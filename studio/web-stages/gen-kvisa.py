# Sprachkursvisum § 16f AufenthG, fa/ku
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

AB=LT('Ausbildung');SK=LT('Sperrkonto')
TX={
 'fa':dict(h1=['ویزای',G('زبان')],p1='کامل و دقیق',pzs='§ 16f AufenthG',big='📚',
  h2=['همه‌ی','مطالب',G('کامل')],s2='توی پیج و سایت ما',
  sc=[('h',0,'ویزای '+G('دوره‌ی زبان'),'§ 16f AufenthG',[('📚','gld','فقط برای یاد گرفتن آلمانی'),('✗','red','بدون پذیرش دانشگاه یا کار')]),
      ('h',0,'کی می‌تونه '+G('بگیره؟'),'',[('🌍','gld','هر کشوری که ویزا لازم داره'),('✓','grn','سن خاص و مدرک زبان لازم نیست'),('!','gld','هدف واقعی و برنامه‌ی روشن')]),
      ('h',0,G('شرط‌ها'),'',[('⏱','gld','هر روز، حداقل ۱۸ ساعت در هفته'),('✗','red','کلاس شبانه و آخر هفته نه'),('📅','gld','۳ ماه تا حداکثر ۱ سال')]),
      ('h',0,'چقدر '+G('پول؟'),'',[('€','gld','خرج زندگی: حدود ۱۱۰۰ یورو در ماه'),('€','gld','کلاس: ۳۰۰ تا ۱۰۰۰ یورو در ماه'),('Σ','red','کل سال: ۱۷ تا ۲۷ هزار یورو')]),
      ('h',0,'کار؟ '+G('بله'),'',[('✓','grn','تا ۲۰ ساعت در هفته'),('✗','red','کار آزاد نه')]),
      ('h',0,'بعد از '+G('کلاس'),'',[('۱','grn',AB+' با سطح B1'),('۲','grn','پذیرش دانشگاه'),('۳','grn','کار تخصصی با مدرک قبول‌شده')]),
      ('h',0,G('حواست')+' باشه','',[('✗','red','خانواده رو نمیشه آورد'),('↩','red','بعد از ۱ سال بدون راه: برگشت'),('!','red','ویزای حتمی وجود نداره')])],
  b9s='جزئیات کامل توی وب‌اپ',b9=LT('Wegweiser News'),f10='سؤالت چیه؟ کامنت کن ♥'),
 'ku':dict(h1=['ڤیزای',G('زمان')],p1='بە تەواوی و ورد',pzs='§ 16f AufenthG',big='📚',
  h2=['هەموو','بابەتەکان',G('بە تەواوی')],s2='لە پەیج و ماڵپەڕەکەمان',
  sc=[('h',0,'ڤیزای '+G('کۆرسی زمان'),'§ 16f AufenthG',[('📚','gld','تەنها بۆ فێربوونی ئەڵمانی'),('✗','red','بێ وەرگیرانی زانکۆ یان کار')]),
      ('h',0,'کێ دەتوانێت '+G('وەریبگرێت؟'),'',[('🌍','gld','هەر وڵاتێک کە ڤیزای پێویستە'),('✓','grn','تەمەن و بڕوانامەی زمان پێویست نییە'),('!','gld','ئامانجی ڕاستەقینە و پلانی ڕوون')]),
      ('h',0,G('مەرجەکان'),'',[('⏱','gld','هەموو ڕۆژێک، لانیکەم ١٨ سەعات لە هەفتەیەکدا'),('✗','red','کۆرسی شەوانە و کۆتایی هەفتە نا'),('📅','gld','٣ مانگ تا زۆرترین ١ ساڵ')]),
      ('h',0,'چەند '+G('پارە؟'),'',[('€','gld','خەرجیی ژیان: نزیکەی ١١٠٠ یۆرۆ لە مانگێکدا'),('€','gld','کۆرس: ٣٠٠ تا ١٠٠٠ یۆرۆ لە مانگێکدا'),('Σ','red','کۆی ساڵ: ١٧ تا ٢٧ هەزار یۆرۆ')]),
      ('h',0,'کار؟ '+G('بەڵێ'),'',[('✓','grn','تا ٢٠ سەعات لە هەفتەیەکدا'),('✗','red','کاری سەربەخۆ نا')]),
      ('h',0,'دوای '+G('کۆرسەکە'),'',[('١','grn',AB+' بە ئاستی B1'),('٢','grn','وەرگیرانی زانکۆ'),('٣','grn','کاری پسپۆڕی بە بڕوانامەی قبووڵکراو')]),
      ('h',0,G('ئاگاداربە'),'',[('✗','red','ناتوانیت خێزانەکەت بهێنیت'),('↩','red','دوای ١ ساڵ بێ ڕێگا: گەڕانەوە'),('!','red','ڤیزای مسۆگەر بوونی نییە')])],
  b9s='هەموو وردەکارییەکان لە وێب ئەپی',b9=LT('Wegweiser News'),f10='پرسیارت چییە؟ کۆمێنت بکە ♥'),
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
</div><div id="ft"><div class="q">Quelle: § 16f AufenthG · Auswärtiges Amt</div><div class="ad">{c['url']}</div><div class="ad" style="margin-top:4px">IG {c['ig']} · TikTok {c['tk']}</div></div><div id="nb"><img src="{c['logo']}"><div class="t">WEGWEISER<span>{c['name']}</span></div><div class="h">{c['h']}</div></div><div id="vig"></div><div class="flash" id="flash"></div></div>'''
    js=open('k254-ku.html').read().split('<script>')[1]
    js=re.sub(r'window\.SC=\[\[.*?\]\];',f"window.SC={TM['SC']};",js)
    js=js.replace("    if(i===10){ $('#url').style.display=TT?'none':''; }\n","").replace("    if(i===11){ $('#lg').style.opacity=TT?0:eo((t-1.5)/0.6); }\n","")
    js=js.replace("  $('#flash').style.opacity=fl;","  $('#flash').style.opacity=fl; $('#wm').style.transform=`rotate(${Math.sin(T0*0.3)*4}deg) scale(${1+Math.sin(T0*0.5)*0.02})`;")
    return head+extra+body+'<script>'+js
TIM=lambda END:{
 'fa':dict(SC=[[0,10.43],[10.43,16.13],[16.13,30.08],[30.08,56.41],[56.41,70.92],[70.92,94.67],[94.67,106.50],[106.50,130.56],[130.56,165.35],[165.35,END]],
   s1p=2.9,s1s=1.0,f10=7.2,url=1.2,g=[[6.0,9.0],[1.5,9.5,14.5],[1.5,5.4,8.7],[2.0,12.3,17.7],[2.0,5.0],[6.5,15.8,17.7],[1.0,8.0,25.7]]),
 'ku':dict(SC=[[0,10.43],[10.43,16.13],[16.13,30.08],[30.08,56.41],[56.41,70.92],[70.92,94.67],[94.67,106.50],[106.50,130.56],[130.56,165.35],[165.35,END]],
   s1p=2.9,s1s=1.0,f10=7.2,url=1.2,g=[[6.0,9.0],[1.5,9.5,14.5],[1.5,5.4,8.7],[2.0,12.3,17.7],[2.0,5.0],[6.5,15.8,17.7],[1.0,8.0,25.7]]),
}
END=float(sys.argv[2]) if len(sys.argv)>2 else 90
def run(lang):
    for tt in (0,1):
        open(f"kvisa-{lang}{'-tt' if tt else ''}.html",'w').write(page(lang,tt,TIM(END)[lang]))
if __name__=='__main__':
    run(sys.argv[1])
