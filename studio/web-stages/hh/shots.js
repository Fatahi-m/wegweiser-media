const { chromium } = require('playwright');
(async()=>{ const br=await chromium.launch(); const p=await br.newPage({viewport:{width:412,height:880},deviceScaleFactor:2});
 for (const l of ['fa','ku']) for (const r of ['wohngeld','kinderzuschlag']) {
  await p.goto(`http://localhost:3123/${l}/rechner/${r}`,{waitUntil:'networkidle'}); await p.waitForTimeout(800);
  await p.evaluate(()=>{document.querySelectorAll('[class*=install],[class*=Install],[id*=install]').forEach(e=>e.remove())});
  await p.screenshot({path:`hh/s-${l}-${r}.png`,fullPage:true}); }
 await br.close(); })();
