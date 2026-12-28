# Builds designed covers for the 7 latest Kurdish reels (Pass-Abgelehnt ... 25-5-Serie).
# Usage: python3 covers7_ku.py <head.part> <outdir>   -> writes cv7-<name>-ku.html into this folder
import sys, os
head = open(sys.argv[1], encoding='utf-8').read()

EXTRA = r"""
.chip2{display:inline-block;padding:14px 30px;border-radius:60px;background:rgba(255,255,255,.13);border:2px solid rgba(255,255,255,.32);font:900 44px V;box-shadow:0 14px 34px rgba(0,0,0,.35);white-space:nowrap}
.chip2.lt{font:900 44px I}
.chips{position:absolute;left:40px;right:40px;display:flex;justify-content:center;gap:22px;flex-wrap:wrap;direction:rtl}
.tag{position:absolute;left:50%;transform:translateX(-50%);top:345px;white-space:nowrap;padding:12px 30px;border-radius:40px;background:linear-gradient(180deg,var(--gold2),var(--gold));color:#1a1405;font:900 40px V;box-shadow:0 0 30px rgba(255,190,60,.5);z-index:12}
.pass{position:absolute;left:50%;width:460px;height:640px;margin-left:-230px;border-radius:26px 40px 40px 26px;background:linear-gradient(150deg,#8f2632,#6a1620 55%,#4e0f17);box-shadow:0 60px 110px rgba(0,0,0,.6),inset 16px 0 20px rgba(0,0,0,.3),inset 0 0 0 3px rgba(255,255,255,.08);overflow:hidden;direction:ltr;transform:rotate(-7deg)}
.pass:after{content:"";position:absolute;inset:0;background:linear-gradient(115deg,rgba(255,255,255,.22),transparent 35%,transparent 70%,rgba(255,255,255,.08))}
.pass .t{position:absolute;top:66px;left:0;right:0;text-align:center;font:900 46px I;letter-spacing:6px;color:#f3cf7a}
.pass .e{position:absolute;top:190px;left:50%;width:190px;height:190px;margin-left:-95px;border-radius:50%;border:6px solid #f3cf7a;display:grid;place-items:center}
.pass .e svg{width:120px;height:120px;fill:#f3cf7a}
.pass .b{position:absolute;bottom:70px;left:10px;right:10px;text-align:center;font:900 32px/1.4 I;letter-spacing:3px;color:#f3cf7a}
.letter{position:absolute;left:170px;width:740px;padding:50px 54px;border-radius:26px;background:#fbfbf7;color:#222;direction:ltr;font-family:I;box-shadow:0 60px 120px rgba(0,0,0,.6);transform:rotate(-5deg)}
.letter .hd{font:900 54px I;color:#8c1a22;border-bottom:4px solid #8c1a22;padding-bottom:14px}
.letter .sb{font:700 34px I;color:#444;margin:20px 0 10px}
.letter .ln{height:16px;background:#e1e1dc;border-radius:8px;margin:18px 0}
.letter .tot{display:flex;justify-content:space-between;align-items:baseline;margin-top:30px;font:700 36px I;color:#444}
.letter .tot b{font:900 92px I;color:#e3262f}
.lens{position:absolute;width:300px;height:300px;border-radius:50%;border:22px solid var(--gold);background:radial-gradient(circle at 40% 35%,rgba(255,255,255,.55),rgba(255,255,255,.12) 60%);box-shadow:0 0 50px rgba(255,190,60,.6),0 30px 60px rgba(0,0,0,.45);z-index:11;display:grid;place-items:center;font:900 190px I;color:#e3262f}
.lens:after{content:"";position:absolute;left:250px;top:250px;width:44px;height:190px;border-radius:22px;background:linear-gradient(90deg,#5a3a12,#2e1d08);transform:rotate(-45deg);transform-origin:50% 0}
.scale{position:absolute;left:0;right:0;height:600px}
.plane{position:absolute;left:50%;width:560px;margin-left:-280px}
.plane svg{width:100%;filter:drop-shadow(0 30px 40px rgba(0,0,0,.5)) drop-shadow(0 0 30px rgba(255,200,80,.35))}
.route{position:absolute;left:90px;right:90px;height:200px;border-top:8px dashed rgba(255,223,126,.7);border-radius:50% 50% 0 0}
.kcard{position:absolute;left:50%;width:780px;height:470px;margin-left:-390px;border-radius:34px;background:linear-gradient(135deg,#eef2f7,#cfd9e6 45%,#e3eaf2);box-shadow:0 60px 120px rgba(0,0,0,.6),inset 0 0 0 3px rgba(255,255,255,.6);overflow:hidden;direction:ltr;color:#1b2a44;font-family:I}
.kcard:before{content:"";position:absolute;left:0;right:0;top:0;height:16px;background:linear-gradient(180deg,#111 0 33%,#d4202b 33% 66%,#f2c230 66%)}
.kcard .h1{position:absolute;left:40px;top:44px;font:900 36px I;letter-spacing:3px}
.kcard .d{position:absolute;right:40px;top:40px;font:900 44px I}
.kcard .ph{position:absolute;left:40px;top:120px;width:200px;height:250px;border-radius:16px;background:#b7c3d4;overflow:hidden}
.kcard .ph svg{width:100%;height:100%;fill:#8d9bb1}
.kcard .chp{position:absolute;left:280px;top:130px;width:96px;height:72px;border-radius:12px;background:linear-gradient(135deg,#f3d27a,#c9972f)}
.kcard .l{position:absolute;left:280px;height:18px;border-radius:9px;background:rgba(27,42,68,.18)}
.kcard .big{position:absolute;left:280px;right:30px;top:300px;padding:10px 22px;border-radius:16px;background:#e3262f;color:#fff;font:900 70px I;text-align:center;box-shadow:0 10px 30px rgba(227,38,47,.4)}
.rem{position:absolute;left:110px;right:110px;padding:30px 40px;border-radius:26px;background:#e8edf3;color:#1b2a44;direction:ltr;box-shadow:0 40px 90px rgba(0,0,0,.5);transform:rotate(-3deg)}
.rem small{display:block;font:700 28px I;letter-spacing:3px;opacity:.6;margin-bottom:8px}
.rem b{white-space:nowrap;font:900 60px 'Courier New',monospace;letter-spacing:2px;color:#1d3f93}
.cal{position:absolute;width:300px;border-radius:30px;overflow:hidden;background:#fff;color:#1b2a44;text-align:center;box-shadow:0 40px 80px rgba(0,0,0,.5);z-index:10;transform:rotate(8deg)}
.cal .top{background:#e3262f;color:#fff;font:900 40px I;padding:14px 0;direction:ltr}
.cal b{display:block;font:900 150px/1.1 I;direction:ltr}
.cal small{display:block;font:900 40px V;padding-bottom:20px}
"""

def page(name, body):
    return (head + EXTRA + '</style></head><body class="ku"><div id="st"><div id="bg"></div><div id="rays"></div><div id="glow"></div><div id="floor"></div><div id="stars"></div>'
        '<img src="logo-ku.png" style="position:absolute;left:50%;top:1050px;width:900px;height:900px;margin:-450px 0 0 -450px;opacity:.07;border-radius:50%">'
        '<div id="nb"><img src="logo-ku.png"><div class="t">WEGWEISER<span>KURDI</span></div><div class="h">@wegweiser_kurdi</div></div>'
        + body +
        '<div id="vig"></div></div><script>let seed=11;const rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647};for(let i=0;i<70;i++){const e=document.createElement("i");e.style.left=rnd()*1080+"px";e.style.top=rnd()*1500+"px";e.style.opacity=.4+rnd()*.6;document.getElementById("stars").appendChild(e)}document.getElementById("rays").style.transform="rotate(8deg)"</script></body></html>')

EAGLE = '<svg viewBox="0 0 24 24"><path d="M12 3l2 3 3-1-1 3 3 2-3 1 1 3-3-1-2 4-2-4-3 1 1-3-3-1 3-2-1-3 3 1z"/></svg>'
PERSON = '<svg viewBox="0 0 100 125"><circle cx="50" cy="45" r="22"/><path d="M10 125c0-28 18-44 40-44s40 16 40 44z"/></svg>'
PLANE = ('<svg viewBox="0 0 24 24"><defs><linearGradient id="pg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#ffd36b"/></linearGradient></defs>'
         '<path fill="url(#pg)" transform="rotate(45 12 12)" d="M21 16v-2l-8-5V3.5c0-.83-.67-1.5-1.5-1.5S10 2.67 10 3.5V9l-8 5v2l8-2.5V19l-2 1.5V22l3.5-1 3.5 1v-1.5L13 19v-5.5l8 2.5z"/></svg>')

def kcard(label, big):
    return (f'<div class="kcard" style="top:{{t}}px;transform:rotate(-4deg)"><div class="h1">{label}</div><div class="d">D</div>'
            f'<div class="ph">{PERSON}</div><div class="chp"></div><div class="l" style="top:230px;width:360px"></div><div class="l" style="top:266px;width:260px"></div>'
            f'<div class="big">{big}</div></div>')

C = {}
C['Pass-Abgelehnt'] = page('Pass-Abgelehnt',
  '<div class="ttl" style="top:360px;font-size:100px">داوای پاسپۆرتت<br>ڕەتکرایەوە؟</div>'
  '<div class="pass" style="top:690px"><div class="t">REISEPASS</div><div class="e">' + EAGLE + '</div><div class="b">BUNDESREPUBLIK<br>DEUTSCHLAND</div></div>'
  '<div class="stamp" style="top:940px;font-size:110px">ABGELEHNT</div>'
  '<div class="ttl" style="top:1350px;font-size:96px"><span class="g">٥ هۆکاری سەرەکی</span></div>'
  '<div class="warn" style="top:1510px;font-size:58px">ژمارە ٤ زۆر کەس نایزانن!</div>')

C['Inkasso'] = page('Inkasso',
  '<div class="ttl" style="top:360px;font-size:104px">نامەی <span class="lt">Inkasso</span> هات؟</div>'
  '<div class="ttl" style="top:510px;font-size:110px"><span class="g">یەک یۆرۆ مەدە!</span></div>'
  '<div class="letter" style="top:760px"><div class="hd">INKASSO GmbH</div><div class="sb">Zahlungsaufforderung</div><div class="ln" style="width:92%"></div><div class="ln" style="width:78%"></div><div class="ln" style="width:85%"></div><div class="tot">Gesamt: <b>389,50 €</b></div></div>'
  '<div class="lens" style="left:640px;top:950px">?</div>'
  '<div class="warn" style="top:1400px;font-size:60px">پێشتر ئەم ٥ خاڵە بپشکنە!</div>'
  '<div class="pill" style="top:1590px;transform:translateX(-50%)">مافی خۆت بزانە</div>')

SCALE = ('<svg viewBox="0 0 1080 600" style="position:absolute;left:0;top:0;width:1080px;height:600px">'
  '<defs><linearGradient id="gd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe9a8"/><stop offset="1" stop-color="#e39a12"/></linearGradient></defs>'
  '<g transform="rotate(-10 540 140)"><rect x="170" y="128" width="740" height="22" rx="11" fill="#fff"/>'
  '<line x1="230" y1="150" x2="170" y2="330" stroke="#fff" stroke-width="5"/><line x1="230" y1="150" x2="320" y2="330" stroke="#fff" stroke-width="5"/>'
  '<line x1="850" y1="150" x2="760" y2="330" stroke="#fff" stroke-width="5"/><line x1="850" y1="150" x2="940" y2="330" stroke="#fff" stroke-width="5"/></g>'
  '<circle cx="540" cy="140" r="30" fill="url(#gd)"/><path d="M500 160h80l60 380H440z" fill="#fff"/><rect x="380" y="530" width="320" height="40" rx="20" fill="#fff"/>'
  '</svg>')
def coins(x, y):
    s = ''
    for row, n in enumerate([4, 3, 2, 1]):
        for k in range(n):
            cx = x + k * 74 + row * 37; cy = y - row * 58
            s += f'<div style="position:absolute;left:{cx}px;top:{cy}px;width:70px;height:70px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff2b8,#ffc23a 50%,#c47f0a);border:4px solid #a86a06;display:grid;place-items:center;font:900 36px I;color:#7a4a00;box-shadow:0 8px 16px rgba(0,0,0,.35)">€</div>'
    return s
C['Schwarzarbeit'] = page('Schwarzarbeit',
  '<div class="ttl" style="top:360px;font-size:130px">کاری ڕەش؟</div>'
  '<div class="sub2" style="top:540px;font-size:70px"><span class="g">تەنها خاوەنکار قازانج دەکات!</span></div>'
  '<div class="scale" style="top:720px">' + SCALE +
  '<div style="position:absolute;left:150px;top:300px;width:200px;height:60px;border-radius:0 0 100px 100px;background:#fff"></div>'
  '<div style="position:absolute;left:740px;top:195px;width:220px;height:60px;border-radius:0 0 110px 110px;background:#fff"></div>'
  + coins(110, 240) +
  '<div style="position:absolute;left:790px;top:30px;font:900 56px I;color:#ff6b74;direction:ltr">0,00 €</div>'
  '<div class="chip2" style="position:absolute;left:140px;top:390px">خاوەنکار</div>'
  '<div class="chip2" style="position:absolute;left:800px;top:280px">تۆ</div></div>'
  '<div class="warn" style="top:1400px;font-size:56px">٥ هۆکار، دوو کۆتایی زۆر مەترسیدارن!</div>'
  '<div class="pill" style="top:1590px;transform:translateX(-50%)">ڕێگای باشتر هەیە</div>')

C['Safar-1'] = page('Safar-1',
  '<div class="tag">سەفەر · بەشی ١</div>'
  '<div class="ttl" style="top:440px;font-size:104px">سەفەر بۆ وڵاتی خۆت؟</div>'
  '<div class="plane" style="top:610px;width:360px;margin-left:-180px">' + PLANE + '</div>'
  '<div class="chips" style="top:960px"><span class="chip2">پەنابەر</span><span class="chip2 lt">subsidiär</span><span class="chip2 lt">§ 25.3</span></div>'
  '<div class="ttl" style="top:1110px;font-size:120px;direction:ltr"><span class="g">§ 25 Abs. 1 · 2 · 3</span></div>'
  '<div class="warn" style="top:1350px;font-size:62px">ئیقامەکەت لە مەترسیدایە!</div>'
  '<div class="pill" style="top:1560px;transform:translateX(-50%)">پێش سەفەر ئەمە بزانە</div>')

C['Safar-2'] = page('Safar-2',
  '<div class="tag">سەفەر · بەشی ٢</div>'
  '<div class="chips" style="top:450px"><span class="chip2 lt">Duldung</span><span class="chip2 lt">Gestattung</span><span class="chip2 lt">25.5</span><span class="chip2 lt">25b</span></div>'
  '<div class="ttl" style="top:580px;font-size:96px">دەتوانیت <span class="g">سەفەر</span> بکەیت؟</div>'
  '<div class="plane" style="top:760px;width:340px;margin-left:-170px">' + PLANE + '</div>'
  '<div class="cal" style="left:110px;top:1060px"><div class="top">6 Monate</div><b>6</b><small>مانگ لە دەرەوە</small></div>'
  '<div class="x" style="left:660px;top:1060px;transform:scale(.7)"></div>'
  '<div class="warn" style="top:1400px;font-size:60px">ئاگادار بە! ئیقامەکەت دەسووتێت</div>'
  '<div class="pill" style="top:1590px;transform:translateX(-50%)">بەڵێ یان نا؟</div>')

C['Safar-3'] = page('Safar-3',
  '<div class="tag">سەفەر · بەشی ٣</div>'
  '<div class="ttl" style="top:440px;font-size:96px">ئیقامەی دائیمیت هەیە؟</div>'
  + kcard('NIEDERLASSUNGSERLAUBNIS', '§ 26 Abs. 3').replace('{t}', '660') +
  '<div class="plane" style="top:1160px;width:170px;margin-left:300px">' + PLANE + '</div>'
  '<div class="ttl" style="top:1200px;font-size:84px;right:200px"><span class="g">سەفەر بۆ وڵاتی خۆت؟</span></div>'
  '<div class="warn" style="top:1410px;font-size:60px">هێشتا مەترسیدارە! ⚠️</div>')

C['25-5-Serie'] = page('25-5-Serie',
  '<div class="ttl" style="top:380px;font-size:170px;white-space:nowrap;direction:ltr"><span class="g">§ 25 Abs. 5</span></div>'
  '<div class="sub2" style="top:640px;font-size:70px">١٨ مانگە <span class="lt">Duldung</span>ت هەیە؟</div>'
  '<div class="rem" style="top:820px"><small>ANMERKUNGEN / REMARKS</small><b>§ 25 ABS. 5 AUFENTHG</b></div>'
  '<div class="cal" style="left:700px;top:1010px"><div class="top">Duldung</div><b>18</b><small>مانگ</small></div>'
  '<div class="sub2" style="top:1090px;left:60px;right:430px;font-size:64px;text-align:right">یاسا دەڵێت:<br><span class="g">دەبێت بیدەن!</span></div>'
  '<div class="warn" style="top:1410px;font-size:58px">بە پێی یاسا دەبێت ئیقامەت بدەنێ!</div>'
  '<div class="pill" style="top:1600px;transform:translateX(-50%)">دەتوانیت کاریش بکەیت!</div>')

for k, v in C.items():
    open(f'cv7-{k}-ku.html', 'w', encoding='utf-8').write(v)
print(list(C))
