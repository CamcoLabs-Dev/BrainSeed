# Structured data with SQLite

Use SQLite when one local workflow needs reliable filters, counts, or totals. You choose the file and the columns. The database commands use Python's `sqlite3` module. Markdown search remains a separate workflow.

## Try an inventory example

Run the commands for your system from the folder that contains `pyproject.toml`. On macOS or Linux, keep the virtual environment active after the README setup.

```sh
workspace="$(mktemp -d)"
brainseed db init "$workspace/inventory.sqlite3"
brainseed db import-csv "$workspace/inventory.sqlite3" inventory examples/inventory.csv --integer on_hand --integer reorder_at
brainseed db query "$workspace/inventory.sqlite3" 'SELECT sku, item, on_hand FROM inventory WHERE on_hand <= reorder_at ORDER BY sku'
```

On Windows PowerShell, use these commands.

```powershell
$workspace = Join-Path $env:TEMP ("brainseed-" + [guid]::NewGuid())
New-Item -ItemType Directory -Path $workspace | Out-Null
$database = Join-Path $workspace 'inventory.sqlite3'
.\.venv\Scripts\brainseed.exe db init $database
.\.venv\Scripts\brainseed.exe db import-csv $database inventory examples/inventory.csv --integer on_hand --integer reorder_at
.\.venv\Scripts\brainseed.exe db query $database 'SELECT sku, item, on_hand FROM inventory WHERE on_hand <= reorder_at ORDER BY sku'
```

The result includes the database filename, column names and these rows in order.

```json
[["001", "Paper", 4], ["003", "Tape", 2]]
```

## Create your working database

The inventory example uses a temporary database. For your own tables, create a persistent database outside the checkout. Run the initialization once and reuse the same file for future imports.

**macOS or Linux**

```sh
mkdir -p "$HOME/BrainSeed-data"
brainseed db init "$HOME/BrainSeed-data/brainseed.sqlite3"
```

**Windows (PowerShell)**

```powershell
$brainseedData = Join-Path $HOME 'BrainSeed-data'
New-Item -ItemType Directory -Force -Path $brainseedData | Out-Null
.\.venv\Scripts\brainseed.exe db init (Join-Path $brainseedData 'brainseed.sqlite3')
```

If the database already exists, `db init` leaves it intact. Use its path with `db import-csv` and a new table name. You can create an empty table by importing a CSV that contains only a header row. Add data rows to the CSV before importing when you want to create and fill the table in one operation.

## Use your own data

- **Clients or suppliers.** Start with your own columns, such as `account_id`, `status`, and `next_follow_up`. ISO dates such as `2026-12-01` sort chronologically as text. Filter by date and status to generate a follow-up list.
- **Numbers from a spreadsheet.** Import an export as a dated snapshot and use a query such as `SUM(amount_cents)` for a total. Mark columns containing whole numbers with `--integer`. Use integer minor units for exact amounts of a single currency. Include the source sheet and export date when sharing results.
- **Inventory.** Use your own identifiers and reorder rules. If a warehouse or inventory system already owns the counts, treat the local database as a snapshot for analysis.

Import creates a new table in an existing database. The first CSV row supplies unique, nonempty column names. Column values are stored as text by default. Declared integer columns accept signed whole numbers within SQLite's 64-bit range, and blank integer values become SQL `NULL`. The whole import rolls back if a row is invalid. A repeated import into an existing table fails safely. Give a new snapshot a different table name.

`brainseed db query` accepts one read-only `SELECT` on the selected database. Use `ORDER BY` when order matters and select the columns needed for the question. Output contains up to five rows by default (`--limit` accepts 1–20), at most 20 columns, and up to 240 characters per text cell. `has_more` signals omitted rows and `truncated_cells` counts shortened cells. Open the database, repeat the query, or check the source snapshot to verify the result.

Keep database files outside the code checkout. If SQLite becomes the source of truth, choose a backup procedure and verify a restore before relying on it. Workflow-specific editing and migrations can be built on the same file when the use case is ready. [SQLite backup guidance](https://sqlite.org/backup.html)
