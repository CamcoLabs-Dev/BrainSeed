# BrainSeed adoption plan

Ship the same product to independent professionals and teams. A user should be able to install it, try a synthetic example, and verify an answer from a tool they already use, all without live help. Use the [roadmap](../ROADMAP.md) for the pilot scope and acceptance criteria.

## Standard installation and first result

1. **Use one guided setup.** Give testers the build link and the [setup prompt](onboarding.md#copy-and-paste-prompt). In the same sequence for everyone, install, run `brainseed doctor`, verify the cited Markdown example, and offer a supported workflow. The pip command skips the update notice reported in the Windows pilot. [Install and verify](../README.md#install-and-verify) · [Pilot evidence](../ROADMAP.md#m1-evidence)
2. **Prepare a local SQLite workspace.** The proposed first-run setup creates a working database outside the release directory if it is missing. It also supplies a separate synthetic inventory demo with a known answer. The working database starts empty and accepts CSV imports that create tables from headers. A second run or an update preserves existing data. Today the CLI can initialize the working file and run the demo manually. [SQLite walkthrough](structured-data.md)
3. **Test the supported path.** Compare clean install, repeat install and first useful result on the platforms being piloted. If a reproducible blocker remains, use it to decide whether the same package needs a simpler installer or a bundled runtime. The pilot measures time from opening the instructions to verifying a useful answer. [Pilot protocol](pilot-validation.md)

## Bundled connector skills

Maintain a shared skill for each supported service or capability. Each skill defines how to find the authorized tool in the current session, scope an operation, verify its result, and offer an alternative when access is missing. Keep one source for each skill and verify the same copy is discoverable in `.agents/skills/` in Codex and `.claude/skills/` in Claude Code. [Codex skill discovery](https://learn.chatgpt.com/docs/build-skills#where-codex-loads-local-skills) · [Claude Code skills](https://code.claude.com/docs/en/skills)

| Candidate | First capability to validate |
| --- | --- |
| Slack | Read a thread or search an agreed channel and date range. Return message permalinks. |
| Gmail | Locate a thread using a scoped query. Return the latest relevant message and its source. |
| Drive and Docs | Locate a named file in the agreed scope and cite the document. |
| Sheets and CSV | Read one table range or import a CSV locally. Verify one total against the source. |
| Outlook, OneDrive, and SharePoint | Validate the equivalent mail or file read for Microsoft 365 users. |
| Calendar | Look up events in an agreed time window and cite the event. |

With the same skills, a user can ask what they agreed with a customer, where a decision was recorded, or what is due this week. Map the request to the tools actually visible and granted in that session. Record client, surface, service, operation, date, and outcome. A listing in a catalog is a candidate for validation. A scoped read with a checked citation establishes what worked. Start with reads. For writes, sends, and sharing changes, get explicit authorization for the operation. [Codex plugins](https://learn.chatgpt.com/docs/plugins) · [Claude connector catalog](https://claude.com/marketplace/connectors-plugins) · [Claude Code MCP](https://code.claude.com/docs/en/mcp#how-connectors-reach-claude-code)

## Questionnaire 1 — Who should we invite?

Use public business information or existing conversations to identify prospects, then use the questions below to confirm fit. Treat sector and team size as signals to compare across the pilot. Start with independent professionals and small teams that handle recurring follow-ups across email, chat, or spreadsheets as an initial hypothesis.

1. What do you or your team do, and what is your role?
2. How many people work in the organization and how many do this task? Options for each are `1`, `2–10`, `11–50`, and `51+`.
3. Which services do you use for mail, chat, documents, spreadsheets, calendar, or task tracking? Select all that apply or write in a service.
4. Which assistant do you use, and which connectors can you already use there? Include an `I don't know yet` option.
5. What recurring task takes time today? How often do you do it and how long does one run typically take?
6. Could you try a short guide on your own and verify one result using a permitted source, a small export, or sample data?

Prioritize prospects with a recurring task, an accessible source, and a person who can verify the result. Use the estimated time spent and task frequency to rank otherwise comparable candidates. Record which roles, sizes, sectors, and tool combinations actually get value.

## Questionnaire 2 — What should we learn from the first workflow?

Send after the user has access to the standard setup. Leave the form optional so the user can start from the guide immediately.

1. What starts the task, how often does it happen, and who uses the result?
2. What steps do you take today, and which one costs the most time or causes errors?
3. Which app has the authoritative information, and what folder, channel, fields, or date range matters? Describe the source without attaching account data or private contents.
4. What should BrainSeed produce? Give one fictional input and the expected answer or action. How would you check that it is correct?
5. Which steps need reading, drafting, sending, or updating records? Who can authorize the action if it changes a record?
6. How far did you get with the standard guide? Report the build, platform, time to a verified result or blocker, and whether you needed live help.
7. Would you do the task this way next time? What would make it worth repeating?

Keep raw answers in the intake system. Record the task, workaround, expected result, and sanitized error in the product backlog. Keep private notes, account data, and credentials with the user.

## GitHub releases and support

- Keep one product repository. For a reproducible blocker or a recurring need, write an issue with a synthetic example and a pass criterion, implement the fix on a short-lived branch, and merge it through a reviewed pull request. Publish tested versions as pilot and stable releases from that history. A participant can stay on their current version or install a specific release. [GitHub immutable releases](https://docs.github.com/en/code-security/concepts/supply-chain-security/immutable-releases)
- Give self-service users a release download and the same update steps. Test that an update preserves local notes and tables. Retain the previous version and verify rollback, including what happens to database changes. For technical testers on a clean clone of a tracking branch, `git pull --ff-only` can update the source and the README install step refreshes the installed CLI. [Git pull](https://git-scm.com/docs/git-pull) · [pip local project installs](https://pip.pypa.io/en/stable/topics/local-project-installs/)
- Use a client-specific private repository only if a contracted engagement needs a shared place for its own documentation or deliverables. The client still gets the common BrainSeed release. Offer a screen-sharing call when someone asks for help after trying the guide. Record assisted runs as such.

## What to measure

- **M1.** Did a new user get a verified answer within 10 minutes without live help? Record the first blocker and whether they would repeat the task. The assisted Windows report is evidence for setup. The unaided trial is pending.
- **M2.2 and M2.3.** Run the same synthetic Markdown and SQLite cases in fresh local Codex and Claude Code sessions. For each bundled connector, verify a scoped read, a citation and the behavior when access is missing before marking a combination supported. Use the [beta targets](../ROADMAP.md#beta-targets) to track self-service adoption across platforms.
- **Release decisions.** Compare the same workflow before and after the change, alongside the existing retrieval baseline. Use repeated friction or a reproducible blocker to prioritize the shared release. [Pilot validation protocol](pilot-validation.md)
