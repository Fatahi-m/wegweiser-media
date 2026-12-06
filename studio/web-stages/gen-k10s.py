# 3 mistakes about German citizenship (§ 10 StAG), fa/ku, IG + TikTok
import re,sys
src=open('gen-k10.py').read()
exec(src.split('\nL={')[0])          # head, extra
extra+='''
.row .k.grn{background:linear-gradient(160deg,#5ee08f,#16a34a);color:#fff}
.row .k.red{background:linear-gradient(160deg,#ff6b74,#e3262f);color:#fff}
.row .k.gld{background:linear-gradient(160deg,#ffe08a,#f2a900);color:#1a1405}
.pz2{position:absolute;left:0;right:0;text-align:center;direction:ltr;font:900 64px I;color:#ffd166;filter:drop-shadow(0 6px 20px rgba(0,0,0,.5))}
.big{position:absolute;left:0;right:0;text-align:center;font:900 170px/1.1 V;filter:drop-shadow(0 10px 30px rgba(0,0,0,.5))}
.lt{direction:ltr;unicode-bidi:isolate;font-family:I}
#scenes .sc>*{margin-top:110px}
'''
BASE={'fa':dict(cls='',d='۰۱۲۳۴۵۶۷۸۹',logo='logo-fa.png',name='FARSI',h='@wegweiser_farsi',url='wegweiser-news.de/fa',ig='@wegweiser_farsi',tk='@wegweiser_farsi'),
 'ku':dict(cls='ku',d='٠١٢٣٤٥٦٧٨٩',logo='logo-ku.png',name='KURDI',h='@wegweiser_kurdi',url='wegweiser-news.de/ku',ig='@wegweiser_kurdi',tk='@wegweiser_kurdi')}
LT=lambda s:f'<span class="lt">{s}</span>'
G=lambda s:f'<span class="g">{s}</span>'

TX={
 'fa':dict(h1=[G('۵'),'سال','آلمانی؟'],p1='<b style="color:#7a1010">۳ اشتباه</b> درباره‌ی پاسپورت',
  h2=['همه‌ی','مطالب',G('کامل')],s2='توی پیج و سایت ما',
  sc=[('n',1,'اشتباه '+G('اول'),'5 Jahre rechtmäßig',[('✕','red','فقط ۵ سال اینجا بودن'),('✓','grn','۵ سال اقامت قانونی'),('✕','red','سال‌های دولدونگ حساب نیست')]),
      ('h',0,'پناهنده '+G('هستی؟'),'§ 55 Abs. 3 AsylG',[('⭐','gld','زمان پرونده‌ی پناهندگی هم حسابه')]),
      ('n',2,'اشتباه '+G('دوم'),'A2 ✕   B1 ✓',[('A2','red','کافی نیست'),('B1','grn','حداقل لازمه'),('✓','grn',LT('Einbürgerungstest'))]),
      ('n',3,'اشتباه '+G('سوم'),'§ 10 Abs. 1 Nr. 2',[('✕','red',LT('§ 25 Abs. 3')),('✕','red',LT('§ 24')),('✕','red','اقامت تحصیلی')]),
      ('h',0,'راه '+G('بازه'),'',[('✓','grn',LT('§ 25 Abs. 2')),('✓','grn',LT('§ 25a · § 25b')),('✓','grn','اقامت دائم')]),
      ('h',0,LT('Jobcenter')+G('؟'),'',[('✕','red','معمولاً رد میشی'),('20/24','gld','ماه کار تمام‌وقت = استثنا')]),
      ('h',0,'بیماری یا '+G('معلولیت؟'),'§ 10 Abs. 6 StAG',[('✓','grn','معافیت از زبان و تست ممکنه')])],
  b9s='اقامتت چیه و چند ساله آلمانی؟',b9='توی کامنت 👇',f10='فالو یادت نره ♥'),
 'ku':dict(h1=[G('٥'),'ساڵە','لێرەیت؟'],p1='<b style="color:#7a1010">٣ هەڵە</b> دەربارەی پاسپۆرت',
  h2=['هەموو','بابەتەکان',G('بە تەواوی')],s2='لە پەیج و ماڵپەڕەکەمان',
  sc=[('n',1,'هەڵەی '+G('یەکەم'),'5 Jahre rechtmäßig',[('✕','red','تەنها ٥ ساڵ لێرە بوون'),('✓','grn','٥ ساڵ ئیقامەی یاسایی'),('✕','red','ساڵەکانی دولدونگ حساب نین')]),
      ('h',0,'پەنابەریت '+G('وەرگرتووە؟'),'§ 55 Abs. 3 AsylG',[('⭐','gld','کاتی دۆسیەی پەنابەریش حسابە')]),
      ('n',2,'هەڵەی '+G('دووەم'),'A2 ✕   B1 ✓',[('A2','red','بەس نییە'),('B1','grn','لانیکەم پێویستە'),('✓','grn',LT('Einbürgerungstest'))]),
      ('n',3,'هەڵەی '+G('سێیەم'),'§ 10 Abs. 1 Nr. 2',[('✕','red',LT('§ 25 Abs. 3')),('✕','red',LT('§ 24')),('✕','red','ئیقامەی خوێندن')]),
      ('h',0,'ڕێگا '+G('کراوەیە'),'',[('✓','grn',LT('§ 25 Abs. 2')),('✓','grn',LT('§ 25a · § 25b')),('✓','grn','ئیقامەی هەمیشەیی')]),
      ('h',0,LT('Jobcenter')+G('؟'),'',[('✕','red','زۆر جار ڕەت دەکرێیتەوە'),('20/24','gld','مانگ کاری تەواو = ڕێگەپێدان')]),
      ('h',0,'نەخۆشی یان '+G('کەمئەندامی؟'),'§ 10 Abs. 6 StAG',[('✓','grn','لەوانەیە لە زمان و تاقیکردنەوە ببووردرێیت')])],
  b9s='ئیقامەکەت چییە و چەند ساڵە لێرەیت؟',b9='لە کۆمێنت 👇',f10='فۆڵۆ لە بیر نەکەیت ♥'),
}
def W(ws): return ' '.join(f'<span class="w">{w}</span>' for w in ws)
def rows(rs,ts,top=800):
    o=''
    for i,(k,cl,tx) in enumerate(rs):
        sm=' sm' if len(k)>5 else ''
        o+=f' <div class="row" style="top:{top+i*165}px" data-t="{ts[i]}" data-a="rise"><span class="k {cl}{sm}">{k}</span><span class="tx">{tx}</span></div>\n'
    return o
def page(lang,tt,TM):
    c=BASE[lang]; S=[]; X=TX[lang]
    S.append(f"""<div class="sc" id="s1">
 <div class="hl" style="top:330px;font-size:130px">{W(X['h1'])}</div>
 <div class="big" style="top:560px;font-size:240px" data-t="0.5" data-a="pop">🇩🇪</div>
 <div class="pill" style="top:960px;font-size:58px" data-t="{TM['s1p']}" data-a="pillx">{X['p1']}</div>
 <div class="pz2" style="top:1110px;font-size:64px" data-t="{TM['s1s']}" data-a="pop">§ 10 StAG</div>
</div>""")
    S.append(f"""<div class="sc" id="s2">
 <div class="hl" style="top:400px;font-size:84px">{W(X['h2'])}</div>
 <div class="de" style="top:640px;direction:rtl;font:700 56px V" data-t="0.8" data-a="pop">{X['s2']}</div>
 <div class="ar adr" style="top:780px" data-t="1.4" data-a="rise"><i>WEB</i>{c['url']}</div>
 <div class="ar adr" style="top:930px" data-t="2.0" data-a="rise"><i>IG</i>{c['ig']}</div>
 <div class="ar adr" style="top:1080px" data-t="2.6" data-a="rise"><i>TT</i>{c['tk']}</div>
</div>""")
    for k,(kind,num,ttl,pz,rs) in enumerate(X['sc']):
        top=800 if pz else 680
        nb=f'<div class="num" style="top:340px">{c["d"][num]}</div>' if kind=='n' else ''
        ht=510 if kind=='n' else 420
        pzh=f'<div class="pz2" style="top:{ht+150}px" data-t="0.4" data-a="pop">{pz}</div>' if pz else ''
        S.append(f"""<div class="sc" id="s{3+k}">{nb}
 <div class="hl" style="top:{ht}px;font-size:88px">{ttl}</div>
 {pzh}
{rows(rs,TM['g'][k],top=top if kind=='n' else top-60)}</div>""")
    S.append(f"""<div class="sc" id="s10">
 <div class="bub" style="top:560px" data-t="0.3" data-a="pop"><small>{X['b9s']}</small><b style="font:900 82px V">{X['b9']}</b></div>
 <div class="ok" style="top:1060px;left:50%;font-size:64px" data-t="{TM['f10']}" data-a="pillx">{X['f10']}</div>
</div>""")
    body=f'''</style></head><body class="{c['cls']}{' tt' if tt else ''}"><div id="st">
<div id="bg"></div><div id="rays"></div><div id="glow"></div><div id="floor"></div><div id="stars"></div><img id="wm" src="{c['logo']}"><div id="scenes">
{chr(10).join(S)}
</div><div id="ft"><div class="q">Quelle: § 10 StAG · § 55 Abs. 3 AsylG</div><div class="ad">{c['url']}</div><div class="ad" style="margin-top:4px">IG {c['ig']} · TikTok {c['tk']}</div></div><div id="nb"><img src="{c['logo']}"><div class="t">WEGWEISER<span>{c['name']}</span></div><div class="h">{c['h']}</div></div><div id="vig"></div><div class="flash" id="flash"></div></div>'''
    js=open('k254-ku.html').read().split('<script>')[1]
    js=re.sub(r'window\.SC=\[\[.*?\]\];',f"window.SC={TM['SC']};",js)
    js=js.replace("    if(i===10){ $('#url').style.display=TT?'none':''; }\n","").replace("    if(i===11){ $('#lg').style.opacity=TT?0:eo((t-1.5)/0.6); }\n","")
    js=js.replace("  $('#flash').style.opacity=fl;","  $('#flash').style.opacity=fl; $('#wm').style.transform=`rotate(${Math.sin(T0*0.3)*4}deg) scale(${1+Math.sin(T0*0.5)*0.02})`;")
    return head+extra+body+'<script>'+js
TIM={
 'fa':dict(SC=[[0,5.48],[5.48,11.4],[11.4,20.3],[20.3,26.3],[26.3,34.3],[34.3,47.68],[47.68,55.36],[55.36,63.94],[63.94,69.6],[69.6,76.3]],
   s1p=3.4,s1s=4.2,f10=4.2,g=[[1.5,3.6,6.7],[2.6],[1.4,4.7,6.3],[3.8,6.0,8.0],[0.6,2.4,5.5],[3.4,4.8],[2.3]]),
 'ku':dict(SC=[[0,5.6],[5.6,13.1],[13.1,21.0],[21.0,27.0],[27.0,35.2],[35.2,49.5],[49.5,57.6],[57.6,66.6],[66.6,71.4],[71.4,77.75]],
   s1p=3.8,s1s=4.6,f10=4.3,g=[[1.0,3.6,5.3],[3.2],[0.9,4.7,6.4],[4.1,6.4,8.6],[0.6,2.4,5.7],[4.3,5.6],[2.3]]),
}

def run(lang):
    for tt in (0,1):
        open(f"k10s-{lang}{'-tt' if tt else ''}.html",'w').write(page(lang,tt,TIM[lang]))
if __name__=='__main__':
    for l in sys.argv[1:]: run(l)
