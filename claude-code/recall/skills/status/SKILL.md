---
name: status
description: >
  Report the state of the recall memory plugin — where the database lives, how
  many sessions/memories are stored, the current session, active settings, and
  recent errors. Use when the user asks "is memory working", "recall status",
  "how much memory is stored", "where is memory saved", or wants to change a
  recall setting (injection size, retention, checkpoints).
argument-hint: "[config set <key> <value>]"
allowed-tools: Bash(python3:*)
---

# /recall:status

```bash
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/recall.py" status
```

To view or change settings:

```bash
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/recall.py" config                       # show all
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/recall.py" config set <key> <json>      # change one
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/recall.py" config reset                 # defaults
```

Keys: `inject_max_chars` (digest cap, default 6000), `inject_memories` (15), `inject_sessions` (3),
`startup_notice` (true), `record_reads` (false), `observation_retention_days` (30),
`auto_checkpoint_tool_calls` (0 = off; e.g. 40 makes the Stop hook ask you to `/recall:save`
every 40 tool calls), `redact_patterns` (regexes replaced with `[redacted]` before storage).

If `$ARGUMENTS` starts with `config`, run that instead of `status`. Settings take effect on the
next hook call — no restart needed. If the log shows errors, read them and explain the likely cause.
