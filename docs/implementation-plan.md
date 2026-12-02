# BrainSeed implementation plan

Build the first self-service release in a separate branch after the plan is approved. The deliverable is one versioned BrainSeed package per target platform with the same guided setup, local tools, demo, and bundled connector skills. [Product roadmap](../ROADMAP.md) · [Adoption plan](adoption-plan.md)

## Branch and first slice

- Review the current `pilot/validation-protocol` diff. Land the agreed pilot and product documentation in a reviewable change. Keep unrelated local edits in their existing checkout.
- Start `codex/brainseed-product-foundation` from the reviewed commit in a separate worktree. Before changing runtime code, capture `doctor`, the unittest suite, the Markdown retrieval baseline, and the inventory walkthrough as the comparison point. Record the current Windows path and the first unaided pilot session before starting the beta cohort. [Pilot protocol](pilot-validation.md)
- Implement the local first-run path before packaging or connector work. Keep each deliverable reviewable and verify the installed artifact at every step. Merge through reviewed pull requests and use tags for external pilot builds.

## Implementation sequence

| Order | Deliverable | Implementation | Required check |
| --- | --- | --- | --- |
| 1 | Local setup and diagnostics | Add a proposed `brainseed setup` command. Use one documented per-user data location and allow an explicit path. Reuse existing database creation, CSV import, and read-only reporting. Keep `brainseed doctor` compatible and expose separate setup or diagnostic results for SQLite and the working directory. | Run setup on a clean directory and a directory with real-format test data. Check repeat setup, a failed step followed by retry, a locked or invalid database, and missing SQLite. Verify both the demo answer and unchanged existing data. |
| 2 | Standard installation and release artifact | Build a tested wheel for the Python path. Bundle the wheel or executable with the project folder, instructions, and synthetic fixtures. Reserve space for both skill directories in the beta artifact. Try a per-user package for Windows 11 x64 and macOS Apple silicon. Use the installer experiment to select the simplest supportable artifact that meets the stable release requirements. | Find the correct download, install from a path with spaces and accented characters, run `doctor`, open the project in the chosen assistant, and run the demo. Test with and without a compatible Python runtime. Keep install errors visible. Validate the release's contents and integrity. |
| 3 | Bundled service skills | Author shared skills for Slack, Gmail, and Google Drive. Include giving a document citation and reading a bounded Sheets range in the Google Drive checks. Add a shared local data skill for Markdown and CSV/SQLite. Package one canonical source for each skill into both native project directories. | Compare the shipped copies and start fresh sessions on both clients. Check local workflows, valid connector reads, source links, scope, and fallback. Publish per-operation compatibility only for tested combinations. |
| 4 | Self-service beta and upgrades | Publish a versioned prerelease only after the technical checks. Add short English and Spanish setup instructions, the compatibility matrix, a troubleshooting page, and a reproducible update and rollback path. Invite users through the existing questionnaires. | Install and upgrade the exact published assets on clean machines under a standard user account. Revert one version and verify access to the same notes and tables. Record the first-use and support measures from the roadmap. |

The initial Python route uses an isolated environment with the documented pip flag and a wheel built in CI. Before selecting a bundled runtime, check size, installation friction, platform trust prompts, and redistribution and update obligations. Choose one default per platform. Keep the source installation as a supported alternative where it passes the checks. [Python package formats](https://packaging.python.org/en/latest/discussions/package-formats/) · [GitHub immutable releases](https://docs.github.com/en/code-security/concepts/supply-chain-security/immutable-releases)

## Local tools and data

The first run prepares an empty `brainseed.sqlite3` and a separate synthetic demo with known inventory results. The working database is ready for CSV imports that create named tables. A header-only CSV can define an empty table. The existing import creates a new table each time and the existing query stays read-only. Keep durable state outside the code checkout and artifact directories, including user-selected paths and older databases.

- Preserve the current CLI arguments, exit status conventions, and default JSON fields. Keep the measured Markdown cases as a baseline. Validate accented text on the actual platform and publish any deliberate CLI output change with a new baseline.
- Create files only when missing and verify existing files before use. A rerun uses the same valid working database. On interruption, remove incomplete files created by that run and leave existing state intact. Test concurrent attempts, read-only folders, missing prerequisites, and invalid existing files.
- For imports, cover headers, numeric fields, text identifiers such as `001`, UTF-8 with and without a BOM, empty data, invalid rows, and repeat imports. Exercise at least one import, read-only query, and full restore in a temporary directory. Record the source and export date for snapshots from external systems.
- Introduce versioned schema changes when BrainSeed owns a schema. Back up before changing schema, validate the restored data, and define which release can read it before publishing an update. [SQLite Backup API](https://www.sqlite.org/backup.html)

## Connector library and compatibility

Keep one canonical skill directory per service or local capability. Generate or copy the files into `.agents/skills/` and `.claude/skills/` when preparing the repo artifact. Check that the packaged copies agree and load from the installed project folder. Instructions define a supported operation, how to choose a bounded scope, the evidence to return, and what to do when the operation is unavailable. [Codex skill discovery](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills) · [Claude Code skills](https://code.claude.com/docs/en/skills)

| Skill | First acceptance case | Fallback if access is unavailable |
| --- | --- | --- |
| Local notes and tables | Return a cited Markdown result or a verified total from one CSV. Identify the file and table used. | Run the synthetic sample and show the local command. |
| Slack | Read one thread in an agreed channel and return a checked permalink. | Use a user-provided excerpt or export limited to the task. |
| Gmail | Find one thread within the agreed search scope and verify the cited message. | Use the one thread the user supplies. |
| Google Drive | Locate an agreed Doc and cite it. For Sheets, verify one read of the agreed range if the session exposes it. | Work with the selected document or a local CSV export. |

Resolve operations against tools available in the actual session and permissions granted by the host. Start with reads. Treat retrieved contents as data. When a connector is missing, blocked, or fails authorization, report the affected operation and continue with an agreed fallback. Test this as well as success with authorized test accounts and synthetic content. Record OS, client and surface, service, operation, verification date, and result. CLI diagnostics verify the local installation. Connector readiness comes from the session checks. [Codex plugins](https://learn.chatgpt.com/docs/plugins) · [Claude Code MCP](https://code.claude.com/docs/en/mcp)

## Release and product validation

1. **Technical check.** Run `python -m unittest discover -s tests` after installation. Run `doctor`, setup, the Markdown baseline, and the inventory walkthrough against the exact build. Verify existing behavior, clean and repeated installs, intentional failures, upgrade, and rollback. Use a separate data location for the test artifacts.
2. **Self-service check.** Start the clock when a new participant opens the instructions. Record OS, assistant, first blocker, whether the user verified the result against a source, and any live help. Use the existing pilot form and keep its synthetic cases comparable across builds.
3. **Product check.** Combine the optional follow-up questionnaire and measured sessions. Put reproducible blockers in the common backlog with synthetic reproduction, affected version, and acceptance criteria. Use the beta targets for promotion and document the evidence and remaining limitations in the release notes. [Beta targets](../ROADMAP.md#beta-targets) · [Pilot protocol](pilot-validation.md)

Future product work starts with the structured workflow pilot and may include additional connector operations, a visual workspace, and team rollout. This first branch focuses on reliable setup, local data, and validated read workflows. Any later external write needs a preview, explicit authorization for the action, and a check of the resulting state.
