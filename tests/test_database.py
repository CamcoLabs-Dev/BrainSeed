import io
import json
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

from brainseed.cli import main

try:
    import sqlite3
except ImportError:
    sqlite3 = None


@unittest.skipUnless(sqlite3, "Python build has no SQLite support")
class DatabaseTests(unittest.TestCase):
    def setUp(self):
        workspace = tempfile.TemporaryDirectory()
        self.addCleanup(workspace.cleanup)
        self.root = Path(workspace.name)
        self.database = self.root / "data #1%.sqlite3"
        self.csv_file = self.root / "snapshot.csv"
        self.assertEqual(self.run_db("init", str(self.database)), {
            "database": self.database.name, "status": "created",
        })

    def run_db(self, *args, error=None):
        stdout, stderr = io.StringIO(), io.StringIO()
        with redirect_stdout(stdout), redirect_stderr(stderr):
            status = main(["db", *args])
        if error is not None:
            self.assertEqual((status, stdout.getvalue()), (1, ""))
            self.assertIn(error, stderr.getvalue())
            return
        self.assertEqual((status, stderr.getvalue()), (0, ""))
        return json.loads(stdout.getvalue())

    def import_snapshot(self, text, table="inventory", error=None):
        self.csv_file.write_text(text, encoding="utf-8-sig")
        return self.run_db("import-csv", str(self.database), table, str(self.csv_file),
                           "--integer", "quantity", error=error)

    def query(self, sql, *args, error=None):
        return self.run_db("query", str(self.database), sql, *args, error=error)

    def test_import_preserves_ids_and_supports_counts_and_totals(self):
        result = self.import_snapshot("sku,quantity\n001,2\n002,5\n003,\n")
        self.assertEqual(result["rows_imported"], 3)
        self.assertEqual(self.query("SELECT sku, quantity FROM inventory ORDER BY sku")["rows"], [
            ["001", 2], ["002", 5], ["003", None],
        ])
        self.assertEqual(self.query("SELECT COUNT(*) FROM inventory")["rows"], [[3]])
        self.assertEqual(self.query("SELECT SUM(quantity) AS units FROM inventory")["rows"], [[7]])

    def test_invalid_row_rolls_back_and_can_be_retried(self):
        self.import_snapshot("sku,quantity\nA,2\nB,two\n", error="Expected an integer")
        self.assertEqual(self.query("SELECT name FROM sqlite_schema WHERE type = 'table'")["rows"], [])
        self.assertEqual(self.import_snapshot("sku,quantity\nA,2\nB,3\n")["rows_imported"], 2)

    def test_existing_data_is_preserved(self):
        self.import_snapshot("sku,quantity\nA,2\n")
        self.run_db("init", str(self.database), error="exists")
        self.import_snapshot("sku,quantity\nA,99\n", error="already exists")
        self.assertEqual(self.query("SELECT quantity FROM inventory")["rows"], [[2]])

    def test_query_rejects_changes_and_external_databases(self):
        self.import_snapshot("sku,quantity\nA,2\n")
        other = self.root / "other.sqlite3"
        for statement in (
            "UPDATE inventory SET quantity = 99",
            f"ATTACH DATABASE '{other.as_posix()}' AS other",
            f"VACUUM INTO '{other.as_posix()}'",
        ):
            with self.subTest(statement=statement):
                self.query(statement, error="authoriz")
        self.assertFalse(other.exists())
        self.assertEqual(self.query("SELECT quantity FROM inventory")["rows"], [[2]])

    def test_quoted_headers_and_bounded_output(self):
        self.import_snapshot(f'sku,"Item ""label""",quantity\nA,{"x" * 250},1\nB,Paper,2\n', "stock now")
        result = self.query('SELECT "Item ""label""", quantity FROM "stock now" ORDER BY sku', "--limit", "1")
        self.assertEqual(result["columns"], ['Item "label"', "quantity"])
        self.assertEqual(result["rows"], [["x" * 240, 1]])
        self.assertTrue(result["has_more"])
        self.assertEqual(result["truncated_cells"], 1)
