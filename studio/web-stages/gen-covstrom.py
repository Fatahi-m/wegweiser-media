# Covers: Stromzähler 31.12 fa + ku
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
'''
T={'ku':('ku','logo-ku.png','KURDI','وێنەی <span class="g">پێوەری کارەبا</span>','تا ٣١ی دیسەمبەر'),
   'fa':('','logo-fa.png','FARSI','عکس از <span class="g">کنتور برق</span>','تا ۳۱ دسامبر')}
for L,(cls,logo,nm,l1,l2) in T.items():
    html=head+css+f'''</style></head><body class="{cls}"><div id="st"><div id="bg"></div><div id="rays" style="transform:rotate(8deg)"></div><div id="glow"></div><div id="floor"></div><div id="stars"></div>
<div id="nb" style="top:44px"><img src="{logo}" style="width:120px;height:120px"><div class="t" style="font-size:48px">WEGWEISER<span>{nm}</span></div></div>
<div class="hl" style="top:270px;font-size:96px;line-height:1.3">{l1}<br><span style="font-size:62px">{l2}</span></div>
<div style="position:absolute;left:250px;top:600px;width:580px;height:620px;border-radius:40px;background:linear-gradient(160deg,#f3f4f6,#cbd5e1);box-shadow:0 40px 90px rgba(0,0,0,.6),inset 0 0 0 10px #94a3b8;display:flex;flex-direction:column;align-items:center;gap:34px;padding-top:60px;direction:ltr;box-sizing:border-box">
<div style="font:900 46px I;color:#111827;letter-spacing:4px">⚡ STROMZÄHLER</div>
<div style="display:flex;gap:8px;background:#0b1220;padding:18px 20px;border-radius:16px;box-shadow:inset 0 4px 12px rgba(0,0,0,.8)"><span style="width:62px;height:96px;display:grid;place-items:center;background:#1f2937;color:#f8fafc;font:900 72px I;border-radius:8px">0</span><span style="width:62px;height:96px;display:grid;place-items:center;background:#1f2937;color:#f8fafc;font:900 72px I;border-radius:8px">4</span><span style="width:62px;height:96px;display:grid;place-items:center;background:#1f2937;color:#f8fafc;font:900 72px I;border-radius:8px">8</span><span style="width:62px;height:96px;display:grid;place-items:center;background:#1f2937;color:#f8fafc;font:900 72px I;border-radius:8px">2</span><span style="width:62px;height:96px;display:grid;place-items:center;background:#1f2937;color:#f8fafc;font:900 72px I;border-radius:8px">7</span><span style="width:62px;height:96px;display:grid;place-items:center;background:#7f1d1d;color:#f8fafc;font:900 72px I;border-radius:8px">1</span></div>
<div style="font:800 40px I;color:#334155">kWh</div>
<div style="width:200px;height:200px;border-radius:50%;background:#111827;display:grid;place-items:center;border:10px solid #facc15;font-size:110px">📸</div>
</div>
<div class="stamp" style="left:300px;top:1180px;font-size:56px;direction:ltr;color:#ef4444;border-color:#ef4444;box-shadow:0 0 50px rgba(239,68,68,.4)">BIS 31.12.</div>
<div class="para" style="font-size:112px">Stromsteuer 2027</div>
<div class="tags"><span>Stromzähler</span><span>Stromsteuer</span><span>Abrechnung</span></div>
<div id="vig"></div></div><script>let seed=7;const rnd=()=>{{seed=(seed*16807)%2147483647;return seed/2147483647}};const st=document.getElementById('stars');
for(let i=0;i<60;i++){{const e=document.createElement('i');e.style.left=rnd()*1080+'px';e.style.top=rnd()*1400+'px';e.style.opacity=.3+rnd()*.7;st.appendChild(e)}}</script></body></html>'''
    open(f'covn-strom-{L}.html','w').write(html)
print('ok')
