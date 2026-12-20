# Identität nur mit Pass? BVerwG 1 C 27.24, fa/ku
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
.shot{position:absolute;left:50%;top:430px;width:420px;height:720px;margin-left:-210px;border-radius:46px;overflow:hidden;border:10px solid #10131c;box-shadow:0 40px 90px rgba(0,0,0,.6),0 0 0 3px rgba(255,255,255,.25)}
.shot img{width:100%;display:block}
'''
BASE={'fa':dict(cls='',d='۰۱۲۳۴۵۶۷۸۹',logo='logo-fa.png',name='FARSI',h='@wegweiser_farsi',url='wegweiser-news.de/fa',ig='@wegweiser_farsi',tk='@wegweiser_farsi'),
 'ku':dict(cls='ku',d='٠١٢٣٤٥٦٧٨٩',logo='logo-ku.png',name='KURDI',h='@wegweiser_kurdi',url='wegweiser-news.de/ku',ig='@wegweiser_kurdi',tk='@wegweiser_kurdi')}
LT=lambda s:f'<span class="lt">{s}</span>'
G=lambda s:f'<span class="g">{s}</span>'

EB=LT('Einbürgerung');SS=LT('subsidiärer Schutz');DU=LT('Duldung')
TX={
 'fa':dict(h1=['فقط','با',G('پاسپورت؟')],p1='نصفش راسته، نصفش نه!',pzs='BVerwG · 1 C 27.24',big='🛂',
  h2=['همه‌ی','مطالب',G('کامل')],s2='توی پیج و سایت ما',
  sc=[('h',0,EB,'BVerwG · 18.12.2025',[('۱','gld','اول: پاسپورت'),('۲','grn','مدرک دیگه: فقط اگه پاسپورت نشه'),('✓','grn','بدون پاسپورت؟ هنوز ممکنه'),('!','gld','ثابت کن همه‌ی تلاشت رو کردی')]),
      ('h',0,'بستگی به '+G('نوع اقامت'),'',[('?','gld','پناهندگی کامل'),('?','gld',SS),('?','gld',DU)]),
      ('h',0,G('پاسپورت')+' لازمه؟','',[('✓','grn','پناهندگی کامل: معمولاً لازم نیست'),('!','gld',SS+': معمولاً لازمه'),('!','gld',DU+': باید تلاش کنی'),('✗','red','همکاری نکنی: اجازه‌ی کار در خطر')]),
      ('h',0,'پاسپورت '+G('معتبر')+' لازمه','',[('✓','grn','اقامت کاری'),('✓','grn','اقامت خانوادگی'),('✓','grn','بیشتر اقامت‌های دیگه')]),
      ('h',0,G('مهم‌ترین')+' نکته','',[('!','gld','همه‌ی تلاش‌ها رو کتبی نگه دار'),('✉','gld','نامه به سفارت'),('📅','gld','وقت گرفتن'),('🧾','gld','رسید')])],
  b9s='جزئیات و فرم‌ها توی وب‌اپ',b9=LT('Wegweiser News'),f10='پاسپورت داری؟ کامنت کن ♥'),
 'ku':dict(h1=['تەنها','بە',G('پاسپۆرت؟')],p1='نیوەی ڕاستە، نیوەی نا!',pzs='BVerwG · 1 C 27.24',big='🛂',
  h2=['هەموو','بابەتەکان',G('بە تەواوی')],s2='لە پەیج و ماڵپەڕەکەمان',
  sc=[('h',0,EB,'BVerwG · 18.12.2025',[('١','gld','سەرەتا: پاسپۆرت'),('٢','grn','بەڵگەی تر: تەنها ئەگەر پاسپۆرت نەبێت'),('✓','grn','بێ پاسپۆرت؟ هێشتا دەکرێت'),('!','gld','بیسەلمێنە هەموو هەوڵێکت داوە')]),
      ('h',0,'بەستراوە بە '+G('جۆری ئیقامە'),'',[('?','gld','پەنابەری تەواو'),('?','gld',SS),('?','gld',DU)]),
      ('h',0,G('پاسپۆرت')+' پێویستە؟','',[('✓','grn','پەنابەری تەواو: زۆرجار پێویست نییە'),('!','gld',SS+': زۆرجار پێویستە'),('!','gld',DU+': دەبێت هەوڵ بدەیت'),('✗','red','هاوکاری نەکەیت: کار لە مەترسیدا')]),
      ('h',0,'پاسپۆرتی '+G('دروست')+' پێویستە','',[('✓','grn','ئیقامەی کار'),('✓','grn','ئیقامەی خێزان'),('✓','grn','زۆربەی ئیقامەکانی تر')]),
      ('h',0,G('گرنگترین')+' خاڵ','',[('!','gld','هەموو هەوڵەکان بە نووسین بپارێزە'),('✉','gld','نامە بۆ باڵیۆزخانە'),('📅','gld','وەرگرتنی کات'),('🧾','gld','پسوولە')])],
  b9s='وردەکاری و فۆرمەکان لە وێب ئەپی',b9=LT('Wegweiser News'),f10='پاسپۆرتت هەیە؟ کۆمێنت بکە ♥'),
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
        if kind=='img':
            S.append(f'''<div class="sc" id="s{3+k}">
 <div class="hl" style="top:300px;font-size:84px">{ttl}</div>
 <div class="shot" data-t="0.4" data-a="rise"><img src="chk9a-{lang}.png"></div>
 <div class="pill" style="top:1205px;font-size:40px;direction:ltr;font-family:I" data-t="{TM['url']}" data-a="pillx">{pz}</div>
</div>''')
            continue
        top=800 if pz else 680
        nb=f'<div class="num" style="top:340px">{c["d"][num]}</div>' if kind=='n' else ''
        ht=510 if kind=='n' else 420
        pzh=f'<div class="pz2" style="top:{ht+150}px;font-size:{46 if len(pz)>24 else 64}px" data-t="0.4" data-a="pop">{pz}</div>' if pz else ''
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
</div><div id="ft"><div class="q">Quelle: BVerwG 1 C 27.24 · § 10 StAG · § 3 AufenthG</div><div class="ad">{c['url']}</div><div class="ad" style="margin-top:4px">IG {c['ig']} · TikTok {c['tk']}</div></div><div id="nb"><img src="{c['logo']}"><div class="t">WEGWEISER<span>{c['name']}</span></div><div class="h">{c['h']}</div></div><div id="vig"></div><div class="flash" id="flash"></div></div>'''
    js=open('k254-ku.html').read().split('<script>')[1]
    js=re.sub(r'window\.SC=\[\[.*?\]\];',f"window.SC={TM['SC']};",js)
    js=js.replace("    if(i===10){ $('#url').style.display=TT?'none':''; }\n","").replace("    if(i===11){ $('#lg').style.opacity=TT?0:eo((t-1.5)/0.6); }\n","")
    js=js.replace("  $('#flash').style.opacity=fl;","  $('#flash').style.opacity=fl; $('#wm').style.transform=`rotate(${Math.sin(T0*0.3)*4}deg) scale(${1+Math.sin(T0*0.5)*0.02})`;")
    return head+extra+body+'<script>'+js
TIM=lambda END:{
 'fa':dict(SC=[[0,6.8],[6.8,11.9],[11.9,32.4],[32.4,36.6],[36.6,61.2],[61.2,66.9],[66.9,77.3],[77.3,END]],
   s1p=4.7,s1s=1.4,f10=9.5,url=1.2,g=[[1.5,5.0,13.2,17.5],[0.8,1.5,2.2],[0.6,10.3,18.2,21.4],[1.3,2.1,2.9],[1.0,5.8,6.9,8.0]]),
 'ku':dict(SC=[[0,6.58],[6.58,12.57],[12.57,34.14],[34.14,38.86],[38.86,63.44],[63.44,68.37],[68.37,78.39],[78.39,END]],
   s1p=4.67,s1s=1.4,f10=6.9,url=1.2,g=[[1.5,4.84,13.85,18.5],[0.8,1.6,2.4],[0.5,10.7,17.9,21.1],[0.9,1.5,2.1],[1.0,5.3,6.8,8.0]]),
}
END=float(sys.argv[2]) if len(sys.argv)>2 else 90
def run(lang):
    for tt in (0,1):
        open(f"kpass-{lang}{'-tt' if tt else ''}.html",'w').write(page(lang,tt,TIM(END)[lang]))
if __name__=='__main__':
    run(sys.argv[1])
