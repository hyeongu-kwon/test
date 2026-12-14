// Render svg/*.svg to raw/*.png (transparent, 2x).
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const svgDir = path.join(__dirname, 'svg');
const rawDir = path.join(__dirname, 'raw');
fs.mkdirSync(rawDir, { recursive: true });
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 680, height: 540 }, deviceScaleFactor: 2 });
  for (const f of fs.readdirSync(svgDir)) {
    const svg = fs.readFileSync(path.join(svgDir, f), 'utf8');
    await page.setContent(`<html><body style="margin:0;background:transparent">${svg}</body></html>`);
    await page.locator('svg').screenshot({ path: path.join(rawDir, f.replace('.svg', '.png')), omitBackground: true });
  }
  await browser.close();
})();
