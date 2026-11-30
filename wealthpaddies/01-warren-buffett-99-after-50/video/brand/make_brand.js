const { chromium } = require('playwright');
const F = '/root/robbiskill/engine/fonts_embedded/';
const css = `@font-face{font-family:Brush;src:url(file://${F}caveat-brush-latin-400-normal.woff2)}
body{margin:0;background:transparent} .ff{font-family:'Inter Display Black','Inter Black',sans-serif;font-weight:900}`;
const logo = (sz) => `<svg width="${sz}" height="${sz}" viewBox="0 0 400 400"><circle cx="200" cy="200" r="194" fill="#1f4d3a" stroke="#0f2a1f" stroke-width="8"/><circle cx="200" cy="200" r="168" fill="#24563f"/>
<text x="200" y="250" text-anchor="middle" font-family="Brush" font-size="230" fill="#f5c542">WP</text><rect x="120" y="268" width="160" height="14" rx="7" fill="#f5c542"/></svg>`;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 400, height: 400 } });
  require('fs').writeFileSync(__dirname+'/a.html',`<style>${css}</style><body>${logo(400)}</body>`);await p.goto('file://'+__dirname+'/a.html'); await p.waitForTimeout(300);
  await p.screenshot({ path: 'logo.png', omitBackground: true });
  await p.setViewportSize({ width: 1000, height: 220 });
  require('fs').writeFileSync(__dirname+'/b.html',`<style>${css}</style><body><div style="display:flex;align-items:center;gap:22px;padding:10px 20px;width:fit-content;background:rgba(15,25,20,.88);border:5px solid #f5c542;border-radius:110px">
   ${logo(170)}<div><div class="ff" style="color:#fff;font-size:42px;letter-spacing:-1px">WEALTH PADDIES SCHOOL</div>
   <div style="display:flex;align-items:center;gap:16px;margin-top:10px"><div class="ff" style="background:#e62117;color:#fff;font-size:44px;padding:8px 30px;border-radius:12px">SUBSCRIBE</div>
   <svg width="56" height="56" viewBox="0 0 24 24"><path d="M12 22a2.5 2.5 0 0 0 2.4-2h-4.8A2.5 2.5 0 0 0 12 22zm7-6V11a7 7 0 0 0-5.5-6.8V3.5a1.5 1.5 0 0 0-3 0v.7A7 7 0 0 0 5 11v5l-2 2v1h18v-1z" fill="#f5c542"/></svg></div></div></div></body>`);await p.goto('file://'+__dirname+'/b.html');
  await p.waitForTimeout(300); const el = await p.$('body > div'); await el.screenshot({ path: 'subscribe.png', omitBackground: true });
  await b.close();
})();
