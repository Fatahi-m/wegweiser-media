# Promo reel for the website tool "Schnell-Check Niederlassungserlaubnis & Einbürgerung" (fa/ku), cinematic style (cine.html look).
# Screens: real screenshots of wegweiser-news.de/{ku,fa}/rechner/check at 412px @2x, passed in via IMG dir.
import json, sys
HEAD = open('cine.html').read().split('<body')[0].replace('</style></head>', '')
CSS = r'''
.stp{position:absolute;z-index:9;left:70px;top:150px;display:flex;align-items:center;gap:22px;direction:rtl}
.stp i{font:900 92px/1 V,I;font-style:normal;width:150px;height:150px;border-radius:44px;display:grid;place-items:center;background:linear-gradient(160deg,var(--gold2),var(--gold));color:#1a1405;box-shadow:0 0 50px rgba(255,190,60,.5)}
.stp span{font:700 40px V;color:rgba(255,255,255,.75)}
.hs{position:absolute;right:60px;left:250px;top:150px;text-align:right;font:900 70px/1.3 V,I}
.hs .w{display:inline-block;margin:0 .1em}
.cd{position:absolute;left:90px;right:90px;display:flex;align-items:center;gap:30px;padding:30px 40px;border-radius:38px;background:linear-gradient(160deg,rgba(255,255,255,.16),rgba(255,255,255,.04));border:2px solid rgba(255,215,120,.45);backdrop-filter:blur(12px);box-shadow:0 30px 60px rgba(0,0,0,.4)}
.cd .ic{flex:none;width:120px;height:120px;border-radius:32px;background:linear-gradient(160deg,var(--gold2),var(--gold));display:grid;place-items:center;font-size:66px}
.cd b{display:block;font:900 56px/1.3 V,I}.cd small{display:block;font:700 38px I;color:rgba(255,255,255,.7);direction:ltr;text-align:right}
.ring{position:absolute;left:50%;top:640px;width:560px;height:560px;margin-left:-280px}
.ring svg{width:100%;height:100%;transform:rotate(-90deg)}
.ring .n{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center}
.ring .n b{font:900 250px/1 V,I}.ring .n span{font:900 64px V;margin-top:6px}
.cm{position:absolute;display:flex;align-items:flex-start;gap:22px;max-width:860px;direction:rtl}
.cm .av{flex:none;width:100px;height:100px;border-radius:50%;display:grid;place-items:center;font:900 46px I;color:#fff}
.cm .tx{background:#fff;color:#111;border-radius:40px 10px 40px 40px;padding:26px 36px;box-shadow:0 26px 60px rgba(0,0,0,.45)}
.cm .tx small{display:block;font:700 30px I;color:#7a8296;direction:ltr;text-align:right}
.cm .tx b{font:900 52px/1.35 V}
.cm .h{position:absolute;left:-20px;bottom:-26px;background:#ff3b5c;color:#fff;border-radius:30px;padding:6px 18px;font:900 30px I}
.rc{position:absolute;z-index:9;right:40px;width:430px;padding:26px 30px;border-radius:34px;font:900 46px/1.3 V;color:#fff;box-shadow:0 26px 60px rgba(0,0,0,.45);direction:rtl;text-align:right}
.rc i{font-style:normal;font-size:56px;margin-left:12px}
.rc.ok{background:linear-gradient(160deg,#22c55e,#15803d)}.rc.al{background:linear-gradient(160deg,#f59e0b,#b45309)}.rc.no{background:linear-gradient(160deg,#ef4444,#b91c1c)}
.qp{position:absolute;z-index:9;left:40px;padding:18px 30px;border-radius:60px;background:rgba(255,255,255,.14);border:2px solid rgba(255,215,120,.5);backdrop-filter:blur(10px);font:900 44px V,I;white-space:nowrap;box-shadow:0 18px 40px rgba(0,0,0,.35);direction:rtl}
.qp i{font-style:normal;color:var(--gold)}
.nw2{position:absolute;z-index:9;padding:14px 40px;border-radius:30px;background:#ff3b5c;font:900 60px I;color:#fff;box-shadow:0 0 50px rgba(255,59,92,.6)}
.hand{position:absolute;z-index:7;width:120px;height:120px;margin:-30px 0 0 -40px;font-size:110px;filter:drop-shadow(0 10px 20px rgba(0,0,0,.6))}
.free{position:absolute;left:50%;top:1050px;z-index:9;font:900 120px V;padding:20px 80px;border-radius:90px;background:linear-gradient(180deg,#4ade80,#16a34a);color:#fff;box-shadow:0 0 70px rgba(34,197,94,.55);white-space:nowrap}
.hd{position:absolute;left:0;right:0;top:40px;display:flex;justify-content:center;align-items:center;gap:18px;direction:ltr;font:900 38px I;letter-spacing:2px;z-index:20;opacity:.92}
.hd img{width:64px;height:64px;border-radius:50%}.hd span{color:var(--gold)}
.ft{position:absolute;left:0;right:0;bottom:44px;text-align:center;font:700 32px I;color:rgba(255,255,255,.75);direction:ltr;z-index:20;letter-spacing:1px}
'''
T = {
 'ku': dict(name='KURDI', h1='کەی دەتوانیت داوای | <g>ئیقامەی هەمیشەیی</g> | یان <g>پاسپۆرت</g> بکەیت؟',
   c1=('🏠', 'ئیقامەی هەمیشەیی', 'Niederlassungserlaubnis'), c2=('🇩🇪', 'پاسپۆرتی ئەڵمانی', 'Einbürgerung'),
   h2='وەڵامەکەی | <g>هەر ئێستا</g>', n2='٢', u2='خولەک', h3='هەموو بابەتەکان <g>بە تەواوی</g> | لە پەیج و ماڵپەڕەکەمان', p3='هەموو بابەتەکان بە تەواوی',
   h4='زۆرێک لە ئێوە <g>دەپرسن</g>', cms=['کەی دەتوانم داوای ئیقامەی هەمیشەیی بکەم؟', 'من ٥ ساڵە لێرەم، پاسپۆرت؟', 'بە § 25 Abs. 2 کەی؟', 'B1 م هەیە، بەسە؟'],
   h5='ئامرازێکی <g>نوێ</g>', nw='نوێ', p5='بێ ئەوەی لە کەس بپرسیت',
   st='هەنگاو', s1='بڕۆ <g>ماڵپەڕەکە</g>', s2='هەڵبژێرە: <g>ئیقامە</g> یان <g>پاسپۆرت</g>', s3='ئێستا چ <g>ئیقامەیەکت</g> هەیە؟', s4='چەند پرسیارێکی <g>سادە</g>',
   qs=['چەند ساڵە لێرەیت؟', 'ئاستی زمان؟', 'تاقیکردنەوە؟', 'Jobcenter؟'],
   h10='تەواو! <g>ئەنجامەکە</g>', r=['دەتوانیت داوا بکەیت', 'یەک دوو مەرج کەمە', 'هێشتا نا'], r4='دەڵێت <g>کام مەرج</g> کەمە',
   h11='هەر ئێستا <g>کارایە</g>', free='بەخۆڕایی', bio='لینک لە بایۆدایە 👆', c12='ئەنجامەکەت <g>چی بوو؟</g>', cS='کۆمێنت بکە:', cB='✅ دەتوانم!', fo='فۆڵۆ لە بیر نەکەیت ♥',
   handle='@wegweiser_kurdi'),
 'fa': dict(name='FARSI', h1='کی می‌تونی درخواست | <g>اقامت دائم</g> | یا <g>پاسپورت</g> بدی؟',
   c1=('🏠', 'اقامت دائم', 'Niederlassungserlaubnis'), c2=('🇩🇪', 'پاسپورت آلمانی', 'Einbürgerung'),
   h2='جوابش رو | <g>همین الان</g>', n2='۲', u2='دقیقه', h3='همه‌ی مطالب <g>کامل</g> | توی پیج و سایت ما', p3='همه‌ی مطالب به‌طور کامل',
   h4='خیلی از شما <g>می‌پرسید</g>', cms=['کی می‌تونم اقامت دائم بگیرم؟', 'من ۵ ساله اینجام، پاسپورت؟', 'با § 25 Abs. 2 کی؟', 'B1 دارم، کافیه؟'],
   h5='یه ابزار <g>جدید</g>', nw='جدید', p5='بدون اینکه از کسی بپرسی',
   st='مرحله', s1='برو توی <g>سایت</g>', s2='انتخاب کن: <g>اقامت</g> یا <g>پاسپورت</g>', s3='الان چه <g>اقامتی</g> داری؟', s4='چند سؤال <g>ساده</g>',
   qs=['چند ساله اینجایی؟', 'سطح زبان؟', 'تست؟', 'Jobcenter؟'],
   h10='تموم! <g>نتیجه</g>', r=['می‌تونی درخواست بدی', 'یکی دو شرط کمه', 'هنوز نه'], r4='میگه <g>کدوم شرط</g> کمه',
   h11='همین الان <g>فعاله</g>', free='رایگان', bio='لینک توی بیوئه 👆', c12='نتیجه‌ت <g>چی شد؟</g>', cS='کامنت کن:', cB='✅ می‌تونم!', fo='فالو یادت نره ♥',
   handle='@wegweiser_farsi'),
}

def page(L, img, M, SC, CU):
    t = T[L]
    data = dict(T=t, M=M, SC=SC, CU=CU, IMG=img, L=L)
    return HEAD + CSS + '</style></head><body class="%s">' % ('ku' if L == 'ku' else '') + '''<div id="st">
<div id="bg"></div><div id="rays"></div><div id="glow"></div><div id="floor"></div><div id="stars"></div>
<div class="hd"><img src="logo-%s.png">WEG<span>WEISER</span>&nbsp;%s</div>
<div id="scenes"></div>
<div class="ft">wegweiser-news.de/%s/rechner/check · %s</div>
<div id="vig"></div><div class="flash" id="flash"></div></div>
<script>const D=%s;</script>
<script>%s</script></body></html>''' % (L, t['name'], L, t['handle'], json.dumps(data, ensure_ascii=False), JS)

JS = r'''
const T=D.T,M=D.M,CU=D.CU,IMG=D.IMG,L=D.L; window.SC=window.SC||D.SC;
const K=564/412;
function HL(s){ return s.split('|').map(line=>{ const out=[]; const re=/<g>(.*?)<\/g>|(\S+)/g; let m; while((m=re.exec(line))){ if(m[1]!==undefined){ m[1].split(/\s+/).forEach(w=>out.push(`<span class="w g">${w}</span>`)); } else out.push(`<span class="w">${m[2]}</span>`);} return out.join(' '); }).join('<br>'); }
function phone(id,src,h=1260){ return `<div class="pw" id="${id}"><div class="ph" style="width:600px;height:${h}px"><div class="scr"><img src="${IMG}/${L}-${src}.png"></div><div class="isl"></div><div class="shine"></div></div></div>`; }
const AV=['#7c3aed','#0ea5e9','#e11d48','#059669'];
const sc=[];
sc[0]=`<div class="hl" style="top:330px;font-size:96px">${HL(T.h1)}</div>
 <div class="cd" id="c1" style="top:1060px"><span class="ic">${T.c1[0]}</span><span><b>${T.c1[1]}</b><small>${T.c1[2]}</small></span></div>
 <div class="cd" id="c2" style="top:1320px"><span class="ic">${T.c2[0]}</span><span><b>${T.c2[1]}</b><small>${T.c2[2]}</small></span></div>`;
sc[1]=`<div class="hl" style="top:250px">${HL(T.h2)}</div>
 <div class="ring"><svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="44" stroke="rgba(255,255,255,.15)" stroke-width="6" fill="none"/><circle id="rg" cx="50" cy="50" r="44" stroke="url(#gg)" stroke-width="6" fill="none" stroke-linecap="round" stroke-dasharray="276.5" stroke-dashoffset="276.5"/><defs><linearGradient id="gg"><stop offset="0" stop-color="#ffe08a"/><stop offset="1" stop-color="#f5b400"/></linearGradient></defs></svg><div class="n"><b class="g">${T.n2}</b><span>${T.u2}</span></div></div>`;
sc[2]=`<div class="logo" id="lg3" style="top:380px"><img src="logo-${L}.png"><div class="wm">WEG<span>WEISER</span></div><div class="ln"></div><div class="nw">${T.name}</div></div>
 <div class="hl" id="h3" style="top:1130px;font-size:66px">${HL(T.h3)}</div>
 <div class="url" id="u3" style="top:1420px;font-size:60px;height:120px">wegweiser-news.de</div>`;
sc[3]=`<div class="hl" style="top:220px">${HL(T.h4)}</div>
 ${T.cms.map((c,k)=>`<div class="cm" id="cm${k}" style="top:${520+k*300}px;${k%2?'left:60px':'right:60px'}"><span class="av" style="background:${AV[k]}">${'ZMSH'[k]}</span><div class="tx"><small>@follower_${k+1}</small><b>${c}</b></div><span class="h">♥ ${[12,8,21,5][k]}</span></div>`).join('')}`;
sc[4]=`<div class="hl" style="top:170px">${HL(T.h5)}</div><div class="nw2" id="nw5" style="right:90px;top:440px">${T.nw}</div>
 ${phone('p5','top')}<div class="pill" id="pl5" style="top:1740px">${T.p5}</div>`;
const STEP=(n,h)=>`<div class="stp"><i>${n}</i></div><div class="hs">${HL(h)}</div>`;
const N=L==='ku'?'١٢٣٤':'۱۲۳۴';
sc[5]=`${STEP(N[0],T.s1)}${phone('p6','home')}<div class="hand" id="hd6">👆</div><div class="tap" id="tp6"></div><div class="pill" id="pl6" style="top:1760px;direction:ltr;font-family:I">wegweiser-news.de</div>`;
sc[6]=`${STEP(N[1],T.s2)}${phone('p7','tabs')}<div class="hand" id="hd7">👆</div><div class="tap" id="tp7"></div>`;
sc[7]=`${STEP(N[2],T.s3)}${phone('p8','status')}<div class="hand" id="hd8">👆</div><div class="tap" id="tp8"></div>`;
sc[8]=`${STEP(N[3],T.s4)}${phone('p9','full')}${T.qs.map((q,k)=>`<div class="qp" id="q${k}" style="top:${520+k*190}px"><i>✓</i> ${q}</div>`).join('')}`;
sc[9]=`<div class="hl" style="top:150px;font-size:84px">${HL(T.h10)}</div>
 <div class="pw" id="p10"><div class="ph" style="width:600px;height:1260px"><div class="scr"><img id="i10a" src="${IMG}/${L}-ok.png"><img id="i10b" src="${IMG}/${L}-almost.png"><img id="i10c" src="${IMG}/${L}-no.png"></div><div class="isl"></div><div class="shine"></div></div></div>
 <div class="rc ok" id="r0" style="top:460px"><i>✅</i>${T.r[0]}</div><div class="rc al" id="r1" style="top:660px"><i>🟡</i>${T.r[1]}</div><div class="rc no" id="r2" style="top:860px"><i>❌</i>${T.r[2]}</div>
 <div class="pill" id="pl10" style="top:1690px">${HL(T.r4).replace(/class="w g"/g,'class="w"')}</div>`;
sc[10]=`<div class="hl" style="top:330px">${HL(T.h11)}</div><div class="free" id="fr">${T.free}</div>
 <div class="url" id="u11" style="top:1380px;left:30px;right:30px;font-size:40px;height:110px"><span id="ut"></span><i style="height:64px"></i></div><div class="pill" id="pl11" style="top:1600px">${T.bio}</div>`;
sc[11]=`<div class="logo" id="lg12" style="top:250px"><img src="logo-${L}.png" style="width:220px;height:220px;border-radius:50%"><div class="wm" style="font-size:110px;margin-top:26px">WEG<span>WEISER</span></div><div class="ln" style="width:600px;height:6px"></div><div class="nw" style="font-size:40px;letter-spacing:18px">${T.name}</div></div>
 <div class="hl" id="c12" style="top:960px;font-size:84px">${HL(T.c12)}</div>
 <div class="bub" id="bub" style="top:1200px"><small>${T.cS}</small><b>${T.cB}</b></div><div class="pill" id="pl12" style="top:1560px">${T.fo}</div>`;
document.getElementById('scenes').innerHTML=sc.map((h,i)=>`<div class="sc" id="s${i+1}">${h}</div>`).join('');
let seed=7; const rnd=()=>{seed=(seed*16807)%2147483647; return seed/2147483647;};
const ST=[]; const stEl=document.getElementById('stars');
for(let i=0;i<70;i++){ const e=document.createElement('i'); const x=rnd()*1080,y=rnd()*1500,s=0.4+rnd()*1.1,ph=rnd()*6.28,sp=0.6+rnd()*1.6; e.style.left=x+'px'; e.style.top=y+'px'; stEl.appendChild(e); ST.push({e,s,ph,sp}); }
const $=(q,e=document)=>e.querySelector(q);
const cl=x=>x<0?0:x>1?1:x, eo=x=>{x=cl(x);return 1-Math.pow(1-x,3)}, eio=x=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const back=x=>{x=cl(x);const c1=1.70158,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
function words(root,t,start,step){ if(!root)return; root.querySelectorAll('.w').forEach((w,k)=>{ const q=eo((t-start-k*step)/0.45); w.style.opacity=q; w.style.transform=`translateY(${(1-q)*40}px) scale(${0.92+0.08*q})`; w.style.filter=`blur(${(1-q)*14}px)`; }); }
function phoneT(el,o){ el.style.left=o.x+'px'; el.style.top=o.y+'px'; const ph=$('.ph',el); ph.style.transform=`rotateY(${o.ry||0}deg) rotateX(${o.rx||0}deg) rotateZ(${o.rz||0}deg) scale(${o.s||1})`; if(o.scroll!==undefined) el.querySelectorAll('img').forEach(i=>i.style.top=(-o.scroll)+'px'); }
function pop(el,q,base=''){ if(!el)return; el.style.opacity=cl(q*1.5); el.style.transform=`${base} scale(${0.6+0.4*back(q)})`; }
function slide(el,q,dx){ el.style.opacity=cl(q); el.style.transform=`translateX(${(1-eo(q))*dx}px)`; }
function tap(s,id,hid,px,py,bx,by,tt){ const x=px+18+bx*K, y=py+18+by*K; const tp=$('#'+id,s), hd=$('#'+hid,s); tp.style.left=x+'px'; tp.style.top=y+'px';
  const ph=((tt%1.3)+1.3)%1.3/1.3; tp.style.opacity=tt>0?(1-ph):0; tp.style.transform=`scale(${0.5+ph})`;
  const hq=eo((tt+0.6)/0.6); hd.style.left=(x+(1-hq)*200)+'px'; hd.style.top=(y+(1-hq)*260)+'px'; hd.style.opacity=cl((tt+0.6)/0.3); }
window.render=function(T0){
  $('#rays').style.transform=`rotate(${T0*2.2}deg)`; $('#floor').style.backgroundPosition=`0 ${(T0*40)%110}px`;
  ST.forEach(s=>{ s.e.style.opacity=0.35+0.65*(0.5+0.5*Math.sin(T0*s.sp+s.ph)); s.e.style.transform=`translateY(${-(T0*6*s.s)%40}px) scale(${s.s})`; });
  let fl=0; const NS=SC.length;
  for(let i=0;i<NS;i++){
    const s=$('#s'+(i+1)); const [a,b]=SC[i]; const d=b-a; const t=T0-a; const c=CU[i]||[];
    if(T0<a-0.001||(T0>b+0.35&&i<NS-1)){ s.style.opacity=0; continue; }
    const fin=i===0?1:eo(t/0.4), fout=i===NS-1?1:1-eio((T0-(b-0.05))/0.4);
    s.style.opacity=Math.min(fin,fout); s.style.transform=`scale(${1+(1-fout)*0.08+(i===0?0:(1-fin)*-0.06)})`; s.style.filter=fout<1?`blur(${(1-fout)*10}px)`:'none';
    if(i>0&&t<0.3) fl=Math.max(fl,(1-t/0.3)*0.16);
    const W=s.querySelectorAll('.hl,.hs'); W.forEach(w=>words(w,t,0.05,0.1));
    const ent=eo(t/0.8), f8=Math.sin(t*1.3)*8;
    if(i===0){ slide($('#c1',s),(t-c[0])/0.5,-300); slide($('#c2',s),(t-c[1])/0.5,300); }
    if(i===1){ $('#rg',s).style.strokeDashoffset=276.5*(1-eio(t/(d-0.4))); pop($('.ring .n',s),t/0.6); }
    if(i===2){ const q=back(t/0.8); const lg=$('#lg3',s); lg.style.opacity=cl(t/0.3); lg.style.transform=`scale(${0.5+0.5*q})`; if(t<0.35) fl=Math.max(fl,0.45*(1-t/0.35)); words($('#h3',s),t,0.6,0.12); pop($('#u3',s),(t-c[0])/0.5); }
    if(i===3){ T.cms.forEach((_,k)=>{ const el=$('#cm'+k,s); const q=(t-c[k])/0.5; pop(el,q); el.style.transform+=` translateY(${Math.sin(t*1.5+k)*8}px)`; }); }
    if(i===4){ phoneT($('#p5',s),{x:240+(1-ent)*500,y:520+f8,ry:-14*(1-ent)-6,rx:5,rz:2*(1-ent)}); pop($('#nw5',s),(t-0.6)/0.5,'rotate(8deg)'); pop($('#pl5',s),(t-c[0])/0.5,'translateX(-50%)'); }
    if(i>=5&&i<=7){ const id='p'+(i+1); const px=240, py=430; phoneT($('#'+id,s),{x:px,y:py+(1-ent)*700+f8*0.5,ry:-6+Math.sin(t*0.7)*3,rx:3});
      const m=[M.home,null,M.st][i-5]; let tx=m;
      if(i===6){ tx = t<c[1]?M.tabNE:M.tabEB; }
      tap(s,'tp'+(i+1),'hd'+(i+1),px,py,tx[0],tx[1], i===6?(t<c[1]?t-c[0]:t-c[1]):t-c[0]);
      s.querySelectorAll('.stp i').forEach(e=>pop(e,t/0.5));
      if(i===5) pop($('#pl6',s),(t-c[1])/0.5,'translateX(-50%)'); }
    if(i===8){ const Q=M.full.qy; const tgt=[Q[0]-140,Q[1]-140,Q[2]-140,Q[3]-140,Q[4]-140]; let y=tgt[0];
      for(let k=0;k<4;k++){ y+= (tgt[k+1]-tgt[k])*eio((t-c[k])/0.8); }
      phoneT($('#p9',s),{x:470,y:430+(1-ent)*700,ry:-8,rx:3,s:0.86,scroll:y*K}); s.querySelectorAll('.stp i').forEach(e=>pop(e,t/0.5));
      T.qs.forEach((_,k)=>slide($('#q'+k,s),(t-c[k])/0.45,-260)); }
    if(i===9){ phoneT($('#p10',s),{x:60+(1-ent)*-500,y:400+f8,ry:10,rx:3,s:0.95,scroll:0});
      const sh=k=>cl((t-c[k])/0.35); $('#i10a',s).style.opacity=1; $('#i10b',s).style.opacity=sh(1); $('#i10c',s).style.opacity=sh(2);
      [0,1,2].forEach(k=>pop($('#r'+k,s),(t-c[k])/0.5)); pop($('#pl10',s),(t-c[3])/0.5,'translateX(-50%)'); words($('#pl10',s),t,c[3],0.08); }
    if(i===10){ pop($('#fr',s),(t-c[0])/0.6,'translateX(-50%)'); if(t>c[0]&&t<c[0]+0.3) fl=Math.max(fl,0.35*(1-(t-c[0])/0.3));
      const U='wegweiser-news.de/'+L+'/rechner/check'; const n=Math.floor(cl((t-0.8)/1.6)*U.length); $('#ut',s).textContent=U.slice(0,n); $('#u11',s).style.opacity=eo((t-0.6)/0.4); $('#u11 i',s).style.opacity=(Math.floor(t*2.5)%2)?1:0.2;
      pop($('#pl11',s),(t-c[1])/0.5,'translateX(-50%)'); }
    if(i===11){ const lg=$('#lg12',s); const q=back(t/0.8); lg.style.opacity=cl(t/0.3); lg.style.transform=`scale(${0.6+0.4*q})`; if(t<0.35) fl=Math.max(fl,0.45*(1-t/0.35));
      pop($('#bub',s),(t-c[0])/0.6); pop($('#pl12',s),(t-c[1])/0.5,'translateX(-50%)'); }
  }
  $('#flash').style.opacity=fl;
};
render(0);
'''

if __name__ == '__main__':
    L, img = sys.argv[1], sys.argv[2]
    M = json.load(open(f'{img}/{L}-map.json'))
    TIM = json.load(open(f'{img}/tim-{L}.json'))
    open(f'chk-{L}.html', 'w').write(page(L, 'file://' + img, M, TIM['SC'], TIM['CU']))
    print('ok', L)
