# Covers: Niederlassungserlaubnis vs § 9a (fa + ku)
src=open('k10-ku.html').read()
head=src.split('</style>')[0]
css='''
.pp{position:absolute;left:290px;top:640px;width:500px;height:680px;border-radius:26px;background:linear-gradient(150deg,#8c1a2b,#5a0c18);box-shadow:0 40px 90px rgba(0,0,0,.6),inset 0 0 0 6px rgba(255,210,120,.25);transform:rotate(-7deg);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:40px;direction:ltr}
.pp b{font:900 40px I;color:#f5cf7a;letter-spacing:6px}
.pp i{width:170px;height:170px;border-radius:50%;border:8px solid #f5cf7a;display:grid;place-items:center;font:900 90px I;color:#f5cf7a;font-style:normal}
.pp small{font:800 30px I;color:#f5cf7a;letter-spacing:3px;text-align:center;line-height:1.4}
.stamp{position:absolute;left:440px;top:1120px;white-space:nowrap;padding:16px 34px;border:10px solid #ff3b47;border-radius:18px;color:#ff3b47;font:900 76px I;transform:rotate(-12deg);background:rgba(255,255,255,.08);box-shadow:0 0 50px rgba(255,59,71,.4)}
.para{position:absolute;left:0;right:0;top:1400px;text-align:center;font:900 110px/1 I;direction:ltr;filter:drop-shadow(0 8px 30px rgba(0,0,0,.5))}
.cd{position:absolute;top:640px;width:440px;height:560px;border-radius:30px;background:linear-gradient(150deg,#7a1622,#3d0a12);box-shadow:0 40px 90px rgba(0,0,0,.6),inset 0 0 0 5px rgba(255,210,120,.3);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:26px;direction:ltr;text-align:center}
.cd span{font-size:120px}.cd b{font:900 40px/1.15 I;color:#fff}.cd small{font:800 34px I;color:#f5cf7a}
.vs{position:absolute;left:50%;top:1110px;width:170px;height:170px;margin-left:-85px;border-radius:50%;background:linear-gradient(160deg,#ffe08a,#f2a900);color:#1a1405;font:900 72px/170px I;text-align:center;box-shadow:0 0 60px rgba(242,169,0,.6);z-index:2}
.sub{position:absolute;left:40px;right:40px;top:1500px;direction:rtl;text-align:center;font:900 64px V;color:#ffd166}
.tags{position:absolute;left:40px;right:40px;top:1560px;display:flex;justify-content:center;gap:16px;flex-wrap:wrap;direction:ltr}
.tags span{padding:12px 22px;border-radius:20px;background:rgba(255,255,255,.12);border:2px solid rgba(255,255,255,.3);font:900 38px I}
'''
T={'ku':('ku','logo-ku.png','KURDI','کامیان <span class="g">باشترە؟</span>','دوو ئیقامەی هەمیشەیی','٦ مانگ یان ١٢ مانگ لە دەرەوە؟'),
   'fa':('','logo-fa.png','FARSI','کدوم <span class="g">بهتره؟</span>','دو تا اقامت دائم','۶ ماه یا ۱۲ ماه بیرون؟')}
for L,(cls,logo,nm,l1,l2,l3) in T.items():
    html=head+css+f'''</style></head><body class="{cls}"><div id="st"><div id="bg"></div><div id="rays" style="transform:rotate(8deg)"></div><div id="glow"></div><div id="floor"></div><div id="stars"></div>
<div id="nb" style="top:44px"><img src="{logo}" style="width:120px;height:120px"><div class="t" style="font-size:48px">WEGWEISER<span>{nm}</span></div></div>
<div class="hl" style="top:270px;font-size:96px;line-height:1.3">{l2}<br>{l1}</div>
<div class="cd" style="right:60px;transform:rotate(4deg)"><span>🇩🇪</span><b>Niederlassungs-<br>erlaubnis</b><small>§ 9 AufenthG</small></div>
<div class="cd" style="left:60px;transform:rotate(-4deg);background:linear-gradient(150deg,#1d4ed8,#0b1b4d)"><span>🇪🇺</span><b>Daueraufenthalt-<br>EU</b><small>§ 9a AufenthG</small></div>
<div class="vs">VS</div>
<div class="para" style="top:1330px;font-size:120px">§ 9 ⟷ § 9a</div>
<div class="sub">{l3}</div>
<div id="vig"></div></div><script>let seed=7;const rnd=()=>{{seed=(seed*16807)%2147483647;return seed/2147483647}};const st=document.getElementById('stars');
for(let i=0;i<60;i++){{const e=document.createElement('i');e.style.left=rnd()*1080+'px';e.style.top=rnd()*1400+'px';e.style.opacity=.3+rnd()*.7;st.appendChild(e)}}</script></body></html>'''
    open(f'covn-9a-{L}.html','w').write(html)
print('ok')
