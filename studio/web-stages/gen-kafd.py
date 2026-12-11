# AfD Ministerpräsident in Sachsen-Anhalt (08.12.2026): plans and real power, fa/ku, IG + TikTok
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
 'fa':dict(h1=['اولین',G('نخست‌وزیر'),LT('AfD')],p1='توی '+LT('Sachsen-Anhalt')+' زندگی می‌کنی؟',pzs='Ministerpräsident',big='🗳️',
  h2=['همه‌ی','مطالب',G('کامل')],s2='توی پیج و سایت ما',
  sc=[('h',0,'انتخابات '+G('۸ دسامبر'),'Landtag Sachsen-Anhalt',[('۴۴','gld',LT('Ulrich Siegmund')+' · ۴۴ رأی'),('۳۹/۸۳','red','کرسی‌های '+LT('AfD')),('✗','red','اکثریت نداره')]),
      ('h',0,'برنامه‌هاش '+G('چیه؟'),'',[('۱','red','دیپورت بیشتر + '+LT('Abschiebehaft')),('۲','red','کار اجباری برای '+LT('AsylbLG')),('€↓','red','قبول نکنی؟ پول کمتر')]),
      ('h',0,'برنامه‌هاش '+G('چیه؟'),'',[('۳','red','کمپ دولتی، نه خونه‌ی شخصی'),('۴','red','کلاس جدا برای بچه‌ها')]),
      ('h',0,'چقدر '+G('قدرت داره؟'),'',[('§','gld','قانون اقامت: فدرال و اروپا'),('✗','red','ایالت نمی‌تونه عوضش کنه'),('✓','grn','اقامتت باطل نمیشه')]),
      ('h',0,'ولی '+G('نفوذ داره'),'',[('!','gld','روی اجرای قانون'),('!','gld',LT('Ausländerbehörde')+' · دیپورت · کمپ'),('🗳','grn','قانون جدید؟ رأی حزب‌های دیگه')]),
      ('h',0,LT('Duldung')+' '+G('داری؟'),'',[('→','gld','الان دنبال اقامت باش'),('§','grn',LT('§ 25b AufenthG')),('✓','grn','مدارکت رو کامل نگه دار')])],
  b9s='تو توی کدوم ایالت زندگی می‌کنی؟',b9='توی کامنت 👇',f10='فالو یادت نره ♥'),
 'ku':dict(h1f=78,h1=['یەکەم',G('سەرۆک وەزیران'),LT('AfD')],p1='لە '+LT('Sachsen-Anhalt')+' دەژیت؟',pzs='Ministerpräsident',big='🗳️',
  h2=['هەموو','بابەتەکان',G('بە تەواوی')],s2='لە پەیج و ماڵپەڕەکەمان',
  sc=[('h',0,'هەڵبژاردنی '+G('٨ی دیسەمبەر'),'Landtag Sachsen-Anhalt',[('٤٤','gld',LT('Ulrich Siegmund')+' · ٤٤ دەنگ'),('٣٩/٨٣','red','کورسییەکانی '+LT('AfD')),('✗','red','زۆرینەی نییە')]),
      ('h',0,'بەرنامەکانی '+G('چییە؟'),'',[('١','red','دیپۆرتی زیاتر + '+LT('Abschiebehaft')),('٢','red','کاری ناچاری بۆ '+LT('AsylbLG')),('€↓','red','قبووڵ نەکەیت؟ پارەی کەمتر')]),
      ('h',0,'بەرنامەکانی '+G('چییە؟'),'',[('٣','red','کەمپی دەوڵەتی، نەک ماڵی تایبەت'),('٤','red','پۆلی جیا بۆ منداڵان')]),
      ('h',0,'چەند '+G('دەسەڵاتی هەیە؟'),'',[('§','gld','یاسای ئیقامە: فیدراڵی و ئەوروپی'),('✗','red','ویلایەت ناتوانێت بیگۆڕێت'),('✓','grn','ئیقامەکەت بەتاڵ نابێتەوە')]),
      ('h',0,'بەڵام '+G('کاریگەری هەیە'),'',[('!','gld','لەسەر جێبەجێکردنی یاسا'),('!','gld',LT('Ausländerbehörde')+' · دیپۆرت · کەمپ'),('🗳','grn','یاسای نوێ؟ دەنگی پارتەکانی تر')]),
      ('h',0,LT('Duldung')+' '+G('ت هەیە؟'),'',[('→','gld','ئێستا بەدوای ئیقامەدا بگەڕێ'),('§','grn',LT('§ 25b AufenthG')),('✓','grn','بەڵگەکانت تەواو بپارێزە')])],
  b9s='تۆ لە کام ویلایەت دەژیت؟',b9='لە کۆمێنت 👇',f10='فۆڵۆ لە بیر نەکەیت ♥'),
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
 <div class="hl" style="top:330px;font-size:100px;white-space:nowrap;font-size:{X.get('h1f',100)}px">{W(X['h1'])}</div>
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
</div><div id="ft"><div class="q">Quelle: Landtag Sachsen-Anhalt 08.12.2026 · ZDFheute</div><div class="ad">{c['url']}</div><div class="ad" style="margin-top:4px">IG {c['ig']} · TikTok {c['tk']}</div></div><div id="nb"><img src="{c['logo']}"><div class="t">WEGWEISER<span>{c['name']}</span></div><div class="h">{c['h']}</div></div><div id="vig"></div><div class="flash" id="flash"></div></div>'''
    js=open('k254-ku.html').read().split('<script>')[1]
    js=re.sub(r'window\.SC=\[\[.*?\]\];',f"window.SC={TM['SC']};",js)
    js=js.replace("    if(i===10){ $('#url').style.display=TT?'none':''; }\n","").replace("    if(i===11){ $('#lg').style.opacity=TT?0:eo((t-1.5)/0.6); }\n","")
    js=js.replace("  $('#flash').style.opacity=fl;","  $('#flash').style.opacity=fl; $('#wm').style.transform=`rotate(${Math.sin(T0*0.3)*4}deg) scale(${1+Math.sin(T0*0.5)*0.02})`;")
    return head+extra+body+'<script>'+js
TIM=lambda END:{
 'fa':dict(SC=[[0,9.0],[9.0,15.6],[15.6,28.1],[28.1,42.9],[42.9,52.0],[52.0,63.7],[63.7,73.8],[73.8,81.4],[81.4,END]],
   s1p=5.2,s1s=2.4,f10=3.0,g=[[3.9,8.4,10.9],[3.1,7.5,12.5],[0.3,4.8],[2.1,5.5,9.1],[0.4,2.8,6.5],[0.4,3.8,5.7]]),
 'ku':dict(SC=[[0,8.0],[8.0,13.7],[13.7,25.0],[25.0,38.6],[38.6,47.0],[47.0,58.4],[58.4,68.65],[68.65,76.85],[76.85,END]],
   s1p=4.6,s1s=2.0,f10=2.0,g=[[3.5,7.6,8.8],[2.3,6.5,11.2],[0.4,4.5],[2.4,5.0,8.6],[0.4,2.8,7.4],[0.3,3.8,5.8]]),
}
END=float(sys.argv[2]) if len(sys.argv)>2 else 90
def run(lang):
    for tt in (0,1):
        open(f"kafd-{lang}{'-tt' if tt else ''}.html",'w').write(page(lang,tt,TIM(END)[lang]))
if __name__=='__main__':
    run(sys.argv[1])
