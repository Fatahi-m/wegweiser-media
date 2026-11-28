# Which residence permits lead fastest to a Niederlassungserlaubnis (fa/ku, IG + TikTok)
import re,sys
src=open('gen-k10.py').read()
exec(src.split('\nL={')[0])          # head, extra
extra+='''
.row .k.grn{background:linear-gradient(160deg,#5ee08f,#16a34a);color:#fff}
.pz2{position:absolute;left:0;right:0;text-align:center;direction:ltr;font:900 58px I;color:#ffd166;filter:drop-shadow(0 6px 20px rgba(0,0,0,.5))}
.big{position:absolute;left:0;right:0;text-align:center;font:900 150px/1.15 V;filter:drop-shadow(0 10px 30px rgba(0,0,0,.5))}
'''
BASE={
 'fa':dict(cls='',d='۰۱۲۳۴۵۶۷۸۹',logo='logo-fa.png',name='FARSI',h='@wegweiser_farsi',url='wegweiser-news.de/fa',ig='@wegweiser_farsi',tk='@wegweiser_farsi'),
 'ku':dict(cls='ku',d='٠١٢٣٤٥٦٧٨٩',logo='logo-ku.png',name='KURDI',h='@wegweiser_kurdi',url='wegweiser-news.de/ku',ig='@wegweiser_kurdi',tk='@wegweiser_kurdi'),
}
LT=lambda s:f'<span class="lt">{s}</span>'
T={
 'fa':dict(
  h1=['<span class="g">۲۱</span>','ماه','یا','<span class="g">۵</span>','سال؟'], p1='اقامت دائم', s1='اقامت تو جزو کدومه؟ 👇',
  h2=['همه‌ی','مطالب','<span class="g">کامل</span>'], s2='توی پیج و سایت ما',
  g=[('<span class="g">'+LT('Blaue Karte')+'</span>','§ 18c Abs. 2',[('۲۷ ماه','کار با '+LT('Blaue Karte')),('۲۱ ماه','با زبان '+LT('B1'))]),
     ('<span class="g">'+LT('Fachkraft')+'</span>','§ 18c Abs. 1',[('۲ سال','درس یا '+LT('Ausbildung')+' توی آلمان'),('۳ سال','بقیه‌ی '+LT('Fachkräfte')+' با زبان '+LT('B1'))]),
     ('خانواده‌ی <span class="g">آلمانی</span>','§ 28 Abs. 2',[('۳ سال','زبان '+LT('B1')),('✓','زندگی مشترک')]),
     ('<span class="g">پناهندگی</span>','§ 26 Abs. 3',[('۵ سال','زبان '+LT('A2')),('۳ سال','زبان '+LT('C1')+' و خرج از درآمد خودت'),('⭐','زمان پرونده‌ی پناهندگی هم حسابه')]),
     ('<span class="g">حمایت تبعی</span>','§ 25 Abs. 3 · 4 · 5',[('۵ سال','زبان '+LT('B1')),('✓','درآمد کامل'),('۶۰ ماه',LT('Rentenversicherung'))])],
  h8=['بقیه‌ی','<span class="g">اقامت‌ها؟</span>'], b8='۵ سال',
  h9=['اقامتت','چیه','و','چند','ساله','داریش؟'], b9s='بنویس تا بگم کی اقامت دائم می‌گیری', b9='توی کامنت 👇',
  f10='فالو یادت نره ♥'),
 'ku':dict(
  h1=['<span class="g">٢١</span>','مانگ','یان','<span class="g">٥</span>','ساڵ؟'], p1='ئیقامەی هەمیشەیی', s1='ئیقامەکەی تۆ لە کامیانە؟ 👇',
  h2=['هەموو','بابەتەکان','<span class="g">بە تەواوی</span>'], s2='لە پەیج و ماڵپەڕەکەمان',
  g=[('<span class="g">'+LT('Blaue Karte')+'</span>','§ 18c Abs. 2',[('٢٧ مانگ','کار بە '+LT('Blaue Karte')),('٢١ مانگ','بە زمانی '+LT('B1'))]),
     ('<span class="g">'+LT('Fachkraft')+'</span>','§ 18c Abs. 1',[('٢ ساڵ','خوێندن یان '+LT('Ausbildung')+' لێرە'),('٣ ساڵ',LT('Fachkräfte')+'ی تر بە زمانی '+LT('B1'))]),
     ('خێزانی <span class="g">ئەڵمانی</span>','§ 28 Abs. 2',[('٣ ساڵ','زمانی '+LT('B1')),('✓','ژیانی هاوبەش')]),
     ('<span class="g">پەنابەری</span>','§ 26 Abs. 3',[('٥ ساڵ','زمانی '+LT('A2')),('٣ ساڵ','زمانی '+LT('C1')+' و خەرجی لە داهاتی خۆت'),('⭐','کاتی دۆسیەی پەنابەریش حسابە')]),
     ('<span class="g">پاراستنی لاوەکی</span>','§ 25 Abs. 3 · 4 · 5',[('٥ ساڵ','زمانی '+LT('B1')),('✓','داهاتی تەواو'),('٦٠ مانگ',LT('Rentenversicherung'))])],
  h8=['ئەی','ئیقامەکانی','<span class="g">تر؟</span>'], b8='٥ ساڵ',
  h9=['ئیقامەکەت','چییە','و','چەند','ساڵە','هەتە؟'], b9s='بنووسە تا پێت بڵێم کەی ئیقامەی هەمیشەیی وەردەگریت', b9='لە کۆمێنت 👇',
  f10='فۆڵۆ لە بیر نەکەیت ♥'),
}
def W(ws): return ' '.join(f'<span class="w">{w}</span>' for w in ws)
def page(lang,tt,TM):
    c=BASE[lang]; t=T[lang]; dg=lambda n:c['d'][n]; S=[]
    S.append(f'''<div class="sc" id="s1">
 <div class="hl" style="top:330px;font-size:{TM["h1f"]}px">{W(t['h1'])}</div>
 <div class="card" style="left:160px;top:640px" data-t="0.4" data-a="card"><div class="top"><span class="d">D</span><span class="tt">AUFENTHALTSTITEL<small>RESIDENCE PERMIT</small></span><span class="chp"></span></div><div class="ph2"><svg viewBox="0 0 60 76"><circle cx="30" cy="27" r="13"/><path d="M6 76c0-15 11-25 24-25s24 10 24 25z"/></svg></div><div class="f" style="top:130px">NAME</div><div class="v" style="top:156px">MUSTERMANN</div><div class="f" style="top:220px">ART DES TITELS</div><div class="v" style="top:246px;font-size:30px">NIEDERLASSUNGSERLAUBNIS</div><div class="pz" style="font-size:62px;top:314px;color:#15803d">UNBEFRISTET</div><div class="ms">MUSTER</div></div>
 <div class="pill" style="top:1170px;font-size:60px" data-t="{TM['s1p']}" data-a="pillx">{t['p1']}</div>
 <div class="de" style="top:1320px;direction:rtl;font:700 50px V" data-t="{TM['s1s']}" data-a="pop">{t['s1']}</div>
</div>''')
    S.append(f'''<div class="sc" id="s2">
 <div class="hl" style="top:400px;font-size:84px">{W(t['h2'])}</div>
 <div class="de" style="top:640px;direction:rtl;font:700 56px V" data-t="0.8" data-a="pop">{t['s2']}</div>
 <div class="ar adr" style="top:780px" data-t="1.4" data-a="rise"><i>WEB</i>{c['url']}</div>
 <div class="ar adr" style="top:930px" data-t="2.0" data-a="rise"><i>IG</i>{c['ig']}</div>
 <div class="ar adr" style="top:1080px" data-t="2.6" data-a="rise"><i>TT</i>{c['tk']}</div>
</div>''')
    for gi,(ttl,pz,rs) in enumerate(t['g']):
        ts=TM['g'][gi]; rows=''
        for i,(k,tx) in enumerate(rs):
            sm=' sm' if len(k)<=1 else ''
            rows+=f' <div class="row" style="top:{800+i*165}px" data-t="{ts[i]}" data-a="rise"><span class="k grn{sm}">{k}</span><span class="tx">{tx}</span></div>\n'
        S.append(f'''<div class="sc" id="s{3+gi}"><div class="num" style="top:340px">{dg(gi+1)}</div>
 <div class="hl" style="top:510px;font-size:84px">{ttl}</div>
 <div class="pz2" style="top:660px" data-t="0.5" data-a="pop">{pz}</div>
{rows}</div>''')
    S.append(f'''<div class="sc" id="s8">
 <div class="hl" style="top:430px;font-size:96px">{W(t['h8'])}</div>
 <div class="pz2" style="top:680px;font-size:96px" data-t="{TM['s8p']}" data-a="pop">§ 9</div>
 <div class="big" style="top:860px" data-t="{TM['s8b']}" data-a="pop"><span class="g">{t['b8']}</span></div>
</div>''')
    S.append(f'''<div class="sc" id="s9">
 <div class="hl" style="top:430px;font-size:84px">{W(t['h9'])}</div>
 <div class="bub" style="top:800px" data-t="{TM['b9']}" data-a="pop"><small>{t['b9s']}</small><b style="font:900 82px V">{t['b9']}</b></div>
</div>''')
    S.append(f'''<div class="sc" id="s10">
 <div class="ok" style="top:620px;left:50%;font-size:64px" data-t="0.1" data-a="pillx">{t['f10']}</div>
 <div class="url adr" style="top:860px;font-size:60px" data-t="0.6" data-a="pop">{c['url']}</div>
</div>''')
    body=f'''</style></head><body class="{c['cls']}{' tt' if tt else ''}"><div id="st">
<div id="bg"></div><div id="rays"></div><div id="glow"></div><div id="floor"></div><div id="stars"></div><img id="wm" src="{c['logo']}"><div id="scenes">
{chr(10).join(S)}
</div><div id="ft"><div class="q">Quelle: §§ 9, 18c, 26, 28 AufenthG</div><div class="ad">{c['url']}</div><div class="ad" style="margin-top:4px">IG {c['ig']} · TikTok {c['tk']}</div></div><div id="nb"><img src="{c['logo']}"><div class="t">WEGWEISER<span>{c['name']}</span></div><div class="h">{c['h']}</div></div><div id="vig"></div><div class="flash" id="flash"></div></div>'''
    js=open('k254-ku.html').read().split('<script>')[1]
    js=re.sub(r'window\.SC=\[\[.*?\]\];',f"window.SC={TM['SC']};",js)
    js=js.replace("    if(i===10){ $('#url').style.display=TT?'none':''; }\n","").replace("    if(i===11){ $('#lg').style.opacity=TT?0:eo((t-1.5)/0.6); }\n","")
    js=js.replace("  $('#flash').style.opacity=fl;","  $('#flash').style.opacity=fl; $('#wm').style.transform=`rotate(${Math.sin(T0*0.3)*4}deg) scale(${1+Math.sin(T0*0.5)*0.02})`;")
    return head+extra+body+'<script>'+js
TIM={
 'fa':dict(SC=[[0,6.5],[6.5,12.95],[12.95,22.86],[22.86,37.12],[37.12,44.45],[44.45,58.06],[58.06,71.57],[71.57,76.55],[76.55,82.05],[82.05,84.5]],
   h1f=120,s1p=2.6,s1s=4.4,g=[[3.7,6.4],[1.8,9.0],[3.0,4.8],[3.0,6.0,9.8],[3.2,6.6,9.4]],s8p=1.4,s8b=3.0,b9=2.4),
 'ku':dict(SC=[[0,7.93],[7.93,15.27],[15.27,24.83],[24.83,35.77],[35.77,42.04],[42.04,58.1],[58.1,68.42],[68.42,74.74],[74.74,81.88],[81.88,88.6]],
   h1f=100,s1p=2.8,s1s=6.3,g=[[3.1,7.6],[1.8,7.5],[2.7,4.6],[3.5,7.6,11.6],[3.4,6.4,8.6]],s8p=1.6,s8b=3.6,b9=2.6),
}
for lang in sys.argv[1:] or ['fa']:
    for tt in (0,1):
        open(f"k25n-{lang}{'-tt' if tt else ''}.html",'w').write(page(lang,tt,TIM[lang]))
print('ok')
