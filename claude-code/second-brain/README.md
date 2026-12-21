> **About this folder.** The schema of an LLM-maintained "second brain": a wiki over a
> person's studies, career, ventures, competitions, research and reading that Claude Code
> writes and keeps current, following [Karpathy's LLM-wiki pattern](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f).
> Raw sources are read once and compiled into linked pages that are then edited as new
> material arrives, instead of re-searching everything on each question. `CLAUDE.md` is the
> contract (domains, ingest/query/lint operations, citation and privacy rules) and
> `bin/manifest.sh` rebuilds the raw-source inventory. No wiki pages or sources are included.
> Below is the vault's own README.

# Second-Brain

An AI-maintained wiki over everything you work on, built on Karpathy's LLM-wiki pattern.
Obsidian is the reader, Claude Code is the writer, `CLAUDE.md` is the contract between them.

Not a study vault. Coursework is one domain of eight.

## Layout

```
raw-sources/       immutable. symlinks to the real folders. Claude reads, never writes.
  academics/       current semester, past semesters as archive
  career/          applications, CVs, past internships, certificates, LinkedIn export
  competitions/    ADR and moots, negotiation training, award nominations
  ventures/        venture work, demo recordings
  research/        papers and essays with a submission target
  reading/         books, papers, health and performance
  systems/         daily brief pipeline, your Claude skills, the recall plugin
  inbox/           drop anything new here
  me/Memory.md     who you are, what you are running
wiki/              Claude owns this. You read it, you don't hand-edit it.
  index.md         catalogue of every page — read first on any query
  log.md           append-only record of every ingest, query and lint
  career/ projects/ people/ competitions/ writing/ reading/ life/
  courses/ cases/ statutes/ doctrines/ exam/ sources/
bin/manifest.sh    rebuilds the raw-source inventory. run after adding files.
CLAUDE.md          the schema. domains, workflows, citation discipline, privacy.
```

## Open it in Obsidian

**Do not create a new vault.** The vault already exists — this folder *is* it. In Obsidian:
`Open folder as vault` → choose `~/Desktop/Second-Brain`. Creating a new vault makes an empty
one; opening the folder gives you every page.

`.obsidian/` is pre-configured: shortest-form wikilinks (which is what every link here uses),
`.docx`/`.pptx`/`.xlsx` visible in the explorer, new attachments landing in
`raw-sources/inbox/`, deletions going to macOS Trash, and the heavy folders (recordings,
past semesters, data exports) excluded from search and graph.

The **graph view** is colour-grouped by domain — red for anything with a deadline, amber for
career, green for ventures, blue for academics, purple for competitions, orange for writing,
pink for people, grey for reading and life. Turn on `wiki/dashboard.md` by installing the
**Dataview** community plugin.

**One caution about the symlinks.** `raw-sources/` points at the real Desktop folders, so
nothing is duplicated and the vault never goes stale. But deleting a file from inside the
vault deletes the real one. Deletions go to system Trash, so they are recoverable — but read
from `raw-sources/`, never edit in it.

## The three operations

**Ingest** — drop a file in `raw-sources/inbox/` (or into the real folder), then:

```
claude "Ingest raw-sources/inbox/<file>. Follow CLAUDE.md: discuss the takeaways first, then write the source page, update every page it touches across domains, update index.md, append to log.md."
```

**Query** — ask the wiki, and file the good answers back:

```
claude "Using only this wiki, answer: <question>. Cite the pages. Then save the answer as a new page."
```

**Lint** — weekly:

```
claude "Health-check the whole wiki per CLAUDE.md. Contradictions, stale claims, stale dates, orphan pages, missing cross-references. Write wiki/lint-report.md."
```

## After adding files anywhere

```
bash bin/manifest.sh
```
