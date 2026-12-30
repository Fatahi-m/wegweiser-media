# s0 hook
scene('s0', 0, 4.95, f'''
<div id="s0a" class="card" style="position:absolute;left:110px;top:60px;width:390px;height:380px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:22px">{ico("tool","ico","width:150px;height:150px")}<div style="font:900 50px V">یادگیری حرفه</div></div>
<div id="s0p" style="position:absolute;left:490px;top:190px;width:100px;text-align:center;font:900 110px I;color:var(--gold)">+</div>
<div id="s0b" class="card" style="position:absolute;left:580px;top:60px;width:390px;height:380px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:22px;border-color:rgba(46,212,122,.6)">{ico("euro","ico icg","width:150px;height:150px")}<div style="font:900 50px V">حقوق ماهانه</div></div>
<div id="s0age" style="position:absolute;left:0;right:0;top:520px;text-align:center"><span id="s0ai" style="display:inline-block;padding:18px 60px;border-radius:60px;background:linear-gradient(160deg,#ffdf8a,#e3a024);color:#1a1405;font:900 64px V">زیر ۳۵ سال</span></div>
<div id="s0t" class="big" style="top:690px;font-size:96px" dir="rtl">بیا <span class="gold">آلمان</span></div>''', f'''
tl.from("#s0a",{{x:-300,opacity:0,filter:"blur(12px)",duration:.6,ease:"expo.out"}},0.1);
tl.from("#s0b",{{x:300,opacity:0,filter:"blur(12px)",duration:.6,ease:"expo.out"}},{W(0,'حقوق',-.2)});
tl.from("#s0p",{{scale:0,rotation:-90,duration:.4,ease:"back.out(2)"}},{W(0,'حقوق',-.3)});
tl.from("#s0ai",{{scale:0,duration:.45,ease:"back.out(2)"}},{W(0,'۳۵')});
tl.from("#s0t",{{opacity:0,y:40,filter:"blur(12px)",duration:.5,ease:"expo.out"}},{W(0,'آلمان')});
''')
# s2 promo
scene('s2', 5.05, 9.95, f'''
<img id="s2logo" src="assets/logo-fa.png" style="position:absolute;left:380px;top:20px;width:320px;height:320px;filter:drop-shadow(0 20px 50px rgba(245,196,81,.35))" />
<div id="s2ring" style="position:absolute;left:350px;top:-10px;width:380px;height:380px;border-radius:50%;border:4px solid var(--gold);opacity:.6"></div>
<div id="s2t" class="big" style="top:390px;font-size:76px" dir="rtl">همه‌ی جزئیات <span class="gold">کامل</span></div>
<div id="s2a" class="card chip" style="top:560px">{WEB}wegweiser-news.de/fa</div>
<div id="s2b" class="card chip" style="top:700px">{IG}@wegweiser_farsi</div>
<div id="s2c" class="card chip" style="top:840px">{TT}@wegweiser_farsi</div>''', '''
tl.from("#s2logo",{scale:0,rotation:-180,duration:.9,ease:"back.out(1.4)"},5.15);
tl.fromTo("#s2ring",{scale:.6,opacity:.8},{scale:1.5,opacity:0,duration:1.2,ease:"power2.out"},5.5);
tl.from("#s2t",{opacity:0,y:40,filter:"blur(12px)",duration:.6,ease:"expo.out"},5.7);
tl.from(["#s2a","#s2b","#s2c"],{x:-160,opacity:0,duration:.6,ease:"expo.out",stagger:.18},6.2);
tl.from("#s2 .lg",{scale:0,rotation:-30,duration:.5,ease:"back.out(2)",stagger:.18},6.4);
''')
# s3 title
hk = ''.join(f'<span class="lt" style="display:inline-block">{c}</span>' for c in 'Ausbildung')
scene('s3', 9.95, 15.45, f'''
<div id="s3k" style="position:absolute;left:0;right:0;top:250px;text-align:center;font:900 130px I;direction:ltr">{hk}</div>
<div id="s3bar" style="position:absolute;left:190px;right:190px;top:420px;height:4px;background:linear-gradient(90deg,transparent,var(--gold),transparent)"></div>
<div id="s3p" class="badge" style="top:480px">§ 16a<div class="sh" id="s3sh"></div></div>
<div id="s3s" style="position:absolute;left:0;right:0;top:710px;text-align:center;font:900 46px I;direction:ltr;color:var(--muted)">AufenthG · Visum zur Berufsausbildung</div>''', f'''
tl.from("#s3k .lt",{{opacity:0,y:60,filter:"blur(10px)",duration:.45,ease:"expo.out",stagger:.04}},{W(2,'Ausbildung',-.2)});
tl.from("#s3bar",{{scaleX:0,duration:.8,ease:"expo.out"}},{W(2,'Ausbildung',.3)});
tl.from("#s3p",{{scale:.3,opacity:0,rotationX:70,duration:.7,ease:"back.out(1.5)"}},{W(2,'§~16a',-.2)});
tl.fromTo("#s3sh",{{x:0}},{{x:900,duration:.9,ease:"power2.inOut"}},{W(2,'§~16a',.5)});
tl.from("#s3s",{{opacity:0,duration:.4}},{W(2,'§~16a',.3)});
''')
# s4 company + school + salary
scene('s4', 15.45, 23.95, f'''
<div id="s4a" class="card" style="position:absolute;left:100px;top:30px;width:410px;height:330px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px">{ico("job","ico","width:130px;height:130px")}<div style="font:900 50px V">کار در شرکت</div></div>
<div id="s4b" class="card" style="position:absolute;left:570px;top:30px;width:410px;height:330px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px">{ico("book","ico","width:130px;height:130px")}<div style="font:900 50px V">مدرسه‌ی حرفه‌ای</div></div>
<div id="s4l" style="position:absolute;left:120px;right:120px;top:440px;height:20px;border-radius:10px;background:rgba(255,255,255,.12);direction:ltr"><i id="s4f" style="position:absolute;left:0;top:0;bottom:0;width:100%;border-radius:10px;background:linear-gradient(90deg,#f5c451,#2ed47a);transform-origin:0 50%"></i></div>
<div id="s4y" style="position:absolute;left:0;right:0;top:490px;text-align:center;font:900 70px V">۲ تا ۳٫۵ <span class="gold">سال</span></div>
<div id="s4c" class="card row2 okc" style="top:640px" dir="rtl">{ico("euro","ico icg")}<div class="tx">حقوق از ماه اول</div><div class="ok">✓</div></div>''', f'''
tl.from("#s4a",{{y:80,opacity:0,filter:"blur(12px)",duration:.6,ease:"expo.out"}},{W(3,'هم',-.1)});
tl.from("#s4b",{{y:80,opacity:0,filter:"blur(12px)",duration:.6,ease:"expo.out"}},{W(3,'مدرسه‌ی')});
tl.from("#s4l",{{opacity:0,duration:.3}},{W(3,'۲',-.2)});
tl.from("#s4f",{{scaleX:0,duration:1.4,ease:"power2.inOut"}},{W(3,'۲')});
tl.from("#s4y",{{opacity:0,y:30,duration:.5,ease:"expo.out"}},{W(3,'۲')});
tl.from("#s4c",{{x:300,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{W(4,'ماه')});
tl.fromTo("#s4c .ico",{{scale:1}},{{scale:1.2,duration:.2,yoyo:true,repeat:1}},{W(4,'حقوق')});
''')
# s5 who
scene('s5', 23.95, 29.25, f'''
<div id="s5g" style="position:absolute;left:320px;top:20px;width:440px;height:440px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#2c5bc0,#0d2563 60%,#071640);box-shadow:0 0 100px rgba(80,140,255,.35)"><svg viewBox="0 0 24 24" style="width:100%;height:100%;fill:none;stroke:rgba(245,196,81,.6);stroke-width:.6">{I["web"]}</svg></div>
<div id="s5q" class="big" style="top:500px;font-size:84px" dir="rtl">کی می‌تونه <span class="gold">بیاد؟</span></div>
<div id="s5t" class="big" style="top:660px;font-size:56px" dir="rtl">هر کسی از هر کشوری که <span class="gold">ویزا لازم داره</span></div>''', f'''
tl.from("#s5g",{{scale:.5,opacity:0,rotation:-60,duration:.9,ease:"expo.out"}},24.1);
tl.fromTo("#s5g svg",{{rotation:0}},{{rotation:40,duration:5,ease:"none"}},24.1);
tl.from("#s5q",{{opacity:0,y:40,filter:"blur(12px)",duration:.5,ease:"expo.out"}},24.3);
tl.from("#s5t",{{opacity:0,y:40,filter:"blur(12px)",duration:.5,ease:"expo.out"}},{W(5,'هر')});
''')
# s6 conditions 1-2 (+ note)
scene('s6', 29.25, 45.6, f'''
<div id="c1" class="card cond" style="top:0" dir="rtl"><div class="nm">۱</div>{ico("doc")}<div class="tx">قرارداد <span class="L">Ausbildung</span> با یه شرکت</div></div>
<div id="c2" class="card cond" style="top:230px" dir="rtl"><div class="nm">۲</div>{ico("chat")}<div class="tx">زبان آلمانی <span class="L">B1</span><small>پرستاری: گاهی <span class="L">B2</span></small></div></div>
<div id="c3" class="card" style="position:absolute;left:150px;right:150px;top:520px;height:260px;padding:34px 40px;display:flex;flex-direction:column;justify-content:center;gap:14px;border-color:rgba(245,196,81,.6)" dir="rtl"><div style="font:900 46px V;color:var(--gold)">شرکت قبول کنه؟</div><div style="font:900 44px V">سطح پایین‌تر + کلاس زبان در آلمان</div></div>''', f'''
tl.from("#c1",{{x:300,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{W(6,'قرارداد',-.2)});
tl.from("#c2",{{x:-300,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{W(7,'زبان',-.2)});
tl.from("#c2 small",{{opacity:0,y:20,duration:.4}},{W(7,'پرستاری')});
tl.from("#c3",{{y:100,opacity:0,filter:"blur(12px)",duration:.6,ease:"expo.out"}},{W(8,'شرکت',-.2)});
''')
# s7 money
scene('s7', 45.6, 59.4, f'''
<div id="s7h" class="card cond" style="top:0" dir="rtl"><div class="nm">۳</div>{ico("euro")}<div class="tx">خرج زندگی باید تأمین باشه</div></div>
<div id="s7m" class="card" style="position:absolute;left:110px;right:110px;top:240px;height:300px;padding:36px 46px;direction:ltr">
 <div style="display:flex;justify-content:space-between;align-items:baseline"><div style="font:900 34px I;color:var(--muted)">Ausbildungsvergütung</div><div style="font:900 80px I;color:var(--gold)"><span id="s7n">0</span> €</div></div>
 <div style="position:relative;margin-top:36px;height:64px;border-radius:32px;background:rgba(255,255,255,.1);overflow:hidden"><i id="s7a" style="position:absolute;left:0;top:0;bottom:0;width:100%;border-radius:32px;background:linear-gradient(90deg,#5ee8a0,#16a34a);transform-origin:0 50%"></i></div>
 <div style="margin-top:18px;font:900 34px V;text-align:right" dir="rtl">حداقل ناخالص در ماه → <span style="color:var(--green)">کافیه ✓</span></div>
</div>
<div id="s7s" class="card" style="position:absolute;left:110px;right:110px;top:600px;height:240px;padding:30px 46px;direction:ltr;border-color:rgba(245,196,81,.6)">
 <div style="font:900 38px V;text-align:right" dir="rtl">کمتره؟ باقیش با <span class="L gold">Sperrkonto</span></div>
 <div style="position:relative;margin-top:30px;height:64px;border-radius:32px;background:rgba(255,255,255,.1);overflow:hidden;display:flex"><i id="s7b1" style="display:block;width:62%;height:100%;background:linear-gradient(90deg,#5ee8a0,#16a34a)"></i><i id="s7b2" style="display:block;width:38%;height:100%;background:linear-gradient(90deg,#ffdf8a,#e3a024);transform-origin:0 50%"></i></div>
</div>''', f'''
tl.from("#s7h",{{x:300,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{W(9,'شرط',-.1)});
tl.from("#s7m",{{y:120,opacity:0,duration:.6,ease:"expo.out"}},{W(10,'حقوق',-.2)});
tl.from("#s7a",{{scaleX:0,duration:1.3,ease:"power2.inOut"}},{W(10,'۱۰۴۸',-.3)});
const c7={{v:0}};tl.to(c7,{{v:1048,duration:1.3,ease:"power3.out",onUpdate:()=>{{document.getElementById("s7n").textContent=Math.round(c7.v).toLocaleString("de-DE")}}}},{W(10,'۱۰۴۸',-.3)});
tl.from("#s7s",{{y:120,opacity:0,duration:.6,ease:"expo.out"}},{W(11,'کمتر')});
tl.from("#s7b2",{{scaleX:0,duration:1,ease:"power2.out"}},{W(11,'Sperrkonto')});
''')
# s8 search visa
scene('s8', 59.4, 69.85, f'''
<div id="s8q" class="big" style="top:0;font-size:70px" dir="rtl">هنوز جای <span class="L">Ausbildung</span> نداری؟</div>
<div id="s8m" style="position:absolute;left:150px;top:170px;width:300px;height:300px">{ico("eye","ico","width:100%;height:100%;border-radius:50%")}</div>
<div id="s8p" class="badge" style="top:200px;left:auto;right:110px;margin-left:0;width:440px;height:170px;font-size:96px">§ 17<div class="sh" id="s8sh"></div></div>
<div id="s8s" style="position:absolute;right:110px;top:385px;width:440px;text-align:center;font:900 38px V" dir="rtl">ویزای جستجو</div>
<div id="s8c" class="card" style="position:absolute;left:250px;right:250px;top:560px;height:300px;display:flex;flex-direction:column;align-items:center;justify-content:center"><div style="font:900 170px/1 I;color:var(--gold)" id="s8n">0</div><div style="font:900 50px V">ماه در آلمان</div></div>''', f'''
tl.from("#s8q",{{opacity:0,y:40,filter:"blur(12px)",duration:.5,ease:"expo.out"}},59.6);
tl.from("#s8m",{{scale:0,rotation:-40,duration:.5,ease:"back.out(1.8)"}},{W(12,'ویزای',-.3)});
tl.to("#s8m",{{x:40,y:-30,duration:1,ease:"sine.inOut",yoyo:true,repeat:3}},{W(12,'ویزای')});
tl.from("#s8p",{{scale:.3,opacity:0,duration:.6,ease:"back.out(1.6)"}},{W(12,'§~17.',-.2)});
tl.fromTo("#s8sh",{{x:0}},{{x:700,duration:.9,ease:"power2.inOut"}},{W(12,'§~17.',.4)});
tl.from("#s8s",{{opacity:0,duration:.4}},{W(12,'جستجو')});
tl.from("#s8c",{{y:100,opacity:0,duration:.6,ease:"expo.out"}},{W(13,'۹',-.4)});
const c8={{v:0}};tl.to(c8,{{v:9,duration:1,ease:"power2.out",onUpdate:()=>{{document.getElementById("s8n").textContent=Math.round(c8.v)}}}},{W(13,'۹',-.3)});
''')
# s9 search conditions
scene('s9', 69.85, 85.5, f'''
<div id="q1" class="pillc2" style="left:90px;top:0">زیر ۳۵ سال</div>
<div id="q2" class="pillc2" style="left:400px;top:0"><span class="L">B1</span> آلمانی</div>
<div id="q3" class="pillc2" style="left:710px;top:0">دیپلم دانشگاهی</div>
<div id="q4" style="position:absolute;left:180px;top:180px;width:720px;height:340px;border-radius:40px;background:linear-gradient(135deg,#1f3f8f,#0b1d4c 60%,#2a1d05);border:2px solid rgba(245,196,81,.5);box-shadow:0 50px 100px rgba(0,0,0,.6);padding:40px 50px;direction:ltr">
 <div style="display:flex;justify-content:space-between;align-items:center"><div style="font:900 42px I;letter-spacing:2px">Sperrkonto</div>{ico("lock","ico","width:72px;height:72px")}</div>
 <div style="margin-top:40px;font:700 30px I;color:var(--muted)">pro Monat · 2026</div>
 <div style="font:900 120px/1 I;color:var(--gold)"><span id="s9n">0</span> €</div>
</div>
<div id="q5" class="card row2" style="top:600px" dir="rtl">{ico("clock")}<div class="tx">کار تا ۲۰ ساعت در هفته</div></div>''', f'''
tl.from("#q1",{{scale:.3,opacity:0,y:40,duration:.5,ease:"back.out(1.8)"}},{W(14,'۳۵',-.3)});
tl.from("#q2",{{scale:.3,opacity:0,y:40,duration:.5,ease:"back.out(1.8)"}},{W(14,'B1،',-.2)});
tl.from("#q3",{{scale:.3,opacity:0,y:40,duration:.5,ease:"back.out(1.8)"}},{W(14,'دیپلمی',-.1)});
tl.from("#q4",{{rotationX:60,y:200,opacity:0,duration:.9,ease:"expo.out"}},{W(15,'برای',-.1)});
const c9={{v:0}};tl.to(c9,{{v:1091,duration:1.3,ease:"power3.out",onUpdate:()=>{{document.getElementById("s9n").textContent=Math.round(c9.v).toLocaleString("de-DE")}}}},{W(15,'۱۰۹۱',-.3)});
tl.from("#q5",{{y:80,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{W(16,'۲۰',-.4)});
''')
# s10 fields
F=[('nurse','پرستاری','پرستاری،'),('food','رستوران و هتل','رستوران'),('tool','برق‌کاری','برق‌کاری،'),('bank','تأسیسات','تأسیسات،'),('cake','نانوایی','نانوایی'),('plane','حمل و نقل','نقل.')]
h=f'<div id="s10q" class="big" style="top:0;font-size:66px" dir="rtl">کدوم رشته‌ها <span class="gold">نیرو لازم دارن؟</span></div>'
for i,(ic,t,_) in enumerate(F):
    x=90+(i%2)*480; y=150+(i//2)*250
    h+=f'<div id="f{i}" class="card ftile" style="left:{x}px;top:{y}px" dir="rtl">{ico(ic)}<div class="tx">{t}</div></div>'
js='tl.from("#s10q",{opacity:0,y:40,filter:"blur(12px)",duration:.5,ease:"expo.out"},85.9);\n'
for i,(_,_,k) in enumerate(F):
    js+=f'tl.from("#f{i}",{{scale:.6,opacity:0,y:40,filter:"blur(10px)",duration:.5,ease:"back.out(1.6)"}},{W(17,k,-.15)});\n'
scene('s10', 85.5, 94.7, h, js)
# s11 where to find
scene('s11', 94.7, 102.0, '''
<div id="s11q" class="big" style="top:0;font-size:66px" dir="rtl">از کجا <span class="gold">پیدا کنی؟</span></div>
<div id="w1" class="brw" style="top:150px"><div class="bar"><i style="background:#ff5f57"></i><i style="background:#febc2e"></i><i style="background:#28c840"></i><div class="u">arbeitsagentur.de · Jobbörse</div></div><div class="bd"><b>Ausbildungsplätze</b><s style="width:85%"></s><s style="width:70%"></s></div></div>
<div id="w2" class="brw" style="top:520px"><div class="bar"><i style="background:#ff5f57"></i><i style="background:#febc2e"></i><i style="background:#28c840"></i><div class="u">make-it-in-germany.com</div></div><div class="bd"><b>Ausbildung in Deutschland</b><s style="width:80%"></s><s style="width:60%"></s></div></div>''', f'''
tl.from("#s11q",{{opacity:0,y:40,filter:"blur(12px)",duration:.5,ease:"expo.out"}},95.0);
tl.from("#w1",{{rotationX:40,y:160,opacity:0,duration:.7,ease:"expo.out"}},{W(18,'Arbeitsagentur',-.2)});
tl.from("#w2",{{rotationX:40,y:160,opacity:0,duration:.7,ease:"expo.out"}},{W(18,'Make',-.2)});
''')
# s12 side job
scene('s12', 102.0, 106.55, f'''
<div id="s12c" style="position:absolute;left:340px;top:60px;width:400px;height:400px"><svg viewBox="0 0 100 100" style="width:100%;height:100%;transform:rotate(-90deg)"><circle cx="50" cy="50" r="42" fill="none" stroke="rgba(255,255,255,.12)" stroke-width="9"/><circle id="s12r" cx="50" cy="50" r="42" fill="none" stroke="#f5c451" stroke-width="9" stroke-linecap="round" stroke-dasharray="263.9" stroke-dashoffset="263.9"/></svg><div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;direction:ltr"><b id="s12n" style="font:900 140px/1 I">0</b><span style="font:900 34px V">ساعت در هفته</span></div></div>
<div id="s12t" class="big" style="top:540px;font-size:64px" dir="rtl">کار جانبی در دوران <span class="L gold">Ausbildung</span></div>''', f'''
tl.from("#s12c",{{scale:.6,opacity:0,duration:.6,ease:"expo.out"}},102.2);
tl.to("#s12r",{{strokeDashoffset:263.9*(1-20/40),duration:1.3,ease:"power2.out"}},{W(19,'۲۰',-.3)});
const c12={{v:0}};tl.to(c12,{{v:20,duration:1.3,ease:"power2.out",onUpdate:()=>{{document.getElementById("s12n").textContent=Math.round(c12.v)}}}},{W(19,'۲۰',-.3)});
tl.from("#s12t",{{opacity:0,y:40,filter:"blur(12px)",duration:.5,ease:"expo.out"}},102.5);
''')
# s13 path to permanent residence
P=[('chk','پایان Ausbildung','Ausbildung',20),('eye','۱۲ ماه جستجوی کار','۱۲',20),('job','کار به عنوان Fachkraft','Fachkraft',21),('star','۲ سال بعد: اقامت دائم','۲',21)]
h='<div id="s13l" style="position:absolute;right:180px;top:40px;width:8px;height:880px;border-radius:4px;background:linear-gradient(var(--gold),rgba(245,196,81,.15));transform-origin:50% 0"></div>'
for i,(ic,t,_,_) in enumerate(P):
    t2=t.replace('Ausbildung','<span class="L">Ausbildung</span>').replace('Fachkraft','<span class="L">Fachkraft</span>')
    h+=f'<div id="p{i}" class="card step" style="top:{20+i*225}px" dir="rtl">{ico(ic,"ico"+(" icg" if i==3 else ""))}<div class="tx">{t2}</div></div>'
js='tl.from("#s13l",{scaleY:0,duration:6,ease:"none"},106.9);\n'
for i,(_,_,k,si) in enumerate(P):
    js+=f'tl.from("#p{i}",{{x:-260,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{W(si,k,-.2)});\n'
js+=f'tl.fromTo("#p3",{{boxShadow:"0 0 0 rgba(46,212,122,0)"}},{{boxShadow:"0 0 80px rgba(46,212,122,.6)",duration:.5,yoyo:true,repeat:1}},{W(21,"دائم")});\n'
scene('s13', 106.55, 119.2, h, js)
# s14 bound to company
scene('s14', 119.2, 128.95, f'''
<div id="s14w" style="position:absolute;left:410px;top:0;width:260px;height:230px"><svg viewBox="0 0 100 90" style="width:100%;height:100%"><path d="M50 4 96 86H4Z" fill="#ffb020" stroke="#fff3c4" stroke-width="3" stroke-linejoin="round"/><path d="M50 30v28" stroke="#1a1405" stroke-width="9" stroke-linecap="round"/><circle cx="50" cy="72" r="5.5" fill="#1a1405"/></svg></div>
<div id="s14a" class="card" style="position:absolute;left:90px;top:300px;width:380px;height:300px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px">{ico("cert","ico","width:120px;height:120px")}<div style="font:900 44px V">اقامت تو</div></div>
<div id="s14b" class="card" style="position:absolute;left:610px;top:300px;width:380px;height:300px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px">{ico("job","ico","width:120px;height:120px")}<div style="font:900 44px V">همون شرکت</div></div>
<div id="s14k" style="position:absolute;left:470px;top:430px;width:140px;height:40px;display:flex;justify-content:space-between;align-items:center"><i id="k1" style="width:64px;height:34px;border:8px solid var(--gold);border-radius:20px"></i><i id="k2" style="width:64px;height:34px;border:8px solid var(--gold);border-radius:20px;margin-left:-20px"></i></div>
<div id="s14t" class="big" style="top:680px;font-size:58px;color:var(--amber)" dir="rtl">ولش کنی؟ زود جای جدید پیدا کن</div>''', f'''
tl.from("#s14w",{{scale:.2,opacity:0,duration:.4,ease:"back.out(2.2)"}},119.4);
tl.from("#s14a",{{x:-200,opacity:0,duration:.5,ease:"expo.out"}},{W(22,'اقامتت',-.2)});
tl.from("#s14b",{{x:200,opacity:0,duration:.5,ease:"expo.out"}},{W(22,'شرکت',-.2)});
tl.from("#s14k",{{scale:0,duration:.4,ease:"back.out(2)"}},{W(22,'بسته‌ست.',-.2)});
tl.to("#k1",{{x:-50,rotation:-25,duration:.4,ease:"power2.out"}},{W(23,'ولش')});
tl.to("#k2",{{x:50,rotation:25,duration:.4,ease:"power2.out"}},{W(23,'ولش')});
tl.to("#s14b",{{opacity:.35,duration:.4}},{W(23,'ولش')});
tl.from("#s14t",{{opacity:0,y:40,filter:"blur(12px)",duration:.5,ease:"expo.out"}},{W(23,'زود',-.2)});
''')
# s15 fee
scene('s15', 128.95, 134.95, '''
<div id="s15r" class="paper" style="left:290px;top:20px;width:500px;height:560px">
 <div class="hd"><b>Gebühr</b><span>Visum<br>national</span></div>
 <div style="margin-top:80px;text-align:center;font:900 150px/1 I;color:#1c2333"><span id="s15n">0</span> €</div>
 <div class="ln" style="width:80%;margin:60px auto 0"></div><div class="ln" style="width:60%;margin:22px auto 0"></div>
 <div class="wm">MUSTER</div>
</div>
<div id="s15f" style="position:absolute;left:760px;top:0;width:130px;height:86px;border-radius:10px;overflow:hidden;box-shadow:0 10px 30px rgba(0,0,0,.4)"><div style="height:33.3%;background:#000"></div><div style="height:33.3%;background:#dd0000"></div><div style="height:33.4%;background:#ffce00"></div></div>
<div id="s15t" class="big" style="top:640px;font-size:58px" dir="rtl">درخواست از <span class="gold">سفارت آلمان</span> توی کشور خودت</div>''', f'''
tl.from("#s15r",{{rotationX:50,y:250,opacity:0,duration:.7,ease:"expo.out"}},129.2);
const c15={{v:0}};tl.to(c15,{{v:75,duration:.9,ease:"power3.out",onUpdate:()=>{{document.getElementById("s15n").textContent=Math.round(c15.v)}}}},{W(24,'۷۵',-.3)});
tl.from("#s15f",{{scaleY:0,transformOrigin:"50% 100%",duration:.5,ease:"back.out(2)"}},{W(24,'سفارت',-.3)});
tl.from("#s15t",{{opacity:0,y:40,filter:"blur(12px)",duration:.5,ease:"expo.out"}},{W(24,'سفارت',-.2)});
''')
# s16 scam
scene('s16', 134.95, 140.55, f'''
<div id="s16c" class="card" style="position:absolute;left:150px;right:150px;top:60px;height:420px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px">
 <div style="font:900 100px/1 I;color:var(--gold);direction:ltr">100%</div><div style="font:900 52px V" dir="rtl">جای <span class="L">Ausbildung</span> تضمینی!</div><div style="font:900 64px I;direction:ltr">€€€€</div></div>
<div id="s16s" class="stamp" style="left:300px;top:360px;font-size:76px">VORSICHT</div>
<div id="s16t" class="big" style="top:640px;font-size:76px" dir="rtl"><span style="color:var(--red)">اعتماد نکن</span></div>''', f'''
tl.from("#s16c",{{y:120,opacity:0,scale:.9,filter:"blur(12px)",duration:.6,ease:"expo.out"}},{W(25,'تضمینی',-.4)});
tl.from("#s16s",{{scale:3,opacity:0,rotation:-25,duration:.28,ease:"power4.in"}},{W(25,'اعتماد',-.2)});
tl.to("#s16s",{{rotation:-10,duration:.01}},{W(25,'اعتماد',.08)});
tl.fromTo("#s16",{{x:0}},{{x:14,duration:.05,yoyo:true,repeat:3,ease:"none"}},{W(25,'اعتماد',.08)});
tl.from("#s16t",{{opacity:0,y:40,duration:.4}},{W(25,'نکن.',-.2)});
''')
# s17 web app
scene('s17', 140.55, 145.1, f'''
<div id="s17p" style="position:absolute;left:330px;top:0;width:420px;height:780px;border-radius:60px;background:#0a0f1f;border:10px solid #2a2f45;box-shadow:0 60px 120px rgba(0,0,0,.6);overflow:hidden">
 <div style="height:100%;background:radial-gradient(500px 600px at 50% 30%,#1d3f93,#081638);display:flex;flex-direction:column;align-items:center;padding-top:90px;gap:26px">
  <img src="assets/logo-fa.png" style="width:170px;height:170px" />
  <div style="font:900 40px I;color:var(--gold);direction:ltr;white-space:nowrap">Wegweiser News</div>
  <div style="width:300px;height:70px;border-radius:20px;background:rgba(255,255,255,.12)"></div><div style="width:300px;height:70px;border-radius:20px;background:rgba(255,255,255,.12)"></div><div style="width:300px;height:70px;border-radius:20px;background:rgba(255,255,255,.12)"></div>
 </div></div>
<div id="s17u" class="card chip" style="top:830px;left:150px;right:150px;white-space:nowrap">{WEB}wegweiser-news.de/fa</div>''', '''
tl.from("#s17p",{y:400,rotationX:30,opacity:0,duration:.9,ease:"expo.out"},140.75);
tl.to("#s17p",{rotationY:-10,duration:4,ease:"sine.inOut"},141.6);
tl.from("#s17u",{y:60,opacity:0,duration:.5,ease:"expo.out"},141.9);
''')
# s18 share
scene('s18', 145.1, END, f'''
<div id="s18s" class="ico" style="position:absolute;left:230px;top:80px;width:230px;height:230px;border-radius:50%"><svg viewBox="0 0 24 24">{I["send"]}</svg></div>
<div id="s18f" style="position:absolute;left:620px;top:80px;width:230px;height:230px">{ico("who","ico","width:100%;height:100%;border-radius:50%;background:linear-gradient(160deg,#dfe6f5,#9fb0d4)")}</div>
<div id="s18t" class="big" style="top:350px;font-size:60px" dir="rtl">برای کسی که می‌خواد بیاد <span class="gold">بفرست</span></div>
<div id="s18c" class="card" style="position:absolute;left:150px;right:150px;top:560px;height:230px;display:flex;align-items:center;gap:30px;padding:0 44px" dir="rtl">{ico("chat","ico","width:120px;height:120px;flex:none")}<div style="font:900 52px V">سؤالت رو توی کامنت بنویس</div></div>
<div id="s18l" style="position:absolute;left:0;right:0;top:830px;display:flex;justify-content:center;gap:30px;direction:ltr">{IG.replace('class="lg ig"','class="lg ig big2"')}{TT.replace('class="lg tt"','class="lg tt big2"')}{WEB.replace('class="lg wb"','class="lg wb big2"')}</div>''', f'''
tl.from("#s18s",{{scale:0,rotation:-60,duration:.5,ease:"back.out(1.8)"}},145.25);
tl.from("#s18f",{{scale:0,duration:.5,ease:"back.out(1.8)"}},145.5);
tl.fromTo("#s18s",{{x:0}},{{x:120,duration:.5,ease:"power2.in",yoyo:true,repeat:1}},146.0);
tl.from("#s18t",{{opacity:0,y:40,filter:"blur(12px)",duration:.5,ease:"expo.out"}},145.4);
tl.from("#s18c",{{y:80,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{W(27,'سؤالت',-.2)});
tl.from("#s18l .lg",{{scale:0,duration:.5,ease:"back.out(2)",stagger:.15}},{W(27,'کامنت',-.2)});
''')
