# a'mie product description style guide (Oct 2026)

Gold standard: the team's Hair Wax rewrite (below). Every product follows the same structure and tone.

## The 5 things every description must have
1. **Tagline (one line):** the result in 6–10 words. Calm, confident, no hype. e.g. «تثبيت متقن، شعر مرتب، ولمعان طبيعي يدوم.»
2. **What it is + key ingredients (one short paragraph):** what the product does, the 2–3 hero ingredients from product-facts.md, the texture/feel. Benefits stay cosmetic (look and feel), never medical.
3. **Who / when it's for (one line):** the moment or look it fits (Sleek Look, after the shower, an evening out, everyday bag).
4. **المميزات (exactly 5 bullets):** short, parallel, one idea each, all supported by product-facts.md.
5. **طريقة الاستخدام + الحجم:** 1–3 simple steps, then the size line. Add «يحتوي على قشور مكسرات» where it applies.

Short description (الوصف المختصر): 1–2 sentences, ≤ 160 characters: tagline idea + the hero ingredient + the main benefit. No lists.

## Template
```
<English name> | <الاسم العربي>

<Tagline>

<Paragraph: what it is, hero ingredients, texture>

<One line: who / when>

المميزات:
* …
* …
* …
* …
* …

طريقة الاستخدام:
<1–3 steps>

الحجم: <size>.
```

## Language and tone
- Elegant Modern Standard Arabic with a soft, feminine address (اختاري، بشرتك). No slang, no exclamation marks, no emoji in descriptions.
- Brand name always written **a'mie** (Latin). Never the Arabic «ايمي» / «في ايمي» (team request, Oct 2026). «فرشاة ايمي» → «فرشاة a'mie» or «الفرشاة».
- Clean punctuation: no space before «،» or «.», no stray commas at line ends, one comma style (Arabic «،»). Use «و» joined to the next word.
- English terms only where the market uses them (Sleek Look, SPF, product names).

## Never write (hard rules, product-marketing.md)
علاج / يعالج · آمن / آمنة · خالٍ من المواد الكيميائية / الضارة · توحيد اللون / يوحّد اللون · تنشيط الدورة الدموية · لا يسد المسام · امتلاء / تكبير (Lip Plump) · نسب مئوية أو «مثبت علمياً» · «100% طبيعي» · «الأول / الأشهر / لا مثيل له» · آمن للحامل أو للأطفال · نتائج طبية · «يزيل التشققات / الخطوط» (use «يخفف مظهر…» / «لملمس أنعم») · sun-protection promises for tan products · COD · competitor names.
**Owner decision (29 Oct 2026):** on product pages these are allowed: «يوحّد لون البشرة», «يزيل الخشونة والتشققات», «من أول استخدام», and the «لماذا a'mie؟» block with «تركيبات خالية من المواد الكيميائية». Use them only where product-facts support the product. Everything else in the list above stays banned. In ads, keep the strict list.

## Reference: Hair Wax (approved style)
a'mie Hair Wax Stick | واكس الشعر

تثبيت متقن، شعر مرتب، ولمعان طبيعي يدوم.

واكس الشعر من a'mie يمنحك تحكمًا مثاليًا بالشعر المتطاير والشعيرات الصغيرة، مع ثبات يحافظ على ترتيب شعرك لساعات. تركيبته الغنية بشمع العسل وزيت اللوز الحلو وفيتامين E سهلة التوزيع، وتمنح الشعر مظهرًا أنيقًا دون ملمس دهني أو ثقيل.

مثالي لـ Sleek Look، وللحصول على مظهر مرتب ومتناسق في أي وقت.

المميزات:
* تثبيت فعّال للشعر والشعيرات المتطايرة.
* لمعان طبيعي دون مظهر دهني.
* يساعد على الحفاظ على ترتيب الشعر لساعات.
* مناسب للاستخدام اليومي وتسريحات الشعر المرفوعة.
* تصميم عملي لسهولة الاستخدام في أي وقت.

طريقة الاستخدام:
يُمرّر الواكس مباشرة على الشعر الجاف أو الرطب، ثم يُصفّف باستخدام الفرشاة للحصول على النتيجة المطلوبة.

الحجم: 30 مل.

## Team edits in this folder (ref-team-*.txt)
Use for product facts and voice. Only fix: Arabic «ايمي» (→ a'mie) and spacing before commas. Claims in them are owner-approved.

## «لماذا a'mie؟» block (owner decision 29 Oct 2026, added at the end of every long description)
Cosmetic products (incl. sets and favors):
```
لماذا a'mie؟
* صنع في السعودية.
* منتجات مسجّلة لدى هيئة الغذاء والدواء.
* تركيبات خالية من المواد الكيميائية.
* خالية من التجارب على الحيوانات.
```
Accessories (bags, favor bags, mirror, brushes):
```
لماذا a'mie؟
* براند سعودي.
* تصميم مختار بعناية ليكمّل روتينك.
* جودة واهتمام بأدق التفاصيل.
```

## Page layout on Zid (owner instruction, 8 Dec 2026)
Whenever a product description is edited on Zid, it must use the same display layout as the products already done (Summer Set, the two highlighter sets, Hair Wax). Do not leave or create a description in another layout. If the product being edited is still in an older layout, rebuild it in this one and keep all of its existing text.

Owner rules that go with it (stated 24–29 Nov 2026):
- Add, never delete: keep every existing sentence unless the owner asks to remove it.
- Every change goes in Arabic and English, in the long and the short description.
- No emoji inside descriptions. The owner uses emoji in the product badge only.
- Badges (الشارة) cannot be set through the Zid tools; the owner sets them in the Zid dashboard.

The layout, in order (inline styles only; copy them from a finished example):
1. Wrapper `div` (`max-width:720px`, text aligned right for Arabic, left for English).
2. Header block: small English product name (Arabic page only), `h2` tagline, intro paragraph, then one extra paragraph for a gift or offer when there is one.
3. Thin divider.
4. One `<details>` per section with a `+` in the `summary`; inside, white rounded cards (`h4` title + paragraph, or a paragraph alone). Usual sections: contents or gift, key ingredients and benefits, how to use, ingredients, warning.
5. Closing row of rounded pills (`#EAE2D9` background): size or set contents, then the gift when there is one.

Finished examples with the exact HTML: `content/products/hair-wax-brush-bag-gift/new.json`, `content/products/highlighter-sets-brush-gift/new-chocolate.json`, `content/products/summer-set-bag-gift/description-ar.html`.

Before sending: take a backup of the live description, check that every word of the old text is still in the new one, and check the live page after saving (the storefront can take about 10 minutes to refresh).

### Why pages lose the layout (found 17 Dec 2026)
Zid's dashboard description editor rewrites the HTML when a description is saved from it: `<details>`, `<summary>` and the wrapper `div`s are dropped, every block becomes `<p style="margin:6px 0px">`, colours turn into `rgb()` spans, and the `+` from each section header is left behind as plain text. The three gift cards were rebuilt on 8 Dec and found flattened again on 17 Dec. Signs of a flattened page: `margin:6px 0px`, a stray `+` after section titles, no `<details>`.
- Change description text through the Zid tools (API), not in the dashboard editor.
- To restore a flattened page, rebuild it from its own text: `content/products/layout-audit-2026-12-17/` has the before and after for 11 products.
- Not verified: whether saving other fields in the dashboard (badge, images, price) without touching the description also flattens it.
