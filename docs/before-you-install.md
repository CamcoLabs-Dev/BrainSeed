# Before you install

Pick one thing you want BrainSeed to help you answer. A small example is enough to get started.

| If you want to… | Have this ready |
| --- | --- |
| Find a decision or a process you wrote down | One or two Markdown notes and a phrase you expect to find. |
| Follow up with clients or suppliers | One question, such as “Who needs a follow-up this week?” Bring a small sample with a name or ID, a date, and a status. If a CRM owns those records, bring the name of the authoritative view or report. |
| Understand numbers you track in a spreadsheet | The sheet or report name, the date range, and two or three columns that matter. A small CSV export and an expected total are enough for a local trial. Keep the spreadsheet as the source if you will continue updating it there. |
| Track inventory locally | A small list with item IDs, quantities, and optional reorder thresholds. You can start with the included inventory example. |

## Get ready

1. **Check your computer.** You need Python 3.11 or newer. If you plan to use the database, run `python3 -c "import sqlite3"` or `py -3 -c "import sqlite3"` on Windows. If the command finishes without an error, you can use the database feature. The Markdown features work independently.
2. **Choose where the working files will live.** Pick a folder you control, outside the BrainSeed checkout. Decide who should have access and where a backup would go if BrainSeed becomes the source for this workflow.
3. **Bring a small sample and an expected answer.** A fictional sample works well. If you export a CSV, make the first row the column names, save it as UTF-8 with comma separators, and decide which columns contain whole numbers. Keep identifiers such as `001` as text. Use the smallest sample you are comfortable sharing with your assistant.

You can start with a sample and decide on connectors after you see your first result. Keep passwords and API keys in the secure authorization flow for the tool you eventually use.

- [Get the source, then install and verify](../README.md#get-the-source)
- [Open a local session in Codex or Claude Code](connect-an-assistant.md)
- [Ask an assistant to guide the setup](onboarding.md#copy-and-paste-prompt)
- [Try the inventory database example](structured-data.md#try-an-inventory-example)
