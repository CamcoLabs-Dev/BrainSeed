"""Build the wheel and both review ZIPs from a checkout with setuptools >=77."""
import hashlib
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"


def main():
    version = tomllib.loads((ROOT / "pyproject.toml").read_text())["project"]["version"]
    DIST.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as temp:
        subprocess.run([sys.executable, "-m", "pip", "wheel", "--disable-pip-version-check",
                        "--no-deps", "--no-index", "--no-build-isolation", "-w", temp, str(ROOT)], check=True)
        wheel, = Path(temp).glob("*.whl")
        (DIST / wheel.name).write_bytes(wheel.read_bytes())
        products = [DIST / wheel.name]
        for target, launcher in [("macos-arm64", "install-macos.sh"), ("windows-x64", "install-windows.cmd")]:
            archive = DIST / f"BrainSeed-{version}-{target}.zip"
            with ZipFile(archive, "w", ZIP_DEFLATED) as bundle:
                def add(source, name):
                    bundle.write(source, f"BrainSeed/{name}")
                for name in ("LICENSE", "CLAUDE.md"):
                    add(ROOT / name, name)
                for name in ("README.md", "AGENTS.md", "install_brainseed.py", "verification.md", launcher):
                    add(ROOT / "release" / name, name)
                add(wheel, f"wheels/{wheel.name}")
                for source in [ROOT / "examples/inventory.csv", *sorted((ROOT / "examples/retrieval-baseline").glob("*.md"))]:
                    add(source, source.relative_to(ROOT))
                for source in sorted((ROOT / "skills").glob("*/SKILL.md")):
                    for client in (".agents", ".claude"):
                        add(source, f"{client}/skills/{source.parent.name}/SKILL.md")
            products.append(archive)
    lines = [f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n" for p in products]
    (DIST / "SHA256SUMS").write_text("".join(lines), encoding="ascii")


if __name__ == "__main__":
    main()
