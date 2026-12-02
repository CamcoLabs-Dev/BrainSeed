# Foundation review evidence · 2026-12-02

Candidate 0.2.0rc1 ships an offline wheel installer in one ZIP per target. Users supply Python 3.11+ with SQLite and venv. Installation without a separately provided runtime, platform trust prompts on a downloaded artifact and unaided first use remain gates for the stable release. No external release was published in this check.

## Local install and data

On macOS 15.7.7 arm64, the pre-change source at 4d8e546 passed 11 installed tests, doctor, the three Markdown baseline cases and the inventory import/query walkthrough. The candidate passed 19 installed tests, including concurrent setup, interrupted demo creation and retry, existing records, a modified demo, a locked database, a read-only directory, missing sqlite3, BOM and header-only CSV, transactional import and restore from a SQLite backup.

The macOS launcher installed and reinstalled from a directory containing spaces and accented characters. Both runs used a separate data directory. The installer reported a missing interpreter and an older Python 3.9 interpreter with an actionable error. The ZIP checks validate SHA-256, CRC, the embedded wheel and all eight native skill copies against the canonical sources.

The demo reorder rows were 001/Paper/4 and 003/Tape/2. A legacy 0.1.0 working database retained the exact file bytes and the verified total of 24 after installing the candidate, reverting to 0.1.0, and reinstalling the candidate. Upgrade checks used Python 3.11.14. The source and target use the same user-defined table schema.

The candidate CLI returned all three expected citations across the exact, empty and overflow cases, with 179, 41 and 320 UTF-8 bytes respectively. One local invocation per case took 28.7, 27.4 and 27.8 ms. These measurements cover CLI output only.

## Assistant and service checks

All rows below concern the macOS project folder on 2026-12-02. Fresh-session tests used only synthetic files. Agent input volume and session elapsed time were not measured.

| Surface | Operation | Observed result |
| --- | --- | --- |
| Claude Code 2.1.220, fresh CLI | Local Markdown search and SQLite report | Verified 01-stock.md line 3 against source, and 24 units against all three inventory CSV rows. |
| Claude Code, MCP disabled | Missing Slack, Gmail, Docs and Sheets reads | Identified the scope and missing operation for each and requested the scoped excerpt or export. |
| Codex CLI 0.147.0, fresh session | Local skill discovery, Markdown, SQLite and service fallbacks | Startup reached the model service, which rejected model access. Client behavior remains unverified. |
| Both clients, Slack | Agreed thread read and checked message permalink | Pending an authorized synthetic thread and an available Slack connector. |
| Both clients, Gmail | Scoped lookup, one message and verified citation | Pending an authorized synthetic test message. |
| Both clients, Drive/Docs | Selected document read and verified citation | Pending an authorized synthetic document. |
| Both clients, Sheets | Selected tab and bounded A1 range with verified citation | Pending an authorized synthetic sheet and range. |

Windows ZIP structure, checksum, fixtures, wheel and skill copies passed inspection on macOS. Windows 11 x64 native install, runtime diagnostics, repeat install, rollback, client discovery and both clients' service operations await a Windows machine. CI is configured to build one wheel, assemble both archives, and test the exact downloads on macOS and Windows Server. Hosted CI has not run for this local branch. The earlier assisted Windows 10 source-install pilot used a different build.

## Reproduce

With Python 3.11+, pip and setuptools 77+ available in a build environment, run `python scripts/build_release.py` at the source root and then `python scripts/check_release.py` on each target. Outputs are in dist/. The check compares both ZIPs, installs the native one in a temporary accented path and runs the installed unittest suite. For a manual legacy round trip, install the 0.1.0 wheel into a temporary environment, initialize a database and import examples/inventory.csv. Record its hash, install the candidate, run setup with that directory, then reinstall the old wheel. At each step query SUM(on_hand) on the imported table and compare the file hash.

## 0.2.0rc2 review

On December 2, 2026, the Apple silicon ZIP passed clean installation, repeat installation, doctor, setup and all 20 installed tests. The three retrieval checks returned 175, 41 and 320 bytes and three verified citations. The CLI now emits accented text directly in UTF-8. The 0.1.0 → rc2 → 0.1.0 → rc2 round trip preserved the working database byte for byte and returned 24 units at every step.

The package verifier uses ZIP member paths on both platforms and compares the bundled skills byte for byte with LF-normalized source files. The Windows Server CI check exercises the Windows launcher. The Windows 11 x64 desktop and trust prompts, fresh Codex CLI cases, authorized connector reads and unaided first use still require evidence before public beta distribution.
