# Einbürgerung without home passport (identity, BVerwG 1 C 36.19), fa/ku, IG + TikTok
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
 'fa':dict(h1=['پناهنده‌ی',G('سیاسی؟')],p1='<b style="color:#7a1010">بدون پاسپورت</b> کشور خودت',pzs='Einbürgerung',big='🛂',
  h2=['همه‌ی','مطالب',G('کامل')],s2='توی پیج و سایت ما',
  sc=[('h',0,'هویت باید '+G('روشن باشه'),'§ 10 Abs. 1 StAG',[('§','gld',LT('Bundesverwaltungsgericht')),('1→4','grn','مرحله‌به‌مرحله')]),
      ('n',1,'مرحله‌ی '+G('اول'),'Pass · Ausweis',[('✓','grn','پاسپورت یا کارت ملی'),('⭐','gld','پناهنده‌ای؟ سفارت لازم نیست')]),
      ('n',2,'مرحله‌ی '+G('دوم'),'Amtliche Dokumente',[('✓','grn','شناسنامه'),('✓','grn','گواهینامه'),('✓','grn','کارت سربازی')]),
      ('n',3,'مرحله‌ی '+G('سوم'),'Nichtamtliche Dokumente',[('✓','grn','مدرک تحصیلی'),('✓','grn','سند ازدواج')]),
      ('n',4,'مرحله‌ی '+G('آخر'),'Zeugen · eigene Angaben',[('✓','grn','شاهد'),('✓','gld','حرف خودت، همیشه یکسان')]),
      ('h',0,'تابعیت '+G('دوگانه'),'seit 27.06.2024',[('✓','grn','مجازه'),('✓','grn','تابعیت قبلی می‌مونه')]),
      ('h',0,LT('subsidiärer Schutz')+G('؟'),'',[('⚠','red','معمولاً پاسپورت می‌خوان'),('✓','grn','مگه اینکه ممکن نباشه')]),
      ('h',0,G('نکته'),'',[('!','gld','اصل مدارک رو نگه دار'),('!','gld','اسمت همه‌جا یکسان')])],
  b9s='تو کدوم مدرک رو داری؟',b9='توی کامنت 👇',f10='فالو یادت نره ♥'),
 'ku':dict(h1=['پەنابەری',G('سیاسیت؟')],p1='<b style="color:#7a1010">بێ پاسپۆرتی</b> وڵاتەکەت',pzs='Einbürgerung',big='🛂',
  h2=['هەموو','بابەتەکان',G('بە تەواوی')],s2='لە پەیج و ماڵپەڕەکەمان',
  sc=[('h',0,'ناسنامە دەبێت '+G('ڕوون بێت'),'§ 10 Abs. 1 StAG',[('§','gld',LT('Bundesverwaltungsgericht')),('1→4','grn','قۆناغ بە قۆناغ')]),
      ('n',1,'قۆناغی '+G('یەکەم'),'Pass · Ausweis',[('✓','grn','پاسپۆرت یان کارتی نیشتمانی'),('⭐','gld','پەنابەریت؟ باڵیۆزخانە پێویست نییە')]),
      ('n',2,'قۆناغی '+G('دووەم'),'Amtliche Dokumente',[('✓','grn','ناسنامەی باری کەسی'),('✓','grn','مۆڵەتی شۆفێری'),('✓','grn','کارتی سەربازی')]),
      ('n',3,'قۆناغی '+G('سێیەم'),'Nichtamtliche Dokumente',[('✓','grn','بڕوانامەی خوێندن'),('✓','grn','گرێبەستی هاوسەرگیری')]),
      ('n',4,'دوا '+G('قۆناغ'),'Zeugen · eigene Angaben',[('✓','grn','شایەت'),('✓','gld','قسەی خۆت، هەمیشە وەک یەک')]),
      ('h',0,'دوو '+G('ڕەگەزنامەیی'),'seit 27.06.2024',[('✓','grn','ڕێگەپێدراوە'),('✓','grn','ڕەگەزنامەی پێشوو دەمێنێت')]),
      ('h',0,LT('subsidiärer Schutz')+G('؟'),'',[('⚠','red','زۆربەی جار پاسپۆرت داوا دەکەن'),('✓','grn','مەگەر بۆت نەکرێت')]),
      ('h',0,G('خاڵی گرنگ'),'',[('!','gld','ئەسڵی بەڵگەکان بپارێزە'),('!','gld','ناوت هەموو شوێنێک وەک یەک')])],
  b9s='تۆ کام بەڵگەت هەیە؟',b9='لە کۆمێنت 👇',f10='فۆڵۆ لە بیر نەکەیت ♥'),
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
 <div class="hl" style="top:330px;font-size:100px;white-space:nowrap">{W(X['h1'])}</div>
 <div class="big" style="top:520px;font-size:240px" data-t="0.5" data-a="pop">{X['big']}</div>
 <div class="pill" style="top:960px;font-size:58px" data-t="{TM['s1p']}" data-a="pillx">{X['p1']}</div>
 <div class="pz2" style="top:1110px;font-size:64px" data-t="{TM['s1s']}" data-a="pop">{X['pzs']}</div>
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
    S.append(f"""<div class="sc" id="s{3+len(X['sc'])}">
 <div class="bub" style="top:560px" data-t="0.3" data-a="pop"><small>{X['b9s']}</small><b style="font:900 82px V">{X['b9']}</b></div>
 <div class="ok" style="top:1060px;left:50%;font-size:64px" data-t="{TM['f10']}" data-a="pillx">{X['f10']}</div>
</div>""")
    body=f'''</style></head><body class="{c['cls']}{' tt' if tt else ''}"><div id="st">
<div id="bg"></div><div id="rays"></div><div id="glow"></div><div id="floor"></div><div id="stars"></div><img id="wm" src="{c['logo']}"><div id="scenes">
{chr(10).join(S)}
</div><div id="ft"><div class="q">Quelle: § 10 StAG · BVerwG 1 C 36.19</div><div class="ad">{c['url']}</div><div class="ad" style="margin-top:4px">IG {c['ig']} · TikTok {c['tk']}</div></div><div id="nb"><img src="{c['logo']}"><div class="t">WEGWEISER<span>{c['name']}</span></div><div class="h">{c['h']}</div></div><div id="vig"></div><div class="flash" id="flash"></div></div>'''
    js=open('k254-ku.html').read().split('<script>')[1]
    js=re.sub(r'window\.SC=\[\[.*?\]\];',f"window.SC={TM['SC']};",js)
    js=js.replace("    if(i===10){ $('#url').style.display=TT?'none':''; }\n","").replace("    if(i===11){ $('#lg').style.opacity=TT?0:eo((t-1.5)/0.6); }\n","")
    js=js.replace("  $('#flash').style.opacity=fl;","  $('#flash').style.opacity=fl; $('#wm').style.transform=`rotate(${Math.sin(T0*0.3)*4}deg) scale(${1+Math.sin(T0*0.5)*0.02})`;")
    return head+extra+body+'<script>'+js
TIM={
 'fa':dict(SC=[[0,8.5],[8.5,15.6],[15.6,24.1],[24.1,34.0],[34.0,40.7],[40.7,46.7],[46.7,55.4],[55.4,63.4],[63.4,71.6],[71.6,76.8],[76.8,81.3]],
   s1p=2.0,s1s=4.1,f10=2.7,g=[[3.9,6.4],[1.3,4.6],[3.5,4.5,5.4],[3.3,4.7],[3.7,4.8],[4.4,5.7],[3.5,5.6],[0.6,3.0]]),
 'ku':dict(SC=[[0,7.8],[7.8,13.5],[13.5,20.1],[20.1,28.8],[28.8,35.7],[35.7,41.0],[41.0,47.7],[47.7,54.8],[54.8,62.35],[62.35,67.8],[67.8,72.85]],
   s1p=2.7,s1s=4.1,f10=2.9,g=[[3.1,5.3],[0.9,3.6],[3.2,4.4,5.8],[2.8,3.9],[2.6,3.4],[4.2,4.9],[3.2,5.4],[0.4,3.3]]),
}
def run(lang):
    for tt in (0,1):
        open(f"kpass-{lang}{'-tt' if tt else ''}.html",'w').write(page(lang,tt,TIM[lang]))
if __name__=='__main__':
    for l in sys.argv[1:]: run(l)
