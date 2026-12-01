// node render_menu.js [out.pdf] [pngDir]
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
(async () => {
  const out = process.argv[2] || path.join(__dirname, '..', '..', '..', '09_Menu_PDF', 'ALaPorte_Menu.pdf');
  const pngDir = process.argv[3];
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: 1.5 });
  await p.goto('file://' + path.join(__dirname, 'menu.html'));
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(600);
  fs.mkdirSync(path.dirname(out), { recursive: true });
  await p.pdf({ path: out, printBackground: true, preferCSSPageSize: true });
  if (pngDir) {
    fs.mkdirSync(pngDir, { recursive: true });
    const n = await p.locator('section.page').count();
    for (let i = 0; i < n; i++) await p.locator('section.page').nth(i).screenshot({ path: path.join(pngDir, `p${String(i + 1).padStart(2, '0')}.png`) });
  }
  await b.close();
})();
