// node render.js <in.html> <out.png> <width> <height>  (Playwright の Chromium で撮る)
const { chromium } = require('playwright');
(async () => {
  const [,, html, out, w, h] = process.argv;
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: +w, height: +h }, deviceScaleFactor: 1 });
  await p.goto('file://' + html);
  await p.screenshot({ path: out });
  await b.close();
})();
