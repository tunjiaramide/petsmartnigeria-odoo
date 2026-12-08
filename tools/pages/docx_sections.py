"""Convert a range of a client .docx into kit sections, printed as Python source to paste
into a content file (tools/pages/content/<key>.py).

    unzip the .docx into a folder first, then:
    python -I -X utf8 tools/pages/docx_sections.py <unzipped docx folder> "<start text>" "<end text>"

Word headings start a section, bold lines become <h3>, Word lists become <ul>/<ol>, and
"Button: X" / "Buttons: A | B" lines become the section's buttons (see kit.LINKS).
Check the output: Word does not always mark step-by-step lists as numbered.
"""
import re, sys, html
d, start, end = sys.argv[1], sys.argv[2], sys.argv[3]
x = open(d + '/word/document.xml', encoding='utf8').read()
nx = open(d + '/word/numbering.xml', encoding='utf8').read()
abs_fmt = {}
for m in re.finditer(r'<w:abstractNum [^>]*?w:abstractNumId="(\d+)"[^>]*>(.*?)</w:abstractNum>', nx, re.S):
    lvl0 = re.search(r'<w:lvl w:ilvl="0"[^>]*>.*?<w:numFmt w:val="([^"]+)"', m.group(2), re.S)
    abs_fmt[m.group(1)] = lvl0.group(1) if lvl0 else 'bullet'
num_fmt = {m.group(1): abs_fmt.get(m.group(2), 'bullet') for m in re.finditer(r'<w:num w:numId="(\d+)"[^>]*>.*?<w:abstractNumId w:val="(\d+)"/>', nx, re.S)}
paras = []
for p in re.findall(r'<w:p[ >].*?</w:p>', x, re.S):
    runs = re.findall(r'<w:r[ >].*?</w:r>', p, re.S)
    t = ''.join(''.join(re.findall(r'<w:t[^>]*>([^<]*)</w:t>', r)) for r in runs)
    t = html.unescape(t).replace('​', '').strip()
    if not t:
        continue
    texty = [r for r in runs if re.search(r'<w:t[^>]*>[^<]*\S', r)]
    bold = bool(texty) and all(re.search(r'<w:b/>|<w:b w:val="(1|true)"/>', r) for r in texty)
    num = re.search(r'<w:numId w:val="(\d+)"/>', p)
    head = '<w:pStyle w:val="Heading' in p
    paras.append((t, bold, num_fmt.get(num.group(1), 'bullet') if num else None, head))
i0 = next(i for i, p in enumerate(paras) if start in p[0])
i1 = next(i for i, p in enumerate(paras) if i > i0 and end in p[0])
e = lambda s: html.escape(s, quote=False)
sections, cur = [], None
lst = None
def close_list():
    global lst
    if lst:
        tag = 'ol' if lst[0] == 'decimal' else 'ul'
        cur['body'].append('<%s>%s</%s>' % (tag, ''.join('<li>%s</li>' % e(t) for t in lst[1]), tag))
        lst = None
for t, bold, fmt, head in paras[i0 + 1:i1]:
    if head:
        close_list()
        cur = dict(title=re.sub(r'^\d+\.\s*', '', t), body=[], buttons=[]); sections.append(cur); continue
    if cur is None:
        continue
    if fmt:
        if lst and lst[0] != fmt:
            close_list()
        lst = lst or (fmt, [])
        lst[1].append(t); continue
    close_list()
    if bold and re.match(r'Buttons?:', t):
        cur['buttons'] += [b.strip() for b in t.split(':', 1)[1].split('|')]
    elif bold:
        cur['body'].append('<h3>%s</h3>' % e(t))
    else:
        cur['body'].append('<p>%s</p>' % e(t))
close_list()
for s in sections:
    print('    dict(title=%r, buttons=%r,\n         body=%r),' % (s['title'], s['buttons'], ''.join(s['body'])))
