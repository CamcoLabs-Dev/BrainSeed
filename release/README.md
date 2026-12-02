# Install the BrainSeed review build

Choose the ZIP ending in windows-x64 for Windows 11 x64 or macos-arm64 for Apple silicon. Compare its SHA-256 with the matching entry in SHA256SUMS using PowerShell Get-FileHash or macOS shasum -a 256. Extract the complete ZIP into a folder you own, keeping the hidden .agents and .claude directories. Open a terminal in the extracted BrainSeed folder.

Install Python 3.11 or newer with SQLite and venv. On Windows run `.\install-windows.cmd` in PowerShell. On macOS run `sh install-macos.sh`. The launcher installs the included wheel into .venv offline, runs doctor and prepares the working database and inventory demo. Read any error in the terminal, correct it and rerun the same command. No administrator account is required.

The default data location is BrainSeed-data under your home folder. To select an existing or new local data directory, append `--data-dir "path to data"` to the install command. Use a writable location outside the extracted project on a filesystem that supports hard links.

The setup result lists separate paths for brainseed.sqlite3 and inventory-demo.sqlite3. The new working database starts empty. The demo reorder list should show Paper (001, 4) and Tape (003, 2). Compare these rows with examples/inventory.csv. Repeat setup with the same data directory to verify it again.

Open this extracted folder as a local project in Codex or Claude Code and start a fresh session. Ask it to use brainseed-local to find CAFÉ in examples/retrieval-baseline and verify the line. For the SQL case ask it to verify the demo's total stock against examples/inventory.csv. The CLI is .venv/bin/brainseed on macOS and .venv\Scripts\brainseed.exe on Windows. Run its --help for search, setup, doctor and db commands.

Skills for Slack, Gmail and Google Drive use the host session's authorized tools. See [verification evidence](verification.md) for platform and connector coverage.

## Instalación en español

Elige el ZIP de tu plataforma y compara su SHA-256 con SHA256SUMS. Extrae la carpeta completa, incluidas .agents y .claude. Necesitas Python 3.11 o posterior con SQLite y venv. Abre una terminal en la carpeta BrainSeed extraída y ejecuta `sh install-macos.sh` en macOS o `.\install-windows.cmd` en PowerShell. Para elegir dónde guardar los datos, añade `--data-dir "ruta a datos"` con una carpeta fuera del proyecto.

Comprueba que doctor devuelve `ok` y que la demo muestra Paper (001, 4) y Tape (003, 2). Puedes repetir el comando con la misma carpeta de datos. Si el instalador falla, revisa el mensaje de la terminal y corrige el requisito indicado antes de reintentar.
