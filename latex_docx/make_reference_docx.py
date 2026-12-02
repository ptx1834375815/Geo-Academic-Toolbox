"""生成 pandoc 参考模板 reference.docx：只改样式，不写正文。
先取 pandoc 默认模板，再统一字体/行距/行号/页码。"""
import subprocess
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

subprocess.run('pandoc -o reference.docx --print-default-data-file reference.docx', shell=True, check=True)
d = Document('reference.docx')
STY = {x.name: x for x in d.styles}
sec = d.sections[0]
sec.page_width, sec.page_height = Cm(21), Cm(29.7)
for m in ('left_margin', 'right_margin', 'top_margin', 'bottom_margin'):
    setattr(sec, m, Cm(2.5))

def font(style, size, bold=None):
    s = STY[style]; s.font.name = 'Times New Roman'; s.font.size = Pt(size)
    s.font.color.rgb = None
    if bold is not None: s.font.bold = bold
    rpr = s.element.get_or_add_rPr(); rf = rpr.find(qn('w:rFonts'))
    if rf is None: rf = OxmlElement('w:rFonts'); rpr.append(rf)
    for a in ('w:ascii', 'w:hAnsi', 'w:cs'): rf.set(qn(a), 'Times New Roman')
    rf.set(qn('w:eastAsia'), 'SimSun')
    for a in ('w:asciiTheme', 'w:hAnsiTheme', 'w:eastAsiaTheme', 'w:cstheme'):
        rf.attrib.pop(qn(a), None)

for st, sz, b in [('Normal', 12, None), ('Body Text', 12, None), ('First Paragraph', 12, None),
                  ('Title', 16, True), ('Abstract', 12, None), ('Heading 1', 13, True),
                  ('Heading 2', 12, True), ('Heading 3', 12, False), ('Bibliography', 12, None),
                  ('Image Caption', 11, None), ('Table Caption', 11, None), ('Compact', 12, None)]:
    if st in STY: font(st, sz, b)

for st in ('Normal', 'Body Text', 'First Paragraph', 'Abstract', 'Bibliography'):
    if st in STY:
        pf = STY[st].paragraph_format; pf.line_spacing = 1.5; pf.space_after = Pt(6)
        pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
if 'Bibliography' in STY:
    pf = STY['Bibliography'].paragraph_format; pf.left_indent = Cm(0.75); pf.first_line_indent = Cm(-0.75)
if 'Heading 2' in STY: STY['Heading 2'].font.italic = False

ln = OxmlElement('w:lnNumType'); ln.set(qn('w:countBy'), '1'); ln.set(qn('w:restart'), 'continuous')
sec._sectPr.append(ln)
p = sec.footer.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.CENTER; r = p.add_run()
for t, v in (('begin', None), (None, 'PAGE'), ('end', None)):
    e = OxmlElement('w:fldChar' if t else 'w:instrText')
    if t: e.set(qn('w:fldCharType'), t)
    else: e.text = v
    r._r.append(e)
d.save('reference.docx'); print('reference.docx ok')
