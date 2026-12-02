import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

from brainseed.cli import console_main, main
from brainseed.search import search


class DoctorTests(unittest.TestCase):
    def test_verifies_citation_and_cleans_up_fixture(self):
        stdout = io.StringIO()
        with patch("brainseed.cli.search", wraps=search) as run_search, redirect_stdout(stdout):
            status = main(["doctor"])

        self.assertEqual(status, 0)
        self.assertEqual(json.loads(stdout.getvalue()), {
            "status": "ok", "check": "markdown_search", "path": "sample.md", "line": 3,
        })
        root = run_search.call_args.args[0]
        self.assertFalse(root.exists())

    def test_unexpected_citation_fails_the_installation_check(self):
        wrong_citation = {
            "path": "sample.md", "line": 2, "excerpt": "Release checklist: verify the backup.",
            "excerpt_truncated": False,
        }
        result = {"matches": [wrong_citation], "has_more": False}
        stdout, stderr = io.StringIO(), io.StringIO()
        with patch("brainseed.cli.search", return_value=result):
            with redirect_stdout(stdout), redirect_stderr(stderr):
                status = main(["doctor"])

        self.assertEqual((status, stdout.getvalue()), (1, ""))
        self.assertIn("unexpected search result", stderr.getvalue())


class SearchTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name) / "notes"
        self.root.mkdir()

    def write_note(self, path, text):
        note = self.root / path
        note.parent.mkdir(parents=True, exist_ok=True)
        note.write_text(text, encoding="utf-8")
        return note

    def run_search(self, query, *options):
        stdout, stderr = io.StringIO(), io.StringIO()
        with redirect_stdout(stdout), redirect_stderr(stderr):
            status = main(["search", str(self.root), query, *options])
        return status, stdout.getvalue(), stderr.getvalue()

    def test_cites_current_note_and_reports_no_match_after_edit(self):
        note = self.write_note("project/release.MD", "# Example\n\nRelease v1.0\n")
        status, stdout, stderr = self.run_search("release V1.0")
        self.assertEqual((status, stderr), (0, ""))
        self.assertEqual(json.loads(stdout), {
            "matches": [{
                "path": "project/release.MD", "line": 3, "excerpt": "Release v1.0",
                "excerpt_truncated": False,
            }],
            "has_more": False,
        })
        self.assertEqual(note.read_text(encoding="utf-8"), "# Example\n\nRelease v1.0\n")
        note.write_text("Release v1x0\n", encoding="utf-8")
        status, stdout, stderr = self.run_search("release v1.0")
        self.assertEqual((status, stderr), (0, ""))
        self.assertEqual(json.loads(stdout), {"matches": [], "has_more": False})

    def test_console_outputs_readable_utf8_through_a_non_utf8_stream(self):
        self.write_note("menu.md", "# Menu\nCafé ☕\n")
        argv = ["brainseed", "search", str(self.root), "café"]
        with io.BytesIO() as raw, io.TextIOWrapper(raw, encoding="ascii") as stdout:
            with patch.object(sys, "argv", argv), redirect_stdout(stdout):
                self.assertEqual(console_main(), 0)
            stdout.flush()
            output = raw.getvalue()

        self.assertIn("Café ☕".encode("utf-8"), output)
        self.assertEqual(json.loads(output)["matches"][0]["excerpt"], "Café ☕")

    def test_limits_results_and_keeps_late_match_visible(self):
        self.write_note("b.md", "checkpoint\n")
        self.write_note("a.md", f"{'x' * 500} CHECKPOINT {'y' * 500}\n")
        status, stdout, stderr = self.run_search("checkpoint", "--limit", "1")
        self.assertEqual((status, stderr), (0, ""))
        result = json.loads(stdout)
        self.assertTrue(result["has_more"])
        match, = result["matches"]
        self.assertEqual(match["path"], "a.md")
        self.assertTrue(match["excerpt_truncated"])
        self.assertIn("CHECKPOINT", match["excerpt"])
        self.assertLessEqual(len(match["excerpt"]), 240)

    def test_skips_private_paths_and_non_markdown(self):
        self.write_note(".cache/internal.md", "hidden token\n")
        self.write_note(".internal.md", "hidden token\n")
        self.write_note("other.txt", "hidden token\n")
        outside = self.root.with_name("elsewhere")
        outside.mkdir()
        (outside / "outside.md").write_text("hidden token\n", encoding="utf-8")
        try:
            (self.root / "linked.md").symlink_to(outside / "outside.md")
            (self.root / "linked").symlink_to(outside, target_is_directory=True)
        except (OSError, NotImplementedError):
            pass  # Some platforms restrict creation of symbolic links.

        status, stdout, stderr = self.run_search("hidden token")
        self.assertEqual((status, stderr), (0, ""))
        self.assertEqual(json.loads(stdout), {"matches": [], "has_more": False})

    def test_read_error_is_distinct_from_empty_results(self):
        (self.root / "broken.md").write_bytes(b"\xff\xff")
        status, stdout, stderr = self.run_search("anything")
        self.assertEqual((status, stdout), (1, ""))
        self.assertIn("brainseed:", stderr)
