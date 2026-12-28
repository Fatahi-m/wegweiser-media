# Covers: Abschiebungsverbot Gerücht fa + ku
src=open('k10-ku.html').read()
head=src.split('</style>')[0]
css='''
.pp{position:absolute;left:290px;top:640px;width:500px;height:680px;border-radius:26px;background:linear-gradient(150deg,#8c1a2b,#5a0c18);box-shadow:0 40px 90px rgba(0,0,0,.6),inset 0 0 0 6px rgba(255,210,120,.25);transform:rotate(-7deg);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:40px;direction:ltr}
.pp b{font:900 40px I;color:#f5cf7a;letter-spacing:6px}
.pp i{width:170px;height:170px;border-radius:50%;border:8px solid #f5cf7a;display:grid;place-items:center;font:900 90px I;color:#f5cf7a;font-style:normal}
.pp small{font:800 30px I;color:#f5cf7a;letter-spacing:3px;text-align:center;line-height:1.4}
.stamp{position:absolute;left:440px;top:1120px;white-space:nowrap;padding:16px 34px;border:10px solid #ff3b47;border-radius:18px;color:#ff3b47;font:900 76px I;transform:rotate(-12deg);background:rgba(255,255,255,.08);box-shadow:0 0 50px rgba(255,59,71,.4)}
.para{position:absolute;left:0;right:0;top:1400px;text-align:center;font:900 110px/1 I;direction:ltr;filter:drop-shadow(0 8px 30px rgba(0,0,0,.5))}
.tags{position:absolute;left:40px;right:40px;top:1560px;display:flex;justify-content:center;gap:16px;flex-wrap:wrap;direction:ltr}
.tags span{padding:12px 22px;border-radius:20px;background:rgba(255,255,255,.12);border:2px solid rgba(255,255,255,.3);font:900 38px I}

.lt{position:absolute;left:200px;top:700px;width:640px;height:650px;border-radius:14px;background:#fbfbf7;box-shadow:0 40px 90px rgba(0,0,0,.6);transform:rotate(-4deg);direction:ltr;color:#222;padding:44px 50px;box-sizing:border-box}
.lt .h{display:flex;justify-content:space-between;align-items:center;border-bottom:5px solid #222;padding-bottom:18px;font:900 46px I}
.lt .h span{font:800 22px I;color:#666;text-align:right;line-height:1.3}
.lt .wsb{margin-top:34px;font:900 44px I;color:#c8102e}
.lt i{display:block;height:20px;border-radius:10px;background:#d8d8d0;margin-top:24px}
.rn{position:absolute;left:640px;top:1090px;width:300px;height:300px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#ffd34d,#f0a500);box-shadow:0 30px 60px rgba(0,0,0,.55),0 0 0 10px rgba(255,255,255,.15);display:flex;flex-direction:column;align-items:center;justify-content:center;direction:ltr;color:#1b2340}
.rn b{font:900 140px/1 I}.rn small{font:900 25px I;letter-spacing:1px}
.mg{position:absolute;left:110px;top:1080px;font-size:170px;transform:rotate(-15deg);filter:drop-shadow(0 20px 30px rgba(0,0,0,.5))}
'''
T={'ku':('ku','logo-ku.png','KURDI','ئیقامەی <span style="font-family:I;font-size:80px">Abschiebungsverbot</span><br><span class="g">درێژ دەکرێتەوە؟</span>','دەنگۆ یان ڕاستی؟'),
   'fa':('','logo-fa.png','FARSI','اقامت <span style="font-family:I;font-size:80px">Abschiebungsverbot</span><br><span class="g">تمدید میشه؟</span>','شایعه یا واقعیت؟')}
for L,(cls,logo,nm,l1,l2) in T.items():
    html=head+css+f'''</style></head><body class="{cls}"><div id="st"><div id="bg"></div><div id="rays" style="transform:rotate(8deg)"></div><div id="glow"></div><div id="floor"></div><div id="stars"></div>
<div id="nb" style="top:44px"><img src="{logo}" style="width:120px;height:120px"><div class="t" style="font-size:48px">WEGWEISER<span>{nm}</span></div></div>
<div class="hl" style="top:300px;font-size:92px;line-height:1.3">{l1}</div>
<div class="lt"><div class="h">BAMF<span>Bundesamt für Migration<br>und Flüchtlinge</span></div>
<div class="wsb">Widerrufsprüfung</div><div style="font:800 34px I;margin-top:14px">Abschiebungsverbot · Prüfung</div>
<i style="width:95%"></i><i style="width:88%"></i><i style="width:92%"></i><i style="width:70%"></i><i style="width:84%"></i></div>
<div class="mg">🔍</div><div class="rn"><b>↻</b><small>VERLÄNGERUNG?</small></div>
<div class="para" style="font-size:84px;white-space:nowrap;top:1450px">§ 25 Abs. 3 AufenthG</div>
<div class="tags" style="top:1590px"><span>Abschiebungsverbot</span><span>Verlängerung</span></div>
<div id="vig"></div></div><script>let seed=7;const rnd=()=>{{seed=(seed*16807)%2147483647;return seed/2147483647}};const st=document.getElementById('stars');
for(let i=0;i<60;i++){{const e=document.createElement('i');e.style.left=rnd()*1080+'px';e.style.top=rnd()*1400+'px';e.style.opacity=.3+rnd()*.7;st.appendChild(e)}}</script></body></html>'''
    open(f'covn-av-{L}.html','w').write(html)
print('ok')
