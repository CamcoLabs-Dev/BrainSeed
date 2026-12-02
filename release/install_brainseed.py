"""Install the adjacent wheel offline into this per-user project."""
import argparse
import subprocess
import sys
from pathlib import Path


def main():
    if sys.version_info < (3, 11):
        sys.exit("Install Python 3.11 or newer with sqlite3 and venv, then retry.")
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-dir", type=Path)
    args = parser.parse_args()
    project = Path(__file__).resolve().parent
    wheels = list((project / "wheels").glob("brainseed-*.whl"))
    if len(wheels) != 1:
        sys.exit("Expected one BrainSeed wheel. Verify and extract the download again.")
    env = project / ".venv"
    subprocess.run([sys.executable, "-m", "venv", str(env)], check=True)
    windows = sys.platform == "win32"
    bin_dir = env / ("Scripts" if windows else "bin")
    python = bin_dir / ("python.exe" if windows else "python")
    cli = bin_dir / ("brainseed.exe" if windows else "brainseed")
    subprocess.run([python, "-m", "pip", "install", "--disable-pip-version-check",
                    "--no-index", "--no-deps", str(wheels[0])], check=True)
    subprocess.run([cli, "doctor"], check=True)
    data_args = ["--data-dir", args.data_dir] if args.data_dir else []
    subprocess.run([cli, "setup", *data_args], check=True)


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as error:
        sys.exit(error.returncode)
