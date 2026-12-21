# docx-oscola-footnotes

Adds real Word footnotes to a `.docx` from simple markers, in OSCOLA 5th edition style.

`python-docx` cannot create footnotes, which makes it awkward to generate law papers and
research notes in code. This script writes the footnotes part (`word/footnotes.xml`) by hand,
adds the footnote styles, and turns every `⟦KEY⟧` marker in the body or in tables into a
numbered footnote.

OSCOLA 5th edition (2026) dropped *ibid*. So the first time a source is cited it appears in
full, and every later citation uses its short form with a cross-reference to the first note,
e.g. *Ssangyong* (n 1). If the source has a URL, the short form links to it.

```bash
pip install python-docx lxml
python3 add_footnotes.py draft.docx example_sources.json draft_footnoted.docx
```

In the draft, put the marker where the footnote number should go:

```
The Supreme Court narrowed the public-policy ground.⟦SSANGYONG⟧
Both points recur.⟦SSANGYONG,ABA512⟧
```

`sources.json` maps each key to `[full citation, short form]`. In a citation, `*text*` is set
in italics and `<https://...>` becomes a link.

A marker has to sit inside one run of text. If Word splits it (for example after editing in
the middle of a marker), retype the marker in one go.

Built with Claude Code, December 2026.
