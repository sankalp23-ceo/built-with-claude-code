---
name: legal-drafting
description: Draft and mark up legal documents for Indian law work at a firm, chambers or legal team. Covers deal documents (term sheets, shareholders' and share subscription agreement clauses, conditions precedent and closing checklists, issues lists and markups), due diligence reports, notes and emails to partners and clients, and litigation drafting (list of dates, synopsis, legal notices and replies, written submissions). Use when the user asks to "draft", "mark up", "redline", "prepare an issues list", "write up the DD findings", "draft an email to the partner", "prepare a list of dates", "send a notice", or shares a precedent to adapt. Not for research memos (use research-memo) or academic essays (use analytical-law-essay).
---

# Legal drafting

Drafting at work means producing something a senior lawyer can review quickly and send with
few changes. Three things make that possible: starting from the right precedent, never
inventing a fact, and making every judgement call visible to the reviewer.

## 1. Intake

Get these from the request; ask in one short message only for what is missing:

1. **Document type** and which mode below it falls in.
2. **Who we act for** (investor, company, founder, buyer, seller, petitioner, respondent),
   because that decides every default position.
3. **Facts and commercial terms** given: parties, amounts, dates, agreed positions.
4. **Precedent.** Ask whether the firm or the user has a precedent or template. If one is
   given, follow its structure, defined terms and house style, and change only what the deal
   requires. A firm precedent always beats this skill's defaults.
5. **Governing law, forum and seat** for contracts; **court and stage** for litigation.
6. **Audience and deadline.** Internal first draft for an associate, or close to client-ready?

## 2. Pick the mode and read its reference file

| Mode | Read |
|---|---|
| Term sheet, SHA/SSA/SPA clauses, CP and closing checklist, issues list, markup | `references/deal-documents.md` |
| Due diligence report or findings table | `references/due-diligence.md` |
| Note or email to a partner, associate or client | `references/notes-and-emails.md` |
| List of dates, synopsis, legal notice or reply, written submissions | `references/litigation.md` |

A request can span modes (for example, DD findings and the email that covers them). Read each
reference file that applies.

## 3. Rules for every draft

**Never invent.** Any fact, amount, date, name or number not given goes in square brackets:
`[●]`, `[Company name]`, `[date of board meeting]`. Never fill a gap with a plausible guess.

**Make judgement calls visible.** Where you chose a position the instructions did not fix,
add a drafter's note for the reviewer, in bold square brackets at the point it applies:
`[Note to draft: investor-friendly position taken; founders likely to push back on the 2x preference.]`
Keep these notes short and remove none of them yourself; the reviewer deletes them.

**Defined terms.** Define once, use exactly as defined, capitalise consistently, and do not
define a term you never use. Check every cross-reference to a clause, schedule or annex.

**Obligation words.** "shall" for an obligation, "may" for a discretion, "shall not" for a
prohibition. Avoid "will" and "must" for obligations unless the precedent uses them.

**Numbers and dates.** Amounts in words and figures where the precedent does so
("INR 10,00,00,000 (Indian Rupees ten crore)"). Use Indian digit grouping (lakh/crore) for
INR unless the document is in millions. Dates as "21 December 2026".

**Law references.** Cite the exact provision (Companies Act 2013, s 62(1)(c)). Before relying
on a statutory deadline, threshold or form, check it is current: thresholds, forms and
timelines change by notification. Mark anything unchecked **[verify]**.

**Plain drafting.** Short sentences, one obligation per sub-clause, no "and/or" where you can
choose, no archaic doublets ("null and void", "save and except") unless the precedent insists.
For notes and emails, write the way a careful associate speaks.

**Confidentiality.** Client and counterparty names stay out of web searches and outside tools.
Research the legal point in neutral terms.

**Never send.** Draft only. Emails and notices are handed to the user to review and send.

## 4. Output

- Contracts, DD reports, notices and submissions: a .docx built with python-docx, with
  numbered clauses or paragraphs, a title, and a header marking it "Draft [date] – subject to
  review" or the precedent's equivalent.
- A markup of someone else's draft: a comparison table (clause | current text | proposed text |
  reason) or tracked changes if the user asks for them, plus a clean version.
- Emails and short notes: in chat, ready to paste, with a subject line.

Close with a short note to the user, outside the document, listing: the brackets left to fill,
the drafter's notes that need a decision, and anything marked [verify].

## 5. Final check

1. Does the draft protect the client we act for, in every clause that matters to them?
2. Is every fact either given or in brackets?
3. Are defined terms and cross-references consistent?
4. Are statutory references and deadlines current, or marked [verify]?
5. Would a reviewer see each judgement call without hunting for it?
6. Did a firm precedent exist, and was it followed?
