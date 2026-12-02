"""Verify review assets and exercise the native launcher from an extracted ZIP."""
import hashlib
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"


def check_assets():
    for line in (DIST / "SHA256SUMS").read_text().splitlines():
        digest, name = line.split()
        assert hashlib.sha256((DIST / name).read_bytes()).hexdigest() == digest, name
    wheel, = DIST.glob("brainseed-*.whl")
    assert (ROOT / "examples/inventory.csv").read_bytes() == (ROOT / "src/brainseed/inventory.csv").read_bytes()
    for target in ("macos-arm64", "windows-x64"):
        path, = DIST.glob(f"*{target}.zip")
        with ZipFile(path) as archive:
            assert archive.testzip() is None
            assert archive.read(f"BrainSeed/wheels/{wheel.name}") == wheel.read_bytes()
            for client in (".agents", ".claude"):
                for name in ("local", "slack", "gmail", "drive"):
                    source = Path(f"skills/brainseed-{name}/SKILL.md")
                    assert archive.read(f"BrainSeed/{client}/{source.as_posix()}") == (ROOT / source).read_bytes()


def run_native(parent):
    windows = os.name == "nt"
    target = "windows-x64" if windows else "macos-arm64"
    package, = DIST.glob(f"*{target}.zip")
    with ZipFile(package) as archive:
        archive.extractall(parent)
    project = parent / "BrainSeed"
    data = parent / "Datos de prueba"
    if windows:
        launcher = ["cmd", "/d", "/c", "install-windows.cmd"]
        bin_dir = project / ".venv/Scripts"
        python, cli = bin_dir / "python.exe", bin_dir / "brainseed.exe"
    else:
        launcher = ["sh", "install-macos.sh"]
        bin_dir = project / ".venv/bin"
        python, cli = bin_dir / "python", bin_dir / "brainseed"
        missing = subprocess.run(["/bin/sh", "install-macos.sh"], cwd=project, env={**os.environ, "PATH": ""},
                                 capture_output=True)
        assert missing.returncode and b"Install Python 3.11" in missing.stderr

    def run(*args):
        return subprocess.check_output(args, cwd=project).replace(b"\r\n", b"\n")

    run(*launcher, "--data-dir", data)
    work = data / "brainseed.sqlite3"
    fixture = project / "examples/inventory.csv"
    run(cli, "db", "import-csv", work, "stock", fixture, "--integer", "on_hand")
    snapshot = work.read_bytes()
    run(*launcher, "--data-dir", data)
    assert work.read_bytes() == snapshot
    assert json.loads(run(cli, "db", "query", work, "SELECT SUM(on_hand) FROM stock"))["rows"] == [[24]]
    assert json.loads(run(cli, "doctor"))["status"] == "ok"
    report = json.loads(run(cli, "setup", "--data-dir", data))
    assert report["demo"]["rows"] == [["001", "Paper", 4], ["003", "Tape", 2]]
    samples = Path("examples/retrieval-baseline")
    cases = [("CAFÉ", "1", 175, [("01-stock.md", 3)], False),
             ("blueberry", "2", 41, [], False),
             ("reorder", "2", 320, [("01-stock.md", 4), ("02-packing.md", 3)], True)]
    for query, limit, count, refs, more in cases:
        raw = run(cli, "search", samples, query, "--limit", limit)
        result = json.loads(raw)
        assert len(raw) == count and result["has_more"] == more
        assert [(m["path"], m["line"]) for m in result["matches"]] == refs
        for match in result["matches"]:
            lines = (project / samples / match["path"]).read_text(encoding="utf-8").splitlines()
            assert match["excerpt"] == lines[match["line"] - 1]
    subprocess.run([python, "-m", "unittest", "discover", "-s", "tests"], cwd=ROOT, check=True)


if __name__ == "__main__":
    check_assets()
    if len(sys.argv) == 2:
        run_native(Path(sys.argv[1]).resolve())
    else:
        with tempfile.TemporaryDirectory(prefix="BrainSeed revisión ") as tmp:
            run_native(Path(tmp))
