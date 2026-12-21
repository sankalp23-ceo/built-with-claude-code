# research-memo

Researches an Indian-law question and writes it up as a memo a partner can act on, with every
authority opened and checked.

- Pins the question down first: the question in one sentence, who it is for, the facts and
  assumptions, jurisdiction, deadline and depth.
- Researches in order of authority: statute and its commencement, rules and regulator
  circulars, Supreme Court, the relevant High Court, tribunals, then commentary. It includes
  rules on bench strength, conflicting High Courts, the 2024 criminal-law switch and s 12A
  mediation.
- Checks every authority before use: citation (with neutral citation), bench, paragraph relied
  on and later history. Anything unchecked is marked [UNVERIFIED], never cited from memory.
- Writes the memo answer-first: question, short answer with a confidence level, facts and
  assumptions, law, analysis with the best counter-argument, risks, next steps, and an
  authorities table.
- Builds it as a Word file with real footnotes (OSCOLA-style Indian citations, no *ibid*), or
  as a short email note.
- Keeps client names out of web searches.

```bash
pip install python-docx lxml
python3 scripts/memo_template.py scripts/example_memo.json draft.docx
python3 scripts/add_footnotes.py draft.docx scripts/example_sources.json memo.docx
```

Install: copy the folder to `~/.claude/skills/research-memo/`.
