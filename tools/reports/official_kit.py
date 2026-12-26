"""a'mie report design on the official brand guidelines v1.0 (black / smoke white / cool grey / silver).
Usage: python3 official_kit.py KIT_DIR CROPS_DIR  -> template.html, brief.html, salah.html in KIT_DIR (render with render_pages.js)"""
import base64, os, re, sys
KIT, CROPS = sys.argv[1], sys.argv[2]
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..'))
MIME = {'png': 'image/png', 'jpg': 'image/jpeg', 'svg': 'image/svg+xml'}
def uri(p):
    return f'data:{MIME[p.rsplit(".", 1)[1]]};base64,' + base64.b64encode(open(p, 'rb').read()).decode()
DARK, SILVER, WHITE = (uri(f'{KIT}/logo/amie-logo-{n}') for n in ('dark.svg', 'silver.svg', 'white.png'))
CSS = '''@page{size:A4;margin:0}
:root{--black:#191919;--smoke:#F2F2F2;--grey:#D9D8D7;--rose:#5E2E21;--dahlia:#F2E4DF;--cafe:#AB8775;--pearl:#F0E8DE;--purple:#6B595C}
*{box-sizing:border-box}body{margin:0;background:#fff;color:var(--black);font-family:'Somar','IBM Plex Sans Arabic',sans-serif;font-size:10pt;line-height:1.75;-webkit-print-color-adjust:exact}
.page{width:210mm;height:297mm;background:var(--smoke);padding:27mm 17mm 20mm;position:relative;overflow:hidden;break-after:page}.page:last-child{break-after:auto}
.top,.bot{position:absolute;left:17mm;right:17mm;direction:ltr;display:flex;justify-content:space-between;align-items:center;font:400 7.5pt Montserrat,sans-serif}
.top{top:10mm}.top img{height:4.6mm}.top i{width:1px;height:8px;background:var(--black)}.bot{bottom:9mm;color:var(--purple)}
.hero{position:relative;height:62mm;margin-bottom:7mm;display:flex;flex-direction:column;justify-content:center;padding-right:9mm}
.hero svg{position:absolute;inset:0;width:100%;height:100%}.hero>*{position:relative}.hero .k{font:300 8pt Montserrat;letter-spacing:3px;direction:ltr;text-align:right;color:var(--purple)}
.hero h1{font-size:22pt;font-weight:400;line-height:1.4;margin:2mm 0 1mm;max-width:118mm}.hero p{margin:0;color:var(--purple);font-size:10.5pt}
.hero .mk{position:absolute;left:14mm;top:50%;transform:translateY(-50%);width:36mm}
h2{position:relative;font-size:14pt;font-weight:400;margin:7mm 0 4mm;padding:3mm 0 2.5mm;line-height:1.4}
h2:first-child{margin-top:0}h2 b{position:absolute;right:-1mm;top:-3.5mm;font:200 27pt/1 Montserrat;color:var(--grey);z-index:0}h2 span{position:relative;padding-right:14mm}
h2:after{content:'';position:absolute;right:0;left:2.4mm;bottom:0;border-bottom:1px solid var(--black)}h2:before{content:'';position:absolute;left:0;bottom:-1.1mm;width:2.4mm;height:2.4mm;border:1px solid var(--black);border-radius:50%}
p{margin:2mm 0}strong{font-weight:600}
table{width:100%;border-collapse:collapse;font-size:9pt;margin:3mm 0}th{background:var(--black);color:var(--smoke);font-weight:400;text-align:right;padding:2mm 2.5mm}
td{padding:1.8mm 2.5mm;border-bottom:1px solid var(--grey);vertical-align:top}td strong{color:var(--rose)}tr.sum td{background:var(--grey)}
.chg,.ltr{direction:ltr;unicode-bidi:isolate;display:inline-block}ul,ol{margin:2mm 0;padding-right:5mm;padding-left:0}li{margin:1mm 0}li::marker{color:var(--cafe)}
.box{background:var(--pearl);border-radius:5mm;padding:4mm 6mm}.box.d{background:var(--black);color:var(--smoke)}.box.d li::marker{color:var(--grey)}
code{font:400 8pt Montserrat;direction:ltr;unicode-bidi:isolate}
.g2{display:grid;grid-template-columns:1fr 1fr;gap:5mm}.g4{display:grid;grid-template-columns:repeat(4,1fr);gap:4mm}.sw i{display:block;height:25mm;border-radius:3mm;margin-bottom:1.5mm}.sw{line-height:1.5;font-size:8.8pt}.sw b{font:500 8pt Montserrat;display:block;direction:ltr;text-align:right}.sw code{display:block;text-align:right}
.lg{height:33mm;border-radius:4mm;display:flex;align-items:center;justify-content:center}.lg img{width:42mm}.im{width:100%;display:block;border-radius:4mm}.cap{font-size:8.5pt;color:var(--purple);margin:1mm 0 0}
.en{font:200 26pt/1.3 Montserrat;direction:ltr;text-align:left}.pr{font-size:8.9pt;line-height:1.7}h3{font-size:10.5pt;font-weight:600;margin:0 0 1mm}'''
FONTS = '<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@300;400;500;600&family=Montserrat:wght@200;300;400;500&display=swap" rel="stylesheet">'
ARC = '<svg viewBox="0 0 176 62" fill="none" stroke="#191919" stroke-width=".25"><path d="M176 3H34a28 28 0 0 0 0 56h142"/><g fill="#F2F2F2"><circle cx="120" cy="3" r="1.2"/><circle cx="70" cy="59" r="1.2"/><circle cx="6" cy="31" r="1.2"/></g></svg>'
def hero(k, t, s): return f'<div class="hero">{ARC}<img class="mk" src="{SILVER}" alt="a\'mie"><div class="k">{k}</div><h1>{t}</h1><p>{s}</p></div>'
def h2(n, t): return f'<h2><b>{n:02d}</b><span>{t}</span></h2>'
def table(head, rows):
    tr = lambda r: f'<tr{" class=sum" if "المجموع" in r[0] else ""}>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>'
    return '<table><thead><tr>' + ''.join(f'<th>{c}</th>' for c in head) + '</tr></thead><tbody>' + ''.join(map(tr, rows)) + '</tbody></table>'
def doc(title, label, date, pages):
    out = ''.join(f'<section class="page"><div class="top"><img src="{DARK}" alt="a\'mie"><i></i><span>{label}</span><i></i><span>{date}</span></div>{b}<div class="bot"><span>amie-sa.com</span><span>{i}</span></div></section>' for i, b in enumerate(pages, 1))
    return f'<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>{title}</title>{FONTS}<style>{CSS}</style></head><body>{out}</body></html>'
chg = lambda t: f'<span class="chg">{t}</span>'
def template():
    R = ['اسم المنتج', '0,000 ريال', '00', '00,000 ريال', 'الحكم في كلمتين']
    return doc("a'mie — قالب التقرير", 'Report', 'MONTH YEAR', [
        hero('REPORT', 'عنوان التقرير: السؤال الرئيسي؟', 'ملخص اجتماع [الاسم]، [اليوم والتاريخ]') + '<p><strong>المصدر الأول</strong> = من أين جاء الرقم. <strong>المصدر الثاني</strong> = من أين جاء الرقم.</p>'
        + h2(1, 'السؤال الأول؟') + table(['المنتج', 'الصرف', 'الطلبات', 'المبلغ', 'الحكم'], [R[:3] + ['<strong>00,000 ريال</strong>', '<strong>الحكم في كلمتين</strong>'], R, R]) + '<ul><li><strong>النتيجة الأهم</strong> في سطر واحد.</li><li>توضيح للرقم إذا كان يحتاج توضيح.</li></ul>',
        h2(2, 'المقارنة') + table(['المنتج', 'الفترة السابقة', 'الفترة الحالية', 'التغيير'], [['اسم المنتج', '0,000', '0,000', chg('+00%')], ['اسم المنتج', '0,000', '0,000', chg('−00%')], ['<strong>المجموع</strong>', '00,000', '00,000', f'<strong>{chg("+00%")}</strong>']])
        + h2(3, 'القرار') + '<div class="box"><ul><li><strong>نكبّر:</strong> المنتج والسبب.</li><li><strong>نوقف:</strong> المنتج والسبب.</li><li><strong>نجرّب:</strong> المنتج والمدة والميزانية.</li></ul></div>'])
def salah():
    s = open(f'{ROOT}/reports/2026-12-19-salah-brief/short/brief.html', encoding='utf-8').read()
    s = re.sub(r'<div class="foot">.*?</div>', '', s.split('</h1>', 1)[1].split('</div></div>', 1)[1].split('</body>')[0], flags=re.S)
    s = re.sub(r'<tr>(\s*<td><strong>المجموع)', r'<tr class="sum">\1', s)
    intro, *secs = re.split(r'<h2>', s)
    secs = [x.split('</h2>', 1) for x in secs]
    f = [h2(i, re.sub(r'^\d+\. ', '', t)) + b for i, (t, b) in enumerate(secs, 1)]
    t, b = secs[3]; f[3] = h2(4, t) + f'<div class="box">{b}</div>'
    return doc("a'mie — ملخص اجتماع صلاح", 'Report · Internal', 'DEC 2026', [hero('REPORT · DECEMBER 2026', 'العطور والسكراب والزبدة: هل نفع التسويق؟', 'ملخص اجتماع صلاح، السبت 19 ديسمبر 2026') + intro + f[0], f[1] + f[2], f[3]])
def brief():
    sw = lambda h, n, u, bd='': f'<div class="sw"><i style="background:{h};{bd}"></i><b>{n}</b><code>{h if h[0] == "#" else "Gradient"}</code>{u}</div>'
    im = lambda n, c: f'<div><img class="im" src="{uri(f"{CROPS}/g{n}.jpg")}" alt=""><p class="cap">{c}</p></div>'
    prompt = open(f'{KIT}/prompt.txt', encoding='utf-8').read().strip().replace('\n', '<br>')
    return doc("a'mie — بريف الهوية والتقارير", 'Design Brief', 'VOL 1.0', [
        hero('DESIGN BRIEF', "هوية a'mie وديزاين التقارير", 'ملخص من دليل الهوية الرسمي v1.0') + h2(1, 'روح البراند')
        + '<p>براند عناية راقٍ لنساء يقدّرن الأناقة والبساطة. <strong>النبرة:</strong> هادئة، راقية، واثقة، ملهمة. <strong>المبادئ:</strong> فخامة، بساطة، ثقة، ابتكار.</p><p><strong>الشعار اللفظي:</strong> <span class="ltr">rooted in nature, defined by luxury</span></p>'
        + '<div class="g2">' + im(1, 'غلاف الدليل: رمادي وفضي وحرف a كبير') + im(8, 'خطوط رفيعة ودوائر ومساحة فاضية واسعة') + '</div>',
        h2(2, 'الشعار') + f'<div class="g2" style="grid-template-columns:repeat(3,1fr)"><div><div class="lg" style="border:1px solid #D9D8D7"><img src="{DARK}"></div><p class="cap">الغامق: الأساسي على الفاتح</p></div><div><div class="lg" style="border:1px solid #D9D8D7"><img src="{SILVER}"></div><p class="cap">الفضي: للأغلفة والقطع الفاخرة</p></div><div><div class="lg" style="background:#191919"><img src="{WHITE}"></div><p class="cap">الأبيض: على الغامق والصور</p></div></div>'
        + '<div class="g2"><div class="box"><h3>القواعد</h3><ul><li>مساحة فاضية حوله بارتفاع حرف a.</li><li>64px أو أكبر في التصاميم والطباعة.</li><li>أصغر من ذلك: الأيقونة a وحدها.</li><li>يُستخدم قليلًا وبأثر.</li></ul></div><div class="box"><h3>ممنوع</h3><ul><li>تدويره أو مطّه.</li><li>تفريغه أو إضافة حد حوله.</li><li>تلوينه بلون من خارج الهوية.</li><li>اختصاره أو حذف حرف منه.</li></ul></div></div>'
        + h2(3, 'الخطوط') + table(['الاستخدام', 'الخط', 'الأوزان'], [['كل العربي', 'Somar', 'Regular للنص، SemiBold للعناوين والمهم'], ['عناوين الإنجليزي', 'Baguile', 'وزن واحد'], ['نص الإنجليزي والأرقام الكبيرة', 'Montserrat', 'Light و Regular و Bold']])
        + '<div class="g2" style="align-items:center"><div class="en">Montserrat</div><p>Somar و Baguile خطوط مدفوعة وملفاتها عند الفريق أو الاستوديو. إذا لم تتوفر: IBM Plex Sans Arabic بدل Somar، و Montserrat Light بدل Baguile.</p></div>',
        h2(4, 'الألوان الأساسية') + '<div class="g4">' + sw('#191919', 'BLACK', 'النص ورأس الجدول') + sw('#F2F2F2', 'SMOKE WHITE', 'خلفية الصفحة', 'border:1px solid #191919') + sw('#D9D8D7', 'COOL GREY', 'الفواصل والأرقام الخلفية') + sw('linear-gradient(135deg,#7d8080,#cfcfcf 60%,#b0b0b0)', 'SILVER', 'الشعار والأغلفة فقط') + '</div>'
        + h2(5, 'الألوان الثانوية') + '<div class="g4">' + sw('#5E2E21', 'NOSTALGIA ROSE', 'الرقم المهم') + sw('#F2E4DF', 'RED DAHLIA', 'دوائر الخلفية') + sw('#FFEDAB', 'GARDENIA', 'للمنتجات فقط') + sw('#AB8775', 'CAFE AU LAIT', 'النقاط والتفاصيل') + sw('#F0E8DE', 'PEARL BLUE', 'مربع القرار') + sw('#6B595C', 'POTENT PURPLE', 'النص الثانوي') + sw('#C4D1DE', 'SPARROW', 'للمنتجات فقط') + '</div>'
        + '<p>الألوان الأساسية هي معظم الصفحة، والثانوية لمسات صغيرة. لا أحمر ولا أخضر للأرقام: الإشارة + أو − تكفي.</p>',
        h2(6, 'ديزاين التقرير') + table(['العنصر', 'المواصفات'], [['الصفحة', 'A4 طولي، خلفية Smoke White كاملة، هوامش جانبية 17mm'], ['الشريط العلوي', 'الشعار الغامق، نوع الملف، التاريخ، بينها خطوط عمودية رفيعة'], ['الغلاف', 'خط رفيع ينتهي بقوس وعليه دوائر صغيرة، والشعار الفضي داخل القوس، والعنوان 22pt'], ['عنوان القسم', '14pt، ورقم كبير خفيف بالرمادي، وتحته خط أسود رفيع ينتهي بدائرة'], ['الجدول', '9pt، رأس أسود، فواصل رمادية رفيعة، صف المجموع رمادي'], ['الرقم المهم', 'عريض بلون <code>#5E2E21</code>، رقم أو رقمان في الصف'], ['مربع القرار', 'خلفية <code>#F0E8DE</code> بزوايا دائرية'], ['المحتوى', 'العنوان سؤال، 3 صفحات بالكثير، 6 أعمدة بالكثير، وكل رقم معه فترته']])
        + '<div class="g2">' + im(14, 'الأيقونة: حرف a وحده') + im(24, 'السوشيال: صورة هادئة وإطار رفيع') + '</div>',
        h2(7, 'برومبت جاهز للنسخ') + '<p>يُلصق في Claude ومعه ملف <code>template.html</code>. النص نفسه في <code>prompt.txt</code>.</p><div class="box pr">' + prompt + '</div>'])
for n, f in (('template', template), ('brief', brief), ('salah', salah)):
    open(f'{KIT}/{n}.html', 'w', encoding='utf-8').write(f())
