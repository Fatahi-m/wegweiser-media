def A(i, f=0.0): return round(T[i][0] + f * (T[i][1] - T[i][0]), 2)
# s0 hook
scene('s0', 0, 5.45, f'''
<div id="s0a" class="card" style="position:absolute;left:150px;top:40px;width:780px;height:330px;display:flex;align-items:center;gap:34px;padding:0 50px" dir="rtl">{ico("doc","ico","width:150px;height:150px;flex:none")}<div style="font:900 60px V">گرێبەستی کار؟</div><div id="s0x" style="position:absolute;left:40px;top:70px;width:190px;height:190px;border-radius:50%;background:#e0364a;display:grid;place-items:center;font:900 130px/1 I;color:#fff">✗</div></div>
<div id="s0m" style="position:absolute;left:390px;top:430px;width:300px;height:300px">{ico("eye","ico","width:100%;height:100%;border-radius:50%")}</div>
<div id="s0t" class="big" style="top:780px;font-size:84px" dir="rtl">خۆت <span class="gold">بەدوای کاردا</span> بگەڕێ</div>''', f'''
tl.from("#s0a",{{y:-120,opacity:0,filter:"blur(12px)",duration:.6,ease:"expo.out"}},0.1);
tl.from("#s0x",{{scale:0,rotation:-90,duration:.45,ease:"back.out(2.2)"}},{A(0,.3)});
tl.from("#s0m",{{scale:0,rotation:-40,duration:.55,ease:"back.out(1.8)"}},{A(0,.55)});
tl.to("#s0m",{{x:60,y:-30,duration:.9,ease:"sine.inOut",yoyo:true,repeat:2}},{A(0,.65)});
tl.from("#s0t",{{opacity:0,y:40,filter:"blur(12px)",duration:.5,ease:"expo.out"}},{A(0,.7)});
''')
# s2 promo
scene('s2', 5.45, 10.75, f'''
<img id="s2logo" src="assets/logo-ku.png" style="position:absolute;left:380px;top:20px;width:320px;height:320px;filter:drop-shadow(0 20px 50px rgba(245,196,81,.35))" />
<div id="s2ring" style="position:absolute;left:350px;top:-10px;width:380px;height:380px;border-radius:50%;border:4px solid var(--gold);opacity:.6"></div>
<div id="s2t" class="big" style="top:390px;font-size:76px" dir="rtl">هەموو وردەکارییەکان <span class="gold">بە تەواوی</span></div>
<div id="s2a" class="card chip" style="top:560px">{WEB}wegweiser-news.de/ku</div>
<div id="s2b" class="card chip" style="top:700px">{IG}@wegweiser_kurdi</div>
<div id="s2c" class="card chip" style="top:840px">{TT}@wegweiser_kurdi.de</div>''', '''
tl.from("#s2logo",{scale:0,rotation:-180,duration:.9,ease:"back.out(1.4)"},5.55);
tl.fromTo("#s2ring",{scale:.6,opacity:.8},{scale:1.5,opacity:0,duration:1.2,ease:"power2.out"},5.9);
tl.from("#s2t",{opacity:0,y:40,filter:"blur(12px)",duration:.6,ease:"expo.out"},6.1);
tl.from(["#s2a","#s2b","#s2c"],{x:-160,opacity:0,duration:.6,ease:"expo.out",stagger:.18},6.6);
tl.from("#s2 .lg",{scale:0,rotation:-30,duration:.5,ease:"back.out(2)",stagger:.18},6.8);
''')
# s3 title
hk = ''.join(f'<span class="lt" style="display:inline-block">{c}</span>' for c in 'Chancenkarte')
scene('s3', 10.75, 17.4, f'''
<div id="s3card" style="position:absolute;left:190px;top:10px;width:700px;height:420px;border-radius:40px;background:linear-gradient(135deg,#1f7a52,#0a3a28 60%,#2a1d05);border:2px solid rgba(245,196,81,.55);box-shadow:0 50px 100px rgba(0,0,0,.6);direction:ltr;padding:44px 50px">
 <div style="display:flex;justify-content:space-between;align-items:center"><div style="font:900 34px I;letter-spacing:3px;color:var(--gold)">DEUTSCHLAND</div><div style="width:120px;height:80px;border-radius:10px;overflow:hidden"><div style="height:33.3%;background:#000"></div><div style="height:33.3%;background:#dd0000"></div><div style="height:33.4%;background:#ffce00"></div></div></div>
 <div id="s3k" style="margin-top:70px;font:900 80px I;white-space:nowrap">{hk}</div>
 <div style="margin-top:20px;font:700 32px I;color:var(--muted)">Opportunity Card · 12 Monate</div>
 <div class="sh" id="s3sh"></div>
</div>
<div id="s3s" class="big" style="top:490px;font-size:62px" dir="rtl">کارتی <span class="gold">دەرفەت</span></div>
<div id="s3p" class="badge" style="top:640px">§ 20a<div class="sh" id="s3sh2"></div></div>''', f'''
tl.from("#s3card",{{rotationX:60,y:200,opacity:0,duration:.9,ease:"expo.out"}},{A(2,.0)});
tl.from("#s3k .lt",{{opacity:0,y:50,filter:"blur(10px)",duration:.4,ease:"expo.out",stagger:.04}},{A(2,.15)});
tl.fromTo("#s3sh",{{x:-200}},{{x:900,duration:1,ease:"power2.inOut"}},{A(2,.35)});
tl.from("#s3s",{{opacity:0,y:40,filter:"blur(12px)",duration:.5,ease:"expo.out"}},{A(2,.45)});
tl.from("#s3p",{{scale:.3,opacity:0,rotationX:70,duration:.7,ease:"back.out(1.5)"}},{A(2,.72)});
tl.fromTo("#s3sh2",{{x:0}},{{x:900,duration:.9,ease:"power2.inOut"}},{A(2,.85)});
''')
# s4 one year
scene('s4', 17.4, 22.25, f'''
<div id="s4c" style="position:absolute;left:290px;top:20px;width:500px;height:500px"><svg viewBox="0 0 100 100" style="width:100%;height:100%;transform:rotate(-90deg)"><circle cx="50" cy="50" r="42" fill="none" stroke="rgba(255,255,255,.12)" stroke-width="8"/><circle id="s4r" cx="50" cy="50" r="42" fill="none" stroke="#f5c451" stroke-width="8" stroke-linecap="round" stroke-dasharray="263.9" stroke-dashoffset="263.9"/></svg><div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center"><b id="s4n" style="font:900 170px/1 I">0</b><span style="font:900 44px V">مانگ</span></div></div>
<div id="s4t" class="card row2" style="top:620px" dir="rtl">{ico("eye")}<div class="tx">لە ئەڵمانیا بەدوای کاردا بگەڕێ</div></div>''', f'''
tl.from("#s4c",{{scale:.6,opacity:0,duration:.6,ease:"expo.out"}},{A(3,0)});
tl.to("#s4r",{{strokeDashoffset:0,duration:1.6,ease:"power2.out"}},{A(3,.15)});
const c4={{v:0}};tl.to(c4,{{v:12,duration:1.6,ease:"power2.out",onUpdate:()=>{{document.getElementById("s4n").textContent=Math.round(c4.v)}}}},{A(3,.15)});
tl.from("#s4t",{{x:300,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{A(3,.5)});
''')
# s5 two routes + route 1
scene('s5', 22.25, 31.2, f'''
<div id="s5n" class="big" style="top:0;font-size:120px" dir="rtl"><span class="gold">٢</span> ڕێگا</div>
<div id="r1" class="card" style="position:absolute;left:100px;right:100px;top:230px;height:300px;padding:34px 44px;border-color:rgba(46,212,122,.7)" dir="rtl">
 <div style="display:flex;align-items:center;gap:24px"><div class="nm" style="width:80px;height:80px;border-radius:50%;background:var(--gold);color:#1a1405;display:grid;place-items:center;font:900 46px V;flex:none">١</div><div style="font:900 50px V">بڕوانامەی ناسێنراو لە ئەڵمانیا</div></div>
 <div style="margin-top:30px;display:flex;gap:20px;justify-content:center"><span class="okp">بێ خاڵ ✓</span><span class="okp">بێ بڕوانامەی زمان ✓</span></div></div>
<div id="r2" class="card" style="position:absolute;left:100px;right:100px;top:590px;height:170px;padding:0 44px;display:flex;align-items:center;gap:24px;opacity:.55" dir="rtl"><div style="width:80px;height:80px;border-radius:50%;background:rgba(255,255,255,.2);display:grid;place-items:center;font:900 46px V;flex:none">٢</div><div style="font:900 50px V">سیستەمی خاڵ</div></div>''', f'''
tl.from("#s5n",{{opacity:0,scale:.6,filter:"blur(12px)",duration:.6,ease:"back.out(1.6)"}},{A(4,0)});
tl.from("#r1",{{x:300,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{A(5,0)});
tl.from("#r1 .okp",{{scale:0,duration:.45,ease:"back.out(2)",stagger:.35}},{A(5,.55)});
tl.from("#r2",{{x:-300,opacity:0,duration:.6,ease:"expo.out"}},{A(5,.8)});
''')
# s6 route 2 conditions 1-2
scene('s6', 31.2, 47.6, f'''
<div id="s6h" class="big" style="top:0;font-size:64px" dir="rtl">ڕێگای ٢: <span class="gold">٣ مەرجی بنەڕەتی</span></div>
<div id="c1" class="card cond" style="top:170px" dir="rtl"><div class="nm">١</div>{ico("uni")}<div class="tx">بڕوانامەی زانکۆ یان پیشەیی<small>لانیکەم ٢ ساڵ · فەرمی لە وڵاتی خۆت</small></div></div>
<div id="c2" class="card cond" style="top:410px" dir="rtl"><div class="nm">٢</div>{ico("chat")}<div class="tx">ئەڵمانی <span class="L">A1</span> یان ئینگلیزی <span class="L">B2</span></div></div>
<div id="c3" class="card cond" style="top:650px;opacity:.45" dir="rtl"><div class="nm">٣</div>{ico("euro")}<div class="tx">خەرجیی ژیان</div></div>''', f'''
tl.from("#s6h",{{opacity:0,y:40,filter:"blur(12px)",duration:.5,ease:"expo.out"}},{A(6,0)});
tl.from("#c1",{{x:300,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{A(7,0)});
tl.from("#c1 small",{{opacity:0,y:20,duration:.4}},{A(7,.5)});
tl.from("#c2",{{x:-300,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{A(8,0)});
tl.from("#c3",{{y:60,opacity:0,duration:.5}},{A(8,.6)});
''')
# s7 money
scene('s7', 47.6, 58.15, f'''
<div id="s7h" class="card cond" style="top:0" dir="rtl"><div class="nm">٣</div>{ico("euro")}<div class="tx">خەرجیی ژیان</div></div>
<div id="q4" style="position:absolute;left:180px;top:250px;width:720px;height:340px;border-radius:40px;background:linear-gradient(135deg,#1f7a52,#0a3a28 60%,#2a1d05);border:2px solid rgba(245,196,81,.5);box-shadow:0 50px 100px rgba(0,0,0,.6);padding:40px 50px;direction:ltr">
 <div style="display:flex;justify-content:space-between;align-items:center"><div style="font:900 42px I;letter-spacing:2px">Sperrkonto</div>{ico("lock","ico","width:72px;height:72px")}</div>
 <div style="margin-top:40px;font:700 30px I;color:var(--muted)">pro Monat</div>
 <div style="font:900 120px/1 I;color:var(--gold)"><span id="s7n">0</span> €</div></div>
<div id="s7o" class="big" style="top:660px;font-size:54px" dir="rtl">یان</div>
<div id="s7v" class="card row2" style="top:760px" dir="rtl">{ico("doc")}<div class="tx L" style="font-size:44px">Verpflichtungserklärung</div></div>''', f'''
tl.from("#s7h",{{x:300,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{A(9,0)});
tl.from("#q4",{{rotationX:60,y:200,opacity:0,duration:.9,ease:"expo.out"}},{A(9,.15)});
const c7={{v:0}};tl.to(c7,{{v:1091,duration:1.4,ease:"power3.out",onUpdate:()=>{{document.getElementById("s7n").textContent=Math.round(c7.v).toLocaleString("de-DE")}}}},{A(9,.25)});
tl.from("#s7o",{{opacity:0,duration:.4}},{A(9,.62)});
tl.from("#s7v",{{y:80,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{A(9,.7)});
''')
# s8 six points target
dots = ''.join(f'<div class="pd" id="pd{k}"></div>' for k in range(6))
scene('s8', 58.15, 62.6, f'''
<div id="s8n" style="position:absolute;left:0;right:0;top:40px;text-align:center;font:900 300px/1 I;color:var(--gold);text-shadow:0 0 80px rgba(245,196,81,.6)">6</div>
<div id="s8l" class="big" style="top:400px;font-size:80px" dir="rtl">لانیکەم ٦ <span class="gold">خاڵ</span></div>
<div id="s8d" style="position:absolute;left:0;right:0;top:600px;display:flex;justify-content:center;gap:26px">{dots}</div>''', f'''
tl.from("#s8n",{{scale:.3,opacity:0,filter:"blur(20px)",duration:.8,ease:"back.out(1.6)"}},{A(10,0)});
tl.from("#s8l",{{opacity:0,y:40,duration:.5}},{A(10,.2)});
tl.from("#s8d .pd",{{scale:0,duration:.35,ease:"back.out(2)",stagger:.12}},{A(10,.35)});
tl.to("#s8d .pd",{{background:"#f5c451",duration:.2,stagger:.12}},{A(10,.6)});
''')
def prow(id_, icon, label, pts, top, sub=''):
    return f'<div id="{id_}" class="card prow" style="top:{top}px" dir="rtl">{ico(icon)}<div class="tx">{label}{f"<small>{sub}</small>" if sub else ""}</div><div class="pts">+{pts}</div></div>'
# s9 points: recognition + experience
scene('s9', 62.6, 72.1, prow('p1','cert','بڕوانامە بە بەشێکی ناسێنراو','4',0) +
      prow('p2','job','ئەزموونی کار','2',250,'٢ ساڵ لە ٥ ساڵی ڕابردوودا') +
      prow('p3','job','ئەزموونی کار','3',500,'٥ ساڵ لە ٧ ساڵی ڕابردوودا'), f'''
tl.from("#p1",{{x:300,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{A(11,.05)});
tl.from("#p1 .pts",{{scale:0,duration:.4,ease:"back.out(2.5)"}},{A(11,.7)});
tl.from("#p2",{{x:300,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{A(12,.1)});
tl.from("#p2 .pts",{{scale:0,duration:.4,ease:"back.out(2.5)"}},{A(12,.4)});
tl.from("#p3",{{x:300,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{A(12,.55)});
tl.from("#p3 .pts",{{scale:0,duration:.4,ease:"back.out(2.5)"}},{A(12,.85)});
''')
# s10 language + age
scene('s10', 72.1, 83.5, f'''
<div id="lg1" class="lrow" style="top:0" dir="rtl"><div class="lv L">A2</div><div class="lbar"><i style="width:33%"></i></div><div class="pts">+1</div></div>
<div id="lg2" class="lrow" style="top:140px" dir="rtl"><div class="lv L">B1</div><div class="lbar"><i style="width:66%"></i></div><div class="pts">+2</div></div>
<div id="lg3" class="lrow" style="top:280px" dir="rtl"><div class="lv L">B2</div><div class="lbar"><i style="width:100%"></i></div><div class="pts">+3</div></div>
<div id="lg4" class="pillc2" style="left:290px;top:430px;width:500px;white-space:nowrap;display:flex;justify-content:center;align-items:center;flex-direction:row;gap:14px" dir="rtl"><span>ئینگلیزی</span><span class="L">C1</span><span class="L">+1</span></div>
{prow('ag1','who','تەمەن خوار ٣٥ ساڵ','2',600)}
{prow('ag2','who','تەمەن ٣٥ بۆ ٤٠ ساڵ','1',820)}''', f'''
tl.from("#lg1",{{x:300,opacity:0,duration:.5,ease:"expo.out"}},{A(13,.1)});
tl.from("#lg1 i",{{scaleX:0,transformOrigin:"100% 50%",duration:.6}},{A(13,.15)});
tl.from("#lg2",{{x:300,opacity:0,duration:.5,ease:"expo.out"}},{A(13,.3)});
tl.from("#lg2 i",{{scaleX:0,transformOrigin:"100% 50%",duration:.6}},{A(13,.35)});
tl.from("#lg3",{{x:300,opacity:0,duration:.5,ease:"expo.out"}},{A(13,.5)});
tl.from("#lg3 i",{{scaleX:0,transformOrigin:"100% 50%",duration:.6}},{A(13,.55)});
tl.from("#lg4",{{scale:.3,opacity:0,duration:.5,ease:"back.out(1.8)"}},{A(13,.75)});
tl.from("#ag1",{{x:300,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{A(14,.05)});
tl.from("#ag2",{{x:300,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{A(14,.55)});
''')
# s11 extra points
scene('s11', 83.5, 95.75, prow('x1','tool','پیشەی کەمبوونی هێزی کار','1',60) +
      prow('x2','map','٦ مانگ مانەوەی یاسایی پێشوو لە ئەڵمانیا','1',330) +
      prow('x3','fam','هاوسەرەکەت مەرجەکانی هەیە','1',600), f'''
tl.from("#x1",{{x:300,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{A(15,.02)});
tl.from("#x2",{{x:300,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{A(15,.3)});
tl.from("#x3",{{x:300,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{A(15,.72)});
''')
# s12 example
scene('s12', 95.75, 105.3, f'''
<div id="e0" class="card" style="position:absolute;left:100px;right:100px;top:0;height:170px;display:flex;align-items:center;gap:26px;padding:0 40px" dir="rtl">{ico("who","ico","width:110px;height:110px;flex:none")}<div style="font:900 44px V">٣٠ ساڵ · ٣ ساڵ ئەزموون · <span class="L">B1</span></div></div>
<div id="e1" class="erow" style="top:240px" dir="rtl"><span>تەمەن</span><b>+2</b></div>
<div id="e2" class="erow" style="top:370px" dir="rtl"><span>ئەزموون</span><b>+2</b></div>
<div id="e3" class="erow" style="top:500px" dir="rtl"><span>زمان</span><b>+2</b></div>
<div id="eline" style="position:absolute;left:180px;right:180px;top:630px;height:6px;border-radius:3px;background:var(--gold)"></div>
<div id="etot" class="erow tot" style="top:660px" dir="rtl"><span>کۆ</span><b><span id="en">0</span> ✓</b></div>
<div id="eok" class="stamp" style="left:560px;top:820px;font-size:70px;color:#2ed47a;border-color:#2ed47a">قبوڵە</div>''', f'''
tl.from("#e0",{{y:-80,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{A(16,0)});
tl.from("#e1",{{x:300,opacity:0,duration:.5,ease:"expo.out"}},{A(16,.42)});
tl.from("#e2",{{x:300,opacity:0,duration:.5,ease:"expo.out"}},{A(16,.55)});
tl.from("#e3",{{x:300,opacity:0,duration:.5,ease:"expo.out"}},{A(16,.68)});
tl.from("#eline",{{scaleX:0,duration:.4}},{A(16,.78)});
tl.from("#etot",{{opacity:0,y:30,duration:.4}},{A(16,.8)});
const ce={{v:0}};tl.to(ce,{{v:6,duration:.8,ease:"power2.out",onUpdate:()=>{{document.getElementById("en").textContent=Math.round(ce.v)}}}},{A(16,.8)});
tl.from("#eok",{{scale:3,opacity:0,rotation:-25,duration:.3,ease:"power4.in"}},{A(16,.9)});
tl.to("#eok",{{rotation:-10,duration:.01}},{A(16,.93)});
''')
# s13 work
scene('s13', 105.3, 113.35, f'''
<div id="w0" style="position:absolute;left:150px;top:30px;width:380px;height:380px"><svg viewBox="0 0 100 100" style="width:100%;height:100%;transform:rotate(-90deg)"><circle cx="50" cy="50" r="42" fill="none" stroke="rgba(255,255,255,.12)" stroke-width="9"/><circle id="wr" cx="50" cy="50" r="42" fill="none" stroke="#f5c451" stroke-width="9" stroke-linecap="round" stroke-dasharray="263.9" stroke-dashoffset="263.9"/></svg><div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center"><b id="wn" style="font:900 130px/1 I">0</b><span style="font:900 30px V">سەعات/هەفتە</span></div></div>
<div id="w1" class="card" style="position:absolute;left:580px;top:60px;width:360px;height:320px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px" dir="rtl">{ico("cal","ico","width:110px;height:110px")}<div style="font:900 40px V;text-align:center">٢ هەفتە<br>کاری تاقیکردنەوە</div></div>
<div id="w2" class="big" style="top:520px;font-size:58px" dir="rtl">کاری لاوەکی + <span class="gold">تاقیکردنەوە</span></div>''', f'''
tl.from("#w0",{{scale:.6,opacity:0,duration:.6,ease:"expo.out"}},{A(17,0)});
tl.to("#wr",{{strokeDashoffset:263.9*(1-20/40),duration:1.3,ease:"power2.out"}},{A(17,.12)});
const cw={{v:0}};tl.to(cw,{{v:20,duration:1.3,ease:"power2.out",onUpdate:()=>{{document.getElementById("wn").textContent=Math.round(cw.v)}}}},{A(17,.12)});
tl.from("#w1",{{x:-260,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{A(17,.6)});
tl.from("#w2",{{opacity:0,y:40,duration:.5}},{A(17,.7)});
''')
# s14 path
scene('s14', 113.35, 127.5, f'''
<div id="pa" class="card" style="position:absolute;left:290px;top:0;width:500px;height:150px;display:flex;align-items:center;justify-content:center;font:900 52px I;direction:ltr">Chancenkarte</div>
<div id="parr" style="position:absolute;left:530px;top:170px;width:20px;height:90px;background:linear-gradient(var(--gold),rgba(245,196,81,.2));border-radius:10px"></div>
<div id="pj" class="card row2 okc" style="top:280px" dir="rtl">{ico("job","ico icg")}<div class="tx">کاری گونجاو دۆزرایەوە</div><div class="ok">✓</div></div>
<div id="pb1" class="pillc2" style="left:120px;top:480px;width:400px;height:130px;font-size:42px"><span class="L">Blaue Karte</span></div>
<div id="pb2" class="pillc2" style="left:560px;top:480px;width:400px;height:130px;font-size:38px;white-space:nowrap;display:flex;justify-content:center;align-items:center;flex-direction:row;gap:12px" dir="rtl"><span>ئیقامەی</span><span class="L">Fachkraft</span></div>
<div id="pf" class="card" style="position:absolute;left:120px;right:120px;top:680px;height:200px;padding:30px 40px;border-color:rgba(245,196,81,.6)" dir="rtl"><div style="font:900 40px V;color:var(--amber)">مەرجەکانت نییە؟</div><div style="font:900 50px V;margin-top:10px"><span class="L">Folge-Chancenkarte</span> · +٢ ساڵ</div></div>''', f'''
tl.from("#pa",{{y:-100,opacity:0,duration:.6,ease:"expo.out"}},{A(18,0)});
tl.from("#parr",{{scaleY:0,transformOrigin:"50% 0",duration:.5}},{A(18,.15)});
tl.from("#pj",{{x:300,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{A(18,.2)});
tl.from("#pb1",{{scale:.3,opacity:0,duration:.5,ease:"back.out(1.8)"}},{A(18,.72)});
tl.from("#pb2",{{scale:.3,opacity:0,duration:.5,ease:"back.out(1.8)"}},{A(18,.88)});
tl.from("#pf",{{y:100,opacity:0,filter:"blur(12px)",duration:.6,ease:"expo.out"}},{A(19,.1)});
''')
# s15 fee
scene('s15', 127.5, 135.7, '''
<div id="s15r" class="paper" style="left:290px;top:20px;width:500px;height:560px">
 <div class="hd"><b>Gebühr</b><span>Visum<br>national</span></div>
 <div style="margin-top:80px;text-align:center;font:900 150px/1 I;color:#1c2333"><span id="s15n">75</span> €</div>
 <div class="ln" style="width:80%;margin:60px auto 0"></div><div class="ln" style="width:60%;margin:22px auto 0"></div>
 <div class="wm">MUSTER</div>
</div>
<div id="s15f" style="position:absolute;left:760px;top:0;width:130px;height:86px;border-radius:10px;overflow:hidden;box-shadow:0 10px 30px rgba(0,0,0,.4)"><div style="height:33.3%;background:#000"></div><div style="height:33.3%;background:#dd0000"></div><div style="height:33.4%;background:#ffce00"></div></div>
<div id="s15t" class="big" style="top:640px;font-size:58px" dir="rtl"><span class="gold">باڵیۆزخانەی ئەڵمانیا</span> · هەولێر / بەغدا</div>''', f'''
tl.from("#s15r",{{rotationX:50,y:250,opacity:0,duration:.7,ease:"expo.out"}},{A(20,0)});
tl.from("#s15f",{{scaleY:0,transformOrigin:"50% 100%",duration:.5,ease:"back.out(2)"}},{A(20,.1)});
tl.from("#s15t",{{opacity:0,y:40,filter:"blur(12px)",duration:.5,ease:"expo.out"}},{A(20,.3)});
const c15={{v:0}};tl.set("#s15n",{{textContent:"0"}},127.5);tl.to(c15,{{v:75,duration:.9,ease:"power3.out",onUpdate:()=>{{document.getElementById("s15n").textContent=Math.round(c15.v)}}}},{A(20,.25)});
''')
# s16 self-check
scene('s16', 135.7, 142.2, f'''
<div id="bw" class="brw" style="top:60px;height:520px"><div class="bar"><i style="background:#ff5f57"></i><i style="background:#febc2e"></i><i style="background:#28c840"></i><div class="u">make-it-in-germany.com</div></div><div class="bd"><b>Self-Check: Chancenkarte</b><s style="width:85%"></s><s style="width:70%"></s><div id="bwb" style="margin-top:40px;display:inline-block;padding:18px 44px;border-radius:14px;background:#1f7a52;color:#fff;font:900 34px I">Start ✓</div></div></div>
<div id="s16t" class="big" style="top:680px;font-size:60px" dir="rtl">تاقیکردنەوەی <span class="gold">بێبەرامبەر</span></div>''', f'''
tl.from("#bw",{{rotationX:40,y:160,opacity:0,duration:.7,ease:"expo.out"}},{A(21,0)});
tl.from("#bwb",{{scale:0,duration:.45,ease:"back.out(2)"}},{A(21,.35)});
tl.from("#s16t",{{opacity:0,y:40,duration:.5}},{A(21,.45)});
''')
# s17 scam
scene('s17', 142.2, 148.85, f'''
<div id="s17c" class="card" style="position:absolute;left:150px;right:150px;top:60px;height:420px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px">
 <div style="font:900 100px/1 I;color:var(--gold);direction:ltr">100%</div><div style="font:900 50px V" dir="rtl"><span class="L">Chancenkarte</span> ی مسۆگەر!</div><div style="font:900 64px I;direction:ltr">€€€€</div></div>
<div id="s17s" class="stamp" style="left:300px;top:500px;font-size:76px">VORSICHT</div>
<div id="s17t" class="big" style="top:700px;font-size:76px" dir="rtl"><span style="color:var(--red)">متمانە مەکە</span></div>''', f'''
tl.from("#s17c",{{y:120,opacity:0,scale:.9,filter:"blur(12px)",duration:.6,ease:"expo.out"}},{A(22,.1)});
tl.from("#s17s",{{scale:3,opacity:0,rotation:-25,duration:.28,ease:"power4.in"}},{A(22,.5)});
tl.to("#s17s",{{rotation:-10,duration:.01}},{A(22,.53)});
tl.fromTo("#s17",{{x:0}},{{x:14,duration:.05,yoyo:true,repeat:3,ease:"none"}},{A(22,.53)});
tl.from("#s17t",{{opacity:0,y:40,duration:.4}},{A(22,.6)});
''')
# s18 web app
scene('s18', 148.85, 154.5, f'''
<div id="s18p" style="position:absolute;left:330px;top:0;width:420px;height:780px;border-radius:60px;background:#0a0f1f;border:10px solid #2a2f45;box-shadow:0 60px 120px rgba(0,0,0,.6);overflow:hidden">
 <div style="height:100%;background:radial-gradient(500px 600px at 50% 30%,#1d7a52,#06281b);display:flex;flex-direction:column;align-items:center;padding-top:90px;gap:26px">
  <img src="assets/logo-ku.png" style="width:170px;height:170px" />
  <div style="font:900 40px I;color:var(--gold);direction:ltr;white-space:nowrap">Wegweiser News</div>
  <div style="width:300px;height:70px;border-radius:20px;background:rgba(255,255,255,.12)"></div><div style="width:300px;height:70px;border-radius:20px;background:rgba(255,255,255,.12)"></div><div style="width:300px;height:70px;border-radius:20px;background:rgba(255,255,255,.12)"></div>
 </div></div>
<div id="s18u" class="card chip" style="top:830px;left:150px;right:150px;white-space:nowrap">{WEB}wegweiser-news.de/ku</div>''', f'''
tl.from("#s18p",{{y:400,rotationX:30,opacity:0,duration:.9,ease:"expo.out"}},{A(23,0)});
tl.to("#s18p",{{rotationY:-10,duration:4,ease:"sine.inOut"}},{A(23,.15)});
tl.from("#s18u",{{y:60,opacity:0,duration:.5,ease:"expo.out"}},{A(23,.25)});
''')
# s19 share
scene('s19', 154.5, END, f'''
<div id="s19s" class="ico" style="position:absolute;left:230px;top:80px;width:230px;height:230px;border-radius:50%"><svg viewBox="0 0 24 24">{I["send"]}</svg></div>
<div id="s19f" style="position:absolute;left:620px;top:80px;width:230px;height:230px">{ico("who","ico","width:100%;height:100%;border-radius:50%;background:linear-gradient(160deg,#dfe6f5,#9fb0d4)")}</div>
<div id="s19t" class="big" style="top:350px;font-size:60px" dir="rtl">بۆ ئەو کەسەی دەیەوێت بێت <span class="gold">بینێرە</span></div>
<div id="s19c" class="card" style="position:absolute;left:150px;right:150px;top:560px;height:230px;display:flex;align-items:center;gap:30px;padding:0 44px" dir="rtl">{ico("chat","ico","width:120px;height:120px;flex:none")}<div style="font:900 50px V">خاڵەکانت لە کۆمێنت بنووسە</div></div>
<div id="s19l" style="position:absolute;left:0;right:0;top:830px;display:flex;justify-content:center;gap:30px;direction:ltr">{IG.replace('class="lg ig"','class="lg ig big2"')}{TT.replace('class="lg tt"','class="lg tt big2"')}{WEB.replace('class="lg wb"','class="lg wb big2"')}</div>''', f'''
tl.from("#s19s",{{scale:0,rotation:-60,duration:.5,ease:"back.out(1.8)"}},{A(24,0)+0.1});
tl.from("#s19f",{{scale:0,duration:.5,ease:"back.out(1.8)"}},{A(24,0)+0.3});
tl.fromTo("#s19s",{{x:0}},{{x:120,duration:.5,ease:"power2.in",yoyo:true,repeat:1}},{A(24,.2)});
tl.from("#s19t",{{opacity:0,y:40,filter:"blur(12px)",duration:.5,ease:"expo.out"}},{A(24,.1)});
tl.from("#s19c",{{y:80,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{A(24,.55)});
tl.from("#s19l .lg",{{scale:0,duration:.5,ease:"back.out(2)",stagger:.15}},{A(24,.7)});
''')
