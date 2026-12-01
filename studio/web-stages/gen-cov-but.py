# Cover: Bildungspaket – 195 € + trips + lunch + 15 €/month (fa + ku)
src=open('k10-ku.html').read()
head=src.split('</style>')[0]
css='''
.money{position:absolute;left:0;right:0;top:560px;text-align:center;font:900 280px/1 V;filter:drop-shadow(0 14px 40px rgba(0,0,0,.55))}
.money small{font:900 100px V;margin-right:24px}
.plus{position:absolute;left:0;right:0;top:880px;text-align:center;font:900 60px V;color:#ffd166}
.bar{position:absolute;left:90px;right:90px;top:1020px;padding:26px 30px;border-radius:34px;text-align:center;background:linear-gradient(160deg,#ff5a64,#d3202b);font:900 60px V;box-shadow:0 24px 60px rgba(0,0,0,.45)}
.para{position:absolute;left:0;right:0;top:1220px;text-align:center;font:900 84px/1.2 I;direction:ltr;filter:drop-shadow(0 8px 30px rgba(0,0,0,.5))}
.tags{position:absolute;left:40px;right:40px;top:1360px;display:flex;justify-content:center;gap:16px;flex-wrap:wrap;direction:ltr}
.tags span{padding:12px 22px;border-radius:20px;background:rgba(255,255,255,.12);border:2px solid rgba(255,255,255,.3);font:900 36px I}
'''
T={'ku':('ku','logo-ku.png','KURDI','پارەی <span class="g">قوتابخانە</span>','١٩٥','یۆرۆ','+ گەشت + نانی نیوەڕۆ + ١٥ € مانگانە','زۆر کەس وەریناگرن!'),
   'fa':('','logo-fa.png','FARSI','پولِ <span class="g">مدرسه‌ی بچه‌ت</span>','۱۹۵','یورو','+ اردو + ناهار + ۱۵ € ماهانه','خیلیا نمی‌گیرنش!')}
for L,(cls,logo,nm,l1,num,unit,plus,bar) in T.items():
    html=head+css+f'''</style></head><body class="{cls}"><div id="st"><div id="bg"></div><div id="rays" style="transform:rotate(8deg)"></div><div id="glow"></div><div id="floor"></div><div id="stars"></div>
<div id="nb" style="top:44px"><img src="{logo}" style="width:120px;height:120px"><div class="t" style="font-size:48px">WEGWEISER<span>{nm}</span></div></div>
<div class="hl" style="top:300px;font-size:104px;line-height:1.25">{l1}</div>
<div class="money"><span class="g">{num}</span><small>{unit}</small></div>
<div class="plus">{plus}</div>
<div class="bar">{bar}</div>
<div class="para">Bildungspaket</div>
<div class="tags"><span>§ 28 SGB II</span><span>Jobcenter</span><span>Wohngeld</span><span>Kinderzuschlag</span><span>AsylbLG</span></div>
<div id="vig"></div></div><script>let seed=7;const rnd=()=>{{seed=(seed*16807)%2147483647;return seed/2147483647}};const st=document.getElementById('stars');
for(let i=0;i<60;i++){{const e=document.createElement('i');e.style.left=rnd()*1080+'px';e.style.top=rnd()*1400+'px';e.style.opacity=.3+rnd()*.7;st.appendChild(e)}}</script></body></html>'''
    open(f'covn-but-{L}.html','w').write(html)
print('ok')
