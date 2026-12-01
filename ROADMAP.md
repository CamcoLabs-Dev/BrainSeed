# Roadmap

**Feature development is paused.** The current work is M1 pilot validation. M2 and M3 remain planned while the pause is in effect. Use the pilot evidence and the repeatable baseline to evaluate future improvements. [Pilot validation protocol](docs/pilot-validation.md)

| Milestone | Status | Acceptance check |
| --- | --- | --- |
| M0 — Foundation | Verified locally | Install in a clean environment, pass `brainseed doctor`, and retrieve a cited line through the CLI. Edit the source and confirm the next search reflects it. Check empty results, output limits, and excluded paths. |
| M0.1 — Optional SQLite | Verified locally | Create a local database, import the synthetic inventory CSV, and get the expected reorder list. Verify a failed import leaves no partial table, a repeated import preserves existing data, and queries have read-only access. |
| M1 — First outside user | Assisted Windows run reported, hands-on trial pending | One person unfamiliar with the project uses the pre-install guide, installs BrainSeed, passes `brainseed doctor`, and verifies one result from their own notes or a small CSV in under 10 minutes without live help. Record the time, onboarding friction, and test environment. |
| M2 — Agent interoperability | Setup documented, cross-agent test pending | Start fresh local sessions in Codex and Claude Code. Confirm both use the shared project instructions and complete the same synthetic Markdown and SQLite cases. Record citation accuracy, returned bytes, and elapsed time. Add an adapter only if a client requires one. |
| M3 — Structured workflow pilot | Planned | Choose one workflow with a user. With synthetic records, generate a report such as overdue follow-ups for a fixed date. Preview and apply one approved update, reject a stale preview, and retry without duplication. Verify the result against a CSV export and a restored backup. |

The local foundation includes an installation self-test, a copy-and-paste prompt for assistant-guided setup, and a checklist to pick a first workflow. The SQLite example provides a repeatable data test. Share the pilot branch with testers before a formal release. [Pre-install guide](docs/before-you-install.md) · [SQLite walkthrough](docs/structured-data.md)

## M1 evidence

An outside tester reported a Claude-assisted installation on Windows 10 with Python 3.13. The environment setup through `doctor` took about 20 seconds, plus a couple of minutes to download and extract. The notes example matched the README and all 11 tests passed. The pip update notice and escaped accents were reported as potential points of confusion. A hands-on run and a specific recurring use case remain pending.

The baseline for commit `b67b654` passed the exact hit, no-match, and overflow cases. All three returned citations were correct. The corresponding JSON payloads were 179, 41, and 320 UTF-8 bytes. The protocol includes the fixture, expected results, and a manual reporting template. [Reproduce the baseline](docs/pilot-validation.md#reproduce-the-retrieval-baseline)

Before an external release, review the diff, verify the install instructions from a clean checkout, and check the distribution name if publishing to a package registry. Additional integrations and unattended actions need their own evidence and acceptance criteria.
