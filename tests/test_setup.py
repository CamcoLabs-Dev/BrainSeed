import json
import os
import subprocess
import sys
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from pathlib import Path

from unittest.mock import patch

try:
    import sqlite3
    from brainseed.setup import EXPECTED, setup
except ImportError:
    sqlite3 = None


@unittest.skipUnless(sqlite3, "Python build has no SQLite support")
class SetupTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name) / "Área de trabajo"

    def test_concurrent_setup_and_restore(self):
        with ThreadPoolExecutor(max_workers=3) as pool:
            results = list(pool.map(setup, [self.root] * 3))
        self.assertEqual([r["working_database"]["status"] for r in results].count("created"), 1)
        self.assertTrue(all(r["demo"]["rows"] == EXPECTED for r in results))
        working = Path(results[0]["working_database"]["path"])
        from brainseed.database import import_csv, query_database
        source = self.root / "accounts.csv"
        source.write_text("account,amount\n001,42\n", encoding="utf-8")
        import_csv(working, "accounts", source, ["amount"])
        source.write_text("account,amount\n", encoding="utf-8-sig")
        import_csv(working, "empty_accounts", source, ["amount"])
        before = working.read_bytes()
        setup(self.root)
        self.assertEqual(working.read_bytes(), before)
        restored = self.root / "restore.sqlite3"
        with closing(sqlite3.connect(working)) as original, closing(sqlite3.connect(restored)) as copy:
            original.backup(copy)
        self.assertEqual(query_database(restored, "SELECT * FROM accounts", 5)["rows"], [["001", 42]])
        self.assertEqual(query_database(restored, "SELECT * FROM empty_accounts", 5)["rows"], [])

    def test_failed_demo_then_retry_and_locked_work(self):
        self.root.mkdir()
        demo = self.root / "inventory-demo.sqlite3"
        demo.write_bytes(b"invalid")
        with self.assertRaisesRegex(ValueError, "header"):
            setup(self.root)
        self.assertEqual(demo.read_bytes(), b"invalid")
        self.assertFalse(list(self.root.glob(".brainseed-setup-*")))
        demo.unlink()
        self.assertEqual(setup(self.root)["working_database"]["status"], "existing")
        with closing(sqlite3.connect(self.root / "brainseed.sqlite3")) as conn:
            conn.execute("BEGIN IMMEDIATE")
            with self.assertRaisesRegex(RuntimeError, "locked"):
                setup(self.root)
        self.assertEqual(setup(self.root)["demo"]["rows"], EXPECTED)

    def test_interrupted_import_then_retry(self):
        with patch("brainseed.setup.import_csv", side_effect=KeyboardInterrupt):
            with self.assertRaises(KeyboardInterrupt):
                setup(self.root)
        self.assertEqual([p.name for p in self.root.iterdir()], ["brainseed.sqlite3"])
        self.assertEqual(setup(self.root)["demo"]["rows"], EXPECTED)

    def test_rejects_project_and_aliased_databases(self):
        (self.root / "src/brainseed").mkdir(parents=True)
        marker = self.root / "pyproject.toml"
        marker.touch()
        with self.assertRaisesRegex(ValueError, "outside"):
            setup(self.root / "user-data")
        self.assertFalse((self.root / "user-data").exists())
        marker.unlink()
        report = setup(self.root)
        work = Path(report["working_database"]["path"])
        work.unlink()
        os.link(report["demo"]["path"], work)
        with self.assertRaisesRegex(ValueError, "separate"):
            setup(self.root)

    def test_modified_demo_is_preserved_and_reported(self):
        demo = setup(self.root)["demo"]["path"]
        with closing(sqlite3.connect(demo)) as conn, conn:
            conn.execute("UPDATE inventory SET on_hand = 99 WHERE sku = '002'")
        before = Path(demo).read_bytes()
        with self.assertRaisesRegex(ValueError, "Unexpected demo inventory"):
            setup(self.root)
        self.assertEqual(Path(demo).read_bytes(), before)

    def test_invalid_work(self):
        self.root.mkdir()
        work = self.root / "brainseed.sqlite3"
        work.touch()
        with self.assertRaisesRegex(ValueError, "header"):
            setup(self.root)
        self.assertEqual(work.read_bytes(), b"")
        self.assertFalse((self.root / "inventory-demo.sqlite3").exists())

    @unittest.skipIf(os.name == "nt" or getattr(os, "geteuid", lambda: 0)() == 0, "POSIX permissions")
    def test_read_only_directory(self):
        self.root.mkdir(mode=0o500)
        self.addCleanup(self.root.chmod, 0o700)
        with self.assertRaisesRegex(RuntimeError, "permissions"):
            setup(self.root)

    def test_absent_sqlite_keeps_doctor_available(self):
        code = ("import sys; sys.modules['sqlite3']=None; from brainseed.cli import main; "
                "raise SystemExit(main(sys.argv[1:]))")
        def run(*args):
            return subprocess.run([sys.executable, "-c", code, *args], capture_output=True, text=True)
        self.assertEqual(json.loads(run("doctor").stdout)["status"], "ok")
        result = run("setup", "--data-dir", str(self.root))
        self.assertEqual(result.returncode, 1)
        self.assertIn("sqlite3 support", result.stderr)
        self.assertFalse(self.root.exists())
