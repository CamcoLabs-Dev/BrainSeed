# BrainSeed

BrainSeed is an open-source, model-agnostic framework for building a second brain around files you own. Search local Markdown notes for cited excerpts or use an optional local SQLite database for structured records. Both workflows return JSON that people and tools can verify against the source.

BrainSeed is maintained by Camco Labs and is available under the [MIT License](LICENSE). Start with one question you want to answer and a small sample. [Before you install](docs/before-you-install.md)

## Current status

The 0.2.0rc2 foundation is a **review build**, not a validated beta release. It adds local setup for a working SQLite database and a separate inventory demo, offline package tooling, and shared skills for local data, Gmail, Google Drive, and Slack. Connector access depends on the assistant session and authorization; connected reads and fresh Codex CLI tests remain to be validated. A native Windows 11 run and an unaided first-use pilot are also pending. See the [roadmap](ROADMAP.md) and [verification record](release/verification.md).

## Install the review package

Review packages can be built for Windows x64 and macOS Apple silicon using the [package instructions](release/README.md). When a ZIP has been provided, extract it to a folder you own and follow its README. Each ZIP includes an offline wheel installer and four project skills for Codex and Claude Code. [Package instructions](release/README.md) · [Verification and open checks](release/verification.md)

Run `brainseed setup` after a source install to check Markdown and SQLite and prepare `~/BrainSeed-data/brainseed.sqlite3` alongside `inventory-demo.sqlite3`. Use `--data-dir PATH` to select another local directory outside the checkout. Compare the demo rows with [the inventory CSV](examples/inventory.csv). Repeat setup reuses valid databases.

## Get the source

On the [BrainSeed GitHub page](https://github.com/CamcoLabs-Dev/BrainSeed) for the version you were given, select **Code → Download ZIP** and extract it. Open a terminal in the extracted folder that contains `pyproject.toml`. If you already cloned BrainSeed, open that folder and switch to the branch or tag you were given. [Download source from GitHub](https://docs.github.com/en/repositories/working-with-files/using-files/downloading-source-code-archives)

## Install and verify

You need Python 3.11 or newer. Use the commands for your system from the folder that contains `pyproject.toml`.

**macOS or Linux (Bash or Zsh)**

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --disable-pip-version-check .
brainseed doctor
```

**Windows (PowerShell)**

Check your Python version with `py -3 --version`. If Python is missing or older than 3.11, install a supported release and reopen PowerShell. [Download Python for Windows](https://www.python.org/downloads/windows/)

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --disable-pip-version-check .
.\.venv\Scripts\brainseed.exe doctor
```

`brainseed doctor` searches a synthetic note in a temporary folder and checks the result and its citation. Success returns exit code `0` and JSON with `"status": "ok"` and `"check": "markdown_search"`. A failure returns a nonzero exit code and an explanation on stderr.

The pip flag skips the check for a newer pip version and keeps installation errors visible. [pip options](https://pip.pypa.io/en/stable/cli/pip/#cmdoption-disable-pip-version-check)

For guided setup, open this checkout as a local workspace in Codex or Claude Code and paste the setup prompt. It runs the same setup and verifies a synthetic result before you choose a workflow. [Open BrainSeed in an assistant](docs/connect-an-assistant.md) · [Setup prompt](docs/onboarding.md#copy-and-paste-prompt)

## Search your first note

```sh
sample_notes="$(mktemp -d)"
printf '# Release process\n\nRelease checklist: verify the backup.\n' > "$sample_notes/release-process.md"
brainseed search "$sample_notes" 'release checklist'
```

On Windows PowerShell, use this example from the same folder.

```powershell
$sampleNotes = Join-Path $env:TEMP ("brainseed-" + [guid]::NewGuid())
New-Item -ItemType Directory -Path $sampleNotes | Out-Null
@('# Release process', '', 'Release checklist: verify the backup.') |
    Set-Content -Path (Join-Path $sampleNotes 'release-process.md') -Encoding utf8
.\.venv\Scripts\brainseed.exe search $sampleNotes 'release checklist'
```

The CLI writes UTF-8 JSON, including when redirected. The sample query produces this output.

```json
{
  "matches": [
    {
      "path": "release-process.md",
      "line": 3,
      "excerpt": "Release checklist: verify the backup.",
      "excerpt_truncated": false
    }
  ],
  "has_more": false
}
```

## Make it yours

- Point the command at a folder of your own UTF-8 Markdown notes. Organize them in any folder structure and edit them in any text editor. Search reads the current files on every run.
- Search for a word or phrase, such as a project name or a procedure. Matching is literal and case-insensitive within a single line. If you want less context to review or pass to a tool, use `--limit 3`.
- Use a dedicated notes folder outside the BrainSeed checkout. Keep credentials out of your notes. Search runs locally without model accounts, network calls, or telemetry. Installing from source may download build tools.

Search skips dot-prefixed files and directories and symbolic links within the selected folder. It returns up to five matches by default (`--limit` accepts 1–20) and up to 240 characters per excerpt. `has_more` indicates an omitted match and `excerpt_truncated` indicates an abbreviated line. Results follow a sorted directory traversal and source line order. A successful search can return an empty list. Input or read errors produce a nonzero exit code and an explanation on stderr.

For data with rows and columns, try the [SQLite inventory example](docs/structured-data.md#try-an-inventory-example) or [create your working database](docs/structured-data.md#create-your-working-database). Each CSV import creates a table and loads the rows. `brainseed doctor` verifies Markdown retrieval. The inventory example verifies the optional database workflow.

## Work with notes visually

Use any Markdown editor to browse, create, and edit notes. If you choose Obsidian, select **Open folder as vault**, choose your existing notes folder, and use **Search** to find notes manually. [Open an existing folder](https://obsidian.md/help/vault) · [Obsidian Search](https://obsidian.md/help/Plugins/Search)

Point `brainseed search` or your assistant at the same notes folder. BrainSeed reads saved edits on the next search and skips the `.obsidian` settings folder. The shared files work without an Obsidian plugin. For structured records and reports, use the SQLite commands. [Structured data walkthrough](docs/structured-data.md)

## Project

- [Architecture and design rationale](docs/architecture.md)
- [Guided setup for assistants](docs/onboarding.md)
- [Roadmap and acceptance criteria](ROADMAP.md)
- [Pilot validation protocol](docs/pilot-validation.md)
- [Potential desktop interface and source reference](docs/desktop-interface/README.md)
- [Third-party attribution](docs/third-party.md)
- [Contributor instructions](AGENTS.md)

After installing, run the checks with `python -m unittest discover -s tests` in the active environment. On Windows PowerShell, use `.\.venv\Scripts\python.exe -m unittest discover -s tests`. BrainSeed is licensed under the [MIT License](LICENSE).
