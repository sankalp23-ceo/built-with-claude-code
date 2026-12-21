---
name: timeline
description: >
  Show what happened across recent Claude Code sessions in chronological order —
  prompts, files edited, commands run, compactions — for this project or one
  session. Use when the user asks "what have we been working on", "what did we
  do yesterday / last week", "show recent sessions", "session history", or wants
  to reconstruct the order of events.
argument-hint: "[--days N] [--session <id>] [--scope all]"
allowed-tools: Bash(python3:*)
---

# /recall:timeline

```bash
python3 "${CLAUDE_PLUGIN_ROOT}/scripts/recall.py" timeline $ARGUMENTS
```

Defaults: this project, last 7 days, 60 most recent entries. Useful variants:

- `--days 1` — today only; `--days 0` — no date limit
- `--session <id>` — one session, step by step (ids come from search/sessions output)
- `--scope all` — every project
- `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/recall.py" sessions` — one line per session instead

Summarise the timeline for the user in a few sentences (what was worked on, in what order,
where it stopped); only reproduce the raw lines if asked. Entries are marked `>` prompt,
`-` tool call, `*` event.
