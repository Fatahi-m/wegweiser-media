import sys
L=sys.argv[1]; T=sys.argv[2] if len(sys.argv)>2 else 'visa'
fa=L=='fa'
bg = "radial-gradient(900px 1100px at 50% 40%,#17357d 0%,#0b1f52 42%,#050d26 78%,#030817 100%)" if fa else "radial-gradient(900px 1100px at 50% 40%,#167a50 0%,#0a4430 42%,#052a1c 78%,#03170f 100%)"
logo='logo-fa.png' if fa else 'logo-ku.png'
name='FARSI' if fa else 'KURDI'
t1='ویزای <span class="g">Ausbildung</span>' if fa else 'ڤیزای <span class="g">Ausbildung</span>'
t2='بیا آلمان، حرفه یاد بگیر و حقوق بگیر' if fa else 'وەرە ئەڵمانیا، پیشە فێر بە و مووچە وەربگرە'
chips=[('زیر ۳۵ سال','🗣️ B1','💶 حقوق از ماه اول')] if fa else [('خوار ٣٥ ساڵ','🗣️ B1','💶 مووچە لە مانگی یەکەم')]
c=chips[0]
web='wegweiser-news.de/'+L; ig='@wegweiser_farsi' if fa else '@wegweiser_kurdi'
w1,w2,w3,yrs=(('کار','مدرسه','حقوق','۲ تا ۳٫۵ سال') if fa else ('کار','قوتابخانە','مووچە','٢ تا ٣٫٥ ساڵ'))
html=f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:V;src:url(fonts/Vazirmatn-Black.ttf);font-weight:900}}
@font-face{{font-family:I;src:url(fonts/Inter-Black.otf);font-weight:900}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1920px;overflow:hidden;background:{bg};font-family:V,I;color:#fff;position:relative}}
.g{{color:#f5c451}}
#wm{{position:absolute;left:50%;top:46%;width:1500px;height:1500px;margin:-750px 0 0 -750px;opacity:.07}}
#rays{{position:absolute;left:50%;top:40%;width:3000px;height:3000px;margin:-1500px 0 0 -1500px;background:repeating-conic-gradient(rgba(255,255,255,.05) 0 5deg,transparent 5deg 14deg);border-radius:50%}}
#vig{{position:absolute;inset:0;background:radial-gradient(1300px 1700px at 50% 45%,transparent 50%,rgba(0,0,0,.6) 100%)}}
#hdr{{position:absolute;top:80px;left:0;right:0;display:flex;justify-content:center;align-items:center;gap:20px;direction:ltr}}
#hdr img{{width:120px;height:120px}}#hdr b{{display:block;font:900 46px I;letter-spacing:3px}}#hdr i{{font:900 26px I;letter-spacing:9px;color:#f5c451;font-style:normal}}
#glow{{position:absolute;left:330px;top:250px;width:700px;height:700px;background:radial-gradient(closest-side,rgba(245,196,81,.35),transparent 70%)}}#map{{position:absolute;left:470px;top:270px;width:440px;height:596px;filter:drop-shadow(0 30px 60px rgba(0,0,0,.55))}}#map path{{fill:#f5c451;stroke:#fff3c4;stroke-width:1.6}}#bk{{position:absolute;left:600px;top:470px;font-size:150px;filter:drop-shadow(0 20px 30px rgba(0,0,0,.5))}}
svg.arc{{position:absolute;left:0;top:250px;width:1080px;height:900px}}
#pl{{position:absolute;left:440px;top:330px;font-size:120px;transform:scaleX(-1) rotate(-10deg);filter:drop-shadow(0 20px 30px rgba(0,0,0,.5))}}
#de{{position:absolute;left:880px;top:350px;padding:10px 22px;border-radius:16px;background:#fff;color:#111;font:900 40px I}}
#para{{position:absolute;left:50%;top:860px;width:720px;margin-left:-360px;height:250px;border-radius:50px;background:linear-gradient(160deg,#ffdf8a,#e3a024);color:#1a1405;display:grid;place-items:center;font:900 150px I;direction:ltr;box-shadow:0 40px 100px rgba(245,196,81,.45)}}
#law{{position:absolute;left:0;right:0;top:1125px;text-align:center;font:900 46px I;color:rgba(255,255,255,.75);direction:ltr}}
#t1{{position:absolute;left:30px;right:30px;top:1215px;text-align:center;font:900 112px/1.25 V;text-shadow:0 8px 30px rgba(0,0,0,.6)}}
#t2{{position:absolute;left:0;right:0;top:1380px;text-align:center;font:900 52px V;color:rgba(255,255,255,.85)}}
#chips{{position:absolute;left:0;right:0;top:1490px;display:flex;justify-content:center;gap:18px}}
.ch{{padding:16px 26px;border-radius:40px;background:rgba(255,255,255,.12);border:2px solid rgba(245,196,81,.55);font:900 36px V}}
#ftr{{position:absolute;bottom:110px;left:0;right:0;text-align:center;font:900 32px I;direction:ltr;color:rgba(255,255,255,.75)}}#ftr b{{color:#f5c451}}
#glow{{left:190px;top:200px}}.tl{{width:240px;height:300px;border-radius:40px;background:linear-gradient(160deg,rgba(255,255,255,.2),rgba(255,255,255,.06));border:2px solid rgba(245,196,81,.55);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:20px;box-shadow:0 30px 70px rgba(0,0,0,.45)}}.tl.gd{{background:linear-gradient(160deg,#ffdf8a,#e3a024);color:#1a1405}}.em{{font-size:120px;line-height:1}}.lb{{font:900 44px V}}.pl{{font:900 90px I;color:#f5c451}}html{{overflow:hidden;width:1080px;height:1920px}}</style></head><body>
<div id="rays"></div><img id="wm" src="{logo}"><div id="vig"></div>
<div id="hdr"><img src="{logo}"><div><b>WEGWEISER</b><i>{name}</i></div></div>
<div id="glow"></div>
<div id="trio" style="position:absolute;left:0;right:0;top:300px;display:flex;justify-content:center;align-items:center;gap:14px;direction:ltr">
 <div class="tl"><div class="em">🛠️</div><div class="lb">{w1}</div></div><div class="pl">+</div>
 <div class="tl"><div class="em">🏫</div><div class="lb">{w2}</div></div><div class="pl">=</div>
 <div class="tl gd"><div class="em">💶</div><div class="lb">{w3}</div></div>
</div>
<div id="bar" style="position:absolute;left:140px;right:140px;top:670px;height:22px;border-radius:11px;background:rgba(255,255,255,.12);overflow:hidden"><i style="display:block;height:100%;width:100%;background:linear-gradient(90deg,#f5c451,#2ed47a)"></i></div>
<div style="position:absolute;left:0;right:0;top:705px;text-align:center;font:900 54px V" dir="rtl">{yrs}</div>
<div id="para">§ 16a</div>
<div id="law">AufenthG · Berufsausbildung</div>
<div id="t1" dir="rtl">{t1}</div>
<div id="t2" dir="rtl">{t2}</div>
<div id="chips" dir="rtl"><div class="ch">{c[0]}</div><div class="ch">{c[1]}</div><div class="ch">{c[2]}</div></div>
<div id="ftr"><b>{web}</b> · {ig}</div>
</body></html>'''
open(f'cov-ausb-{L}.html','w').write(html)
