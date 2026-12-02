# Guided setup for assistants

Use this guide when someone wants to install BrainSeed and make it useful for their own work. Work with one workflow and one verified result at a time.

Start from a local session with this checkout as the working folder. [Open BrainSeed in Codex or Claude Code](connect-an-assistant.md)

## Copy-and-paste prompt

```text
Help me set up BrainSeed from this checkout. Read its README and the before-you-install guide.
Follow the standard install steps in an isolated environment, run brainseed doctor and brainseed setup,
and verify a cited result using the synthetic Markdown example. Then help me try
one task with my own data if I ask. If the task uses local tables, show me the
inventory example and how to create my working database and import a CSV.
Use a connector already authorized for the task if its tools are available in
this session. End with the commands that worked and how I can repeat the result.
```

## 1. Install and verify

Use the README commands in the intended environment. Run `brainseed doctor` and verify exit code `0` and `"status": "ok"`. If you lack terminal access, give the commands for the user's platform and ask for the verification output. If the check fails, report the command and error and resolve the immediate dependency or environment issue before moving on. Run brainseed setup and check its working path and demo reorder list. Run the synthetic Markdown example and verify the cited line.

## 2. Find the first useful workflow

Use the [pre-install guide](before-you-install.md) to help the user choose a small sample and an expected answer. Ask only for information they have yet to provide.

- What recurring question or task should BrainSeed make easier? Ask for one expected result, such as finding a supplier decision or listing overdue client follow-ups.
- Where is the current source of truth and which fields or notes matter? Ask whether it is a local folder, spreadsheet, CRM, or another system.
- Who will use it, what must stay local, and does the first workflow need to read or write? Get the operating system or shell only if you cannot determine it safely.

If the workflow uses notes, run one query against a dedicated notes folder the user has authorized, then open the cited line and verify it. For structured records, run the synthetic inventory example, then help the user create a working database, choose a small CSV, and verify one filter or aggregate. Record the source and export date if the data came from another system. [SQLite walkthrough](structured-data.md)

For users who prefer a visual workspace, open the same notes folder in their Markdown editor. Have them save one note manually and verify that BrainSeed finds the updated text. [Optional Obsidian setup](../README.md#work-with-notes-visually)

## 3. Explore connectors when a workflow needs them

Inspect the tools, plugins, and connectors available to the current assistant. Verify current availability and required permissions in official documentation. If the task needs an external source, compare up to two ways to reach it, such as an existing connector or a bounded export. Compare supported operations, access scope, data destination, freshness, and setup effort. Recommend the option that can answer the agreed question with the least access.

Before enabling a connector or sharing data, identify the account, source, destination, and requested access, and verify that the user has authorized them. Use the host's secure authorization flow and start with a read-only call limited to a test record or agreed scope. Verify the result against the authoritative source. Keep workflow-specific instructions and credentials in their appropriate local or authorized locations outside the BrainSeed code checkout.

## 4. Confirm the outcome

Give the user the verified installation status, the first result with its source, and a command or short procedure they can repeat. Label any untested connector or planned feature as pending. Keep test evidence free of credentials and private note content.
