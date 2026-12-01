"""Local SQLite storage and read-only reporting."""

import csv
import os
import re
import sqlite3
from contextlib import closing
from pathlib import Path

MAX_QUERY_COLUMNS = 20
MAX_CELL_LENGTH = 240


def _connect(path: Path, mode: str) -> sqlite3.Connection:
    if not path.is_file():
        raise FileNotFoundError(f"Database file does not exist: {path}")
    return sqlite3.connect(f"{path.resolve().as_uri()}?mode={mode}", uri=True)


def init_database(path: Path) -> dict[str, str]:
    """Create a database at a new path, without opening an existing file for writing."""
    descriptor = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    os.close(descriptor)
    try:
        with closing(_connect(path, "rw")) as connection:
            connection.execute("VACUUM")
    except BaseException:
        path.unlink(missing_ok=True)
        raise
    return {"database": path.name, "status": "created"}


def _identifier(value: str) -> str:
    if not value.strip() or "\x00" in value:
        raise ValueError("Table and column names must be nonempty and contain no null characters.")
    return '"' + value.replace('"', '""') + '"'


def import_csv(path: Path, table: str, source: Path, integers: list[str]) -> dict[str, str | int]:
    """Import the CSV as one new table in a single transaction."""
    table_name = _identifier(table)
    with source.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream, strict=True)
        columns = [name.strip() for name in next(reader, [])]
        if not columns or len({name.casefold() for name in columns}) != len(columns):
            raise ValueError("CSV needs a header with unique column names.")
        unknown = sorted(set(integers) - set(columns))
        if unknown:
            raise ValueError(f"Unknown integer column: {', '.join(unknown)}")
        integer_positions = [index for index, name in enumerate(columns) if name in integers]
        definitions = ", ".join(
            f"{_identifier(name)} {'INTEGER' if name in integers else 'TEXT'}" for name in columns
        )
        placeholders = ", ".join("?" for _ in columns)
        insert = f"INSERT INTO {table_name} VALUES ({placeholders})"
        # SQLite's implicit transaction for DML would leave the CREATE outside the transaction.
        with closing(_connect(path, "rw")) as connection, connection:
            connection.execute("BEGIN")
            connection.execute(f"CREATE TABLE {table_name} ({definitions})")
            count = 0
            for row in reader:
                if len(row) != len(columns):
                    raise ValueError(f"CSV line {reader.line_num} has the wrong number of fields.")
                values: list[str | int | None] = list(row)
                for index in integer_positions:
                    cell = row[index].strip()
                    if not cell:
                        values[index] = None
                        continue
                    if not re.fullmatch(r"[+-]?[0-9]+", cell):
                        raise ValueError(f"Expected an integer for '{columns[index]}' on CSV line {reader.line_num}.")
                    number = int(cell)
                    if not -(2**63) <= number < 2**63:
                        raise ValueError(f"Integer out of range for '{columns[index]}' on CSV line {reader.line_num}.")
                    values[index] = number
                connection.execute(insert, values)
                count += 1
    return {"database": path.name, "table": table, "source": source.name, "rows_imported": count}


def _authorize_query(
    action: int, _name: str | None, detail: str | None, database: str | None, _origin: str | None,
) -> int:
    if action == sqlite3.SQLITE_SELECT:
        return sqlite3.SQLITE_OK
    # SQLite can omit the schema when a table is used without naming a column, as in COUNT(*).
    if action == sqlite3.SQLITE_READ and database in (None, "main"):
        return sqlite3.SQLITE_OK
    if action == sqlite3.SQLITE_FUNCTION and (detail or "").lower() != "load_extension":
        return sqlite3.SQLITE_OK
    return sqlite3.SQLITE_DENY


def query_database(path: Path, sql: str, limit: int) -> dict:
    """Return bounded JSON-compatible results from one read-only query."""
    with closing(_connect(path, "ro")) as connection:
        connection.execute("PRAGMA trusted_schema = OFF")
        connection.set_authorizer(_authorize_query)
        cursor = connection.execute(sql)
        if cursor.description is None:
            raise ValueError("Provide a single SQL SELECT query.")
        columns = [column[0] for column in cursor.description]
        if len(columns) > MAX_QUERY_COLUMNS:
            raise ValueError(f"Select at most {MAX_QUERY_COLUMNS} columns.")
        fetched = cursor.fetchmany(limit + 1)

    rows = []
    truncated_cells = 0
    for raw_row in fetched[:limit]:
        row = []
        for value in raw_row:
            if isinstance(value, bytes):
                raise ValueError("Select text or use hex() for binary values.")
            if isinstance(value, str) and len(value) > MAX_CELL_LENGTH:
                value = value[:MAX_CELL_LENGTH]
                truncated_cells += 1
            row.append(value)
        rows.append(row)
    return {
        "database": path.name,
        "columns": columns,
        "rows": rows,
        "has_more": len(fetched) > limit,
        "truncated_cells": truncated_cells,
    }
