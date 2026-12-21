"""Turn citation markers in a Word document into real Word footnotes, OSCOLA 5th edition style.

python-docx cannot write footnotes. This script builds word/footnotes.xml by hand when the
document has none, adds the Footnote Text / Footnote Reference styles, and replaces every
marker like  ⟦KEY⟧  or  ⟦KEY1,KEY2⟧  in the body text and tables with a numbered footnote.

OSCOLA 5th edition dropped "ibid", so the first citation of a source is given in full and
every later one uses the short form with a cross-reference, e.g. "Ssangyong (n 3)".
Where the source has a URL, the short form is a live hyperlink to it.

Usage:
    python3 add_footnotes.py input.docx sources.json output.docx

sources.json maps each key to [full citation, short form]. Inside a citation, *text* is set
in italics and <https://...> becomes a clickable link. See example_sources.json.

Limits: a marker must sit inside a single run of text (type it in one go; Word can split a
run if you edit the middle of a marker). Footnotes use Calibri 9 pt.

Author: Sankalp Dharana. Built with Claude Code, December 2026.
"""
import copy, json, re, sys
from docx import Document
from docx.shared import Pt
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.text.paragraph import Paragraph

if len(sys.argv) != 4:
    sys.exit(__doc__)
SRC, SOURCES, OUT = sys.argv[1:4]
# key: (full citation, short form). *x* = italics
S = {k: tuple(v) for k, v in json.load(open(SOURCES, encoding='utf-8')).items()}

doc = Document(SRC)
body = doc.element.body
def all_paras():
    for el in body.iterchildren():
        t = el.tag.split('}')[1]
        if t == 'p': yield Paragraph(el, doc)
        elif t == 'tbl':
            for p in el.iter(qn('w:p')): yield Paragraph(p, doc)
# footnote styles
st = doc.styles
if 'Footnote Text' not in [s.name for s in st]:
    s = st.add_style('Footnote Text', WD_STYLE_TYPE.PARAGRAPH); s.base_style = st['Normal']
    s.font.size = Pt(9); s.font.name = 'Calibri'
    pf = s.paragraph_format; pf.space_before = Pt(0); pf.space_after = Pt(0); pf.line_spacing = 1.0
    s.element.set(qn('w:styleId'), 'FootnoteText')
if 'Footnote Reference' not in [s.name for s in st]:
    s = st.add_style('Footnote Reference', WD_STYLE_TYPE.CHARACTER)
    s.font.superscript = True
    s.element.set(qn('w:styleId'), 'FootnoteReference')

# footnotes part
fpart = None
for rel in doc.part.rels.values():
    if rel.reltype.endswith('/footnotes'): fpart = rel.target_part
from lxml import etree
if fpart is None:
    from docx.opc.part import Part
    from docx.opc.packuri import PackURI
    from docx.opc.constants import RELATIONSHIP_TYPE as RT, CONTENT_TYPE as CT
    xml = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:footnotes xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">'
      '<w:footnote w:type="separator" w:id="-1"><w:p><w:pPr><w:spacing w:before="0" w:after="0"/></w:pPr><w:r><w:separator/></w:r></w:p></w:footnote>'
      '<w:footnote w:type="continuationSeparator" w:id="0"><w:p><w:pPr><w:spacing w:before="0" w:after="0"/></w:pPr><w:r><w:continuationSeparator/></w:r></w:p></w:footnote></w:footnotes>').encode()
    fpart = Part(PackURI('/word/footnotes.xml'), CT.WML_FOOTNOTES, xml, doc.part.package)
    doc.part.relate_to(fpart, RT.FOOTNOTES)
froot = etree.fromstring(fpart.blob)
W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
def w(tag): return '{%s}%s' % (W, tag)

def run_el(text, italic=False, style=None):
    r = etree.SubElement(etree.Element('x'), w('r'))
    rpr = etree.SubElement(r, w('rPr'))
    if style:
        rs = etree.SubElement(rpr, w('rStyle')); rs.set(w('val'), style)
    f = etree.SubElement(rpr, w('rFonts'))
    for a in ('ascii','hAnsi','cs'): f.set(w(a), 'Calibri')
    if italic: etree.SubElement(rpr, w('i'))
    sz = etree.SubElement(rpr, w('sz')); sz.set(w('val'), '18')
    t = etree.SubElement(r, w('t')); t.text = text
    t.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
    return r

first = {}
def note_text(keys, n):
    parts = []
    for k in keys:
        full, short = S[k]
        if k in first:
            u = re.search(r'<(https?://[^>]+)>', full)
            parts.append(f"⟪{u.group(1)}¦{short} (n {first[k]})⟫" if u else f"{short} (n {first[k]})")
        else: first[k] = n; parts.append(full)
    s = '; '.join(parts)
    return s if s.endswith('.') else s + '.'

def add_footnote(n, text):
    fn = etree.SubElement(froot, w('footnote')); fn.set(w('id'), str(n))
    p = etree.SubElement(fn, w('p'))
    ppr = etree.SubElement(p, w('pPr')); ps = etree.SubElement(ppr, w('pStyle')); ps.set(w('val'), 'FootnoteText')
    jc = etree.SubElement(ppr, w('jc')); jc.set(w('val'), 'left')
    r = etree.SubElement(p, w('r')); rpr = etree.SubElement(r, w('rPr'))
    rs = etree.SubElement(rpr, w('rStyle')); rs.set(w('val'), 'FootnoteReference')
    etree.SubElement(r, w('footnoteRef'))
    p.append(run_el(' '))
    for chunk in re.split(r'(<https?://[^>]+>|⟪[^⟫]+⟫)', text):
        if not chunk: continue
        if chunk.startswith('⟪'):
            url, label = chunk[1:-1].split('¦', 1)
            rid = fpart.relate_to(url, 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink', is_external=True)
            h = etree.SubElement(p, w('hyperlink'))
            h.set('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id', rid)
            for i, seg in enumerate(re.split(r'\*', label)):
                if not seg: continue
                lr = run_el(seg, italic=(i % 2 == 1)); lrpr = lr.find(w('rPr'))
                c = etree.SubElement(lrpr, w('color')); c.set(w('val'), '0563C1')
                u_ = etree.SubElement(lrpr, w('u')); u_.set(w('val'), 'single')
                h.append(lr)
            continue
        if chunk.startswith('<http'):
            url = chunk[1:-1]
            rid = fpart.relate_to(url, 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink', is_external=True)
            p.append(run_el('<'))
            h = etree.SubElement(p, w('hyperlink'))
            h.set('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id', rid)
            lr = run_el(url)
            lrpr = lr.find(w('rPr'))
            c = etree.SubElement(lrpr, w('color')); c.set(w('val'), '0563C1')
            u = etree.SubElement(lrpr, w('u')); u.set(w('val'), 'single')
            h.append(lr)
            p.append(run_el('>'))
            continue
        for i, seg in enumerate(re.split(r'\*', chunk)):
            if seg: p.append(run_el(seg, italic=(i % 2 == 1)))

from docx.text.run import Run
n = 0
for par in all_paras():
    while True:
        runs = par.runs
        hit = next((r for r in runs if '⟦' in r.text), None)
        if not hit: break
        t = hit.text; i = t.index('⟦'); j = t.index('⟧')
        keys = t[i+1:j].split(',')
        n += 1
        add_footnote(n, note_text(keys, n))
        tail = copy.deepcopy(hit._r)
        hit.text = t[:i]
        ref = OxmlElement('w:r'); rpr = OxmlElement('w:rPr'); rs = OxmlElement('w:rStyle'); rs.set(qn('w:val'), 'FootnoteReference')
        rpr.append(rs); ref.append(rpr); fr = OxmlElement('w:footnoteReference'); fr.set(qn('w:id'), str(n)); ref.append(fr)
        hit._r.addnext(ref)
        if t[j+1:]:
            ref.addnext(tail); Run(tail, par).text = t[j+1:]
fpart._blob = etree.tostring(froot, xml_declaration=True, encoding='UTF-8', standalone=True)
doc.save(OUT)
print('footnotes', n)
