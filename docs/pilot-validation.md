# Pilot validation protocol

Run one short session per tester. Start with the published build and one question the tester would actually ask. Use a fictional note or CSV if they prefer. They can verify an answer against their own files locally and report only the outcome. [Install instructions](../README.md#install-and-verify)

## Run the session

1. Record the BrainSeed commit, OS version, Python version, and mode (`hands-on` or `agent-executed`). Record any live help. Keep the two modes separate when comparing results.
2. Start the clock when the tester opens the shared instructions. Record when they start creating the virtual environment and when `brainseed doctor` first returns `"status": "ok"`. **Install time** is the interval from starting the environment to `doctor`. The earlier interval covers download, extraction, and prerequisites.
3. Ask them to answer their chosen question and verify the result against its source. **Time to first useful result** is the elapsed time from opening the instructions to the verified answer they consider useful. Mark whether they used the fixture or their own data. Record where they stopped and the elapsed time if blocked. Use the roadmap's 10-minute mark to distinguish completion within the target from longer attempts.
4. Record the first step that caused delay, doubt, a retry, or help. Ask how useful the result was and what real task was still hard or impossible. If they name a gap, record how often it occurs and what they do today.

Use the synthetic baseline below for comparable precision and context measurements. It can run after the timed session. If a tester uses an agent, record the size of the synthetic JSON actually passed to it. Count UTF-8 bytes of the JSON payload with line endings normalized to LF and one final LF. Sum the payloads for repeated calls. For a real task, the tester can measure locally and report just the byte total, labeled separately. Record `N/A` when the agent received none or `unknown` when the amount cannot be measured. This measures the CLI payload supplied to the agent. Agent instructions and other input can add context beyond this figure.

## Report one record per session

Copy this short form and share only the answers. Keep notes, screenshots, raw logs, account information, absolute paths, and credentials out of the pilot record. For errors, give a brief generic description. The protocol has no automated reporting.

```text
BrainSeed commit, OS, Python, mode, live help (yes/no):
Download/prerequisites time, install time, doctor (ok/blocked):
Time to first useful result (or elapsed time when blocked):
Workflow category, fixture/own data, result verified (yes/no):
First confusing or failed step and what helped:
Synthetic cases passed, correct returned matches / returned matches:
JSON given to the agent (fixture case IDs and bytes, real task byte total, N/A, or unknown):
Usefulness (1 no useful result, 2 useful with a workaround, 3 would use again):
One unmet task, how often it occurs, and the current workaround (or none):
```

## Reproduce the retrieval baseline

Keep this repository copy open for the [synthetic Markdown fixture](../examples/retrieval-baseline/). Install the build being measured in a fresh virtual environment. For the recorded baseline, install from the [source ZIP pinned to `b67b654`](https://github.com/CamcoLabs-Dev/BrainSeed/archive/b67b65413f4a26380cf9bc7612bad1c7f44f890d.zip). The pinned build and the fixture can live in separate folders. Run from the protocol checkout and adjust the `.venv` paths if you installed the build elsewhere.

For each case, compare the ordered `path` and `line` pairs with the table, read the cited lines to confirm the excerpts, and check `has_more`. A failed command or mismatched result fails the case. Report both the number of cases passed and **precision** as correct returned matches divided by returned matches across all three cases. The empty result is checked separately and adds zero matches to that calculation. Compare the byte counts against the same fixture and query limits on future builds.

| Case | Query and limit | Expected citations | `has_more` | Baseline bytes |
| --- | --- | --- | --- | ---: |
| A | `CAFÉ`, `1` | `01-stock.md:3` | `false` | 179 |
| B | `blueberry`, `2` | Empty result | `false` | 41 |
| C | `reorder`, `2` | `01-stock.md:4`, `02-packing.md:3` | `true` | 320 |

The table records the original build. Starting with 0.2.0rc2, case A returns 175 bytes because the CLI writes the accented character directly in UTF-8. Cases B and C keep their original sizes and all citations stay the same.

Run the example command once per case, replacing the last query and limit with the values in the table. It prints the JSON and the UTF-8 byte count with line endings normalized. If you pass the output to an agent, send the JSON portion and record which case it came from.

**macOS or Linux**

```sh
.venv/bin/python -c "import subprocess, sys; data = subprocess.check_output(sys.argv[1:]).replace(b'\r\n', b'\n'); sys.stdout.buffer.write(data); print('UTF-8 bytes:', len(data))" .venv/bin/brainseed search examples/retrieval-baseline 'CAFÉ' --limit 1
```

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe -c "import subprocess, sys; data = subprocess.check_output(sys.argv[1:]).replace(b'\r\n', b'\n'); sys.stdout.buffer.write(data); print('UTF-8 bytes:', len(data))" .\.venv\Scripts\brainseed.exe search examples/retrieval-baseline 'CAFÉ' --limit 1
```

**Recorded run, December 1, 2026.** On macOS 15.7.7 (arm64), Python 3.11.14, and commit `b67b654`, all three cases passed and all three returned matches were correct. The median elapsed times over five CLI invocations per case were 25.6, 28.4, and 27.0 ms. Setup through `doctor` took 2.85 seconds with a local build wheel. These timings describe the local environment. Useful-result time and perceived utility come from actual pilot sessions.

## Technical validation of 0.2.0rc1

On December 2, 2026, the review build at `4c9ae9f` passed all 19 installed tests on macOS 15.7.7 (arm64). All three Markdown cases passed with 3/3 correct returned citations and 179, 41, and 320 UTF-8 bytes. The SQLite demo returned the expected reorder list. A working database created with 0.1.0 kept the same bytes through upgrade, rollback and reinstall. A fresh Claude Code CLI session verified the cited Markdown line and the inventory total of 24 against the CSV. [Build evidence and reproduction](../release/verification.md)

This was a technical run with synthetic data. Time to first useful result and independent first use still need a participant session using the form above. The Windows x64 ZIP passed archive and checksum checks. Native Windows execution, a fresh Codex CLI run, and authorized Slack, Gmail, Docs and Sheets reads remain pending.

## Use the evidence

Keep feature development paused during the pilot. For each proposed improvement, record the observed task or friction, the current workaround, and a metric or check the change should improve. Re-run the same baseline and the observed case on the candidate build. Use independent reports or a reproducible blocker to prioritize work, and keep synthetic accuracy separate from usefulness in real work. Report how many sessions support a conclusion.
