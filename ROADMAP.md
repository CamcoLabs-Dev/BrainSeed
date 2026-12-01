# Roadmap

Each milestone has an acceptance check. Advance when the current workflow works and the next capability addresses an observed need.

| Milestone | Status | Acceptance check |
| --- | --- | --- |
| M0 — Foundation | Verified locally | Install in a clean environment, pass `brainseed doctor`, and retrieve a cited line through the CLI. Edit the source and confirm the next search reflects it. Check empty results, output limits, and excluded paths. |
| M0.1 — Optional SQLite | Verified locally | Create a local database, import the synthetic inventory CSV, and get the expected reorder list. Verify a failed import leaves no partial table, a repeated import preserves existing data, and queries have read-only access. |
| M1 — First outside user | Pending independent test | One person unfamiliar with the project uses the pre-install guide, installs BrainSeed, passes `brainseed doctor`, and verifies one result from their own notes or a small CSV in under 10 minutes without live help. Record the time, onboarding friction, and test environment. |
| M2 — Agent interoperability | Setup documented, cross-agent test pending | Start fresh local sessions in Codex and Claude Code. Confirm both use the shared project instructions and complete the same synthetic Markdown and SQLite cases. Record citation accuracy, returned bytes, and elapsed time. Add an adapter only if a client requires one. |
| M3 — Structured workflow pilot | Planned | Choose one workflow with a user. With synthetic records, generate a report such as overdue follow-ups for a fixed date. Preview and apply one approved update, reject a stale preview, and retry without duplication. Verify the result against a CSV export and a restored backup. |

The local foundation includes an installation self-test, a copy-and-paste prompt for assistant-guided setup, and a checklist to pick a first workflow. The SQLite example provides a repeatable data test. Share the pilot branch with testers before a formal release. [Pre-install guide](docs/before-you-install.md) · [SQLite walkthrough](docs/structured-data.md)

## M1 baseline

For the first Windows run, have the tester download the ZIP from the shared branch and use the PowerShell instructions. Record the Python version, whether `brainseed doctor` returned `ok`, the elapsed time to an example result, and the first point of friction. Ask what task they would try next. Use synthetic data for the example. [Windows installation](README.md#install-and-verify)

Use three synthetic cases that cover an exact hit, a query with no matches, and more matches than the requested limit. Check expected paths and line numbers, the result count, and the `has_more` flag. Record UTF-8 bytes returned and elapsed time on a named test environment. Record onboarding time and friction without collecting the tester's notes. Use that baseline to decide whether better ranking or an index would help.

Record how the tester adds, finds, and verifies an item, including whether they can do it with their preferred editor or assistant. If a recurring task still requires terminal work that blocks users, prototype a view for that task. For example, a local read-only inventory view could run one saved SQLite query. Accept it when a user gets the expected result without opening a terminal and the view matches the CLI output.

Start the structured pilot once a user identifies a recurring workflow that needs reliable filters, relationships, or totals. Record which system owns the records before designing the workflow. If an existing system owns the records, use an authorized sample or dated export for initial evaluation.

Before an external release, review the diff, verify the install instructions from a clean checkout, and check the distribution name if publishing to a package registry. Additional integrations and unattended actions need their own evidence and acceptance criteria.
