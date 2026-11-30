# Cover: Kindergeld ohne Antrag 2027 + fake 300 € bonus (fa + ku)
src=open('k10-ku.html').read()
head=src.split('</style>')[0]
css='''
.kg{position:absolute;left:0;right:0;top:250px;text-align:center;font:900 150px/1 I;direction:ltr;filter:drop-shadow(0 10px 30px rgba(0,0,0,.5))}
.fake{position:absolute;left:230px;top:700px;width:620px;height:360px;border-radius:40px;background:linear-gradient(160deg,#ffffff,#e9eef7);color:#0b1d4f;box-shadow:0 40px 90px rgba(0,0,0,.5);direction:ltr;text-align:center}
.fake .b{font:900 150px/1 I;margin-top:70px}
.fake .c{font:900 54px I;margin-top:10px;color:#e3262f}
.stamp{position:absolute;left:0;right:0;top:790px;text-align:center;direction:ltr}
.stamp span{display:inline-block;font:900 130px/1 I;color:#e3262f;border:12px solid #e3262f;border-radius:26px;padding:10px 40px 18px;transform:rotate(-14deg);background:rgba(255,255,255,.55)}
.bar{position:absolute;left:90px;right:90px;top:1110px;padding:26px 30px;border-radius:34px;text-align:center;background:linear-gradient(160deg,#ff5a64,#d3202b);font:900 60px V;box-shadow:0 24px 60px rgba(0,0,0,.45)}
.para{position:absolute;left:0;right:0;top:1300px;text-align:center;font:900 70px/1.2 I;direction:ltr;filter:drop-shadow(0 8px 30px rgba(0,0,0,.5))}
.tags{position:absolute;left:40px;right:40px;top:1430px;display:flex;justify-content:center;gap:16px;flex-wrap:wrap;direction:ltr}
.tags span{padding:12px 22px;border-radius:20px;background:rgba(255,255,255,.12);border:2px solid rgba(255,255,255,.3);font:900 36px I}
'''
T={'ku':('ku','logo-ku.png','KURDI','بەبێ <span class="g">داواکاری؟</span>','نەک بۆ هەمووان!'),
   'fa':('','logo-fa.png','FARSI','بدون <span class="g">درخواست؟</span>','نه برای همه!')}
for L,(cls,logo,nm,l1,bar) in T.items():
    html=head+css+f'''</style></head><body class="{cls}"><div id="st"><div id="bg"></div><div id="rays" style="transform:rotate(8deg)"></div><div id="glow"></div><div id="floor"></div><div id="stars"></div>
<div id="nb" style="top:44px"><img src="{logo}" style="width:120px;height:120px"><div class="t" style="font-size:48px">WEGWEISER<span>{nm}</span></div></div>
<div class="kg"><span class="g">Kindergeld</span></div>
<div class="hl" style="top:450px;font-size:110px">{l1}</div>
<div class="fake"><div class="b">300 €</div><div class="c">BONUS</div></div><div class="stamp"><span>FAKE</span></div>
<div class="bar">{bar}</div>
<div class="para">§ 67 Abs. 2 EStG</div>
<div class="tags"><span>ohne Antrag</span><span>259 €</span><span>267 € ?</span><span>2027</span></div>
<div id="vig"></div></div><script>let seed=7;const rnd=()=>{{seed=(seed*16807)%2147483647;return seed/2147483647}};const st=document.getElementById('stars');
for(let i=0;i<60;i++){{const e=document.createElement('i');e.style.left=rnd()*1080+'px';e.style.top=rnd()*1400+'px';e.style.opacity=.3+rnd()*.7;st.appendChild(e)}}</script></body></html>'''
    open(f'covn-kg-{L}.html','w').write(html)
print('ok')
