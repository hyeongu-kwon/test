// Render each SVG to a transparent PNG, and build a preview sheet.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const dir = __dirname;
const svgDir = path.join(dir, 'svg');
const pngDir = path.join(dir, 'png');
fs.mkdirSync(pngDir, { recursive: true });

const who = [
  ['dad_gun', '군만두 아빠', 'Dad Mandu · 겉바속촉 무뚝뚝'],
  ['mom_jjin', '찐만두 엄마', 'Mom Mandu · 말랑하고 따뜻'],
  ['kid_mul', '물만두 아이', 'Baby Mandu · 작고 말랑'],
  ['grandma_kimchi', '김치만두 할머니', 'Grandma Kimchi · 맵고 화끈'],
];
const exprs = [['basic', '기본'], ['happy', '신남'], ['flustered', '당황'], ['touched', '감동'], ['angry', '화남']];

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 512, height: 512 } });
  for (const f of fs.readdirSync(svgDir)) {
    const svg = fs.readFileSync(path.join(svgDir, f), 'utf8');
    await page.setContent(`<html><body style="margin:0;background:transparent">${svg}</body></html>`);
    await page.locator('svg').screenshot({ path: path.join(pngDir, f.replace('.svg', '.png')), omitBackground: true });
  }

  // preview sheet
  let rows = '';
  for (const [k, name, desc] of who) {
    let cells = '';
    for (const [e, label] of exprs) {
      const svg = fs.readFileSync(path.join(svgDir, `${k}_${e}.svg`), 'utf8').replace('width="512" height="512"', 'width="150" height="150"');
      cells += `<div class="cell">${svg}<div class="lab">${label}</div></div>`;
    }
    rows += `<div class="row"><div class="name"><b>${name}</b><span>${desc}</span></div>${cells}</div>`;
  }
  const html = `<html><head><style>
    body{margin:0;padding:36px 40px;background:#FFF8EE;font-family:'Noto Sans CJK KR','Noto Sans CJK SC',sans-serif;color:#3B2A20}
    h1{margin:0 0 4px;font-size:30px} p{margin:0 0 24px;color:#8a6d55;font-size:15px}
    .row{display:flex;align-items:center;background:#fff;border-radius:20px;padding:10px 16px;margin-bottom:14px;box-shadow:0 2px 6px rgba(0,0,0,.05)}
    .name{width:180px;display:flex;flex-direction:column;gap:4px} .name b{font-size:19px} .name span{font-size:12.5px;color:#8a6d55}
    .cell{width:160px;text-align:center} .lab{font-size:13px;color:#8a6d55;margin-top:-4px}
  </style></head><body><h1>🥟 만두 가족 캐릭터 샘플</h1><p>가족마다 만두 종류가 다르고, 표정 5종을 상황에 맞게 바꿔 씁니다</p>${rows}</body></html>`;
  await page.setViewportSize({ width: 1060, height: 900 });
  await page.setContent(html);
  await page.screenshot({ path: path.join(dir, 'preview.png'), fullPage: true });
  await browser.close();
  console.log('done');
})();
