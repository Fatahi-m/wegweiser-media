# Covers: Sprachkursvisum § 16f fa + ku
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

.bp{position:absolute;left:70px;top:720px;width:940px;height:560px;border-radius:34px;background:#fdf8ec;box-shadow:0 40px 90px rgba(0,0,0,.6);transform:rotate(-5deg);direction:ltr;color:#1b2340;overflow:hidden}
.bp .bph{height:96px;background:linear-gradient(90deg,#d4202c,#f2b705);display:flex;align-items:center;justify-content:space-between;padding:0 40px;color:#fff;font:900 42px I;letter-spacing:4px}
.bp .bpt{display:flex;align-items:center;justify-content:space-between;padding:36px 50px 0}
.bp .bpt div{font:900 92px I}.bp .bpt small{display:block;font:800 26px I;color:#7a809a;letter-spacing:3px}
.bp .pl{font-size:90px}
.bp .bpr{display:flex;gap:46px;padding:26px 50px 0;font:900 36px I}.bp .bpr small{display:block;font:800 22px I;color:#7a809a;letter-spacing:2px}
.bp .bpc{position:absolute;right:230px;top:96px;bottom:0;border-left:6px dashed #c9c2ad}
.bp .bpb{position:absolute;right:40px;top:140px;width:150px;height:280px;background:repeating-linear-gradient(90deg,#1b2340 0 6px,transparent 6px 11px,#1b2340 11px 14px,transparent 14px 22px)}
.fly{position:absolute;left:60px;top:560px;font-size:150px;transform:rotate(-10deg);filter:drop-shadow(0 20px 30px rgba(0,0,0,.5))}
'''
T={'ku':('ku','logo-ku.png','KURDI','<span class="g">ڤیزای زمان</span>','مەرج، تێچوون و دەرفەتەکان'),
   'fa':('','logo-fa.png','FARSI','<span class="g">ویزای زبان</span>','شرط‌ها، هزینه و شانس‌ها')}
for L,(cls,logo,nm,l1,l2) in T.items():
    html=head+css+f'''</style></head><body class="{cls}"><div id="st"><div id="bg"></div><div id="rays" style="transform:rotate(8deg)"></div><div id="glow"></div><div id="floor"></div><div id="stars"></div>
<div id="nb" style="top:44px"><img src="{logo}" style="width:120px;height:120px"><div class="t" style="font-size:48px">WEGWEISER<span>{nm}</span></div></div>
<div class="hl" style="top:270px;font-size:96px;line-height:1.3">{l1}<br><span style="font-size:62px">{l2}</span></div>
<div class="bp"><div class="bph"><span>BOARDING PASS</span><span>VISUM</span></div>
<div class="bpt" style="padding-right:290px"><div><small>FROM</small>🌍</div><span class="pl">✈︎</span><div><small>TO</small>DE</div></div>
<div class="bpr"><div><small>KLASSE</small>SPRACHKURS</div><div><small>KURS</small>18 Std/Woche</div></div>
<div class="bpr"><div><small>DAUER</small>3–12 Monate</div></div>
<div class="bpc"></div><div class="bpb"></div></div><div class="fly">✈️</div>
<div class="para" style="font-size:112px">§ 16f AufenthG</div>
<div class="tags"><span>Sperrkonto</span><span>Ausbildung</span><span>20 Std. Arbeit</span></div>
<div id="vig"></div></div><script>let seed=7;const rnd=()=>{{seed=(seed*16807)%2147483647;return seed/2147483647}};const st=document.getElementById('stars');
for(let i=0;i<60;i++){{const e=document.createElement('i');e.style.left=rnd()*1080+'px';e.style.top=rnd()*1400+'px';e.style.opacity=.3+rnd()*.7;st.appendChild(e)}}</script></body></html>'''
    open(f'covn-visa-{L}.html','w').write(html)
print('ok')
