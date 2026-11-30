const { chromium } = require('playwright');
const fs=require('fs');
(async()=>{
 const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1280,height:720},deviceScaleFactor:2});
 const svg=fs.readFileSync('buffett.svg','utf8');
 // character sheet
 await p.setContent(`<body style="margin:0;background:#1f4d3a;display:flex;align-items:center;justify-content:center;height:720px;font-family:Arial">
 <div style="width:420px">${svg.replace('width="600" height="800"','width="420" height="560"')}</div>
 <div style="color:#fff;margin-left:40px"><div style="font-size:52px;font-weight:900;color:#f5c542">"WARREN"</div>
 <div style="font-size:24px;line-height:1.5;margin-top:10px">Wealth Paddies School character<br>Flat 2D · thick outlines<br>White hair · big dark glasses · navy suit · red tie</div></div></body>`);
 await p.screenshot({path:'buffett_character.png'});
 // thumbnail mockup
 let cells=''; for(let i=0;i<40;i++){const up=Math.random()>.45;cells+=`<div style="background:${up?'#0f3d22':'#3d0f12'};border:2px solid #111;color:${up?'#3ddc6e':'#ff4d4d'};font:bold 14px monospace;display:flex;align-items:center;justify-content:center">${up?'▲':'▼'}${(Math.random()*9).toFixed(1)}%</div>`}
 await p.setContent(`<body style="margin:0;width:1280px;height:720px;position:relative;overflow:hidden;font-family:'Inter Display Black','Inter Black',sans-serif;font-weight:900;letter-spacing:-2px;background:#0b0b0b">
 <div style="position:absolute;inset:0;display:grid;grid-template-columns:repeat(8,1fr);grid-template-rows:repeat(5,1fr);gap:6px;padding:6px;opacity:.75">${cells}</div>
 <svg style="position:absolute;left:470px;top:440px" width="340" height="250" viewBox="0 0 420 260"><polyline points="10,235 110,228 190,220 240,195 280,135 310,60 330,12" fill="none" stroke="#3ddc6e" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/></svg>
 <div style="position:absolute;left:20px;bottom:-40px;width:520px">${svg.replace('width="600" height="800"','width="520" height="693"')}</div>
 <div style="position:absolute;right:50px;top:60px;text-align:right">
  <div style="font-size:230px;color:#3ddc6e;line-height:.9;-webkit-text-stroke:6px #062b14;text-shadow:8px 8px 0 #000">99%</div>
  <div style="font-size:120px;color:#f5c542;line-height:1;-webkit-text-stroke:4px #000;text-shadow:6px 6px 0 #000">AFTER 50?!</div>
  <div style="display:inline-block;margin-top:24px;background:#f5c542;color:#111;font-size:46px;padding:6px 22px;border:5px solid #000;transform:rotate(-2deg)">WARREN BUFFETT</div>
 </div></body>`);
 await p.screenshot({path:'thumbnail_mockup.png'});
 await b.close();
})();
