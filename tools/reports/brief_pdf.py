"""Branded a'mie A4 PDF from an Arabic Markdown brief.
Usage: python3 brief_pdf.py in.md out_dir  -> out_dir/brief.html (then render with render_brief.js)"""
import sys, re, os, markdown
SRC, OUT = sys.argv[1], sys.argv[2]
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
md = open(SRC, encoding='utf-8').read()
title, _, body = md.partition('\n')
# python-markdown needs 4-space nesting and a blank line before a list
lines, out = body.split('\n'), []
for ln in lines:
    ln = re.sub(r'^   (?=[-*] )', '    ', ln)
    is_item = bool(re.match(r'\s*([-*]|\d+\.) ', ln))
    if is_item and out and out[-1].strip() and not re.match(r'\s*([-*]|\d+\.) ', out[-1]):
        out.append('')
    out.append(ln)
body = '\n'.join(out)
title = title.lstrip('# ').strip()
m = re.match(r'(.*?)\s*\((.*)\)$', title)
t1, t2 = (m.group(1), m.group(2)) if m else (title, '')
html = markdown.markdown(body, extensions=['tables'])
html = re.sub(r'(‎?[−+]\d+%‎?)', r'<span class="chg">\1</span>', html)
logo = f'file://{ROOT}/content/link-card/logo-dark.png'
page = f'''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@300;400;500;600;700&family=Montserrat:wght@300;400;500&display=swap" rel="stylesheet">
<style>
@page{{size:A4;margin:16mm 15mm 16mm 15mm}}
:root{{--bg:#F6F0EB;--panel:#EADFD7;--btn:#663C3C;--h:#5E2E21;--dark:#3A2522;--bronze:#B98B6E;--ink:#2b2321}}
html{{background:#fff}}body{{margin:0;font-family:'IBM Plex Sans Arabic',sans-serif;color:var(--ink);font-size:10.4pt;line-height:1.75}}
.cover{{background:var(--bg);border-radius:14px;padding:22px 26px 18px;margin-bottom:16px;position:relative}}
.cover img{{width:120px;display:block;margin-bottom:14px}}
.cover .k{{font-family:Montserrat;font-size:8pt;letter-spacing:3px;color:var(--bronze);direction:ltr;text-align:right}}
.cover h1{{margin:4px 0 2px;font-size:20pt;line-height:1.35;color:var(--h);font-weight:700}}
.cover .s{{color:var(--btn);font-size:11pt;font-weight:500}}
h2{{color:var(--h);font-size:13.5pt;margin:20px 0 8px;padding-bottom:5px;border-bottom:1.5px solid var(--bronze);page-break-after:avoid}}
p{{margin:6px 0}}strong{{color:var(--dark);font-weight:600}}
ul,ol{{margin:6px 0;padding-inline-start:20px}}li{{margin:3px 0}}li::marker{{color:var(--bronze)}}
table{{width:100%;border-collapse:separate;border-spacing:0;margin:8px 0 10px;font-size:9.4pt;page-break-inside:avoid;border:1px solid var(--panel);border-radius:10px;overflow:hidden}}
th{{background:var(--btn);color:#fff;font-weight:600;padding:7px 8px;text-align:right}}
td{{padding:6px 8px;border-top:1px solid var(--panel);vertical-align:top}}
tr:nth-child(even) td{{background:#FBF8F5}}
td strong{{color:var(--btn)}}
.chg{{direction:ltr;unicode-bidi:isolate;display:inline-block;font-weight:600}}
h2+ol,h2+ul{{background:var(--bg);border-radius:10px;padding:10px 30px 10px 14px}}
.foot{{margin-top:18px;color:#9a8a80;font-size:8pt;text-align:center;font-family:Montserrat}}
</style></head><body>
<div class="cover"><img src="{logo}"><div class="k">REPORT · DECEMBER 2026</div><h1>{t1}</h1><div class="s">{t2}</div></div>
{html}
<div class="foot">a'mie · rooted in nature, defined by luxury</div>
</body></html>'''
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, 'brief.html'), 'w', encoding='utf-8').write(page)
print('html ok')
