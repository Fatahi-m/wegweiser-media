# Covers for the quick-check promo (fa/ku)
import sys
HEAD = open('cine.html').read().split('<body')[0].replace('</style></head>', '')
CSS = '''.c-hl{position:absolute;left:50px;right:50px;top:200px;text-align:center;font:900 100px/1.28 V,I}
.c-pw{position:absolute;left:150px;top:820px;transform:rotate(-6deg)}
.c-pw .ph{width:520px;height:1092px}
.c-tag{position:absolute;z-index:9;padding:20px 34px;border-radius:34px;font:900 50px/1.2 V;color:#fff;box-shadow:0 26px 60px rgba(0,0,0,.45);white-space:nowrap}
.c-par{position:absolute;left:0;right:0;top:640px;z-index:9;display:flex;justify-content:center;gap:24px;direction:ltr}
.c-par span{padding:16px 30px;border-radius:26px;background:rgba(255,255,255,.14);border:3px solid rgba(255,215,120,.7);font:900 62px I;background:#0b1f4a;box-shadow:0 20px 40px rgba(0,0,0,.4)}
.c-bot{position:absolute;left:0;right:0;top:1660px;text-align:center}
.c-bot b{display:inline-block;padding:22px 60px;border-radius:80px;background:linear-gradient(180deg,var(--gold2),var(--gold));color:#1a1405;font:900 68px V;box-shadow:0 0 60px rgba(255,190,60,.5)}
.c-hd{position:absolute;left:0;right:0;top:60px;display:flex;justify-content:center;align-items:center;gap:20px;direction:ltr;font:900 46px I;letter-spacing:2px}
body.ku .c-par span{background:#0b3a22}.c-hd img{width:84px;height:84px;border-radius:50%}.c-hd span{color:var(--gold)}
'''
T = {'fa': ('FARSI', 'کی می‌تونی <span class="g">اقامت دائم</span><br>یا <span class="g">پاسپورت</span> بگیری؟', '۲ دقیقه خودت چک کن ✓', 'اقامت دائم ✓', 'پاسپورت ✓'),
     'ku': ('KURDI', 'کەی دەتوانیت<br><span class="g">ئیقامەی هەمیشەیی</span><br>یان <span class="g">پاسپۆرت</span> وەربگریت؟', 'لە ٢ خولەکدا خۆت بپشکنە ✓', 'ئیقامەی هەمیشەیی ✓', 'پاسپۆرت ✓')}
L, img = sys.argv[1], sys.argv[2]
n, hl, bot, a, b = T[L]
html = HEAD + CSS + '</style></head><body class="%s"><div id="st"><div id="bg"></div><div id="rays" style="transform:rotate(6deg)"></div><div id="glow"></div><div id="floor"></div><div id="stars"></div>' % ('ku' if L == 'ku' else '') + f'''
<div class="c-hd"><img src="logo-{L}.png">WEG<span>WEISER</span>&nbsp;{n}</div>
<div class="c-hl"{' style="font-size:84px;top:180px"' if L=='ku' else ''}>{hl}</div>
<div class="pw c-pw"><div class="ph"><div class="scr"><img src="file://{img}/{L}-ok.png"></div><div class="isl"></div><div class="shine"></div></div></div>
<div class="c-par"><span>§ 26 AufenthG</span><span>§ 10 StAG</span></div>
<div class="c-tag" style="right:30px;top:1180px;background:linear-gradient(160deg,#22c55e,#15803d);transform:rotate(4deg)">✅ {a.replace(' ✓','')}</div>
<div class="c-tag" style="right:50px;top:1360px;background:linear-gradient(160deg,#22c55e,#15803d);transform:rotate(-3deg)">✅ {b.replace(' ✓','')}</div>
<div class="c-bot"><b>{bot}</b></div>
<div id="vig"></div></div>
<script>let seed=7;const rnd=()=>{{seed=(seed*16807)%2147483647;return seed/2147483647}};const st=document.getElementById('stars');
for(let i=0;i<60;i++){{const e=document.createElement('i');e.style.left=rnd()*1080+'px';e.style.top=rnd()*1400+'px';e.style.opacity=.3+rnd()*.7;st.appendChild(e)}}</script></body></html>'''
open(f'covn-chk-{L}.html', 'w').write(html)
print('ok')
