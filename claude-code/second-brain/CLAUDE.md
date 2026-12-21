# Second brain — schema file

A **persistent, compounding wiki** built and maintained by Claude over everything its owner
works on. Follows Karpathy's LLM-wiki pattern
(gist.github.com/karpathy/442a6bf555914893e9891c11519de94f).

This is **not a study vault.** Coursework is one domain of eight. The wiki covers the owner's
degree, career pipeline, ventures, competition record, research and writing, reading, the
tooling they build, and how they run themselves. The interesting pages are the ones
that cross domains — a mediation competition that feeds a venture hypothesis, a research
paper that is also a writing sample for an application.

## The core idea

Do not treat this vault as RAG. Do not re-derive knowledge on every question. Raw sources are
read **once**; what they contain is compiled into wiki pages that are then *kept current*.
When something new arrives, read it, extract what is new, and **edit the existing pages** —
update the project page, add the person, revise the application status, flag where the new
thing contradicts an older one. One source may touch 10–15 pages.

The owner never writes the wiki. Claude writes and maintains all of it. The owner's job is sourcing,
direction, and asking good questions.

## Architecture

**`raw-sources/`** — immutable. Read from it, never write to it, never rename or delete
anything inside it. Almost every folder is a **symlink to the real thing on the Desktop** (or
to `~/.claude/skills`), so the vault never goes stale, and so deleting from inside the vault
would delete the real files. Read only.

**`wiki/`** — Claude owns this entirely. Create, update, cross-link, keep consistent.

**`CLAUDE.md`** — this file. Edit it with the owner when a rule stops fitting the work.

## Domains

| `raw-sources/` | What lives there |
|---|---|
| `academics/` | the current semester, plus past semesters as archive |
| `career/` | applications pipeline, CVs and cover letters, past internships, certificates, transcripts, LinkedIn export |
| `competitions/` | ADR and mediation tournaments, moots, negotiation training, award nominations |
| `ventures/` | venture work, product blueprints, demo recordings |
| `research/` | papers and essays with a publication or submission target |
| `reading/` | books, papers, health and performance protocols |
| `systems/` | the daily legal-news brief, the owner's own Claude skills, the recall plugin |

## Wiki layout

| Folder | One page per | Notes |
|---|---|---|
| `sources/` | raw file | what it says, key claims, quotable lines, what it feeds. **Every domain.** |
| `courses/` | course, then module | syllabus spine, what is examinable |
| `cases/` `statutes/` `doctrines/` | judgment, Act, concept | the legal knowledge layer — serves coursework, competitions and research alike |
| `career/` | application, employer, CV version | status, deadline, what was sent, what came back |
| `projects/` | venture, product, tool | thesis, current state, decisions taken and why, open questions |
| `people/` | person | who they are, how the owner knows them, every interaction, what they could unlock |
| `competitions/` | tournament | role, true dates, result, what transfers |
| `writing/` | paper or essay | argument, status, where submitted, reusable material |
| `reading/` | book or paper | the argument, what the owner took from it, where it has been used |
| `life/` | protocol or system | health, habits, how the owner runs things |
| `exam/` | assessment | briefings, gap reports, revision plans |

Two special files:

**`wiki/index.md`** — content-oriented catalogue of every page with a one-line summary,
grouped by category. Updated on **every** ingest. On a query, read the index first, then
drill into pages. This is what makes the vault scale without embeddings.

**`wiki/log.md`** — append-only, chronological. Every ingest, query and lint gets a line
starting `## [YYYY-MM-DD] ingest | <title>` so the log stays greppable.

## Operations

**Ingest.** Something new lands. Read it. Tell the owner the takeaways in chat *before* writing.
Then write its `sources/` page, create or update every page it touches **across domains**,
update `index.md`, append to `log.md`.

**Query.** Answer from the wiki with citations. File good answers back as new pages — the owner's
questions compound the same way sources do.

**Lint.** On request, health-check everything: contradictions, claims a newer source has
superseded, orphan pages, things mentioned everywhere with no page of their own, missing
cross-references, **stale dates** (an application with a passed deadline, a project page that
has not moved in a month). Write `wiki/lint-report.md`.

## Conventions — non-negotiable

1. **Never state a holding, ratio, citation, section, date, result or figure that is not in a
   raw source.** This is the rule the whole vault rests on. Every substantive claim carries a
   ref: `[Author, Title](raw-sources/academics/<course>/...)`.
2. If something is needed but absent, write `> [!missing] Not in corpus — verify before
   relying on this` rather than filling it in. Applies as hard to a competition date or an
   application deadline as to a case holding.
3. **Dates are load-bearing.** Bare-year labels on a CV can mislead on eligibility
   windows. When a source gives a real month or day, record it
   precisely and say where it came from.
4. Distinguish **what a source says** from **what the owner thinks** from **what the audience
   wants** — examiner, recruiter, judge, investor. Never blur them.
5. Cross-link with `[[wikilinks]]`. Every new page links from at least one existing page.
6. YAML frontmatter on every page (Dataview reads it):
   ```
   ---
   type: case | statute | doctrine | source | course | module | exam |
         career | project | person | competition | writing | reading | life
   domain: [career]         # may be several — this is the point of the vault
   sources: ["raw-sources/..."]
   status: stub | working | solid
   updated: YYYY-MM-DD
   ---
   ```
7. Indian legal citation style, OSCOLA-ish, as in the owner's written work. Case names in
   *italics*.
8. British spelling. No em dashes in prose written for the owner's use.
9. A page is `stub` until built from an actual read. Never leave a confident-looking page
   generated from a folder name.

## Two rules specific to the personal material

**Privacy.** `career/`, `people/` and `life/` hold other people's names, contact details,
interview notes and other personal material. Never send any of it anywhere — no email, no
upload, no external tool — without the owner asking for that specific thing in that specific
message. Summarising it back to the owner in chat is fine; anything leaving the machine is not.

**Honesty in career material.** When building CV lines, applications or award nominations,
every claim must trace to something in `raw-sources/`. If the corpus will not support a
claim, say so rather than phrasing around it. Overstated credentials are the one failure mode
here that can follow the owner for years.

## Who this is for

Read `raw-sources/me/Memory.md` at the start of any substantial session.
