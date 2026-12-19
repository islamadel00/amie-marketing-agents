// Render a brief HTML to A4 PDF with page numbers. Usage: node render_brief.js in.html out.pdf
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({args:['--allow-file-access-from-files']});
  const p = await b.newPage();
  await p.goto('file://' + process.argv[2], {waitUntil:'networkidle'});
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({path: process.argv[3], format:'A4', printBackground:true, preferCSSPageSize:true,
    displayHeaderFooter:true, headerTemplate:'<div></div>',
    footerTemplate:'<div style="width:100%;font-size:7px;color:#9a8a80;padding:0 15mm;display:flex;justify-content:space-between;font-family:sans-serif"><span>a\'mie · Internal · Dec 2026</span><span class="pageNumber"></span></div>'});
  await b.close();
})();
