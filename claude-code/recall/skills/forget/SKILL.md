---
name: forget
description: >
  Delete stored memory — a specific memory entry, a whole session's activity log,
  everything for this project, or the entire database. Use when the user says
  "forget that", "delete memory #12", "remove that session", "wipe memory for
  this project", "clear recall". Always confirm before deleting.
argument-hint: "--id <n> [n...] | --session <id> | --project | --everything"
allowed-tools: Bash(python3:*)
disable-model-invocation: true
---

# /recall:forget

Deletion is permanent (SQLite rows are removed; `--project`/`--everything` also VACUUM).
Before running anything, restate exactly what will be deleted and get an explicit yes —
unless the user's message already names the precise target (an id, a session id).

```bash
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/recall.py" forget --id 12 13            # memory entries
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/recall.py" forget --id 12 --archive     # hide, keep the row
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/recall.py" forget --session 7f3a12c4    # session + its activity (memories kept)
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/recall.py" forget --session 7f3a12c4 --memories
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/recall.py" forget --project --yes       # everything for this project
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/recall.py" forget --everything --yes    # the whole database
```

To find ids first: `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/recall.py" memories` or `sessions`.
Afterwards, report what was removed in one line.
