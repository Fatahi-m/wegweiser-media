# 4 kinds of Duldung (§§ 60a-60d) and which one leads to a residence permit (fa, user's own AI Studio voice; IG + TikTok)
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
 'fa':dict(h1=['دولدونگ','داری؟'],p1='<b style="color:#7a1010">۳ از ۴</b> نوعش راه اقامت داره',h2=['همه‌ی','مطالب',G('کامل')],s2='توی پیج و سایت ما',
  g4=[('دولدونگ '+G('معمولی'),'§ 60a',[('⏸','gld','اخراج فعلاً متوقف شده'),('۶ سال','grn','کار + زبان آلمانی'),('۴ سال','grn','با بچه‌ی زیر ۱۸ سال'),('➜','gld','اقامت '+LT('§ 25b'))]),
      ('هویت '+G('نامشخص'),'§ 60b',[('✕','red','اجازه‌ی کار نداری'),('✕','red','این زمان برای اقامت حساب نمیشه')]),
      ('دولدونگ '+G('آموزشی'),'§ 60c',[('🎓','gld',LT('Ausbildung')+' رو تموم کن'),('۲ سال','grn','اقامت کاری '+LT('§ 19d'))]),
      ('دولدونگ '+G('کاری'),'§ 60d',[('۲۰۲۲','gld','ورود تا آخر این سال'),('۱۲ ماه','grn','دولدونگ داشته باشی'),('۱۲ ماه','grn','کار، هفته‌ای ۲۰ ساعت')])],
  h7=['خبر',G('خوب')],b7='۳۰ ماه',r7=[('€','grn','خرج از درآمد خودت'),('A2','grn','زبان آلمانی')],
  h8=['فقط','یکی','راهش',G('بسته‌ست')],r8=[('60a','grn','راه به '+LT('§ 25b')),('60b','red','اول هویتت روشن بشه'),('60c','grn','راه به '+LT('§ 19d')),('60d','grn','راه به '+LT('§ 25b Abs. 6'))],
  h9=['دولدونگِ','تو','کدومه؟'],b9s='بنویس تا بگم راه اقامتت چیه',b9='توی کامنت 👇',f10='فالو یادت نره ♥'),
 'ku':dict(h1=['دولدونگت','هەیە؟'],p1='<b style="color:#7a1010">٣ لە ٤</b> جۆری ڕێگای ئیقامەی هەیە',h2=['هەموو','بابەتەکان',G('بە تەواوی')],s2='لە پەیج و ماڵپەڕەکەمان',
  g4=[('دولدونگی '+G('ئاسایی'),'§ 60a',[('⏸','gld','دیپۆرتکردن ڕاگیراوە'),('٦ ساڵ','grn','کار + زمانی ئەڵمانی'),('٤ ساڵ','grn','لەگەڵ منداڵی خوار ١٨ ساڵ'),('➜','gld','ئیقامەی '+LT('§ 25b'))]),
      ('ناسنامەی '+G('نادیار'),'§ 60b',[('✕','red','مۆڵەتی کارت نییە'),('✕','red','ئەم ماوەیە بۆ ئیقامە حساب ناکرێت')]),
      ('دولدونگی '+G('خوێندن'),'§ 60c',[('🎓','gld',LT('Ausbildung')+' تەواو بکە'),('٢ ساڵ','grn','ئیقامەی کار '+LT('§ 19d'))]),
      ('دولدونگی '+G('کار'),'§ 60d',[('٢٠٢٢','gld','هاتن تا کۆتایی ئەم ساڵە'),('١٢ مانگ','grn','دولدونگت هەبێت'),('١٢ مانگ','grn','کار، هەفتانە ٢٠ سەعات')])],
  h7=['هەواڵی',G('خۆش')],b7='٣٠ مانگ',r7=[('€','grn','خەرجی خۆت بدەیت'),('A2','grn','زمانی ئەڵمانی')],
  h8=['تەنها','یەکیان','ڕێگاکەی',G('داخراوە')],r8=[('60a','grn','ڕێگا بۆ '+LT('§ 25b')),('60b','red','سەرەتا ناسنامە ڕوون بکەرەوە'),('60c','grn','ڕێگا بۆ '+LT('§ 19d')),('60d','grn','ڕێگا بۆ '+LT('§ 25b Abs. 6'))],
  h9=['دولدونگی','تۆ','کامیانە؟'],b9s='بنووسە تا پێت بڵێم ڕێگای ئیقامەکەت چییە',b9='لە کۆمێنت 👇',f10='فۆڵۆ لە بیر نەکەیت ♥'),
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
 <div class="hl" style="top:330px;font-size:130px">{W(X['h1'])}</div>
 <div class="card" style="left:160px;top:600px" data-t="0.4" data-a="card"><div class="top"><span class="d">D</span><span class="tt">BESCHEINIGUNG<small>AUSSETZUNG DER ABSCHIEBUNG</small></span><span class="chp"></span></div><div class="ph2"><svg viewBox="0 0 60 76"><circle cx="30" cy="27" r="13"/><path d="M6 76c0-15 11-25 24-25s24 10 24 25z"/></svg></div><div class="f" style="top:130px">NAME</div><div class="v" style="top:156px">MUSTERMANN</div><div class="f" style="top:220px">ART</div><div class="v" style="top:246px;font-size:34px">DULDUNG</div><div class="pz" style="font-size:40px;top:318px;color:#b91c1c">KEIN AUFENTHALTSTITEL</div><div class="ms">MUSTER</div></div>
 <div class="pill" style="top:1150px;font-size:58px" data-t="{TM['s1p']}" data-a="pillx">{X['p1']}</div>
 <div class="pz2" style="top:1290px;font-size:52px" data-t="{TM['s1s']}" data-a="pop">§ 60a · 60b · 60c · 60d</div>
</div>''')
    S.append(f'''<div class="sc" id="s2">
 <div class="hl" style="top:400px;font-size:84px">{W(X['h2'])}</div>
 <div class="de" style="top:640px;direction:rtl;font:700 56px V" data-t="0.8" data-a="pop">{X['s2']}</div>
 <div class="ar adr" style="top:780px" data-t="1.4" data-a="rise"><i>WEB</i>{c['url']}</div>
 <div class="ar adr" style="top:930px" data-t="2.0" data-a="rise"><i>IG</i>{c['ig']}</div>
 <div class="ar adr" style="top:1080px" data-t="2.6" data-a="rise"><i>TT</i>{c['tk']}</div>
</div>''')
    G4=X['g4']
    for gi,(ttl,pz,rs) in enumerate(G4):
        S.append(f'''<div class="sc" id="s{3+gi}"><div class="num" style="top:340px">{c['d'][gi+1]}</div>
 <div class="hl" style="top:510px;font-size:88px">{ttl}</div>
 <div class="pz2" style="top:660px" data-t="0.4" data-a="pop">{pz}</div>
{rows(rs,TM['g'][gi])}</div>''')
    S.append(f'''<div class="sc" id="s7">
 <div class="hl" style="top:360px;font-size:96px">{W(X['h7'])}</div>
 <div class="big" style="top:520px" data-t="{TM['s7b']}" data-a="pop">{G(X['b7'])}</div>
 <div class="pz2" style="top:740px" data-t="{TM['s7p']}" data-a="pop">§ 60d ➜ § 25b Abs. 6</div>
{rows(X['r7'],TM['s7r'],top=900)}</div>''')
    S.append(f'''<div class="sc" id="s8">
 <div class="hl" style="top:380px;font-size:86px">{W(X['h8'])}</div>
{rows(X['r8'],TM['s8r'],top=640)}</div>''')
    S.append(f'''<div class="sc" id="s9">
 <div class="hl" style="top:430px;font-size:92px">{W(X['h9'])}</div>
 <div class="bub" style="top:800px" data-t="{TM['b9']}" data-a="pop"><small>{X['b9s']}</small><b style="font:900 82px V">{X['b9']}</b></div>
</div>''')
    S.append(f'''<div class="sc" id="s10">
 <div class="ok" style="top:620px;left:50%;font-size:64px" data-t="0.1" data-a="pillx">{X['f10']}</div>
 <div class="url adr" style="top:860px;font-size:60px" data-t="0.4" data-a="pop">{c['url']}</div>
</div>''')
    body=f'''</style></head><body class="{c['cls']}{' tt' if tt else ''}"><div id="st">
<div id="bg"></div><div id="rays"></div><div id="glow"></div><div id="floor"></div><div id="stars"></div><img id="wm" src="{c['logo']}"><div id="scenes">
{chr(10).join(S)}
</div><div id="ft"><div class="q">Quelle: §§ 60a–60d, 25b, 19d AufenthG</div><div class="ad">{c['url']}</div><div class="ad" style="margin-top:4px">IG {c['ig']} · TikTok {c['tk']}</div></div><div id="nb"><img src="{c['logo']}"><div class="t">WEGWEISER<span>{c['name']}</span></div><div class="h">{c['h']}</div></div><div id="vig"></div><div class="flash" id="flash"></div></div>'''
    js=open('k254-ku.html').read().split('<script>')[1]
    js=re.sub(r'window\.SC=\[\[.*?\]\];',f"window.SC={TM['SC']};",js)
    js=js.replace("    if(i===10){ $('#url').style.display=TT?'none':''; }\n","").replace("    if(i===11){ $('#lg').style.opacity=TT?0:eo((t-1.5)/0.6); }\n","")
    js=js.replace("  $('#flash').style.opacity=fl;","  $('#flash').style.opacity=fl; $('#wm').style.transform=`rotate(${Math.sin(T0*0.3)*4}deg) scale(${1+Math.sin(T0*0.5)*0.02})`;")
    return head+extra+body+'<script>'+js
TIM={'ku':dict(SC=[[0,4.73],[4.73,10.94],[10.94,26.9],[26.9,38.0],[38.0,47.1],[47.1,58.9],[58.9,68.7],[68.7,73.9],[73.9,78.8],[78.8,80.78]],
   s1p=2.0,s1s=3.4,g=[[4.6,7.5,10.5,13.5],[4.0,7.5],[3.2,6.5],[4.6,6.4,8.6]],s7b=0.6,s7p=2.0,s7r=[5.0,7.0],s8r=[0.6,1.5,2.4,3.3],b9=1.6),
 'fa':dict(SC=[[0,4.95],[4.95,10.82],[10.82,27.69],[27.69,39.9],[39.9,49.85],[49.85,63.46],[63.46,74.2],[74.2,79.58],[79.58,84.2],[84.2,86.16]],
   s1p=2.2,s1s=3.8,g=[[5.0,10.5,12.5,14.5],[5.6,8.0],[3.2,6.0],[4.5,7.6,10.0]],s7b=0.8,s7p=2.2,s7r=[5.1,7.5],s8r=[0.6,1.5,2.4,3.3],b9=1.6)}
for lang in sys.argv[1:] or ['fa','ku']:
    for tt in (0,1):
        open(f"k60d-{lang}{'-tt' if tt else ''}.html",'w').write(page(lang,tt,TIM[lang]))
print('ok')
