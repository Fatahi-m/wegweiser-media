# Kindergeld 2027: fake 300 € bonus vs. what is real (antragslos, 259 €, 267 € only planned) – fa/ku (IG + TikTok)
import re,sys,json
src=open('gen-k10.py').read()
exec(src.split('\nL={')[0])          # head, extra
extra+='''
.row .k.grn{background:linear-gradient(160deg,#5ee08f,#16a34a);color:#fff}
.row .k.lt2{font:900 34px I;direction:ltr}
.de{position:absolute;left:0;right:0;text-align:center}
.big2 .u{font:900 70px V;margin-right:18px}
.big2 .ul{font:900 90px I;margin-left:14px}
.fake{position:absolute;left:190px;width:700px;height:420px;border-radius:40px;background:linear-gradient(160deg,#ffffff,#e9eef7);color:#0b1d4f;box-shadow:0 40px 90px rgba(0,0,0,.5);direction:ltr;text-align:center;overflow:visible}
.fake .a{font:900 46px I;margin-top:46px;color:#64748b;letter-spacing:2px}
.fake .b{font:900 150px/1 I;margin-top:14px}
.fake .c{font:900 54px I;margin-top:10px;color:#e3262f}
.stamp{position:absolute;left:0;right:0;text-align:center;direction:ltr}
.stamp span{display:inline-block;font:900 140px/1 I;color:#e3262f;border:12px solid #e3262f;border-radius:26px;padding:10px 40px 18px;transform:rotate(-14deg);background:rgba(255,255,255,.55)}
'''
BASE={'fa':dict(cls='',d='۰۱۲۳۴۵۶۷۸۹',logo='logo-fa.png',name='FARSI',h='@wegweiser_farsi',url='wegweiser-news.de/fa',ig='@wegweiser_farsi',tk='@wegweiser_farsi',eu='یورو'),
      'ku':dict(cls='ku',d='٠١٢٣٤٥٦٧٨٩',logo='logo-ku.png',name='KURDI',h='@wegweiser_kurdi',url='wegweiser-news.de/ku',ig='@wegweiser_kurdi',tk='@wegweiser_kurdi',eu='یۆرۆ')}
T={'ku':dict(
  h1a='Kindergeld', h1=['بەبێ','<span class="g">داواکاری؟</span>'], p1='نەک بۆ هەمووان!', q1='تۆ لەوانەیت؟ 👇',
  h2=['هەموو','بابەتەکان','<span class="g">بە تەواوی</span>'], s2='لە پەیج و ماڵپەڕەکەمان',
  c3='Familienportal · 04.2026', w3='⚠️ هەواڵی ساختە',
  q4='ئێستا بەڕاستی چی هەیە؟', b4='٢٥٩', s4='بۆ هەر منداڵێک، مانگانە',
  g5='Kindergeld ohne Antrag', r5=('✓','بووە بە یاسا'), src5='§ 67 Abs. 2 EStG · 2027',
  h6=['منداڵی','<span class="g">نوێ</span>'], r6=[('03.2027','بەپێی پلان'),('👶','لە ئەڵمانیا لەدایک دەبێت'),('✓','بۆ منداڵە گەورەکەت پارەی منداڵ وەردەگریت')], p6='فەرمانگەکە دەتوانێت بێ داواکاری بیدات',
  h7=['منداڵی','<span class="g">یەکەم</span>'], r7=[('11.2027','زووتر نا'),('✓','لەگەڵ منداڵەکە لە ئەڵمانیا دەژیت'),('✓','دایک یان باوک لێرە کار دەکات'),('✓','ژمارەی حساب لای فەرمانگەی باج')],
  w8='ئەگەرنا: خۆت داواکاری بدە!', r8=[('✗','منداڵ لە دەرەوە دێت'),('⏰','تەنها ٦ مانگ بۆ دواوە')], src8='§ 66 Abs. 3 EStG',
  b9='٢٦٧', w9='⚠️ هێشتا نەبووە بە یاسا', s9='تەنها پڕۆژەی حکوومەت',
  r10=[('✓','<span class="lt">familienkasse.de</span>'),('✗','ڤیدیۆی ساختە')],
  h11=['تۆش','<span class="g">بینیبووت؟</span>'], b11s='ڤیدیۆی سێ سەد یۆرۆکە', b11='لە کۆمێنت بنووسە 👇', f11='فۆڵۆ لە بیر نەکەیت ♥',
  q='Quelle: Familienportal 04.2026 · § 67 Abs. 2 EStG'),
}
T['fa']=dict(
  h1a='Kindergeld', h1=['بدونِ','<span class="g">درخواست؟</span>'], p1='نه برای همه!', q1='تو جزوشونی؟ 👇',
  h2=['همه‌ی','مطالب','<span class="g">کامل</span>'], s2='توی پیج و سایت ما',
  c3='Familienportal · 04.2026', w3='⚠️ خبر جعلی',
  q4='الان واقعاً چی هست؟', b4='۲۵۹', s4='برای هر بچه، در ماه',
  g5='Kindergeld ohne Antrag', r5=('✓','قانون شده'), src5='§ 67 Abs. 2 EStG · 2027',
  h6=['بچه‌ی','<span class="g">جدید</span>'], r6=[('03.2027','طبق برنامه'),('👶','توی آلمان به دنیا میاد'),('✓','برای بچه‌ی بزرگترت پول بچه می‌گیری')], p6='اداره می‌تونه بدون درخواست بده',
  h7=['بچه‌ی','<span class="g">اوّل</span>'], r7=[('11.2027','زودتر نه'),('✓','با بچه توی آلمان زندگی می‌کنی'),('✓','پدر یا مادر اینجا کار می‌کنه'),('✓','شماره‌ی حساب پیشِ اداره‌ی مالیات')],
  w8='وگرنه: خودت درخواست بده!', r8=[('✗','بچه از خارج میاد'),('⏰','فقط ۶ ماه به عقب')], src8='§ 66 Abs. 3 EStG',
  b9='۲۶۷', w9='⚠️ هنوز قانون نشده', s9='فقط طرحِ دولت',
  r10=[('✓','<span class="lt">familienkasse.de</span>'),('✗','ویدیوی جعلی')],
  h11=['تو','هم','<span class="g">دیده','بودی؟</span>'], b11s='ویدیوی سیصد یورویی', b11='توی کامنت بنویس 👇', f11='فالو یادت نره ♥',
  q='Quelle: Familienportal 04.2026 · § 67 Abs. 2 EStG')
def W(ws): return ' '.join(f'<span class="w">{w}</span>' for w in ws)
def page(lang,tt,TM):
    c=BASE[lang]; t=T[lang]; dg=lambda n:c['d'][n]; S=[]; m=TM['m']
    def rows(rs,ts,top,gap=160):
        o=''
        for i,(k,tx) in enumerate(rs):
            cls='grn' if k=='✓' else ('red' if k=='✗' else ('' if len(k)<=2 else 'lt2'))
            o+=f' <div class="row" style="top:{top+i*gap}px" data-t="{ts[i]}" data-a="rise"><span class="k {cls}">{k}</span><span class="tx">{tx}</span></div>\n'
        return o
    S.append(f'''<div class="sc" id="s1">
 <div class="hl" style="top:360px;font:900 120px I;direction:ltr"><span class="w g">{t['h1a']}</span></div>
 <div class="hl" style="top:520px;font-size:96px">{W(t['h1'])}</div>
 <div class="warn" style="top:740px" data-t="{m[0]}" data-a="pop">{t['p1']}</div>
 <div class="de" style="top:920px;direction:rtl;font:900 76px V" data-t="{m[1]}" data-a="pop">{t['q1']}</div>
</div>''')
    S.append(f'''<div class="sc" id="s2">
 <div class="hl" style="top:400px;font-size:{TM.get('h2f',84)}px">{W(t['h2'])}</div>
 <div class="de" style="top:640px;direction:rtl;font:700 56px V" data-t="0.8" data-a="pop">{t['s2']}</div>
 <div class="ar adr" style="top:780px" data-t="1.4" data-a="rise"><i>WEB</i>{c['url']}</div>
 <div class="ar adr" style="top:930px" data-t="2.0" data-a="rise"><i>IG</i>{c['ig']}</div>
 <div class="ar adr" style="top:1080px" data-t="2.6" data-a="rise"><i>TT</i>{c['tk']}</div>
</div>''')
    S.append(f'''<div class="sc" id="s3">
 <div class="src" style="top:360px;font-size:40px" data-t="{m[2]}" data-a="pop">{t['c3']}</div>
 <div class="fake" style="top:470px" data-t="0.3" data-a="pop"><div class="a">KINDERGELD</div><div class="b">300 €</div><div class="c">BONUS</div></div>
 <div class="stamp" style="top:620px" data-t="{m[3]}" data-a="pop"><span>FAKE</span></div>
 <div class="warn" style="top:960px" data-t="{m[3]+0.4:.1f}" data-a="pop">{t['w3']}</div>
</div>''')
    S.append(f'''<div class="sc" id="s4"><div class="num" style="top:340px">{dg(1)}</div>
 <div class="de" style="top:480px;direction:rtl;font:700 50px V;color:rgba(255,255,255,.85)" data-t="0.2" data-a="pop">{t['q4']}</div>
 <div class="hl" style="top:570px;font:900 96px I;direction:ltr"><span class="w g">Kindergeld</span></div>
 <div class="big2" style="top:720px" data-t="{m[4]}" data-a="pop"><span class="g">{t['b4']}</span><span class="u">{c['eu']}</span><small>{t['s4']}</small></div>
</div>''')
    S.append(f'''<div class="sc" id="s5"><div class="num" style="top:340px">{dg(2)}</div>
 <div class="hl" style="top:520px;font:900 66px I;direction:ltr"><span class="w g">{t['g5']}</span></div>
{rows([t['r5']],[m[5]],720)} <div class="src" style="top:900px" data-t="{m[5]+0.6:.1f}" data-a="pop">{t['src5']}</div>
</div>''')
    S.append(f'''<div class="sc" id="s6">
 <div class="hl" style="top:360px;font-size:96px">{W(t['h6'])}</div>
{rows(t['r6'],m[6],560)} <div class="pill" style="top:1080px;font-size:44px;white-space:nowrap" data-t="{m[7]}" data-a="pillx">{t['p6']}</div>
</div>''')
    S.append(f'''<div class="sc" id="s7">
 <div class="hl" style="top:360px;font-size:96px">{W(t['h7'])}</div>
{rows(t['r7'],m[8],540,150)}</div>''')
    S.append(f'''<div class="sc" id="s8">
 <div class="warn" style="top:420px" data-t="{m[9]}" data-a="pop">{t['w8']}</div>
{rows(t['r8'],m[10],640)} <div class="src" style="top:980px" data-t="{m[10][1]+0.6:.1f}" data-a="pop">{t['src8']}</div>
</div>''')
    S.append(f'''<div class="sc" id="s9"><div class="num" style="top:340px">{dg(3)}</div>
 <div class="big2" style="top:500px" data-t="{m[11]}" data-a="pop"><span class="g">{t['b9']}</span><span class="u">{c['eu']}</span><span class="ul">?</span><small>2027</small></div>
 <div class="warn" style="top:860px" data-t="{m[12]}" data-a="pop">{t['w9']}</div>
 <div class="de" style="top:1040px;direction:rtl;font:700 50px V" data-t="{m[12]+0.6:.1f}" data-a="pop">{t['s9']}</div>
</div>''')
    S.append(f'''<div class="sc" id="s10">
{rows(t['r10'],m[13],560,180)}</div>''')
    S.append(f'''<div class="sc" id="s11">
 <div class="hl" style="top:400px;font-size:96px">{W(t['h11'])}</div>
 <div class="bub" style="top:640px" data-t="{m[14]}" data-a="pop"><small>{t['b11s']}</small><b style="font:900 80px V">{t['b11']}</b></div>
 <div class="ok" style="top:1060px;left:50%;font-size:60px" data-t="{m[15]}" data-a="pillx">{t['f11']}</div>
</div>''')
    body=f'''</style></head><body class="{c['cls']}{' tt' if tt else ''}"><div id="st">
<div id="bg"></div><div id="rays"></div><div id="glow"></div><div id="floor"></div><div id="stars"></div><img id="wm" src="{c['logo']}"><div id="scenes">
{chr(10).join(S)}
</div><div id="ft"><div class="q">{t['q']}</div><div class="ad">{c['url']}</div><div class="ad" style="margin-top:4px">IG {c['ig']} · TikTok {c['tk']}</div></div><div id="nb"><img src="{c['logo']}"><div class="t">WEGWEISER<span>{c['name']}</span></div><div class="h">{c['h']}</div></div><div id="vig"></div><div class="flash" id="flash"></div></div>'''
    js=open('k254-ku.html').read().split('<script>')[1]
    js=re.sub(r'window\.SC=\[\[.*?\]\];',f"window.SC={json.dumps(TM['SC'])};",js)
    js=js.replace("    if(i===10){ $('#url').style.display=TT?'none':''; }\n","").replace("    if(i===11){ $('#lg').style.opacity=TT?0:eo((t-1.5)/0.6); }\n","")
    js=js.replace("  $('#flash').style.opacity=fl;","  $('#flash').style.opacity=fl; $('#wm').style.transform=`rotate(${Math.sin(T0*0.3)*4}deg) scale(${1+Math.sin(T0*0.5)*0.02})`;")
    return head+extra+body+'<script>'+js
TIM=json.load(open('kg/timing.json'))
for lang in sys.argv[1:] or ['ku']:
    for tt in (0,1):
        open(f"kg-{lang}{'-tt' if tt else ''}.html",'w').write(page(lang,tt,TIM[lang]))
print('ok')
