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

Markdown remains the source for narrative knowledge such as meeting notes and decisions. The optional SQLite module lives in `src/brainseed/database.py`. It creates a database at a user-selected path, imports a CSV into a new table in one transaction, and exposes read-only SQL reporting. The user owns the table structure and chooses how to represent dates, statuses, and amounts. Each query identifies the database and returns bounded JSON.

SQLite runs without a database server and supports transactions. It allows one writer at a time per database file, which makes low-concurrency local use a good starting point. The CSV import is an explicit write. The reporting command opens the specified file read-only and authorizes only query operations on that connection. [SQLite usage guidance](https://sqlite.org/whentouse.html)

Choose one authoritative source per record type. When BrainSeed owns the records, store them in a user-selected database outside the code checkout and link to related notes by stable record ID where needed. When a CRM, spreadsheet, or accounting system owns the records, keep imported data as a snapshot and retain the source name and export date. [Structured data walkthrough](structured-data.md)

For changes to existing records, preview the destination and change, check that the record still matches the preview, and verify the resulting state after approval. Keep workflow-specific schemas and migrations with the workflow. Verify CSV export and backup and restore before relying on a workflow as the system of record. [SQLite Backup API](https://sqlite.org/backup.html)
