# Covers: which residence permits lead fastest to a Niederlassungserlaubnis (fa + ku)
src=open('k10-ku.html').read()
head=src.split('</style>')[0]
css='''
.card{transform:rotate(-6deg) scale(1.12);transform-origin:center}
.clk{position:absolute;left:770px;top:600px;width:220px;height:220px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#ffe08a,#f2a900 70%);box-shadow:0 0 80px rgba(255,200,60,.5),0 30px 60px rgba(0,0,0,.5);display:grid;place-items:center;font:900 120px/1 I}
.para{position:absolute;left:0;right:0;top:1250px;text-align:center;font:900 120px/1 I;direction:ltr;filter:drop-shadow(0 8px 30px rgba(0,0,0,.5))}
.sub{position:absolute;left:0;right:0;top:1400px;text-align:center;font:900 44px I;direction:ltr;color:#ffd166;letter-spacing:2px}
.tags{position:absolute;left:40px;right:40px;top:1500px;display:flex;justify-content:center;gap:16px;flex-wrap:wrap;direction:ltr}
.tags span{padding:12px 22px;border-radius:20px;background:rgba(255,255,255,.12);border:2px solid rgba(255,255,255,.3);font:900 36px I}
'''
card='<div class="card" style="left:150px;top:640px"><div class="top"><span class="d">D</span><span class="tt">AUFENTHALTSTITEL<small>RESIDENCE PERMIT</small></span><span class="chp"></span></div><div class="ph2"><svg viewBox="0 0 60 76"><circle cx="30" cy="27" r="13"/><path d="M6 76c0-15 11-25 24-25s24 10 24 25z"/></svg></div><div class="f" style="top:130px">NAME</div><div class="v" style="top:156px">MUSTERMANN</div><div class="f" style="top:220px">ART DES TITELS</div><div class="v" style="top:246px;font-size:30px">NIEDERLASSUNGSERLAUBNIS</div><div class="pz" style="font-size:62px;top:314px;color:#15803d">UNBEFRISTET</div><div class="ms">MUSTER</div></div>'
T={'ku':('ku','logo-ku.png','KURDI','<span class="g">٢١</span> مانگ یان <span class="g">٥</span> ساڵ؟','ئیقامەی هەمیشەیی'),
   'fa':('','logo-fa.png','FARSI','<span class="g">۲۱</span> ماه یا <span class="g">۵</span> سال؟','اقامت دائم')}
for L,(cls,logo,nm,l1,l2) in T.items():
    html=head+css+f'''</style></head><body class="{cls}"><div id="st"><div id="bg"></div><div id="rays" style="transform:rotate(8deg)"></div><div id="glow"></div><div id="floor"></div><div id="stars"></div>
<div id="nb" style="top:44px"><img src="{logo}" style="width:120px;height:120px"><div class="t" style="font-size:48px">WEGWEISER<span>{nm}</span></div></div>
<div class="hl" style="top:270px;font-size:108px;line-height:1.25">{l1}<br><span style="font-size:84px">{l2}</span></div>
{card}<div class="clk">⏱</div>
<div class="para">§ 9 · § 18c · § 26</div>
<div class="sub">NIEDERLASSUNGSERLAUBNIS</div>
<div class="tags"><span>Blaue Karte</span><span>Fachkraft</span><span>§ 28</span><span>Asyl</span><span>§ 25 Abs. 3</span></div>
<div id="vig"></div></div><script>let seed=7;const rnd=()=>{{seed=(seed*16807)%2147483647;return seed/2147483647}};const st=document.getElementById('stars');
for(let i=0;i<60;i++){{const e=document.createElement('i');e.style.left=rnd()*1080+'px';e.style.top=rnd()*1400+'px';e.style.opacity=.3+rnd()*.7;st.appendChild(e)}}</script></body></html>'''
    open(f'covn-25n-{L}.html','w').write(html)
print('ok')
