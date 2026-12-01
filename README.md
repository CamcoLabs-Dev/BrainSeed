# BrainSeed

BrainSeed is an open-source, model-agnostic framework for building a second brain around files you own. Search local Markdown notes for cited excerpts or use an optional local SQLite database for structured records. Both workflows return JSON that people and tools can verify against the source.

Start with one question you want to answer and a small sample. [Before you install](docs/before-you-install.md)

## Install and verify

Run these commands from the root of a BrainSeed checkout. You need Python 3.11 or newer.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install .
brainseed doctor
```

On Windows PowerShell, create the environment with `py -3 -m venv .venv` and activate it with `.\.venv\Scripts\Activate.ps1`. Then run the same install and verification commands.

`brainseed doctor` searches a synthetic note in a temporary folder and checks the result and its citation. Success returns exit code `0` and JSON with `"status": "ok"` and `"check": "markdown_search"`. A failure returns a nonzero exit code and an explanation on stderr.

For guided setup, open this checkout as a local workspace in Codex or Claude Code, then paste the setup prompt into the session. The guide covers choosing a first workflow, verifying a result, and checking whether connectors are needed. [Open BrainSeed in an assistant](docs/connect-an-assistant.md) · [Setup prompt](docs/onboarding.md#copy-and-paste-prompt)

## Search your first note

```sh
sample_notes="$(mktemp -d)"
printf '# Release process\n\nRelease checklist: verify the backup.\n' > "$sample_notes/release-process.md"
brainseed search "$sample_notes" 'release checklist'
```

On Windows PowerShell, create `release-process.md` in your notes folder with a text editor and pass that folder to `brainseed search`.

The sample query produces this JSON output.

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

For data with rows and columns, start with the [SQLite inventory example](docs/structured-data.md). It covers creating a database, importing a CSV into a new table, and running a read-only query. `brainseed doctor` verifies Markdown retrieval. The inventory example verifies the optional database workflow.

## Work with notes visually

Use any Markdown editor to browse, create, and edit notes. If you choose Obsidian, select **Open folder as vault**, choose your existing notes folder, and use **Search** to find notes manually. [Open an existing folder](https://obsidian.md/help/vault) · [Obsidian Search](https://obsidian.md/help/Plugins/Search)

Point `brainseed search` or your assistant at the same notes folder. BrainSeed reads saved edits on the next search and skips the `.obsidian` settings folder. The shared files work without an Obsidian plugin. For structured records and reports, use the SQLite commands. [Structured data walkthrough](docs/structured-data.md)

## Project

- [Architecture and design rationale](docs/architecture.md)
- [Guided setup for assistants](docs/onboarding.md)
- [Roadmap and acceptance criteria](ROADMAP.md)
- [Third-party attribution](docs/third-party.md)
- [Contributor instructions](AGENTS.md)

Run the checks after installing with `python -m unittest discover -s tests`. BrainSeed is licensed under the [MIT License](LICENSE).
