#!/usr/bin/env python3
# Author: Sankalp Dharana (github.com/sankalp23-ceo). Built with Claude Code, 2026. MIT licence.
"""Build a research memo as a Word file from a JSON outline.

Usage:
    python3 memo_template.py memo.json out.docx

memo.json:
{
  "label": "PRIVILEGED AND CONFIDENTIAL | Prepared for internal discussion",   (optional)
  "to": "...", "from": "...", "date": "...", "re": "...",
  "sections": [
    {"heading": "Short answer", "paragraphs": ["text ⟦KEY⟧", "..."]},
    {"heading": "Analysis", "subsections": [
        {"heading": "Issue 1: ...", "paragraphs": ["..."]}
    ]}
  ],
  "authorities": [                                                            (optional)
    ["Authority", "Citation", "Court & bench", "Point relied on (para)", "Later history", "Checked"],
    ["...", "...", "...", "...", "...", "Yes / [UNVERIFIED]"]
  ]
}

In any text, *words* are set in italics and **words** in bold. Footnote markers such as
⟦KEY⟧ are left in place for add_footnotes.py to turn into real footnotes afterwards.
Sections are numbered automatically (1., 2., ...; subsections 5.1, 5.2, ...).
"""
import json, re, sys
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, Cm, RGBColor

if len(sys.argv) != 3:
    sys.exit(__doc__)
memo = json.load(open(sys.argv[1], encoding="utf-8"))

doc = Document()
for s in doc.sections:
    s.left_margin = s.right_margin = Cm(2.5)
    s.top_margin = s.bottom_margin = Cm(2.2)
normal = doc.styles["Normal"]
normal.font.name = "Calibri"
normal.font.size = Pt(11)
normal.paragraph_format.space_after = Pt(6)
normal.paragraph_format.line_spacing = 1.15
for name, size in (("Heading 1", 13), ("Heading 2", 11.5)):
    st = doc.styles[name]
    st.font.name = "Calibri"; st.font.size = Pt(size); st.font.bold = True
    st.font.color.rgb = RGBColor(0x1F, 0x2A, 0x44)
    st.paragraph_format.space_before = Pt(12); st.paragraph_format.space_after = Pt(4)

TOKEN = re.compile(r"(\*\*[^*]+\*\*|\*[^*]+\*)")
def smart_quotes(text):
    """Straight quotes to curly ones: opening after a space, bracket or dash, closing elsewhere."""
    text = re.sub(r'(^|[\s(\[\u2013\u2014/*])"', "\\1\u201c", text)
    text = text.replace('"', "\u201d")
    text = re.sub(r"(^|[\s(\[\u2013\u2014/*])'", "\\1\u2018", text)
    return text.replace("'", "\u2019")

def add_runs(par, text):
    text = smart_quotes(text)
    for part in TOKEN.split(text):
        if not part:
            continue
        if part.startswith("**"):
            par.add_run(part[2:-2]).bold = True
        elif part.startswith("*"):
            par.add_run(part[1:-1]).italic = True
        else:
            par.add_run(part)

def shade(cell, hex_fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), hex_fill)
    tcPr.append(shd)

# confidentiality label
label = memo.get("label", "PRIVILEGED AND CONFIDENTIAL | Prepared for internal discussion")
p = doc.add_paragraph(); r = p.add_run(label); r.bold = True; r.font.size = Pt(9)
p.alignment = WD_ALIGN_PARAGRAPH.RIGHT

# title and header block
p = doc.add_paragraph(); r = p.add_run("MEMORANDUM"); r.bold = True; r.font.size = Pt(16)
hdr = [("To", memo.get("to", "")), ("From", memo.get("from", "")),
       ("Date", memo.get("date", "")), ("Re", memo.get("re", ""))]
t = doc.add_table(rows=len(hdr), cols=2)
t.alignment = WD_TABLE_ALIGNMENT.LEFT
t.autofit = False
for col, w in zip(t.columns, (Cm(2.2), Cm(13.8))):
    col.width = w
for i, (k, v) in enumerate(hdr):
    a, b = t.rows[i].cells
    a.width, b.width = Cm(2.2), Cm(13.8)
    a.paragraphs[0].add_run(k + ":").bold = True
    add_runs(b.paragraphs[0], v)
rule = doc.add_paragraph()
pPr = rule._p.get_or_add_pPr(); bdr = OxmlElement("w:pBdr"); bot = OxmlElement("w:bottom")
for k, v in (("w:val", "single"), ("w:sz", "8"), ("w:space", "1"), ("w:color", "1F2A44")):
    bot.set(qn(k), v)
bdr.append(bot); pPr.append(bdr)

# numbered sections
for n, sec in enumerate(memo.get("sections", []), 1):
    doc.add_heading(f"{n}. {sec['heading']}", level=1)
    for para in sec.get("paragraphs", []):
        add_runs(doc.add_paragraph(), para)
    for m, sub in enumerate(sec.get("subsections", []), 1):
        doc.add_heading(f"{n}.{m} {sub['heading']}", level=2)
        for para in sub.get("paragraphs", []):
            add_runs(doc.add_paragraph(), para)

# authorities annex
rows = memo.get("authorities")
if rows:
    doc.add_page_break()
    doc.add_heading("Annex: Table of authorities", level=1)
    t = doc.add_table(rows=len(rows), cols=len(rows[0]))
    t.style = "Table Grid"
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            c = t.rows[i].cells[j]
            add_runs(c.paragraphs[0], str(val))
            for run in c.paragraphs[0].runs:
                run.font.size = Pt(9)
                if i == 0:
                    run.bold = True
            if i == 0:
                shade(c, "DCE3EE")

doc.save(sys.argv[2])
print(f"wrote {sys.argv[2]}")
