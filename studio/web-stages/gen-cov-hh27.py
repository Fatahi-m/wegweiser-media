# Cover: Haushalt 2027 – Regelsatz 563 € frozen until mid-2028 (fa + ku)
src=open('k10-ku.html').read()
head=src.split('</style>')[0]
css='''
.money{position:absolute;left:0;right:0;top:560px;text-align:center;font:900 300px/1 V;filter:drop-shadow(0 14px 40px rgba(0,0,0,.55))}
.money small{font:900 110px V;margin-right:24px}
.lock{position:absolute;left:850px;top:470px;width:150px;height:150px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#ff8a8a,#d81f2a 70%);box-shadow:0 0 70px rgba(255,60,60,.5),0 30px 60px rgba(0,0,0,.5);display:grid;place-items:center;font:900 80px/1 I}
.until{position:absolute;left:0;right:0;top:930px;text-align:center;font:900 72px V;color:#ffd166}
.bar{position:absolute;left:90px;right:90px;top:1090px;padding:26px 30px;border-radius:34px;text-align:center;background:linear-gradient(160deg,#ff5a64,#d3202b);font:900 58px V;box-shadow:0 24px 60px rgba(0,0,0,.45)}
.para{position:absolute;left:0;right:0;top:1300px;text-align:center;font:900 62px/1.2 I;direction:ltr;filter:drop-shadow(0 8px 30px rgba(0,0,0,.5))}
.tags{position:absolute;left:40px;right:40px;top:1470px;display:flex;justify-content:center;gap:16px;flex-wrap:wrap;direction:ltr}
.tags span{padding:12px 22px;border-radius:20px;background:rgba(255,255,255,.12);border:2px solid rgba(255,255,255,.3);font:900 36px I}
'''
T={'fa':('','logo-fa.png','FARSI','پول جاب‌سنتر <span class="g">۲۰۲۷</span>','۵۶۳','یورو','تا ژوئن ۲۰۲۸ بدون افزایش','Bundestag تصویب کرد'),
   'ku':('ku','logo-ku.png','KURDI','پارەی Jobcenter <span class="g">٢٠٢٧</span>','٥٦٣','یۆرۆ','تا مانگی ٦ی ٢٠٢٨ زیاد نابێت','Bundestag پەسەندی کرد')}
for L,(cls,logo,nm,l1,num,unit,until,bar) in T.items():
    html=head+css+f'''</style></head><body class="{cls}"><div id="st"><div id="bg"></div><div id="rays" style="transform:rotate(8deg)"></div><div id="glow"></div><div id="floor"></div><div id="stars"></div>
<div id="nb" style="top:44px"><img src="{logo}" style="width:120px;height:120px"><div class="t" style="font-size:48px">WEGWEISER<span>{nm}</span></div></div>
<div class="hl" style="top:300px;font-size:{110 if L=='fa' else 90}px;line-height:1.25">{l1}</div>
<div class="money"><span class="g">{num}</span><small>{unit}</small></div><div class="lock">🔒</div>
<div class="until">{until}</div>
<div class="bar">{bar}</div>
<div class="para">Regelsatz 2027<br><span style="font-size:44px;color:#ffd166">Haushaltsbegleitgesetz 2027</span></div>
<div class="tags"><span>Grundsicherungsgeld</span><span>Kinderzuschlag</span><span>AsylbLG</span><span>Wohngeld</span></div>
<div id="vig"></div></div><script>let seed=7;const rnd=()=>{{seed=(seed*16807)%2147483647;return seed/2147483647}};const st=document.getElementById('stars');
for(let i=0;i<60;i++){{const e=document.createElement('i');e.style.left=rnd()*1080+'px';e.style.top=rnd()*1400+'px';e.style.opacity=.3+rnd()*.7;st.appendChild(e)}}</script></body></html>'''
    open(f'covn-hh27-{L}.html','w').write(html)
print('ok')
