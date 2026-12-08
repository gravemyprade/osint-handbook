// HTML -> PDF with page numbers in the footer.
// Usage: node tools/pdf/render.js <in.html> <out.pdf>
const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const [src, out] = process.argv.slice(2);
  if (!src || !out) {
    console.error('usage: node tools/pdf/render.js <in.html> <out.pdf>');
    process.exit(1);
  }
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + path.resolve(src), { waitUntil: 'networkidle' });
  await page.pdf({
    path: out,
    format: 'A4',
    printBackground: true,
    displayHeaderFooter: true,
    headerTemplate: '<div></div>',
    footerTemplate:
      '<div style="font-family:Arial;font-size:7pt;color:#8a94a6;width:100%;text-align:center;padding-top:4mm;">' +
      'OSINT Handbook · <span class="pageNumber"></span></div>',
    margin: { top: '18mm', bottom: '16mm', left: '18mm', right: '18mm' },
  });
  await browser.close();
})();
