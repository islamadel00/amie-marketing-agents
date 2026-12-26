// Render fixed-page HTML to A4 PDF and fail if content runs into the footer. Usage: node render_pages.js in.html out.pdf [in2 out2 ...]
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(), a = process.argv.slice(2), jobs = [];
  for (let i = 0; i < a.length; i += 2) jobs.push([a[i], a[i + 1]]);
  await Promise.all(jobs.map(async ([src, out]) => {
    const p = await b.newPage({ viewport: { width: 794, height: 1123 } });
    await p.goto('file://' + src, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    const over = await p.$$eval('.page', ps => ps.map((x, i) => {
      const lim = x.querySelector('.bot').getBoundingClientRect().top;
      const low = Math.max(...[...x.children].filter(c => !c.matches('.bot,.top')).map(c => c.getBoundingClientRect().bottom));
      return { page: i + 1, spare: Math.round(lim - low) };
    }));
    console.log(out.split('/').pop(), JSON.stringify(over));
    if (over.some(o => o.spare < 0)) process.exitCode = 1;
    await p.pdf({ path: out, preferCSSPageSize: true, printBackground: true });
  }));
  await b.close();
})();
