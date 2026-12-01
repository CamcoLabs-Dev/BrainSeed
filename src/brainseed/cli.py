"""Command-line interface for BrainSeed."""

import argparse
import json
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from .search import search


def _check_installation() -> dict[str, str | int]:
    filename = "sample.md"
    excerpt = "Release checklist: verify the backup."
    expected = {
        "path": filename, "line": 3, "excerpt": excerpt, "excerpt_truncated": False,
    }
    with TemporaryDirectory(prefix="brainseed-doctor-") as directory:
        root = Path(directory)
        (root / filename).write_text(f"# Example\n\n{excerpt}\n", encoding="utf-8")
        result = search(root, "release checklist", 1)
        if result != {"matches": [expected], "has_more": False}:
            raise RuntimeError("Installation check returned an unexpected search result.")

    return {"status": "ok", "check": "markdown_search", "path": filename, "line": 3}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="brainseed", description="Work with local notes.")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("doctor", help="Verify the installation using a temporary sample note.")
    command = commands.add_parser("search", help="Find a literal phrase in Markdown notes.")
    command.add_argument("directory", type=Path, help="Root directory of your notes.")
    command.add_argument("query", help="Word or phrase to find, ignoring case.")
    command.add_argument(
        "--limit", type=int, choices=range(1, 21), default=5, metavar="N",
        help="Maximum matches (1–20, default 5).",
    )
    args = parser.parse_args(argv)

    try:
        if args.command == "doctor":
            result = _check_installation()
        else:
            query = args.query.strip()
            if not query:
                command.error("query must contain a non-whitespace character")
            result = search(args.directory.expanduser(), query, args.limit)
    except (OSError, UnicodeError, RuntimeError) as error:
        print(f"brainseed: {error}", file=sys.stderr)
        return 1

    print(json.dumps(result, indent=2))
    return 0
