"""Prepare independent working and demonstration databases for the current user."""

import os
import sqlite3
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory

from .database import import_csv, init_database, query_database

REORDER = "SELECT sku, item, on_hand FROM inventory WHERE on_hand <= reorder_at ORDER BY sku"
EXPECTED = [["001", "Paper", 4], ["003", "Tape", 2]]


def _demo_rows(path: Path) -> list:
    snapshot = query_database(path, "SELECT sku, item, on_hand, reorder_at FROM inventory ORDER BY sku", 3)
    inventory = [["001", "Paper", 4, 5], ["002", "Labels", 18, 10], ["003", "Tape", 2, 3]]
    if snapshot["has_more"] or snapshot["rows"] != inventory:
        raise ValueError("Unexpected demo inventory. Choose another data directory or restore the demo.")
    answer = query_database(path, REORDER, len(EXPECTED))
    if answer["has_more"] or answer["rows"] != EXPECTED:
        raise ValueError("Unexpected demo inventory. Choose another data directory or restore the demo.")
    return answer["rows"]


def _prepare(path: Path, stage: Path, *, demo: bool) -> str:
    status = "existing"
    if not path.exists():
        candidate = stage / path.name
        init_database(candidate)
        if demo:
            import_csv(candidate, "inventory", Path(__file__).with_name("inventory.csv"),
                       ["on_hand", "reorder_at"])
            _demo_rows(candidate)
        # Publish only a finished, closed database. A concurrent winner owns its file.
        try:
            os.link(candidate, path)
            status = "created"
        except FileExistsError:
            pass
    if path.is_symlink() or not path.is_file():
        raise ValueError(f"Expected a regular database file at {path}")
    with path.open("rb") as stream:
        if stream.read(16) != b"SQLite format 3\x00":
            raise ValueError(f"Invalid SQLite header in {path.name}. Select a valid database directory.")
    mode = "ro" if demo else "rw"
    with closing(sqlite3.connect(f"{path.as_uri()}?mode={mode}", uri=True, timeout=1)) as conn:
        conn.execute("PRAGMA trusted_schema = OFF")
        if not demo:
            conn.execute("BEGIN IMMEDIATE")
        if conn.execute("PRAGMA quick_check(1)").fetchone() != ("ok",):
            raise ValueError(f"Integrity check failed for {path.name}. Restore a verified backup.")
    return status


def setup(directory: Path) -> dict:
    root = directory.expanduser().resolve()
    for parent in (root, *root.parents):
        if ((parent / "pyproject.toml").is_file() and (parent / "src/brainseed").is_dir()
                or (parent / "install_brainseed.py").is_file()):
            raise ValueError("Choose a data directory outside the BrainSeed project.")
    root.mkdir(mode=0o700, parents=True, exist_ok=True)
    work = root / "brainseed.sqlite3"
    demo = root / "inventory-demo.sqlite3"
    if work.exists() and demo.exists() and work.samefile(demo):
        raise ValueError("Choose separate files for the working database and inventory demo.")
    try:
        with TemporaryDirectory(dir=root, prefix=".brainseed-setup-") as temporary:
            stage = Path(temporary)
            work_status = _prepare(work, stage, demo=False)
            demo_status = _prepare(demo, stage, demo=True)
            rows = _demo_rows(demo)
    except (sqlite3.Error, OSError) as error:
        raise RuntimeError(f"Setup in {root}: {error}. Check permissions, free space, "
                           "local hard-link support and open database transactions; then retry.") from error
    return {"status": "ok", "directory": str(root), "sqlite": sqlite3.sqlite_version,
            "working_database": {"path": str(work), "status": work_status},
            "demo": {"path": str(demo), "status": demo_status, "table": "inventory", "rows": rows}}
