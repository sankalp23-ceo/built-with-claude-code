---
name: save
description: >
  Save durable memory from this session so future sessions start with it. Use when
  the user says "remember this", "save that", "note for next time", "add to memory",
  "don't forget", at natural milestones (a bug is fixed, a decision is made, an
  approach is chosen or rejected), or when a recall checkpoint asks you to before
  stopping. Distils the session into a few concrete reusable entries — never a
  transcript.
argument-hint: "[what to remember — or leave empty to distil the whole session]"
allowed-tools: Bash(python3:*)
---

# /recall:save

You are the compression step of the memory system. Hooks already record the raw
activity (prompts, files, commands); your job is to write the few things worth
carrying forward that no log can infer.

## What counts as durable

| kind         | keep when …                                                                          |
|--------------|---------------------------------------------------------------------------------------|
| `decision`   | an approach was chosen or rejected — record **what and why**                          |
| `bugfix`     | a bug was fixed — record symptom → cause → fix, with the file/function                 |
| `fact`       | something about the codebase, environment or data that the code does not show         |
| `preference` | how the user wants things done (style, tools, formats, what to avoid)                 |
| `todo`       | an open thread to pick up next time                                                   |
| `insight`    | a non-obvious lesson that would save time later                                       |
| `summary`    | a 2–3 sentence wrap-up of the session (also becomes the session's summary line)       |

Rules:
- One entry per idea. Under 300 characters. Concrete: file names, commands, versions, numbers.
- No narrative ("we then…"), no praise, no restating what the diff shows.
- Never store secrets, credentials or anything the user wrapped in `<private>…</private>`.
- Use `--global` for things true in every project (mostly `preference`); otherwise leave
  memories project-scoped. Use `--pin` only for the handful of things that should always be
  injected first.
- Do not invent. If nothing durable happened, say so and save nothing.

## Steps

1. If `$ARGUMENTS` is non-empty, that is the thing to remember: pick the kind, tighten the
   wording, save it. Otherwise review the conversation and pick 1–5 entries using the table.
2. Save each one:
   ```bash
   python3 "${CLAUDE_PLUGIN_ROOT}/scripts/recall.py" save --kind <kind> --text "<text>" [--tags a,b] [--global] [--pin]
   ```
3. If the session did real work, also set its summary:
   ```bash
   python3 "${CLAUDE_PLUGIN_ROOT}/scripts/recall.py" save --kind summary --text "<2–3 sentences: what was done, what is left>"
   ```
4. Reply with one line per saved entry (`#id kind — text`). Nothing else.

Check what is already stored before duplicating:
`python3 "${CLAUDE_PLUGIN_ROOT}/scripts/recall.py" memories --limit 30`
