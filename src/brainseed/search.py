"""Read-only retrieval over a local Markdown directory."""

import os
import re
import stat
from collections.abc import Iterator
from itertools import islice
from pathlib import Path

MAX_EXCERPT_LENGTH = 240


def _raise_walk_error(error: OSError) -> None:
    raise error


def _matching_lines(root: Path, pattern: re.Pattern[str]) -> Iterator[dict[str, str | int | bool]]:
    for directory, subdirs, files in os.walk(root, onerror=_raise_walk_error):
        subdirs[:] = sorted(name for name in subdirs if not name.startswith("."))
        for name in sorted(files):
            if name.startswith(".") or not name.lower().endswith(".md"):
                continue
            path = Path(directory) / name
            if not stat.S_ISREG(path.lstat().st_mode):
                continue
            with path.open(encoding="utf-8-sig") as note:
                for number, line in enumerate(note, start=1):
                    text = line.strip()
                    match = pattern.search(text)
                    if match is None:
                        continue
                    start = max(0, match.start() - 40) if len(text) > MAX_EXCERPT_LENGTH else 0
                    excerpt = text[start:start + MAX_EXCERPT_LENGTH]
                    yield {
                        "path": path.relative_to(root).as_posix(),
                        "line": number,
                        "excerpt": excerpt,
                        "excerpt_truncated": len(excerpt) < len(text),
                    }


def search(root: Path, query: str, limit: int) -> dict:
    """Return up to limit matches for a nonempty query and a positive limit."""
    if not root.is_dir():
        raise NotADirectoryError(f"Not a notes directory: {root}")
    pattern = re.compile(re.escape(query), re.IGNORECASE)
    matches = _matching_lines(root, pattern)
    try:
        found = list(islice(matches, limit + 1))
    finally:
        matches.close()
    return {"matches": found[:limit], "has_more": len(found) > limit}
