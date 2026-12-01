# Bildungspaket (Bildung und Teilhabe) – fa/ku (IG + TikTok)
import re,sys,json
src=open('gen-k10.py').read()
exec(src.split('\nL={')[0])          # head, extra
extra+='''
.row .k.grn{background:linear-gradient(160deg,#5ee08f,#16a34a);color:#fff}
.row .k.lt2{font:900 34px I;direction:ltr}
.de{position:absolute;left:0;right:0;text-align:center}
.big2 .u{font:900 70px V;margin-right:18px}
'''
BASE={'fa':dict(cls='',d='۰۱۲۳۴۵۶۷۸۹',logo='logo-fa.png',name='FARSI',h='@wegweiser_farsi',url='wegweiser-news.de/fa',ig='@wegweiser_farsi',tk='@wegweiser_farsi',eu='یورو'),
      'ku':dict(cls='ku',d='٠١٢٣٤٥٦٧٨٩',logo='logo-ku.png',name='KURDI',h='@wegweiser_kurdi',url='wegweiser-news.de/ku',ig='@wegweiser_kurdi',tk='@wegweiser_kurdi',eu='یۆرۆ')}
T={'ku':dict(
  h1=['ساڵانە','<span class="g">سەدان','یۆرۆ</span>'], s1='مافی منداڵەکەتە', w1='زۆربەی خەڵک داوای ناکەن!',
  h2=['هەموو','بابەتەکان','<span class="g">بە تەواوی</span>'], s2='لە پەیج و ماڵپەڕەکەمان',
  r3=('✓','بە پارەی پەنابەریش'),
  h4=['کەرەستەی','<span class="g">قوتابخانە</span>'], b4='١٩٥', s4='لە ساڵێکدا', r4=[('01.08.','١٣٠ یۆرۆ'),('01.02.','٦٥ یۆرۆ')],
  h5=['گەشتی','<span class="g">پۆل</span>'], r5=('✓','بە تەواوی دەدرێت'), d5='Klassenfahrt · Kita-Ausflug',
  r6=[('✓','بە پشتڕاستی قوتابخانە'),('⚠️','داواکاری جیا پێویستە')], d6='Lernförderung',
  h7=['نانی','<span class="g">نیوەڕۆ</span>'], r7=('✓','بێبەرامبەر'), d7='Schule · Kita',
  b8='١٥', s8='مانگانە، تا ١٨ ساڵی', d8='Sport · Musik · Kultur',
  w9='⚠️ خۆکار نایەت!', r9=('✓','خۆت لە شارەکەت داواکاری بدە'), d9='BuT-Stelle · Stadt / Landkreis',
  h10=['پێش','<span class="g">پارەدان</span>'], r10=('⏰','یەکەم داواکاری، دواتر پارەدان'),
  h11=['تا','ئێستا','<span class="g">وەرتگرتووە؟</span>'], b11s='منداڵەکەت', b11='لە کۆمێنت بنووسە 👇', f11='فۆڵۆ لە بیر نەکەیت ♥'),
}
Q='Quelle: § 28 SGB II · § 6b BKGG · § 3 Abs. 4 AsylbLG'
def W(ws): return ' '.join(f'<span class="w">{w}</span>' for w in ws)
def page(lang,tt,TM):
    c=BASE[lang]; t=T[lang]; dg=lambda n:c['d'][n]; S=[]; m=TM['m']
    def row(k,tx,top,ts):
        cls='grn' if k=='✓' else ('red' if k=='✗' else ('' if len(k)<=2 else 'lt2'))
        return f' <div class="row" style="top:{top}px" data-t="{ts}" data-a="rise"><span class="k {cls}">{k}</span><span class="tx">{tx}</span></div>\n'
    LAT=lambda tx,top,ts,size=60: f' <div class="hl" style="top:{top}px;font:900 {size}px I;direction:ltr"><span class="w g">{tx}</span></div>\n' if ts is None else f' <div class="de" style="top:{top}px;font:800 {size}px I;color:rgba(255,255,255,.85)" data-t="{ts}" data-a="pop">{tx}</div>\n'
    S.append(f'''<div class="sc" id="s1">
{LAT('Jobcenter · Wohngeld · Kinderzuschlag',360,0.2,44)} <div class="hl" style="top:460px;font-size:{TM.get('h1f',100)}px">{W(t['h1'])}</div>
 <div class="de" style="top:620px;direction:rtl;font:900 64px V" data-t="{m[0]}" data-a="pop">{t['s1']}</div>
 <div class="warn" style="top:800px" data-t="{m[1]}" data-a="pop">{t['w1']}</div>
</div>''')
    S.append(f'''<div class="sc" id="s2">
 <div class="hl" style="top:400px;font-size:{TM.get('h2f',84)}px">{W(t['h2'])}</div>
 <div class="de" style="top:640px;direction:rtl;font:700 56px V" data-t="0.8" data-a="pop">{t['s2']}</div>
 <div class="ar adr" style="top:780px" data-t="1.4" data-a="rise"><i>WEB</i>{c['url']}</div>
 <div class="ar adr" style="top:930px" data-t="2.0" data-a="rise"><i>IG</i>{c['ig']}</div>
 <div class="ar adr" style="top:1080px" data-t="2.6" data-a="rise"><i>TT</i>{c['tk']}</div>
</div>''')
    S.append(f'''<div class="sc" id="s3">
{LAT('Bildungspaket',420,None,110)}{LAT('Bildung und Teilhabe',580,m[2],52)}{row(*t['r3'],720,m[3])}{LAT('AsylbLG ✓',900,m[3]+0.5,44)}</div>''')
    S.append(f'''<div class="sc" id="s4"><div class="num" style="top:340px">{dg(1)}</div>
 <div class="hl" style="top:500px;font-size:84px">{W(t['h4'])}</div>
 <div class="big2" style="top:640px" data-t="{m[4]}" data-a="pop"><span class="g">{t['b4']}</span><span class="u">{c['eu']}</span><small>{t['s4']}</small></div>
{row(*t['r4'][0],990,m[5][0])}{row(*t['r4'][1],1150,m[5][1])}</div>''')
    S.append(f'''<div class="sc" id="s5"><div class="num" style="top:340px">{dg(2)}</div>
 <div class="hl" style="top:500px;font-size:96px">{W(t['h5'])}</div>
{row(*t['r5'],720,m[6])}{LAT(t['d5'],900,m[6]+1.0,48)}</div>''')
    S.append(f'''<div class="sc" id="s6"><div class="num" style="top:340px">{dg(3)}</div>
{LAT('Nachhilfe',500,None,110)}{LAT(t['d6'],650,0.6,50)}{row(*t['r6'][0],780,m[7][0])}{row(*t['r6'][1],940,m[7][1])}</div>''')
    S.append(f'''<div class="sc" id="s7"><div class="num" style="top:340px">{dg(4)}</div>
 <div class="hl" style="top:500px;font-size:96px">{W(t['h7'])}</div>
{row(*t['r7'],720,m[8])}{LAT(t['d7'],900,m[8]+0.6,48)}</div>''')
    S.append(f'''<div class="sc" id="s8"><div class="num" style="top:340px">{dg(5)}</div>
 <div class="big2" style="top:500px" data-t="{m[9]}" data-a="pop"><span class="g">{t['b8']}</span><span class="u">{c['eu']}</span><small>{t['s8']}</small></div>
{LAT(t['d8'],860,m[9]+1.0,52)}</div>''')
    S.append(f'''<div class="sc" id="s9">
 <div class="warn" style="top:400px" data-t="{m[10]}" data-a="pop">{t['w9']}</div>
{LAT('Wohngeld · Kinderzuschlag',580,m[10]+0.5,56)}{row(*t['r9'],720,m[11])}{LAT(t['d9'],900,m[11]+0.6,40)}</div>''')
    S.append(f'''<div class="sc" id="s10">
 <div class="hl" style="top:420px;font-size:100px">{W(t['h10'])}</div>
{row(*t['r10'],680,m[12])}</div>''')
    S.append(f'''<div class="sc" id="s11">
 <div class="hl" style="top:400px;font-size:90px">{W(t['h11'])}</div>
 <div class="bub" style="top:660px" data-t="{m[13]}" data-a="pop"><small>{t['b11s']}</small><b style="font:900 80px V">{t['b11']}</b></div>
 <div class="ok" style="top:1060px;left:50%;font-size:60px" data-t="{m[14]}" data-a="pillx">{t['f11']}</div>
</div>''')
    body=f'''</style></head><body class="{c['cls']}{' tt' if tt else ''}"><div id="st">
<div id="bg"></div><div id="rays"></div><div id="glow"></div><div id="floor"></div><div id="stars"></div><img id="wm" src="{c['logo']}"><div id="scenes">
{chr(10).join(S)}
</div><div id="ft"><div class="q">{Q}</div><div class="ad">{c['url']}</div><div class="ad" style="margin-top:4px">IG {c['ig']} · TikTok {c['tk']}</div></div><div id="nb"><img src="{c['logo']}"><div class="t">WEGWEISER<span>{c['name']}</span></div><div class="h">{c['h']}</div></div><div id="vig"></div><div class="flash" id="flash"></div></div>'''
    js=open('k254-ku.html').read().split('<script>')[1]
    js=re.sub(r'window\.SC=\[\[.*?\]\];',f"window.SC={json.dumps(TM['SC'])};",js)
    js=js.replace("    if(i===10){ $('#url').style.display=TT?'none':''; }\n","").replace("    if(i===11){ $('#lg').style.opacity=TT?0:eo((t-1.5)/0.6); }\n","")
    js=js.replace("  $('#flash').style.opacity=fl;","  $('#flash').style.opacity=fl; $('#wm').style.transform=`rotate(${Math.sin(T0*0.3)*4}deg) scale(${1+Math.sin(T0*0.5)*0.02})`;")
    return head+extra+body+'<script>'+js
TIM=json.load(open('but/timing.json'))
for lang in sys.argv[1:] or ['ku']:
    for tt in (0,1):
        open(f"but-{lang}{'-tt' if tt else ''}.html",'w').write(page(lang,tt,TIM[lang]))
print('ok')
