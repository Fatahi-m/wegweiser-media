# From 1 January 2027: what gets more expensive (fuel, Deutschlandticket, Krankenkasse) + good news (Mindestlohn, Minijob); fa/ku, IG + TikTok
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
'''
BASE={'fa':dict(cls='',d='۰۱۲۳۴۵۶۷۸۹',logo='logo-fa.png',name='FARSI',h='@wegweiser_farsi',url='wegweiser-news.de/fa',ig='@wegweiser_farsi',tk='@wegweiser_farsi'),
 'ku':dict(cls='ku',d='٠١٢٣٤٥٦٧٨٩',logo='logo-ku.png',name='KURDI',h='@wegweiser_kurdi',url='wegweiser-news.de/ku',ig='@wegweiser_kurdi',tk='@wegweiser_kurdi')}
LT=lambda s:f'<span class="lt">{s}</span>'
G=lambda s:f'<span class="g">{s}</span>'

TX={
 'fa':dict(q='Quelle: Bundesregierung · BMG · Mindestlohnkommission',
  h1=['از',G('۱ ژانویه')],r1=[('⛽','red','بنزین و گازوئیل'),('🚆','red',LT('Deutschlandticket')),('🏥','red',LT('Krankenkasse'))],p1='ولی یه <b style="color:#14532d">خبر خوب</b> هم داریم 💶',
  h2=['همه‌ی','مطالب',G('کامل')],s2='توی پیج و سایت ما',
  g3=[('بنزین و '+G('گازوئیل'),'+17 Cent / Liter',[('اکتبر','gld','تخفیف مالیات شروع شد'),('۳۱.۱۲','red','تخفیف تموم میشه'),('+۱۷','red','سنت هر لیتر گرون‌تر')]),
      (G(LT('Deutschlandticket')),'63 € ➜ 66,80 €',[('۶۳ €','gld','تا آخر دسامبر'),('۶۶٫۸۰ €','red','از ژانویه'),('+۴۵ €','red','سالی بیشتر')]),
      (G(LT('Krankenkasse')),'Zusatzbeitrag ↑',[('↑','red','خیلی از بیمه‌ها گرون‌تر میشن'),('✉','red','دیگه جدا نامه نمیاد')])],
  h6=['خودت',G('چک کن')],r6=[('🔍','gld','سایت بیمه‌ت رو ببین'),('⇄','grn','تا آخر همون ماه عوضش کن'),('✓','grn','بیمه‌ی جدید بقیه‌ی کارها رو می‌کنه')],
  h7=['خبر',G('خوب')],b7=LT('14,60 €'),d7='حداقل دستمزد در ساعت',
  r8=[('+۳۰ €','grn','در ماه بیشتر می‌تونی دربیاری')],
  h9=['کدومش','بیشتر','فشار','میاره؟'],b9s='نظرت رو بنویس',b9='توی کامنت 👇',
  s10='برای کسی که ماشین یا بلیط داره بفرست ↗',f10='فالو یادت نره ♥'),
 'ku':dict(q='Quelle: Bundesregierung · BMG · Mindestlohnkommission',
  h1=['لە',G('یەکی جانیوەری')],r1=[('⛽','red','بەنزین و گازوایل'),('🚆','red',LT('Deutschlandticket')),('🏥','red',LT('Krankenkasse'))],p1='بەڵام <b style="color:#14532d">هەواڵێکی خۆش</b>یشمان هەیە 💶',
  h2=['هەموو','بابەتەکان',G('بە تەواوی')],s2='لە پەیج و ماڵپەڕەکەمان',
  g3=[('بەنزین و '+G('گازوایل'),'+17 Cent / Liter',[('ئۆکتۆبەر','gld','داشکاندنی باج دەستی پێکرد'),('٣١.١٢','red','داشکاندن تەواو دەبێت'),('+١٧','red','سەنت هەر لیترێک گرانتر')]),
      (G(LT('Deutschlandticket')),'63 € ➜ 66,80 €',[('٦٣ €','gld','تا کۆتایی دیسەمبەر'),('٦٦٫٨٠ €','red','لە جانیوەرییەوە'),('+٤٥ €','red','ساڵانە زیاتر')]),
      (G(LT('Krankenkasse')),'Zusatzbeitrag ↑',[('↑','red','زۆرێک لە بیمەکان گرانتر دەبن'),('✉','red','ئیتر نامە نایەت')])],
  h6=['خۆت',G('سەیر بکە')],r6=[('🔍','gld','ماڵپەڕی بیمەکەت ببینە'),('⇄','grn','تا کۆتایی هەمان مانگ بیگۆڕە'),('✓','grn','بیمەی نوێ باقی کارەکان دەکات')],
  h7=['هەواڵی',G('خۆش')],b7=LT('14,60 €'),d7='کەمترین کرێ لە سەعاتێکدا',
  r8=[('+٣٠ €','grn','مانگانە زیاتر دەتوانیت پەیدا بکەیت')],
  h9=['کامیان','زیاتر','فشارت','بۆ','دەهێنێت؟'],b9s='بۆچوونت بنووسە',b9='لە کۆمێنت 👇',
  s10='بۆ کەسێک بنێرە کە ئۆتۆمبێل یان بلیتی هەیە ↗',f10='فۆڵۆ لە بیر نەکەیت ♥'),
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
    S.append(f'''<div class="sc" id="s1">
 <div class="hl" style="top:330px;font-size:120px">{W(X['h1'])}</div>
{rows(X['r1'],TM['r1'],top=640)}
 <div class="pill" style="top:1180px;font-size:56px" data-t="{TM['s1p']}" data-a="pillx">{X['p1']}</div>
</div>''')
    S.append(f'''<div class="sc" id="s2">
 <div class="hl" style="top:400px;font-size:84px">{W(X['h2'])}</div>
 <div class="de" style="top:640px;direction:rtl;font:700 56px V" data-t="0.8" data-a="pop">{X['s2']}</div>
 <div class="ar adr" style="top:780px" data-t="1.4" data-a="rise"><i>WEB</i>{c['url']}</div>
 <div class="ar adr" style="top:930px" data-t="2.0" data-a="rise"><i>IG</i>{c['ig']}</div>
 <div class="ar adr" style="top:1080px" data-t="2.6" data-a="rise"><i>TT</i>{c['tk']}</div>
</div>''')
    for gi,(ttl,pz,rs) in enumerate(X['g3']):
        S.append(f'''<div class="sc" id="s{3+gi}"><div class="num" style="top:340px">{c['d'][gi+1]}</div>
 <div class="hl" style="top:510px;font-size:88px">{ttl}</div>
 <div class="pz2" style="top:660px" data-t="{TM['pz'][gi]}" data-a="pop">{pz}</div>
{rows(rs,TM['g'][gi])}</div>''')
    S.append(f'''<div class="sc" id="s6">
 <div class="hl" style="top:420px;font-size:96px">{W(X['h6'])}</div>
{rows(X['r6'],TM['r6'],top=680)}</div>''')
    S.append(f'''<div class="sc" id="s7">
 <div class="hl" style="top:360px;font-size:96px">{W(X['h7'])}</div>
 <div class="pz2" style="top:540px;font-size:56px" data-t="{TM['s7p']}" data-a="pop">Mindestlohn: 13,90 € ➜ 14,60 €</div>
 <div class="big" style="top:680px" data-t="{TM['s7b']}" data-a="pop">{G(X['b7'])}</div>
 <div class="de" style="top:900px;direction:rtl;font:700 56px V" data-t="{TM['s7d']}" data-a="pop">{X['d7']}</div>
</div>''')
    S.append(f'''<div class="sc" id="s8">
 <div class="hl" style="top:420px;font-size:110px"><span class="w">{LT('Minijob')}</span></div>
 <div class="pz2" style="top:620px;font-size:80px" data-t="0.8" data-a="pop">603 € ➜ 633 €</div>
{rows(X['r8'],TM['r8'],top=820)}</div>''')
    S.append(f'''<div class="sc" id="s9">
 <div class="hl" style="top:430px;font-size:92px">{W(X['h9'])}</div>
 <div class="bub" style="top:800px" data-t="{TM['b9']}" data-a="pop"><small>{X['b9s']}</small><b style="font:900 82px V">{X['b9']}</b></div>
</div>''')
    S.append(f'''<div class="sc" id="s10">
 <div class="de" style="top:440px;direction:rtl;font:700 54px V" data-t="0.2" data-a="pop">{X['s10']}</div>
 <div class="ok" style="top:620px;left:50%;font-size:64px" data-t="{TM['f10']}" data-a="pillx">{X['f10']}</div>
 <div class="url adr" style="top:860px;font-size:60px" data-t="{TM['f10']}" data-a="pop">{c['url']}</div>
</div>''')
    body=f'''</style></head><body class="{c['cls']}{' tt' if tt else ''}"><div id="st">
<div id="bg"></div><div id="rays"></div><div id="glow"></div><div id="floor"></div><div id="stars"></div><img id="wm" src="{c['logo']}"><div id="scenes">
{chr(10).join(S)}
</div><div id="ft"><div class="q">{X['q']}</div><div class="ad">{c['url']}</div><div class="ad" style="margin-top:4px">IG {c['ig']} · TikTok {c['tk']}</div></div><div id="nb"><img src="{c['logo']}"><div class="t">WEGWEISER<span>{c['name']}</span></div><div class="h">{c['h']}</div></div><div id="vig"></div><div class="flash" id="flash"></div></div>'''
    js=open('k254-ku.html').read().split('<script>')[1]
    js=re.sub(r'window\.SC=\[\[.*?\]\];',f"window.SC={TM['SC']};",js)
    js=js.replace("    if(i===10){ $('#url').style.display=TT?'none':''; }\n","").replace("    if(i===11){ $('#lg').style.opacity=TT?0:eo((t-1.5)/0.6); }\n","")
    js=js.replace("  $('#flash').style.opacity=fl;","  $('#flash').style.opacity=fl; $('#wm').style.transform=`rotate(${Math.sin(T0*0.3)*4}deg) scale(${1+Math.sin(T0*0.5)*0.02})`;")
    return head+extra+body+'<script>'+js
TIM={'ku':dict(SC=[[0,5.46],[5.46,12.34],[12.34,21.5],[21.5,30.83],[30.83,38.57],[38.57,47.54],[47.54,54.73],[54.73,59.79],[59.79,62.82],[62.82,68.32]],
   r1=[0.9,1.5,2.1],s1p=3.1,pz=[0.7,0.8,1.2],g=[[3.2,5.1,7.8],[3.1,4.6,7.3],[2.0,4.9]],r6=[1.0,2.4,6.5],s7p=1.8,s7b=4.5,s7d=6.2,r8=[3.4],b9=1.9,f10=3.3),
 'fa':dict(SC=[[0,4.9],[4.9,10.66],[10.66,19.76],[19.76,28.45],[28.45,39.87],[39.87,47.8],[47.8,52.7],[52.7,57.1],[57.1,60.9],[60.9,66.3]],
   r1=[0.6,1.2,1.8],s1p=2.9,pz=[0.6,0.6,0.6],g=[[2.6,4.8,6.6],[2.3,4.2,6.6],[2.3,6.0]],r6=[0.5,2.9,5.2],s7p=0.6,s7b=1.6,s7d=2.4,r8=[2.2],b9=1.4,f10=1.2)}
for lang in sys.argv[1:] or ['fa']:
    for tt in (0,1):
        open(f"k27j-{lang}{'-tt' if tt else ''}.html",'w').write(page(lang,tt,TIM[lang]))
print('ok')
