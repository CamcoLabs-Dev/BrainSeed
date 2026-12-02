#!/bin/sh
set -eu
if ! command -v python3 >/dev/null 2>&1; then
    echo "Install Python 3.11 or newer with sqlite3 and venv, then retry." >&2
    exit 1
fi
exec python3 "$(dirname "$0")/install_brainseed.py" "$@"
