# recall

Persistent memory for [Claude Code](https://code.claude.com). recall records what
happens in every session — what you asked, which files changed, which commands ran,
what Claude concluded — and hands a compact digest of it to the next session, so
Claude starts already knowing where you left off.

It is a single Python file with no dependencies: no background worker, no Node or
Bun, no vector database, no API key. Everything stays on your machine in one SQLite
file.

```
<recall-memory project="docx-tools" as-of="2026-09-20 21:03">
## Remembered (3 of 3 — /recall:search for more)
- [pinned · #2 preference · global] Deliver written memos as .docx, not .md
- [#3 todo] Add a regression test that opens the docx with fitz and checks footnote count
- [#1 bugfix] Word 'repair' prompt was caused by duplicate rId7 in footnotes.xml; fixed in scripts/footnotes.py

## Recent sessions (1 of 4)
### 2026-09-19 20:31 → 22:05 · Fix the footnote generator · 9 turns · 24 tool calls · session 7f3a12c4
Files: scripts/footnotes.py, tests/test_footnotes.py, scripts/relationships.py
Summary: Fixed the docx footnote repair bug. Tests green. Regression test still to write.
</recall-memory>
```

## How it works

Two layers, like [claude-mem](https://github.com/thedotmack/claude-mem), but with
the compression step done *inside* the session by Claude itself instead of by an
external Agent-SDK worker:

1. **Hooks capture, deterministically.** Six lifecycle hooks write small rows to
   SQLite. No model call, ~55 ms each, never block a session.

   | Hook               | What recall does                                                            |
   |--------------------|-----------------------------------------------------------------------------|
   | `SessionStart`     | Injects the digest above (memories + recent sessions) as context             |
   | `UserPromptSubmit` | Logs the prompt; the first one becomes the session title                     |
   | `PostToolUse`      | Logs one line per tool call: `edit src/app.py`, `git commit: …`, `bash: $ …`  |
   | `Stop`             | Keeps Claude's latest wrap-up message; optional save-before-stopping nudge    |
   | `PreCompact`       | Reconciles files/prompts from the transcript before context is compacted     |
   | `SessionEnd`       | Closes the session (runs inside the 1.5 s SessionEnd budget)                 |

2. **Claude compresses, on demand.** `/recall:save` asks Claude to distil the session
   into a handful of durable entries — decisions and why, bugs fixed, facts the code
   doesn't show, preferences, open todos. Those are what get injected first next time.
   Set `auto_checkpoint_tool_calls` and the Stop hook will ask Claude to do this every
   N tool calls, so nothing is lost even when you forget.

Everything is searchable with SQLite FTS5 (stemmed full-text search, BM25 ranking)
across memories, session digests and the raw activity log.

## Install

**From this checkout (skills-dir plugin — loads in place, no cache):**

```bash
git clone https://github.com/YOUR-GITHUB-USERNAME/recall ~/.claude/skills/recall
```

Then run `/reload-plugins` or start a new session. Claude Code discovers
`~/.claude/skills/<name>/.claude-plugin/plugin.json` automatically as `recall@skills-dir`.

**From GitHub as a marketplace:**

```
/plugin marketplace add YOUR-GITHUB-USERNAME/recall
/plugin install recall@sankalp-plugins
```

**Try it for one session without installing:**

```bash
claude --plugin-dir /path/to/recall
```

Requirements: Python 3.9+ with SQLite FTS5 (the macOS system Python qualifies) and
`git` on PATH (used only to find the project root).

## Use

| Command                          | Purpose                                                              |
|----------------------------------|----------------------------------------------------------------------|
| `/recall:search <query>`         | Search memories, sessions and activity. `--scope all` for every project |
| `/recall:save [note]`            | Save durable memory; with no argument, distil the whole session       |
| `/recall:timeline [--days N]`    | What happened, in order; `--session <id>` for one session             |
| `/recall:status`                 | Where the data is, how much there is, settings; `config set k v`      |
| `/recall:forget …`               | Delete a memory, a session, a project or everything (confirms first)  |

Claude can also invoke `search` and `save` on its own when the conversation calls for
it ("what did we decide last time?", "remember this"). `forget` is user-only.

The same functionality is available from the shell:

```bash
python3 ~/.claude/skills/recall/scripts/recall.py --help
python3 ~/.claude/skills/recall/scripts/recall.py search footnotes --scope all
python3 ~/.claude/skills/recall/scripts/recall.py save --kind decision --text "..." --tags a,b
python3 ~/.claude/skills/recall/scripts/recall.py export --out memory.md
```

### Memory kinds

`decision` · `bugfix` · `fact` · `preference` · `todo` · `insight` · `summary`
(a `summary` also becomes the session's one-line summary in the digest).
Memories are scoped to a project (the git root, else the working directory) unless
saved with `--global`. `--pin` puts an entry at the top of every digest.

## Configuration

`~/.claude-recall/config.json` is created with defaults on first run. Change values
with `/recall:status config set <key> <value>`; they apply on the next hook call.

| Key                          | Default | Meaning                                                              |
|------------------------------|---------|----------------------------------------------------------------------|
| `inject_max_chars`           | 6000    | Hard cap on the injected digest (~1.5k tokens)                       |
| `inject_memories`            | 15      | Memories in the digest, pinned first then newest                     |
| `inject_sessions`            | 3       | Recent sessions in the digest                                        |
| `startup_notice`             | true    | Show "recall: loaded N memories…" in the UI at session start          |
| `record_reads`               | false   | Also log `Read`/`Grep`/`Glob` calls                                  |
| `ignore_tools`               | […]     | Tools never logged (TodoWrite, ToolSearch, …)                         |
| `observation_retention_days` | 30      | Raw activity log is pruned after this; memories and sessions are kept |
| `auto_checkpoint_tool_calls` | 0       | >0: Stop hook asks Claude to `/recall:save` every N tool calls        |
| `redact_patterns`            | […]     | Regexes (or `[regex, replacement]` pairs) applied before storage      |

Set `RECALL_HOME` to move the data directory (useful for tests).

## Privacy

- Everything is local: `~/.claude-recall/recall.db`. Nothing is uploaded.
- Text inside `<private>…</private>` in a prompt is never stored, and `save` refuses it.
- Bash commands and prompts are passed through `redact_patterns` (API keys, tokens,
  passwords, bearer headers, common key formats) before being written.
- The plugin's own `recall.py` invocations are not logged.
- `/recall:forget --everything --yes` wipes the database; deleting `~/.claude-recall`
  does the same.

## Layout

```
recall/
├── .claude-plugin/
│   ├── plugin.json         # manifest
│   └── marketplace.json    # lets the repo be added with /plugin marketplace add
├── hooks/hooks.json        # the six hooks → scripts/recall.py hook <event>
├── scripts/recall.py       # hook handlers + CLI, stdlib only
├── skills/
│   ├── search/SKILL.md
│   ├── save/SKILL.md
│   ├── timeline/SKILL.md
│   ├── status/SKILL.md
│   └── forget/SKILL.md
├── LICENSE
└── README.md
```

## Development

```bash
claude plugin validate . --strict          # manifest and component checks
RECALL_HOME=/tmp/recall-test \
  printf '{"session_id":"t1","cwd":"'$PWD'","source":"startup"}' \
  | python3 scripts/recall.py hook session-start   # drive any hook by hand
```

Hooks read the event JSON on stdin, so every handler can be exercised without
Claude Code. Errors go to `~/.claude-recall/recall.log`; hooks always exit 0 except
the deliberate exit 2 of the Stop checkpoint.

## Roadmap

- Optional LLM compression at `SessionEnd` via `claude -p` when a logged-in CLI is present
- Embedding-based search as a second ranking signal beside FTS5
- Per-project `.recall.json` overrides (retention, ignored tools)

## License

MIT — see [LICENSE](LICENSE).
