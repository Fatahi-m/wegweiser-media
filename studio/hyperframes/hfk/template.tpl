<!doctype html>
<html lang="fa">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<script src="assets/gsap.min.js"></script>
<style>
@font-face{font-family:V;src:url(assets/fonts/Vazirmatn-Black.ttf);font-weight:900}
@font-face{font-family:V;src:url(assets/fonts/Vazirmatn-Bold.ttf);font-weight:700}
@font-face{font-family:I;src:url(assets/fonts/Inter-Black.otf);font-weight:900}
@font-face{font-family:I;src:url(assets/fonts/Inter-Bold.otf);font-weight:700}
:root{--gold:#f5c451;--gold2:#ffdf8a;--navy:#081638;--ink:#fff;--muted:rgba(255,255,255,.62);--red:#ff4757;--green:#2ed47a;--amber:#ffb020}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#040b1f}
#root{position:relative;width:100%;height:100%;font-family:V,I;color:var(--ink);overflow:hidden}
.L{direction:ltr;unicode-bidi:isolate;font-family:I}
.gold{color:var(--gold)}
/* ---------- world ---------- */
#world{position:absolute;inset:0}
#bg{position:absolute;inset:0;background:radial-gradient(900px 1100px at 50% 40%,#17357d 0%,#0b1f52 42%,#050d26 78%,#030817 100%)}
#beam{position:absolute;left:50%;top:-200px;width:1400px;height:1500px;margin-left:-700px;background:radial-gradient(closest-side,rgba(245,196,81,.16),transparent 70%);filter:blur(30px)}
#compass{position:absolute;left:50%;top:44%;width:1500px;height:1500px;margin:-750px 0 0 -750px;opacity:.07}
#compass svg{width:100%;height:100%}
#grid{position:absolute;left:-200px;right:-200px;bottom:-40px;height:620px;background:linear-gradient(rgba(245,196,81,.18) 2px,transparent 2px) 0 0/100% 70px,linear-gradient(90deg,rgba(245,196,81,.18) 2px,transparent 2px) 0 0/90px 100%;transform:perspective(700px) rotateX(62deg);transform-origin:50% 100%;-webkit-mask-image:linear-gradient(transparent,#000 70%);mask-image:linear-gradient(transparent,#000 70%);opacity:.5}
.bk{position:absolute;border-radius:50%;background:radial-gradient(circle,rgba(255,223,138,.9),rgba(255,223,138,0) 70%)}
#vig{position:absolute;inset:0;background:radial-gradient(1300px 1700px at 50% 45%,transparent 50%,rgba(0,0,0,.6) 100%)}
/* chrome */
#hdr{position:absolute;top:70px;left:70px;display:flex;align-items:center;gap:18px;direction:ltr}
#hdr img{width:92px;height:92px}
#hdr b{font:900 34px I;letter-spacing:2px;display:block}#hdr i{font:700 22px I;letter-spacing:7px;color:var(--gold);font-style:normal}
#src{position:absolute;top:84px;right:70px;text-align:right;direction:rtl;font:700 28px V;line-height:1.45;color:var(--muted)}
#src b{color:#fff;font-weight:900}
#ftr{position:absolute;bottom:120px;left:0;right:0;text-align:center;font:700 28px/1.55 I;direction:ltr;color:rgba(255,255,255,.7)}
#ftr b{color:var(--gold)}
/* captions */
.cap{position:absolute;left:80px;right:80px;top:1330px;text-align:center;font:900 64px/1.45 V;text-shadow:0 6px 24px rgba(0,0,0,.6)}
.cw{display:inline-block;opacity:.42;color:#fff;margin:0 .13em}
.cw.L{font-family:I;font-size:58px;direction:ltr;unicode-bidi:isolate}
#capline{position:absolute;left:50%;top:1300px;width:520px;height:3px;margin-left:-260px;background:linear-gradient(90deg,transparent,var(--gold),transparent);opacity:.65}
/* ---------- shared visual parts ---------- */
.stage{position:absolute;left:0;right:0;top:250px;height:1040px;perspective:1600px}
.ctr{position:absolute;left:50%;top:50%}
.paper{position:absolute;width:560px;height:740px;border-radius:18px;background:linear-gradient(170deg,#ffffff,#e9ecf2);box-shadow:0 60px 120px rgba(0,0,0,.55),0 0 0 1px rgba(255,255,255,.6);color:#1c2333;direction:ltr;padding:54px 56px;overflow:hidden}
.paper .hd{display:flex;justify-content:space-between;align-items:flex-start;border-bottom:4px solid #1c2333;padding-bottom:18px}
.paper .hd b{font:900 30px I}.paper .hd span{font:700 17px/1.35 I;color:#667;text-align:right}
.paper h3{font:900 46px I;margin-top:34px}
.paper .ln{height:16px;border-radius:8px;background:#d4d9e3;margin-top:22px}
.paper .wm{position:absolute;left:50%;top:56%;font:900 120px I;color:rgba(28,35,51,.06);transform:translate(-50%,-50%) rotate(-28deg);letter-spacing:10px}
.stamp{position:absolute;padding:14px 34px;border:9px solid var(--red);border-radius:16px;color:var(--red);font:900 72px I;letter-spacing:3px;background:rgba(255,71,87,.06);white-space:nowrap;direction:ltr}
.card{position:absolute;border-radius:34px;background:linear-gradient(160deg,rgba(255,255,255,.16),rgba(255,255,255,.04));border:2px solid rgba(255,255,255,.22);box-shadow:0 40px 80px rgba(0,0,0,.45),inset 0 1px 0 rgba(255,255,255,.25);backdrop-filter:blur(6px)}
.ico{display:grid;place-items:center;border-radius:28px;background:linear-gradient(160deg,var(--gold2),#e9a92a);color:#1a1405;font:900 60px I;box-shadow:0 14px 30px rgba(233,169,42,.35)}
.ico svg{width:58%;height:58%;fill:none;stroke:#1a1405;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}
.big{position:absolute;left:40px;right:40px;text-align:center;font:900 120px/1.2 V}
.chip{position:absolute;left:170px;right:170px;height:112px;border-radius:28px;display:flex;align-items:center;gap:24px;padding:0 32px;direction:ltr;font:900 44px I}
.chip i{font-style:normal;width:92px;height:58px;border-radius:14px;background:var(--gold);color:#1a1405;display:grid;place-items:center;font:900 26px I}
/* v4 map */
#map{position:absolute;left:90px;top:60px;width:500px;height:677px}
#map svg{width:100%;height:100%;overflow:visible}
.st{fill:rgba(255,255,255,.08);stroke:rgba(245,196,81,.55);stroke-width:1.4}
/* v5 flow */
.node{position:absolute;left:150px;right:150px;height:170px;display:flex;align-items:center;gap:30px;padding:0 36px}
.node .ico{width:110px;height:110px;flex:none}
.node .tx{font:900 50px V;line-height:1.25}.node .tx small{display:block;font:700 30px I;color:var(--muted);direction:ltr;text-align:right}
.arr{position:absolute;left:50%;width:6px;margin-left:-3px;height:90px;border-radius:3px;background:linear-gradient(var(--gold),rgba(245,196,81,.2));transform-origin:50% 0}
/* v7 tiles */
.tile{position:absolute;width:420px;height:250px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:20px;text-align:center}
.tile .ico{width:104px;height:104px}
.tile .tx{font:900 44px V;line-height:1.2}
/* v10 routes */
.rt{position:absolute;width:430px;height:210px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;text-align:center}
.rt .ico{width:90px;height:90px}
.rt .tx{font:900 38px V}.rt small{font:700 26px I;color:var(--muted);direction:ltr}
.seal{position:absolute;left:50%;width:300px;height:300px;margin-left:-150px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#2a4fa8,#0e2463);border:6px solid var(--gold);box-shadow:0 0 60px rgba(245,196,81,.35);display:flex;flex-direction:column;align-items:center;justify-content:center;direction:ltr;text-align:center}
.seal b{font:900 30px/1.2 I}.seal span{font:900 58px I;color:var(--gold)}
.ln2{position:absolute;height:5px;border-radius:3px;background:linear-gradient(90deg,rgba(245,196,81,.15),var(--gold));transform-origin:0 50%}
/* misc */
.xbig{position:absolute;display:grid;place-items:center;border-radius:50%;background:var(--red);color:#fff;font:900 90px I;box-shadow:0 0 50px rgba(255,71,87,.5)}
.redc{position:absolute;left:120px;right:120px;height:200px;display:flex;align-items:center;gap:32px;padding:0 40px;border-color:rgba(255,71,87,.5)!important;background:linear-gradient(160deg,rgba(255,71,87,.22),rgba(255,71,87,.06))!important}
.redc .ico{width:112px;height:112px;background:linear-gradient(160deg,#ff7a85,#e3263a);color:#fff;flex:none}
.redc .ico svg{stroke:#fff}
.redc .tx{font:900 54px V}
#ring{position:absolute;left:50%;top:150px;width:520px;height:520px;margin-left:-260px}
#ring svg{width:100%;height:100%;transform:rotate(-90deg)}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="%%END%%" data-width="1080" data-height="1920" data-motion-blur="on">

<div id="world" class="clip" data-start="0" data-duration="%%END%%" data-track-index="0" data-layout-allow-overlap data-layout-allow-overflow>
  <div id="bg"></div><div id="beam"></div>
  <div id="compass"><svg viewBox="-100 -100 200 200"><circle r="92" fill="none" stroke="#f5c451" stroke-width="3"/><circle r="70" fill="none" stroke="#f5c451" stroke-width="1.5"/><path d="M0-95 12 0 0 95-12 0Z" fill="#f5c451"/><path d="M-95 0 0-12 95 0 0 12Z" fill="#f5c451" opacity=".6"/></svg></div>
  <div id="grid"></div>
  <div id="bks"></div>
  <div id="vig"></div>
  <div id="hdr"><img src="assets/logo-fa.png" /><div><b>WEGWEISER</b><i>FARSI</i></div></div>
  <div id="src">منبع: <b class="L">§ 23a AufenthG</b><br>به‌روز: دسامبر ۲۰۲۶</div>
  <div id="capline"></div>
  <div id="ftr"><b>wegweiser-news.de/fa</b> · IG @wegweiser_farsi · TikTok @wegweiser_farsi</div>
</div>

<!-- v0 hook -->
<div id="v0" class="clip stage" data-start="0" data-duration="3.75" data-track-index="1" data-layout-allow-overlap data-layout-allow-overflow>
  <div id="v0doc" class="paper" style="left:250px;top:90px">
    <div class="hd"><b>Bescheid</b><span>Bundesamt<br>Musterstadt</span></div>
    <h3>Asylantrag</h3>
    <div class="ln" style="width:92%"></div><div class="ln" style="width:80%"></div><div class="ln" style="width:88%"></div><div class="ln" style="width:60%"></div><div class="ln" style="width:85%"></div><div class="ln" style="width:72%"></div>
    <div class="wm">MUSTER</div>
  </div>
  <div id="v0st" class="stamp" style="left:330px;top:520px">ABGELEHNT</div>
  <div id="v0dul" class="card" style="left:110px;top:640px;width:470px;height:290px;padding:34px;direction:ltr;background:linear-gradient(160deg,#cfd5df,#9aa3b3);color:#1c2333;border-color:rgba(255,255,255,.7)">
    <div style="font:900 52px I">Duldung</div><div style="font:700 24px I;margin-top:8px;color:#3a4255">Aussetzung der Abschiebung</div>
    <div style="margin-top:40px;height:14px;width:80%;border-radius:7px;background:rgba(28,35,51,.25)"></div><div style="margin-top:16px;height:14px;width:55%;border-radius:7px;background:rgba(28,35,51,.25)"></div>
    <div style="position:absolute;right:30px;bottom:24px;font:900 26px I;color:rgba(28,35,51,.35)">MUSTER</div>
  </div>
</div>

<!-- v1 open door -->
<div id="v1" class="clip stage" data-start="3.6" data-duration="3.75" data-track-index="2" data-layout-allow-overlap data-layout-allow-overflow>
  <div id="v1glow" style="position:absolute;left:50%;top:70px;width:900px;height:900px;margin-left:-450px;background:radial-gradient(closest-side,rgba(255,223,138,.85),rgba(245,196,81,.25) 45%,transparent 72%)"></div>
  <div style="position:absolute;left:330px;top:150px;width:420px;height:700px;border-radius:20px 20px 0 0;background:linear-gradient(#fff6d6,#f5c451);box-shadow:0 0 120px rgba(245,196,81,.8)"></div>
  <div id="v1l" style="position:absolute;left:330px;top:150px;width:210px;height:700px;border-radius:20px 0 0 0;background:linear-gradient(160deg,#1d3a80,#0c1d4a);border:3px solid rgba(245,196,81,.6);transform-origin:0 50%"></div>
  <div id="v1r" style="position:absolute;left:540px;top:150px;width:210px;height:700px;border-radius:0 20px 0 0;background:linear-gradient(200deg,#1d3a80,#0c1d4a);border:3px solid rgba(245,196,81,.6);transform-origin:100% 50%"></div>
  <div style="position:absolute;left:290px;top:110px;width:500px;height:760px;border:14px solid #24438f;border-bottom:none;border-radius:34px 34px 0 0;box-shadow:0 30px 60px rgba(0,0,0,.5)"></div>
  <div id="v1floor" style="position:absolute;left:190px;top:850px;width:700px;height:160px;background:radial-gradient(closest-side,rgba(245,196,81,.6),transparent);transform:scaleY(.4)"></div>
</div>

<!-- v2 promo -->
<div id="v2" class="clip stage" data-start="7.2" data-duration="5.95" data-track-index="1" data-layout-allow-overlap data-layout-allow-overflow>
  <img id="v2logo" src="assets/logo-fa.png" style="position:absolute;left:390px;top:40px;width:300px;height:300px" />
  <div id="v2ring" style="position:absolute;left:360px;top:10px;width:360px;height:360px;border-radius:50%;border:4px solid var(--gold);opacity:.6"></div>
  <div id="v2t" class="big" style="top:400px;font-size:76px" dir="rtl">همه‌ی جزئیات <span class="gold">کامل</span></div>
  <div id="v2a" class="card chip" style="top:560px"><i>WEB</i>wegweiser-news.de/fa</div>
  <div id="v2b" class="card chip" style="top:700px"><i>IG</i>@wegweiser_farsi</div>
  <div id="v2c" class="card chip" style="top:840px"><i>TT</i>@wegweiser_farsi</div>
</div>

<!-- v3 title -->
<div id="v3" class="clip stage" data-start="13.0" data-duration="4.25" data-track-index="2" data-layout-allow-overlap data-layout-allow-overflow>
  <div id="v3k" style="position:absolute;left:0;right:0;top:260px;text-align:center;font:900 96px I;direction:ltr;letter-spacing:-1px">%%HK%%</div>
  <div id="v3bar" style="position:absolute;left:190px;right:190px;top:410px;height:4px;background:linear-gradient(90deg,transparent,var(--gold),transparent)"></div>
  <div id="v3p" style="position:absolute;left:50%;top:470px;width:600px;margin-left:-300px;height:190px;border-radius:40px;background:linear-gradient(160deg,var(--gold2),#e3a024);color:#1a1405;display:grid;place-items:center;font:900 100px I;direction:ltr;box-shadow:0 30px 80px rgba(245,196,81,.35);overflow:hidden">§ 23a<div id="v3sh" style="position:absolute;top:-50px;left:-200px;width:120px;height:300px;background:linear-gradient(90deg,transparent,rgba(255,255,255,.75),transparent);transform:rotate(20deg)"></div></div>
  <div id="v3s" style="position:absolute;left:0;right:0;top:700px;text-align:center;font:900 46px I;direction:ltr;color:var(--muted)">AufenthG</div>
</div>

<!-- v4 map -->
<div id="v4" class="clip stage" data-start="17.05" data-duration="5.5" data-track-index="1" data-layout-allow-overlap data-layout-allow-overflow>
  <div id="map"><svg viewBox="0 0 586 793">%%MAP%%</svg></div>
  <div id="v4n" class="card" style="position:absolute;left:650px;top:250px;width:330px;height:260px;display:flex;flex-direction:column;align-items:center;justify-content:center"><div style="font:900 120px/1 I;color:var(--gold)" id="v4c">0</div><div style="font:900 40px V">ایالت</div></div>
  <div id="v4f" class="card" style="position:absolute;left:100px;top:780px;width:880px;height:170px;display:flex;align-items:center;gap:30px;padding:0 36px" dir="rtl"><div class="ico" style="width:110px;height:110px;flex:none"><svg viewBox="0 0 24 24"><path d="M3 7h6l2 2h10v10H3z"/></svg></div><div style="font:900 50px V">هر ایالت = یه کمیسیون</div></div>
</div>

<!-- v5 flow -->
<div id="v5" class="clip stage" data-start="22.4" data-duration="7.75" data-track-index="2" data-layout-allow-overlap data-layout-allow-overflow>
  <div id="n1" class="card node" style="top:40px" dir="rtl"><div class="ico" style="background:linear-gradient(160deg,#5ee8a0,#16a34a)"><svg viewBox="0 0 24 24"><path d="M5 12l5 5 9-10"/></svg></div><div class="tx">کمیسیون قبول می‌کنه<small>Härtefallkommission</small></div></div>
  <div id="a1" class="arr" style="top:225px"></div>
  <div id="n2" class="card node" style="top:330px" dir="rtl"><div class="ico"><svg viewBox="0 0 24 24"><path d="M3 21h18M5 21V10M19 21V10M9 21v-7M15 21v-7M2 10l10-6 10 6z"/></svg></div><div class="tx">اداره‌ی ایالت<small>Landesbehörde</small></div></div>
  <div id="a2" class="arr" style="top:515px"></div>
  <div id="n3" class="card node" style="top:620px;border-color:rgba(46,212,122,.6);background:linear-gradient(160deg,rgba(46,212,122,.25),rgba(46,212,122,.06))" dir="rtl"><div class="ico"><svg viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="9" cy="11" r="2.5"/><path d="M14 10h4M14 14h4M6 16h6"/></svg></div><div class="tx">اجازه‌ی اقامت<small>§ 23a AufenthG</small></div></div>
  <div id="n4" style="position:absolute;left:50%;top:840px;transform:translateX(-50%)"><div id="n4i" style="padding:16px 40px;border-radius:50px;background:var(--gold);color:#1a1405;font:900 44px V;white-space:nowrap">حتی بدون شرط‌های معمولی</div></div>
</div>

<!-- v6 question -->
<div id="v6" class="clip stage" data-start="30.1" data-duration="1.5" data-track-index="1" data-layout-allow-overlap data-layout-allow-overflow>
  <div id="v6q" style="position:absolute;left:0;right:0;top:120px;text-align:center;font:900 360px/1 I;color:var(--gold);text-shadow:0 0 80px rgba(245,196,81,.5)">?</div>
  <div id="v6t" class="big" style="top:560px" dir="rtl">کی <span class="gold">شانس</span> داره؟</div>
</div>

<!-- v7 tiles -->
<div id="v7" class="clip stage" data-start="31.5" data-duration="13.2" data-track-index="2" data-layout-allow-overlap data-layout-allow-overflow>
  <div id="t1" class="card tile" style="left:90px;top:20px"><div class="ico"><svg viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/></svg></div><div class="tx">سال‌ها در آلمان</div></div>
  <div id="t2" class="card tile" style="left:570px;top:20px"><div class="ico"><svg viewBox="0 0 24 24"><rect x="3" y="8" width="18" height="12" rx="2"/><path d="M9 8V5h6v3M3 13h18"/></svg></div><div class="tx">کار یا دنبال کار</div></div>
  <div id="t3" class="card tile" style="left:90px;top:300px"><div class="ico"><svg viewBox="0 0 24 24"><path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 2 9 2 12 0v-5"/></svg></div><div class="tx">بچه‌ها در مدرسه</div></div>
  <div id="t4" class="card tile" style="left:570px;top:300px"><div class="ico"><svg viewBox="0 0 24 24"><path d="M4 5h16v11H9l-5 4z"/><path d="M8 9h8M8 12h5"/></svg></div><div class="tx">زبان آلمانی</div></div>
  <div id="t5" class="card tile" style="left:90px;top:580px"><div class="ico"><svg viewBox="0 0 24 24"><path d="M12 21s-8-5-8-11a4.5 4.5 0 0 1 8-3 4.5 4.5 0 0 1 8 3c0 6-8 11-8 11z"/><path d="M12 9v5M9.5 11.5h5"/></svg></div><div class="tx">بیماری جدی</div></div>
  <div id="t6" class="card tile" style="left:570px;top:580px"><div class="ico"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/><path d="M5 5l14 14" stroke-width="2.8"/></svg></div><div class="tx">بی‌ارتباط با وطن</div></div>
</div>

<!-- v8 how -->
<div id="v8" class="clip stage" data-start="44.6" data-duration="1.85" data-track-index="1" data-layout-allow-overlap data-layout-allow-overflow>
  <div id="v8i" class="ico" style="position:absolute;left:420px;top:150px;width:240px;height:240px;border-radius:60px"><svg viewBox="0 0 24 24"><path d="M14 3h-8a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6M9 14h6M9 17h4"/></svg></div>
  <div id="v8t" class="big" style="top:470px;font-size:104px" dir="rtl">چطور <span class="gold">درخواست</span> بدی؟</div>
</div>

<!-- v9 not direct -->
<div id="v9" class="clip stage" data-start="46.4" data-duration="3.0" data-track-index="2" data-layout-allow-overlap data-layout-allow-overflow>
  <div id="v9p" class="ico" style="position:absolute;left:120px;top:250px;width:220px;height:220px;border-radius:50%;background:linear-gradient(160deg,#dfe6f5,#9fb0d4)"><svg viewBox="0 0 24 24"><circle cx="12" cy="8" r="4"/><path d="M4 21c1-5 15-5 16 0"/></svg></div>
  <div id="v9l" style="position:absolute;left:370px;top:356px;width:340px;height:8px;border-radius:4px;background:repeating-linear-gradient(90deg,var(--gold) 0 26px,transparent 26px 44px);transform-origin:0 50%"></div>
  <div id="v9k" class="seal" style="left:auto;margin-left:0;right:90px;top:210px;width:300px;height:300px"><b>Härtefall-<br>kommission</b></div>
  <div id="v9x" class="xbig" style="left:470px;top:290px;width:140px;height:140px">✕</div>
  <div id="v9t" class="big" style="top:620px;font-size:80px" dir="rtl">مستقیم <span style="color:var(--red)">نه</span></div>
</div>

<!-- v10 routes -->
<div id="v10" class="clip stage" data-start="49.3" data-duration="8.35" data-track-index="1" data-layout-allow-overlap data-layout-allow-overflow>
  <div id="r1" class="card rt" style="left:90px;top:10px"><div class="ico"><svg viewBox="0 0 24 24"><path d="M4 5h16v11H9l-5 4z"/></svg></div><div class="tx">مرکز مشاوره</div><small>Beratungsstelle</small></div>
  <div id="r2" class="card rt" style="left:560px;top:10px"><div class="ico"><svg viewBox="0 0 24 24"><path d="M12 2v6M9 5h6M5 21V12l7-4 7 4v9M10 21v-5h4v5"/></svg></div><div class="tx">کلیسا</div><small>Kirche</small></div>
  <div id="r3" class="card rt" style="left:90px;top:250px"><div class="ico"><svg viewBox="0 0 24 24"><path d="M12 21s-8-5-8-11a4.5 4.5 0 0 1 8-3 4.5 4.5 0 0 1 8 3c0 6-8 11-8 11z"/></svg></div><div class="tx">کمک به پناهنده‌ها</div><small>Flüchtlingshilfe</small></div>
  <div id="r4" class="card rt" style="left:560px;top:250px"><div class="ico"><svg viewBox="0 0 24 24"><circle cx="12" cy="8" r="4"/><path d="M4 21c1-5 15-5 16 0"/></svg></div><div class="tx">عضو کمیسیون</div><small>Mitglied</small></div>
  <div id="v10k" class="seal" style="top:600px"><b>Härtefall-<br>kommission</b><span>✓</span></div>
  <div id="g1" class="ln2" style="left:305px;top:470px;width:330px;transform:rotate(52deg)"></div>
  <div id="g2" class="ln2" style="left:775px;top:470px;width:330px;transform:rotate(128deg)"></div>
</div>

<!-- v11 warning -->
<div id="v11" class="clip stage" data-start="57.6" data-duration="1.6" data-track-index="2" data-layout-allow-overlap data-layout-allow-overflow>
  <div id="v11w" style="position:absolute;left:340px;top:120px;width:400px;height:360px"><svg viewBox="0 0 100 90" style="width:100%;height:100%"><path d="M50 4 96 86H4Z" fill="#ffb020" stroke="#fff3c4" stroke-width="3" stroke-linejoin="round"/><path d="M50 30v28" stroke="#1a1405" stroke-width="9" stroke-linecap="round"/><circle cx="50" cy="72" r="5.5" fill="#1a1405"/></svg></div>
  <div id="v11t" class="big" style="top:560px;font-size:110px;color:var(--amber)" dir="rtl">حواست باشه!</div>
</div>

<!-- v12 no right -->
<div id="v12" class="clip stage" data-start="59.05" data-duration="3.65" data-track-index="1" data-layout-allow-overlap data-layout-allow-overflow>
  <div id="v12d" class="paper" style="left:260px;top:40px;height:640px">
    <div class="hd"><b>Härtefallkommission</b><span>Entscheidung</span></div>
    <h3 style="font-size:40px">Ermessen</h3>
    <div class="ln" style="width:90%"></div><div class="ln" style="width:76%"></div><div class="ln" style="width:84%"></div><div class="ln" style="width:58%"></div>
    <div class="wm">MUSTER</div>
  </div>
  <div id="v12s" class="stamp" style="left:190px;top:500px;font-size:58px;color:var(--amber);border-color:var(--amber)">KEIN RECHTSANSPRUCH</div>
  <div id="v12t" class="big" style="top:760px;font-size:66px" dir="rtl">تصمیم <span class="gold">فقط</span> با کمیسیونه</div>
</div>

<!-- v13 exclusions -->
<div id="v13" class="clip stage" data-start="62.6" data-duration="6.35" data-track-index="2" data-layout-allow-overlap data-layout-allow-overflow>
  <div id="e1" class="card redc" style="top:120px" dir="rtl"><div class="ico"><svg viewBox="0 0 24 24"><path d="M14 4l6 6M4 20l9-9M11 6l7 7M9 8l7 7"/></svg></div><div class="tx">جرم سنگین</div></div>
  <div id="e2" class="card redc" style="top:380px" dir="rtl"><div class="ico"><svg viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4M9 14l6 5M15 14l-6 5"/></svg></div><div class="tx">تاریخ دیپورت مشخص</div></div>
  <div id="e3" class="big" style="top:680px;font-size:64px;color:var(--muted)" dir="rtl">معمولاً <span style="color:var(--red)">قبول نمی‌کنن</span></div>
</div>

<!-- v14 time -->
<div id="v14" class="clip stage" data-start="68.8" data-duration="3.45" data-track-index="1" data-layout-allow-overlap data-layout-allow-overflow>
  <div id="ring"><svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="44" fill="none" stroke="rgba(255,255,255,.12)" stroke-width="7"/><circle id="rg" cx="50" cy="50" r="44" fill="none" stroke="#f5c451" stroke-width="7" stroke-linecap="round" stroke-dasharray="276.5" stroke-dashoffset="0"/></svg></div>
  <div id="v14h" style="position:absolute;left:0;right:0;top:330px;text-align:center;font:900 150px I;direction:ltr">⏳</div>
  <div id="v14t" class="big" style="top:740px;font-size:84px" dir="rtl">هر چی <span class="gold">زودتر</span></div>
</div>

<!-- v15 end -->
<div id="v15" class="clip stage" data-start="72.1" data-duration="4.24" data-track-index="2" data-layout-allow-overlap data-layout-allow-overflow>
  <div id="v15s" class="ico" style="position:absolute;left:440px;top:30px;width:200px;height:200px;border-radius:50%"><svg viewBox="0 0 24 24"><path d="M4 12l16-8-6 16-3-6z"/></svg></div>
  <div id="v15t" class="big" style="top:270px;font-size:70px" dir="rtl">برای کسی که لازمش داره <span class="gold">بفرست</span></div>
  <div id="v15a" class="card" style="position:absolute;left:140px;right:140px;top:520px;height:330px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px;border-color:rgba(245,196,81,.6)">
    <div style="font:700 40px V;color:var(--muted)" dir="rtl">جزئیات کامل توی وب‌اپ</div>
    <div style="font:900 84px I;color:var(--gold);direction:ltr">Wegweiser News</div>
    <div style="font:700 38px I;direction:ltr">wegweiser-news.de/fa</div>
  </div>
</div>

%%CAPS%%
<audio id="vo" class="clip" src="assets/vo.wav" data-start="0" data-track-index="10" data-volume="1"></audio>
%%SFX%%
</div>

<script>
const tl = gsap.timeline({ paused: true });
const E=(sel,t,from,d=0.6,ease="expo.out")=>tl.from(sel,Object.assign({duration:d,ease},from),t);
const inBlur=(sel,t,st=0)=>tl.from(sel,{opacity:0,filter:"blur(14px)",scale:0.92,y:40,duration:0.6,ease:"expo.out",stagger:st},t);
const outBlur=(sel,t)=>tl.to(sel,{opacity:0,filter:"blur(16px)",scale:1.06,duration:0.28,ease:"power3.in"},t);

// world
tl.fromTo("#compass",{rotation:0},{rotation:60,duration:%%END%%,ease:"none"},0);
tl.fromTo("#beam",{x:-120},{x:120,duration:%%END%%,ease:"sine.inOut"},0);
tl.fromTo("#grid",{backgroundPosition:"0px 0px"},{backgroundPosition:"0px 700px",duration:%%END%%,ease:"none"},0);
document.querySelectorAll(".bk").forEach((b,i)=>{tl.fromTo(b,{y:0},{y:-260-(i%5)*60,duration:%%END%%,ease:"none"},0)});
tl.from(["#hdr","#src"],{opacity:0,y:-30,duration:0.6,ease:"expo.out",stagger:0.1},0.1);

// captions karaoke
document.querySelectorAll(".cap").forEach(c=>{
  const p0=+c.dataset.start;
  tl.from(c,{opacity:0,y:24,filter:"blur(8px)",duration:0.22,ease:"power3.out"},p0);
  c.querySelectorAll(".cw").forEach(w=>{
    const a=+w.dataset.a,b=+w.dataset.b, key=w.classList.contains("key");
    tl.to(w,{opacity:1,color:key?"#f5c451":"#ffffff",scale:key?1.08:1.03,duration:0.12,ease:"power2.out"},a);
    tl.to(w,{scale:1,duration:0.2,ease:"power2.out"},Math.max(a+0.12,b-0.05));
  });
});

// v0
tl.from("#v0doc",{rotationX:55,rotationZ:-8,y:380,opacity:0,duration:0.9,ease:"expo.out"},0.05);
tl.to("#v0doc",{rotationZ:-4,rotationY:-10,duration:3.4,ease:"sine.inOut"},0.4);
tl.from("#v0st",{scale:3,opacity:0,rotation:-24,duration:0.28,ease:"power4.in"},0.9);
tl.to("#v0st",{rotation:-12,duration:0.01},1.18);
tl.fromTo("#v0",{x:0},{x:14,duration:0.05,yoyo:true,repeat:3,ease:"none"},1.18);
tl.from("#v0dul",{x:-520,rotation:-18,opacity:0,duration:0.7,ease:"expo.out"},1.75);
outBlur("#v0 > *",3.45);

// v1
tl.from("#v1",{opacity:0,scale:1.15,filter:"blur(20px)",duration:0.5,ease:"expo.out"},3.6);
tl.from("#v1glow",{opacity:0,scale:0.4,duration:1.4,ease:"power2.out"},4.4);
tl.to("#v1l",{rotationY:-78,duration:1.3,ease:"power3.inOut"},4.3);
tl.to("#v1r",{rotationY:78,duration:1.3,ease:"power3.inOut"},4.3);
tl.from("#v1floor",{opacity:0,duration:1},4.8);
tl.to("#v1",{scale:1.5,duration:1.4,ease:"power2.in"},5.9);
tl.to("#v1",{opacity:0,filter:"blur(20px)",duration:0.3,ease:"power2.in"},7.05);

// v2
tl.from("#v2logo",{scale:0,rotation:-180,duration:0.9,ease:"back.out(1.4)"},7.35);
tl.fromTo("#v2ring",{scale:0.6,opacity:0.8},{scale:1.5,opacity:0,duration:1.2,ease:"power2.out"},7.7);
inBlur("#v2t",8.0);
tl.from(["#v2a","#v2b","#v2c"],{x:-160,opacity:0,duration:0.6,ease:"expo.out",stagger:0.18},8.6);
outBlur("#v2 > *",12.85);

// v3
tl.from("#v3k .lt",{opacity:0,y:60,filter:"blur(10px)",duration:0.5,ease:"expo.out",stagger:0.035},13.3);
tl.from("#v3bar",{scaleX:0,duration:0.8,ease:"expo.out"},13.9);
tl.from("#v3p",{scale:0.3,opacity:0,rotationX:70,duration:0.8,ease:"back.out(1.5)"},15.1);
tl.fromTo("#v3sh",{x:0},{x:900,duration:0.9,ease:"power2.inOut"},15.8);
tl.from("#v3s",{opacity:0,duration:0.4},15.7);
outBlur("#v3 > *",16.95);

// v4
tl.from("#map",{opacity:0,scale:0.8,rotationX:40,duration:0.9,ease:"expo.out"},17.1);
tl.to(".st",{fill:"#f5c451",stroke:"#fff3c4",duration:0.25,ease:"power2.out",stagger:0.17},17.6);
tl.from("#v4n",{x:200,opacity:0,duration:0.6,ease:"expo.out"},17.5);
const cc={v:0};tl.to(cc,{v:16,duration:2.7,ease:"none",onUpdate:()=>{document.getElementById("v4c").textContent=Math.round(cc.v)}},17.6);
tl.from("#v4f",{y:120,opacity:0,filter:"blur(10px)",duration:0.6,ease:"expo.out"},%%T:پرونده‌ی%%);
outBlur("#v4 > *",22.25);

// v5
tl.from("#n1",{x:300,opacity:0,filter:"blur(10px)",duration:0.6,ease:"expo.out"},22.5);
tl.from("#a1",{scaleY:0,duration:0.5,ease:"power2.out"},%%T:اداره‌ی%%-0.3);
tl.from("#n2",{x:-300,opacity:0,filter:"blur(10px)",duration:0.6,ease:"expo.out"},%%T:اداره‌ی%%);
tl.from("#a2",{scaleY:0,duration:0.5,ease:"power2.out"},%%T:اقامت%%-0.3);
tl.from("#n3",{scale:0.7,opacity:0,filter:"blur(10px)",duration:0.7,ease:"back.out(1.6)"},%%T:اقامت%%);
tl.from("#n4i",{y:60,opacity:0,duration:0.5,ease:"expo.out"},%%T:حتی%%);
outBlur("#v5 > *",29.9);

// v6
tl.from("#v6q",{scale:0.2,rotation:-90,opacity:0,duration:0.5,ease:"back.out(2)"},30.15);
inBlur("#v6t",30.3);
outBlur("#v6 > *",31.3);

// v7 tiles on cue
[["#t1","%%T:سال‌ها%%"],["#t2","%%T:کار%%"],["#t3","%%T:بچه‌هاش%%"],["#t4","%%T:زبان%%"],["#t5","%%T:بیماری%%"],["#t6","%%T:ارتباطی%%"]].forEach(([s,t])=>{
  tl.from(s,{y:80,scale:0.85,opacity:0,filter:"blur(12px)",duration:0.6,ease:"expo.out"},+t);
  tl.fromTo(s+" .ico",{scale:1},{scale:1.15,duration:0.18,yoyo:true,repeat:1,ease:"power2.out"},+t+0.35);
});
outBlur("#v7 > *",44.4);

// v8
tl.from("#v8i",{y:-200,rotation:-25,opacity:0,duration:0.6,ease:"back.out(1.6)"},44.7);
inBlur("#v8t",44.85);
outBlur("#v8 > *",46.2);

// v9
tl.from("#v9p",{x:-200,opacity:0,duration:0.5,ease:"expo.out"},46.5);
tl.from("#v9k",{x:200,opacity:0,duration:0.5,ease:"expo.out"},46.6);
tl.from("#v9l",{scaleX:0,duration:0.6,ease:"power2.out"},47.0);
tl.from("#v9x",{scale:3,opacity:0,duration:0.25,ease:"power4.in"},%%T:مستقیم%%);
inBlur("#v9t",%%T:مستقیم%%+0.2);
outBlur("#v9 > *",49.15);

// v10
[["#r1","%%T:مشاوره،%%"],["#r2","%%T:کلیسا%%"],["#r3","%%T:پناهنده‌ها%%"],["#r4","%%T:اعضای%%"]].forEach(([s,t],i)=>{
  tl.from(s,{y:-60,opacity:0,filter:"blur(10px)",scale:0.9,duration:0.55,ease:"expo.out"},+t-0.15);
});
tl.from("#v10k",{scale:0.4,opacity:0,duration:0.7,ease:"back.out(1.5)"},49.6);
tl.from(["#g1","#g2"],{scaleX:0,duration:0.6,ease:"power2.out",stagger:0.15},%%T:پرونده‌ت%%);
tl.fromTo("#v10k",{boxShadow:"0 0 60px rgba(245,196,81,.35)"},{boxShadow:"0 0 140px rgba(245,196,81,.9)",duration:0.5,yoyo:true,repeat:1},%%T:ببری.%%);
outBlur("#v10 > *",57.4);

// v11
tl.from("#v11w",{scale:0.2,opacity:0,duration:0.4,ease:"back.out(2.2)"},57.7);
tl.fromTo("#v11w",{rotation:0},{rotation:6,duration:0.08,yoyo:true,repeat:5,ease:"none"},58.1);
inBlur("#v11t",57.85);
outBlur("#v11 > *",58.95);

// v12
tl.from("#v12d",{rotationX:50,y:300,opacity:0,duration:0.8,ease:"expo.out"},59.1);
tl.from("#v12s",{scale:3,opacity:0,rotation:-20,duration:0.28,ease:"power4.in"},%%T:قانونی%%);
tl.to("#v12s",{rotation:-8,duration:0.01},%%T:قانونی%%+0.28);
inBlur("#v12t",%%T:کمیسیون%%);
outBlur("#v12 > *",62.45);

// v13
tl.from("#e1",{x:400,opacity:0,filter:"blur(10px)",duration:0.6,ease:"expo.out"},%%T:جرم%%);
tl.from("#e2",{x:-400,opacity:0,filter:"blur(10px)",duration:0.6,ease:"expo.out"},%%T:دیپورتت%%);
inBlur("#e3",%%T:معمولاً%%);
outBlur("#v13 > *",68.7);

// v14
tl.from("#ring",{scale:0.5,opacity:0,duration:0.6,ease:"expo.out"},68.85);
tl.to("#rg",{strokeDashoffset:276.5,duration:2.8,ease:"none"},69.0);
tl.to("#rg",{stroke:"#ff4757",duration:0.6},70.8);
tl.from("#v14h",{scale:0,duration:0.5,ease:"back.out(2)"},69.0);
tl.fromTo("#v14h",{rotation:0},{rotation:180,duration:0.6,ease:"power2.inOut"},70.4);
inBlur("#v14t",69.3);
outBlur("#v14 > *",71.95);

// v15
tl.from("#v15s",{scale:0,rotation:-60,duration:0.6,ease:"back.out(1.8)"},72.2);
tl.to("#v15s",{x:30,y:-30,duration:0.4,ease:"power2.out",yoyo:true,repeat:1},73.0);
inBlur("#v15t",72.45);
tl.from("#v15a",{y:120,opacity:0,scale:0.9,filter:"blur(12px)",duration:0.8,ease:"expo.out"},73.4);

window.__timelines["main"] = tl;
tl.seek(0);
</script>
</body>
</html>
