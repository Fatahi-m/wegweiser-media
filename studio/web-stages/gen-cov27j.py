# Covers: what gets more expensive from 1 January 2027 (fa + ku)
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
css+=""".tile{position:absolute;width:440px;height:300px;border-radius:36px;background:rgba(255,255,255,.1);border:3px solid rgba(255,255,255,.25);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;box-shadow:0 20px 50px rgba(0,0,0,.35)}
.tile .e{font-size:96px;line-height:1}.tile .v{font:900 64px I;direction:ltr}.tile .n{font:900 30px I;opacity:.85;direction:ltr}
.tile.up .v{color:#ff6b74}.tile.dn .v{color:#5ee08f}"""
T={'fa':('','logo-fa.png','FARSI','از <span class="g">۱ ژانویه</span>','گرون میشه!'),
   'ku':('ku','logo-ku.png','KURDI','لە <span class="g">یەکی جانیوەری</span>','گران دەبێت!')}
tiles=[('⛽','+17 ct','Benzin / Diesel','up',80,640),('🚆','66,80 €','Deutschlandticket','up',560,640),('🏥','↑ %','Krankenkasse','up',80,980),('💶','14,60 €','Mindestlohn','dn',560,980)]
for L,(cls,logo,nm,l1,l2) in T.items():
    tl=''.join(f'<div class="tile {k}" style="left:{x}px;top:{y}px"><div class="e">{e}</div><div class="v">{v}</div><div class="n">{n}</div></div>' for e,v,n,k,x,y in tiles)
    html=head+css+f'''</style></head><body class="{cls}"><div id="st"><div id="bg"></div><div id="rays" style="transform:rotate(8deg)"></div><div id="glow"></div><div id="floor"></div><div id="stars"></div>
<div id="nb" style="top:44px"><img src="{logo}" style="width:120px;height:120px"><div class="t" style="font-size:48px">WEGWEISER<span>{nm}</span></div></div>
<div class="hl" style="top:270px;font-size:120px;line-height:1.25">{l1}<br><span style="font-size:100px">{l2}</span></div>
{tl}
<div class="sub" style="top:1360px;font-size:52px">2027 · 4 ÄNDERUNGEN</div>
<div id="vig"></div></div><script>let seed=7;const rnd=()=>{{seed=(seed*16807)%2147483647;return seed/2147483647}};const st=document.getElementById('stars');
for(let i=0;i<60;i++){{const e=document.createElement('i');e.style.left=rnd()*1080+'px';e.style.top=rnd()*1400+'px';e.style.opacity=.3+rnd()*.7;st.appendChild(e)}}</script></body></html>'''
    open(f'covn-27j-{L}.html','w').write(html)
print('ok')
