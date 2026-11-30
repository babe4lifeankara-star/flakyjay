const { chromium } = require('playwright'); const fs=require('fs');
const svg=fs.readFileSync('buffett.svg','utf8').replace('width="600" height="800"','width="520" height="693"');
let seed=7; const rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647};
let cells=''; for(let i=0;i<40;i++){const up=rnd()>.45;cells+=`<div style="background:${up?'#0f3d22':'#3d0f12'};border:2px solid #111;color:${up?'#3ddc6e':'#ff4d4d'};font:bold 14px monospace;display:flex;align-items:center;justify-content:center">${up?'▲':'▼'}${(rnd()*9).toFixed(1)}%</div>`}
const base=(text)=>`<body style="margin:0;width:1280px;height:720px;position:relative;overflow:hidden;font-family:'Inter Display Black','Inter Black',sans-serif;font-weight:900;letter-spacing:-2px;background:#0b0b0b">
<div style="position:absolute;inset:0;display:grid;grid-template-columns:repeat(8,1fr);grid-template-rows:repeat(5,1fr);gap:6px;padding:6px;opacity:.6">${cells}</div>
<div style="position:absolute;left:20px;bottom:-40px;width:520px">${svg}</div>
<div style="position:absolute;right:50px;top:50px;text-align:right">${text}</div></body>`;
const s='-webkit-text-stroke:4px #000;text-shadow:6px 6px 0 #000;line-height:1';
const A=`<div style="font-size:66px;color:#fff;${s}">99% OF HIS MONEY</div>
<div style="font-size:66px;color:#fff;${s};margin-top:4px">CAME AFTER</div>
<div style="font-size:178px;color:#f5c542;${s};-webkit-text-stroke:6px #000;margin-top:8px">AGE 50</div>
<div style="display:inline-block;margin-top:26px;background:#3ddc6e;color:#062b14;font-size:44px;padding:6px 22px;border:5px solid #000;transform:rotate(-2deg)">WARREN BUFFETT</div>`;
const B=`<div style="font-size:70px;color:#fff;${s}">AT 50: <span style="color:#ff5a5a">$0.3B</span></div>
<div style="font-size:70px;color:#fff;${s};margin-top:8px">TODAY:</div>
<div style="font-size:210px;color:#3ddc6e;${s};-webkit-text-stroke:6px #062b14">$100B+</div>
<div style="display:inline-block;margin-top:14px;background:#f5c542;color:#111;font-size:44px;padding:6px 22px;border:5px solid #000;transform:rotate(-2deg)">WARREN BUFFETT</div>`;
const C=`<div style="font-size:200px;color:#f5c542;${s};-webkit-text-stroke:6px #000">RICH</div>
<div style="font-size:150px;color:#fff;${s}">AFTER 50</div>
<div style="font-size:58px;color:#3ddc6e;${s};margin-top:14px">HOW BUFFETT DID IT</div>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1280,height:720},deviceScaleFactor:2});
for(const [n,t] of [['A',A],['B',B],['C',C]]){await p.setContent(base(t));await p.screenshot({path:`thumb_${n}.png`});}
await b.close();})();
