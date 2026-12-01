# Roadmap

Each milestone has an acceptance check. Advance when the current workflow works and the next capability addresses an observed need.

| Milestone | Deliverable | Acceptance check |
| --- | --- | --- |
| M0 — Foundation | Installable CLI, Markdown source, bounded search, onboarding, and architecture notes | Install in a clean environment and use the documented CLI to retrieve a cited line. Edit the source and confirm the next search reflects it. Check empty results, output limits, and excluded paths. |
| M1 — First outside user | A source release candidate and a quickstart tested by someone unfamiliar with the project | One independent tester installs it, points it at their own Markdown folder, and verifies a cited result in under 10 minutes without live help. Record time, onboarding issues, and a baseline for the cases below. |
| M2 — Agent interoperability | A documented way for an agent to consume search output and request only the needed context | Two independent clients complete the same synthetic cases using the CLI contract. Record citation accuracy, returned bytes, and elapsed time. Add an adapter only if a client requires one. |
| M3 — Verified local changes | One scoped write action with an inspectable plan and explicit approval | A synthetic test proves the approved change can be verified, a stale source is rejected, and a retry leaves a single intended change. |

## M1 baseline

Use three synthetic cases that cover an exact hit, a query with no matches, and more matches than the requested limit. Check expected paths and line numbers, the result count, and the `has_more` flag. Record UTF-8 bytes returned and elapsed time on a named test environment. Record onboarding time and friction without collecting the tester's notes. Use that baseline to decide whether better ranking or an index would help.

Before an external release, review the diff, verify the install instructions from a clean checkout, and check the distribution name if publishing to a package registry. Additional storage, integrations, and unattended actions need their own evidence and acceptance criteria.
