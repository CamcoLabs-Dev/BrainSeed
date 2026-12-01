"""Command-line interface for BrainSeed."""

import argparse
import json
import sys
from pathlib import Path

from .search import search


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="brainseed", description="Search local notes.")
    commands = parser.add_subparsers(dest="command", required=True)
    command = commands.add_parser("search", help="Find a literal phrase in Markdown notes.")
    command.add_argument("directory", type=Path, help="Root directory of your notes.")
    command.add_argument("query", help="Word or phrase to find, ignoring case.")
    command.add_argument(
        "--limit", type=int, choices=range(1, 21), default=5, metavar="N",
        help="Maximum matches (1–20, default 5).",
    )
    args = parser.parse_args(argv)
    query = args.query.strip()
    if not query:
        command.error("query must contain a non-whitespace character")

    try:
        result = search(args.directory.expanduser(), query, args.limit)
    except (OSError, UnicodeError, RuntimeError) as error:
        print(f"brainseed: {error}", file=sys.stderr)
        return 1

    print(json.dumps(result, indent=2))
    return 0
