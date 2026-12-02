"""Command-line interface for BrainSeed."""

import argparse
import csv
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


def _add_database_commands(commands: argparse.ArgumentParser) -> None:
    database_commands = commands.add_subparsers(dest="database_command", required=True)
    initialize = database_commands.add_parser("init", help="Create an empty local SQLite database.")
    initialize.add_argument("database", type=Path, help="New database file in an existing directory.")
    load = database_commands.add_parser("import-csv", help="Import a CSV into a new table.")
    load.add_argument("database", type=Path)
    load.add_argument("table")
    load.add_argument("csv_file", type=Path)
    load.add_argument(
        "--integer", action="append", default=[], metavar="COLUMN",
        help="Import this column as a whole number. May be repeated.",
    )
    query = database_commands.add_parser("query", help="Run one read-only SQL SELECT query.")
    query.add_argument("database", type=Path)
    query.add_argument("sql", help="SQL SELECT statement.")
    query.add_argument(
        "--limit", type=int, choices=range(1, 21), default=5, metavar="N",
        help="Maximum rows (1–20, default 5).",
    )


def _run_database_command(args: argparse.Namespace) -> dict:
    try:
        import sqlite3

        from . import database
    except ImportError as error:
        raise RuntimeError("SQLite commands require a Python build with sqlite3 support.") from error

    path = args.database.expanduser()
    try:
        if args.database_command == "init":
            return database.init_database(path)
        if args.database_command == "import-csv":
            return database.import_csv(path, args.table, args.csv_file.expanduser(), args.integer)
        return database.query_database(path, args.sql, args.limit)
    except (csv.Error, sqlite3.Error) as error:
        raise RuntimeError(str(error)) from error


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="brainseed", description="Work with local notes and records.")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("doctor", help="Verify the installation using a temporary sample note.")
    setup_command = commands.add_parser("setup", help="Verify Markdown and prepare local working and demo databases.")
    setup_command.add_argument("--data-dir", type=Path, default=Path.home() / "BrainSeed-data")
    _add_database_commands(commands.add_parser("db", help="Work with an optional local SQLite database."))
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
        elif args.command == "setup":
            try:
                from .setup import setup
            except ImportError as error:
                raise RuntimeError("Setup requires a Python build with sqlite3 support.") from error
            markdown = _check_installation()
            result = {**setup(args.data_dir), "markdown": markdown}
        elif args.command == "db":
            result = _run_database_command(args)
        else:
            query = args.query.strip()
            if not query:
                command.error("query must contain a non-whitespace character")
            result = search(args.directory.expanduser(), query, args.limit)
        output = json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False)
    except (OSError, ValueError, RuntimeError) as error:
        print(f"brainseed: {error}", file=sys.stderr)
        return 1

    print(output)
    return 0


def console_main() -> int:
    """Use UTF-8 for CLI output, including when redirected."""
    sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    return main()
