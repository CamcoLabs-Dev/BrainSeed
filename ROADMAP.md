# Roadmap

**M1 pilot validation is active.** The 0.2.0rc1 artifacts for foundation items 1–3 are ready for review. The next checks are an unaided first-use session, a native Windows 11 x64 run, a fresh Codex CLI run, and authorized connector reads. [Pilot and technical evidence](docs/pilot-validation.md#technical-validation-of-020rc1) · [Implementation plan](docs/implementation-plan.md)

## Product goal

Give independent professionals and small teams one standard BrainSeed release. A new user should be able to install it independently, verify a sample, and get a source-backed answer from local files, a table, or an app they already use. BrainSeed owns the local tooling and shared skills. The user's assistant manages authorization for connected services. [Adoption plan and questionnaires](docs/adoption-plan.md)

The first release candidates target Windows 11 x64 and macOS on Apple silicon, with local Codex and Claude Code sessions as the assistant targets. Keep the Python source path available and publish support for additional combinations as they pass the same checks. Start with Slack, Gmail, and Google Drive, including Docs and a bounded Sheets read where available. Add Microsoft 365, Calendar, and other services when pilot workflows justify them and their operations pass validation.

## Milestones

| Milestone | Status | Acceptance check |
| --- | --- | --- |
| M0 — Foundation | Verified locally | Install in a clean environment, pass `brainseed doctor`, and retrieve a cited line through the CLI. Edit the source and confirm the next search reflects it. Check empty results, output limits, and excluded paths. |
| M0.1 — Optional SQLite | Verified locally | Create a local database, import the synthetic inventory CSV, and get the expected reorder list. Verify a failed import leaves no partial table, a repeated import preserves existing data, and queries have read-only access. |
| M1 — First outside user | Assisted Windows run reported, hands-on trial pending | One person unfamiliar with the project uses the pre-install guide, installs BrainSeed, passes `brainseed doctor`, and verifies one result from their own notes or a small CSV in under 10 minutes without live help. Record the time, onboarding friction, and test environment. |
| M2.1 — Ready-to-use local workspace | macOS review build checked, Windows pending | Install per user on the target systems. One guided run checks Markdown, initializes a persistent working SQLite database, and opens a separate synthetic inventory demo. Repeat setup preserves data. Successful setup works without a model account and reports actionable errors. |
| M2.2 — Agent interoperability and bundled skills | Claude Code local cases passed, Codex CLI and connected reads pending | Both clients complete the shared synthetic Markdown and SQLite cases in fresh local sessions. Read and cite a test source with each advertised connector capability, and verify the missing-access behavior. Record tested combinations, citation accuracy, returned bytes, and elapsed time. |
| M2.3 — Self-service beta | Planned | Distribute one versioned release with a suitable artifact for each target OS, a short guide, and a published compatibility matrix. Verify clean install, upgrade, and rollback with the user's database unchanged. Observe unaided first use with the pilot cohort. |
| M3 — Structured workflow pilot | Planned after beta validation | Choose one workflow with a user. With synthetic records, generate a report such as overdue follow-ups for a fixed date. Preview and apply one approved update, reject a stale preview, and retry without duplication. Verify the result against a CSV export and a restored backup. |
| M4 — Stable release | Planned | Meet the beta adoption targets, resolve reproducible install or data-preservation blockers, and document the supported upgrade and recovery procedures. Offer a direct per-user install route that works on the declared targets without manually installing Python or Git. Ship validated capabilities and list any workflow still in pilot. |
| M5 — Product maturity | Evidence-driven | Extend connector and platform coverage in order of observed demand. Review support cases and release regressions each cycle. Evaluate a visual workspace, team deployment, or scheduled workflows once a pilot demonstrates a need and establishes verification and recovery criteria. |

The local foundation includes an installation self-test, a copy-and-paste prompt for assistant-guided setup, and a checklist to pick a first workflow. The SQLite example provides a repeatable data test. Share a pinned pilot build for the M1 session. Record that session before inviting the beta cohort. [Pre-install guide](docs/before-you-install.md) · [SQLite walkthrough](docs/structured-data.md)

If pilot users need a visual workflow, evaluate a local interface for browsing and editing notes and managing Markdown tasks across Work and Personal. The [desktop interface reference](docs/desktop-interface/README.md) preserves source for later adaptation.

## Beta targets

| Measure | Proposed target |
| --- | --- |
| Install and recovery | Every advertised OS artifact passes a clean install, repeat install, an upgrade, and a rollback with the documented checks. |
| Activation | At least 8 of the first 10 unaided beta participants verify a useful result in under 10 minutes, from opening the installation instructions. Include both target platforms and both assistants. Report completions and blockers by environment. |
| Connector and retrieval quality | All synthetic acceptance cases pass. Every advertised client, service, and operation combination passes a bounded read, a verified citation, and a missing-access test. |
| Continued use | Record independent reuse at the next scheduled occurrence among participants whose task recurs during follow-up. Report the eligible count, verified repeats, and missing responses. Use this with initial usefulness to decide which workflows to expand. |
| Support load | Track how many users need live help and their first blocker. Prioritize a reproducible blocker or repeated friction and re-run the same case after the fix. |

Keep assisted sessions and synthetic demos visible in the evidence. Record beta results through the [pilot protocol](docs/pilot-validation.md) and the optional [workflow questionnaire](docs/adoption-plan.md#questionnaire-2--what-should-we-learn-from-the-first-workflow). The pilot reports contain timing, outcomes, and sanitized blockers.

## M1 evidence

An outside tester reported a Claude-assisted installation on Windows 10 with Python 3.13. The environment setup through `doctor` took about 20 seconds, plus a couple of minutes to download and extract. The notes example matched the README and all 11 tests passed. The pip update notice and escaped accents were reported as potential points of confusion. The install guide now disables the pip version check for that command. A hands-on run and a specific recurring use case remain pending. [Install and verify](README.md#install-and-verify)

The baseline for commit `b67b654` passed the exact hit, no-match, and overflow cases. All three returned citations were correct. The corresponding JSON payloads were 179, 41, and 320 UTF-8 bytes. The protocol includes the fixture, expected results, and a manual reporting template. [Reproduce the baseline](docs/pilot-validation.md#reproduce-the-retrieval-baseline)

Before an external release, review the diff, verify the install instructions from a clean checkout, and check the distribution name if publishing to a package registry. Additional integrations and unattended actions need their own evidence and acceptance criteria.
