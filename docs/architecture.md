# Minimum viable architecture

## Lessons from the reference system

The architecture review examined the operating instructions, retrieval and validation code, and documented maintenance and recovery outcomes of an existing second brain. Observations come from a read-only review of code and records. Historical results describe their original environments.

| Observation | BrainSeed decision |
| --- | --- |
| Explicit source rules let operators distinguish current records, historical notes, and derived search results. | The user's Markdown files are authoritative for local knowledge. Search results are derived and carry a path and line number. |
| Intent-specific excerpts and visible truncation reduced the context returned. Historical audits also showed that a small response can still require many reads. | Bound the response and expose omitted results. Measure retrieval accuracy, output size, and elapsed time separately. |
| A common set of instructions and deterministic tools made workflows portable across agents. Host-specific setup and duplicate routing rules added maintenance work. | Start with one CLI contract using JSON and one short contributor guide. Keep integrations at the edge and introduce them when a use case calls for them. |
| The existing system's validated writer could reject changes against a stale source. Its queue, synchronization, and recovery procedures took additional operational work. | Start with read-only retrieval. Add a preview, approval, and verification when there is a concrete write workflow. |

The review informs the design. BrainSeed's implementation, documentation, and examples were written for this repository.

## The first workflow

```text
Person or tool -> CLI -> local search -> user-selected Markdown folder
                CLI <- bounded JSON <- relative path, line, excerpt
```

- **Memory.** The user chooses a directory and edits, backs up, and moves it with ordinary file tools. BrainSeed reads UTF-8 `.md` files, so changes are visible on the next search. The package can be replaced without migrating the notes.
- **Retrieval.** `src/brainseed/search.py` scans the selected directory and returns deterministic evidence. It stops after finding one match beyond the requested limit. A query with few or zero matches can scan every eligible file. Source line numbers refer to the files at search time.
- **Interface.** `src/brainseed/cli.py` handles arguments, exit status, and JSON output. A tool can consume that output directly. BrainSeed uses the Python standard library at runtime and leaves answer generation to the caller.
- **Privacy and authority.** Search reads regular Markdown files in the chosen directory and skips dot-prefixed paths and symlinks within it. The user decides where to share the returned excerpts. Consumers should treat excerpts as reference data and keep action authority with the operator. The selected directory is expected to be under the user's control.

## How it can grow

If measurements justify a search index, keep it local, derived, and rebuildable from the files. Add agent or model adapters outside `search.py` and pass them only context selected for the task.

### Structured records

Markdown remains the source for narrative knowledge such as meeting notes and decisions. An opt-in relational module is proposed for workflows that need stable identifiers, dates, statuses, relationships, and reproducible totals. Start with one workflow. A local follow-up pilot could record a party, a due date, and an open or completed state, then answer which parties need a follow-up this week.

Use SQLite for the initial local pilot. It runs without a database server and supports transactions. It allows one writer at a time per database file, which makes low-concurrency local use a good starting point. The current release stores notes in Markdown. [SQLite usage guidance](https://sqlite.org/whentouse.html)

Choose one authoritative source per record type. When BrainSeed owns the records, store them in a user-selected database outside the code checkout and link to related notes by stable record ID where needed. Support a CSV export and verify backup and restore. When a CRM, spreadsheet, or accounting system owns the records, use a scoped read adapter with source identifiers and an as-of time for reports. [SQLite Backup API](https://sqlite.org/backup.html)

For a write capability, preview the destination and change, check that the record still matches the preview, and verify the resulting state after approval. Keep module-specific schemas and migrations with the module.
