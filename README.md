# BrainSeed

BrainSeed is an open-source, model-agnostic framework for building a second brain around files you own. This foundation lets you search local Markdown notes and retrieve short excerpts with a source path and line number. People can verify the result in any text editor, and tools can consume the same output as JSON.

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

For guided setup, give the [setup prompt] and the link to this repository to an assistant. The guide covers interviewing the user, verifying a first workflow, and checking whether connectors are needed.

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

## Project

- [Architecture and design rationale](docs/architecture.md)
- [Guided setup for assistants](docs/onboarding.md)
- [Roadmap and acceptance criteria](ROADMAP.md)
- [Third-party attribution](docs/third-party.md)
- [Contributor instructions](AGENTS.md)

Run the checks after installing with `python -m unittest discover -s tests`. BrainSeed is licensed under the [MIT License](LICENSE).

[setup prompt]: docs/onboarding.md#copy-and-paste-prompt
