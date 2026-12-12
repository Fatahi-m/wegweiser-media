# Niederlassungserlaubnis vs § 9a Daueraufenthalt-EU, fa/ku, IG + TikTok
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

NE=LT('Niederlassungserlaubnis')
TX={
 'fa':dict(h1=['دو تا',G('اقامت دائم؟')],p1='۶ ماه بیرون = <b style="color:#7a1010">باطل؟</b>',pzs='Niederlassungserlaubnis · § 9a',big='🇩🇪🇪🇺',
  h2=['همه‌ی','مطالب',G('کامل')],s2='توی پیج و سایت ما',
  sc=[('h',0,'کدوم '+G('دو تا؟'),'',[('DE','gld',NE),('EU','gld',LT('§ 9a Daueraufenthalt-EU'))]),
      ('h',0,'شرط‌های '+LT('§ 9a'),'',[('۵','gld','پنج سال با اقامت'),('€','gld','درآمد ثابت'),('B1','gld',LT('B1 + Leben in Deutschland')),('🏠','gld','خونه‌ی کافی')]),
      ('h',0,'خبر '+G('خوب'),'Flüchtling · subsidiärer Schutz',[('✓','grn','مدت پرونده‌ی پناهندگی حساب میشه')]),
      ('h',0,'فرق '+G('اول'),'',[('9a','grn','کشور دیگه‌ی اروپا؟ راحت‌تر')]),
      ('h',0,'فرق '+G('دوم'),'',[('NE','red','۶ ماه بیرون از آلمان = باطل'),('9a','grn','۱۲ ماه بیرون از اروپا'),('9a','grn','یا ۶ سال دور از آلمان')]),
      ('h',0,'فرق '+G('سوم'),'',[('✗ 9a','red',LT('25.3 · 25.5 · 25a · 25b')),('✓','grn','فقط '+NE)]),
      ('img',0,'تست '+G('سریع'),'wegweiser-news.de/fa/rechner/check',[])],
  b9s='تو کدومش رو داری؟',b9='توی کامنت 👇',f10='فالو یادت نره ♥'),
 'ku':dict(h1=['دوو',G('ئیقامەی هەمیشەیی؟')],h1f=86,p1='٦ مانگ دەرەوە = <b style="color:#7a1010">بەتاڵ؟</b>',pzs='Niederlassungserlaubnis · § 9a',big='🇩🇪🇪🇺',
  h2=['هەموو','بابەتەکان',G('بە تەواوی')],s2='لە پەیج و ماڵپەڕەکەمان',
  sc=[('h',0,'کام '+G('دووانە؟'),'',[('DE','gld',NE),('EU','gld',LT('§ 9a Daueraufenthalt-EU'))]),
      ('h',0,'مەرجەکانی '+LT('§ 9a'),'',[('٥','gld','پێنج ساڵ بە ئیقامە'),('€','gld','داهاتی جێگیر'),('B1','gld',LT('B1 + Leben in Deutschland')),('🏠','gld','خانووی گونجاو')]),
      ('h',0,'هەواڵی '+G('خۆش'),'Flüchtling · subsidiärer Schutz',[('✓','grn','ماوەی دۆسیەی پەنابەری حیساب دەکرێت')]),
      ('h',0,'جیاوازیی '+G('یەکەم'),'',[('9a','grn','وڵاتێکی تری ئەوروپا؟ ئاسانتر')]),
      ('h',0,'جیاوازیی '+G('دووەم'),'',[('NE','red','٦ مانگ دەرەوەی ئەڵمانیا = بەتاڵ'),('9a','grn','١٢ مانگ دەرەوەی ئەوروپا'),('9a','grn','یان ٦ ساڵ دوور لە ئەڵمانیا')]),
      ('h',0,'جیاوازیی '+G('سێیەم'),'',[('✗ 9a','red',LT('25.3 · 25.5 · 25a · 25b')),('✓','grn','تەنها '+NE)]),
      ('img',0,'تاقیکردنەوەی '+G('خێرا'),'wegweiser-news.de/ku/rechner/check',[])],
  b9s='تۆ کامیانت هەیە؟',b9='لە کۆمێنت 👇',f10='فۆڵۆ لە بیر نەکەیت ♥'),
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
</div><div id="ft"><div class="q">Quelle: §§ 9, 9a, 9b, 51 AufenthG</div><div class="ad">{c['url']}</div><div class="ad" style="margin-top:4px">IG {c['ig']} · TikTok {c['tk']}</div></div><div id="nb"><img src="{c['logo']}"><div class="t">WEGWEISER<span>{c['name']}</span></div><div class="h">{c['h']}</div></div><div id="vig"></div><div class="flash" id="flash"></div></div>'''
    js=open('k254-ku.html').read().split('<script>')[1]
    js=re.sub(r'window\.SC=\[\[.*?\]\];',f"window.SC={TM['SC']};",js)
    js=js.replace("    if(i===10){ $('#url').style.display=TT?'none':''; }\n","").replace("    if(i===11){ $('#lg').style.opacity=TT?0:eo((t-1.5)/0.6); }\n","")
    js=js.replace("  $('#flash').style.opacity=fl;","  $('#flash').style.opacity=fl; $('#wm').style.transform=`rotate(${Math.sin(T0*0.3)*4}deg) scale(${1+Math.sin(T0*0.5)*0.02})`;")
    return head+extra+body+'<script>'+js
TIM=lambda END:{
 'fa':dict(SC=[[0,8.2],[8.2,14.2],[14.2,26.5],[26.5,41.9],[41.9,49.8],[49.8,58.5],[58.5,71.5],[71.5,86.0],[86.0,98.4],[98.4,END]],
   s1p=3.6,s1s=1.4,f10=2.0,url=4.6,g=[[0.3,5.2],[2.6,5.6,8.6,12.5],[0.6,4.4],[2.1],[0.3,6.1,9.8],[3.6,12.0],[]]),
 'ku':dict(SC=[[0,8.8],[8.8,14.4],[14.4,26.0],[26.0,40.5],[40.5,48.5],[48.5,57.65],[57.65,71.7],[71.7,84.8],[84.8,100.75],[100.75,END]],
   s1p=3.6,s1s=1.4,f10=1.6,url=5.0,g=[[0.5,4.7],[2.2,5.2,8.2,11.5],[0.6,4.0],[3.4],[0.4,6.4,10.8],[4.2,11.3],[]]),
}
END=float(sys.argv[2]) if len(sys.argv)>2 else 90
def run(lang):
    for tt in (0,1):
        open(f"k9a-{lang}{'-tt' if tt else ''}.html",'w').write(page(lang,tt,TIM(END)[lang]))
if __name__=='__main__':
    run(sys.argv[1])
