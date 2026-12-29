import sys
L=sys.argv[1]
fa=L=='fa'
bg = "radial-gradient(900px 1100px at 50% 40%,#17357d 0%,#0b1f52 42%,#050d26 78%,#030817 100%)" if fa else "radial-gradient(900px 1100px at 50% 40%,#167a50 0%,#0a4430 42%,#052a1c 78%,#03170f 100%)"
logo='logo-fa.png' if fa else 'logo-ku.png'
name='FARSI' if fa else 'KURDI'
t1='ویزای <span class="g">زبان</span> آلمان' if fa else 'ڤیزای <span class="g">زمان</span>ی ئەڵمانیا'
t2='شرایط · هزینه · شانس‌های بعدش' if fa else 'مەرج · تێچوو · دەرفەتەکانی دواتر'
chips=[('کی می‌تونه؟','💶 ۱۷–۲۷ هزار €','🕒 ۱۸ ساعت/هفته')] if fa else [('کێ دەتوانێت؟','💶 ١٧–٢٧ هەزار €','🕒 ١٨ سەعات/هەفتە')]
c=chips[0]
web='wegweiser-news.de/'+L; ig='@wegweiser_farsi' if fa else '@wegweiser_kurdi'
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
#glb{{position:absolute;left:190px;top:330px;width:700px;height:700px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#2c5bc0,#0d2563 60%,#071640);box-shadow:0 0 140px rgba(80,140,255,.35),inset -40px -40px 120px rgba(0,0,0,.5)}}
svg.arc{{position:absolute;left:0;top:250px;width:1080px;height:900px}}
#pl{{position:absolute;left:800px;top:400px;font-size:130px;transform:rotate(12deg);filter:drop-shadow(0 20px 30px rgba(0,0,0,.5))}}
#de{{position:absolute;left:880px;top:350px;padding:10px 22px;border-radius:16px;background:#fff;color:#111;font:900 40px I}}
#para{{position:absolute;left:50%;top:860px;width:720px;margin-left:-360px;height:250px;border-radius:50px;background:linear-gradient(160deg,#ffdf8a,#e3a024);color:#1a1405;display:grid;place-items:center;font:900 150px I;direction:ltr;box-shadow:0 40px 100px rgba(245,196,81,.45)}}
#law{{position:absolute;left:0;right:0;top:1125px;text-align:center;font:900 46px I;color:rgba(255,255,255,.75);direction:ltr}}
#t1{{position:absolute;left:30px;right:30px;top:1215px;text-align:center;font:900 112px/1.25 V;text-shadow:0 8px 30px rgba(0,0,0,.6)}}
#t2{{position:absolute;left:0;right:0;top:1380px;text-align:center;font:900 52px V;color:rgba(255,255,255,.85)}}
#chips{{position:absolute;left:0;right:0;top:1490px;display:flex;justify-content:center;gap:18px}}
.ch{{padding:16px 26px;border-radius:40px;background:rgba(255,255,255,.12);border:2px solid rgba(245,196,81,.55);font:900 36px V}}
#ftr{{position:absolute;bottom:110px;left:0;right:0;text-align:center;font:900 32px I;direction:ltr;color:rgba(255,255,255,.75)}}#ftr b{{color:#f5c451}}
html{{overflow:hidden;width:1080px;height:1920px}}</style></head><body>
<div id="rays"></div><img id="wm" src="{logo}"><div id="vig"></div>
<div id="hdr"><img src="{logo}"><div><b>WEGWEISER</b><i>{name}</i></div></div>
<div id="glb"></div>
<svg class="arc" viewBox="0 0 1080 900"><path d="M170 650 Q520 0 880 200" fill="none" stroke="#f5c451" stroke-width="8" stroke-linecap="round"/><circle cx="170" cy="650" r="14" fill="#f5c451"/></svg>
<div id="de">DE</div><div id="pl">✈️</div>
<div id="para">§ 16f</div>
<div id="law">AufenthG · Sprachkursvisum</div>
<div id="t1" dir="rtl">{t1}</div>
<div id="t2" dir="rtl">{t2}</div>
<div id="chips" dir="rtl"><div class="ch">{c[0]}</div><div class="ch">{c[1]}</div><div class="ch">{c[2]}</div></div>
<div id="ftr"><b>{web}</b> · {ig}</div>
</body></html>'''
open(f'cov-{L}.html','w').write(html)
