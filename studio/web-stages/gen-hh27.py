# Haushalt 2027 (Regelsatz-Nullrunde, KiZ, AsylbLG, Wohngeld) – fa (IG + TikTok). Voice: vidIQ Connery, no German words spoken.
import re,sys,json
src=open('gen-k10.py').read()
exec(src.split('\nL={')[0])          # head, extra
extra+='''
.row .k.grn{background:linear-gradient(160deg,#5ee08f,#16a34a);color:#fff}
.row .k.lt2{font:900 36px I;direction:ltr}
.de{position:absolute;left:0;right:0;text-align:center}
.big2 .u{font:900 70px V;margin-right:18px}
#s8 .pw{left:305px;top:560px}
#s8 .ph{width:470px;height:880px}
#s8 .scr img{transition:none}
#s8 .im2{opacity:0}
body.tt #s8 .pw{display:none}
#s8 .ttx{display:none}
body.tt #s8 .ttx{display:block}
'''
BASE={'fa':dict(cls='',d='۰۱۲۳۴۵۶۷۸۹',logo='logo-fa.png',name='FARSI',h='@wegweiser_farsi',url='wegweiser-news.de/fa',ig='@wegweiser_farsi',tk='@wegweiser_farsi'),
      'ku':dict(cls='ku',d='٠١٢٣٤٥٦٧٨٩',logo='logo-ku.png',name='KURDI',h='@wegweiser_kurdi',url='wegweiser-news.de/ku',ig='@wegweiser_kurdi',tk='@wegweiser_kurdi')}
LT=lambda s:f'<span class="lt">{s}</span>'
T={'fa':dict(
  h1=['پول','جاب‌سنتر','<span class="g">۲۰۲۷</span>'], b1='۵۶۳', u1='یورو', w1='تا تابستون ۲۰۲۸ بدون افزایش', c1='Bundestag · 27.11.2026',
  h2=['همه‌ی','مطالب','<span class="g">کامل</span>'], s2='توی پیج و سایت ما',
  g3='Grundsicherungsgeld', d3='Regelsatz · برای یه نفر', b3='۵۶۳', r3=[('30.06.2028','بدون تغییر'),('01.07.','تغییر بعدی: ژوئیه، نه ژانویه')],
  g4='Kinderzuschlag', d4='کمک‌هزینه‌ی اضافه‌ی بچه', b4='۲۹۷', s4='برای هر بچه در ماه', r4=('✓','کم نمیشه'),
  g5='AsylbLG', d5='Asylbewerberleistungsgesetz', r5=[('−25 €','بچه‌ها: از ژانویه ۲۰۲۷ تموم میشه'),('31.05.2027','حداکثر، برای پرونده‌های تأییدشده')],
  g6='Wohngeld', d6='کمک‌هزینه‌ی خونه', r6=[('✓','کاهش نه'),('✗','افزایش ژانویه هم نه')], w6='⚠️ فقط توافق دولت، هنوز قانون نشده',
  g7='Bundesrat', d7='قانون Regelsatz', w7='⚠️ هنوز تصویب نهایی نشده', s7='خبر جدید بیاد، همین‌جا میگیم',
  h8=['ماشین‌حساب','<span class="g">رایگان</span>'], s8='کمک‌هزینه‌ی خونه و بچه', t8='لینک توی بیو 👆',
  h9=['با','<span class="g">۵۶۳','یورو</span>','میشه','زندگی','کرد؟'], b9s='نظرت رو بنویس', b9='توی کامنت 👇', f9='فالو یادت نره ♥',
  q='Quelle: Bundestag 27.11.2026 · Haushaltsbegleitgesetz 2027'),
}
T['ku']=dict(
  h1=['پارەی','<span class="lt">Jobcenter</span>','<span class="g">٢٠٢٧</span>'], b1='٥٦٣', u1='یۆرۆ', w1='تا هاوینی ٢٠٢٨ زیاد ناکرێت', c1='Bundestag · 27.11.2026',
  h2=['هەموو','بابەتەکان','<span class="g">بە تەواوی</span>'], s2='لە پەیج و ماڵپەڕەکەمان',
  g3='Grundsicherungsgeld', d3='Regelsatz · بۆ کەسێکی تەنها', b3='٥٦٣', r3=[('30.06.2028','بێ گۆڕان'),('01.07.','گۆڕینی داهاتوو: مانگی ٧، نەک مانگی ١')],
  g4='Kinderzuschlag', d4='یارمەتیی زیادەی منداڵ', b4='٢٩٧', s4='بۆ هەر منداڵێک مانگانە', r4=('✓','کەم ناکرێتەوە'),
  g5='AsylbLG', d5='Asylbewerberleistungsgesetz', r5=[('−25 €','منداڵان: لە جانیوەری ٢٠٢٧ تەواو دەبێت'),('31.05.2027','لانی زۆر، بۆ دۆسیە پەسەندکراوەکان')],
  g6='Wohngeld', d6='یارمەتیی کرێی خانوو', r6=[('✓','کەمکردنەوە نییە'),('✗','زیادکردنی جانیوەریش نییە')], w6='⚠️ تەنها ڕێککەوتنی حکوومەت، هێشتا یاسا نییە',
  g7='Bundesrat', d7='یاسای Regelsatz', w7='⚠️ هێشتا پەسەندی کۆتایی نەکراوە', s7='هەواڵی نوێ هات، لێرە پێت دەڵێین',
  h8=['حاسیبەی','<span class="g">بێبەرامبەر</span>'], s8='یارمەتیی کرێ و منداڵ', t8='لینک لە بایۆدایە 👆',
  h9=['بە','<span class="g">٥٦٣','یۆرۆ</span>','دەژیت؟'], b9s='بیرۆکەت بنووسە', b9='لە کۆمێنت 👇', f9='فۆڵۆ لە بیر نەکەیت ♥',
  q='Quelle: Bundestag 27.11.2026 · Haushaltsbegleitgesetz 2027')
def W(ws): return ' '.join(f'<span class="w">{w}</span>' for w in ws)
def page(lang,tt,TM):
    c=BASE[lang]; t=T[lang]; dg=lambda n:c['d'][n]; S=[]
    def rows(rs,ts,top):
        o=''
        for i,(k,tx) in enumerate(rs):
            cls='grn' if k=='✓' else ('red' if k=='✗' or k.startswith('−') else 'lt2')
            o+=f' <div class="row" style="top:{top+i*165}px" data-t="{ts[i]}" data-a="rise"><span class="k {cls}">{k}</span><span class="tx">{tx}</span></div>\n'
        return o
    S.append(f'''<div class="sc" id="s1">
 <div class="hl" style="top:360px;font-size:{TM.get('h1f',104)}px">{W(t['h1'])}</div>
 <div class="big2" style="top:560px" data-t="1.2" data-a="pop"><span class="g">{t['b1']}</span><span class="u">{t['u1']}</span></div>
 <div class="warn" style="top:830px" data-t="{TM['s1w']}" data-a="pop">{t['w1']}</div>
 <div class="src" style="top:1010px" data-t="{TM['s1w']+0.8:.1f}" data-a="pop">{t['c1']}</div>
</div>''')
    S.append(f'''<div class="sc" id="s2">
 <div class="hl" style="top:400px;font-size:{TM.get('h2f',84)}px">{W(t['h2'])}</div>
 <div class="de" style="top:640px;direction:rtl;font:700 56px V" data-t="0.8" data-a="pop">{t['s2']}</div>
 <div class="ar adr" style="top:780px" data-t="1.4" data-a="rise"><i>WEB</i>{c['url']}</div>
 <div class="ar adr" style="top:930px" data-t="2.0" data-a="rise"><i>IG</i>{c['ig']}</div>
 <div class="ar adr" style="top:1080px" data-t="2.6" data-a="rise"><i>TT</i>{c['tk']}</div>
</div>''')
    S.append(f'''<div class="sc" id="s3"><div class="num" style="top:340px">{dg(1)}</div>
 <div class="hl" style="top:500px;font:900 78px I;direction:ltr"><span class="w g">{t['g3']}</span></div>
 <div class="de" style="top:610px;direction:rtl;font:700 46px V;color:rgba(255,255,255,.8)" data-t="0.6" data-a="pop">{t['d3']}</div>
 <div class="big2" style="top:690px;font-size:130px" data-t="1.0" data-a="pop"><span class="g">{t['b3']}</span><span class="u">{t['u1'] if lang=='fa' else 'یۆرۆ'}</span></div>
{rows(t['r3'],TM['s3r'],900)}</div>''')
    S.append(f'''<div class="sc" id="s4"><div class="num" style="top:340px">{dg(2)}</div>
 <div class="hl" style="top:500px;font:900 84px I;direction:ltr"><span class="w g">{t['g4']}</span></div>
 <div class="de" style="top:620px;direction:rtl;font:700 48px V;color:rgba(255,255,255,.8)" data-t="0.6" data-a="pop">{t['d4']}</div>
 <div class="big2" style="top:710px" data-t="{TM['s4b']}" data-a="pop"><span class="g">{t['b4']}</span><span class="u">{t['u1'] if lang=='fa' else 'یۆرۆ'}</span><small>{t['s4']}</small></div>
{rows([t['r4']],[TM['s4b']-0.6],1060)}</div>''')
    S.append(f'''<div class="sc" id="s5"><div class="num" style="top:340px">{dg(3)}</div>
 <div class="hl" style="top:500px;font:900 96px I;direction:ltr"><span class="w g">{t['g5']}</span></div>
 <div class="de" style="top:640px;font:800 44px I;color:rgba(255,255,255,.8)" data-t="0.4" data-a="pop">{t['d5']}</div>
{rows(t['r5'],TM['s5r'],790)}</div>''')
    S.append(f'''<div class="sc" id="s6"><div class="num" style="top:340px">{dg(4)}</div>
 <div class="hl" style="top:500px;font:900 96px I;direction:ltr"><span class="w g">{t['g6']}</span></div>
 <div class="de" style="top:640px;direction:rtl;font:700 48px V;color:rgba(255,255,255,.8)" data-t="0.5" data-a="pop">{t['d6']}</div>
{rows(t['r6'],TM['s6r'],760)} <div class="warn" style="top:1120px;font-size:44px" data-t="{TM['s6w']}" data-a="pop">{t['w6']}</div>
</div>''')
    S.append(f'''<div class="sc" id="s7">
 <div class="de" style="top:420px;direction:rtl;font:700 54px V;color:rgba(255,255,255,.85)" data-t="0.2" data-a="pop">{t['d7']}</div>
 <div class="hl" style="top:520px;font:900 120px I;direction:ltr"><span class="w g">{t['g7']}</span></div>
 <div class="warn" style="top:760px" data-t="{TM['s7w']}" data-a="pop">{t['w7']}</div>
 <div class="de" style="top:960px;direction:rtl;font:700 50px V" data-t="{TM['s7s']}" data-a="pop">{t['s7']}</div>
</div>''')
    S.append(f'''<div class="sc" id="s8">
 <div class="hl" style="top:330px;font-size:90px">{W(t['h8'])}</div>
 <div class="de" style="top:455px;direction:rtl;font:700 48px V;color:rgba(255,255,255,.85)" data-t="0.5" data-a="pop">{t['s8']}</div>
 <div class="pw" data-t="0.6" data-a="pop"><div class="ph"><div class="scr"><img class="im1" src="hh/s-{lang}-wohngeld.png"><img class="im2" src="hh/s-{lang}-kinderzuschlag.png"></div><div class="isl"></div><div class="shine"></div></div></div>
 <div class="de ttx" style="top:800px;direction:rtl;font:900 70px V" data-t="1.5" data-a="pop">{t['t8']}</div>
</div>''')
    S.append(f'''<div class="sc" id="s9">
 <div class="hl" style="top:400px;font-size:86px">{W(t['h9'])}</div>
 <div class="bub" style="top:740px" data-t="{TM['s9b']}" data-a="pop"><small>{t['b9s']}</small><b style="font:900 80px V">{t['b9']}</b></div>
 <div class="ok" style="top:1130px;left:50%;font-size:60px" data-t="{TM['s9f']}" data-a="pillx">{t['f9']}</div>
</div>''')
    body=f'''</style></head><body class="{c['cls']}{' tt' if tt else ''}"><div id="st">
<div id="bg"></div><div id="rays"></div><div id="glow"></div><div id="floor"></div><div id="stars"></div><img id="wm" src="{c['logo']}"><div id="scenes">
{chr(10).join(S)}
</div><div id="ft"><div class="q">{t['q']}</div><div class="ad">{c['url']}</div><div class="ad" style="margin-top:4px">IG {c['ig']} · TikTok {c['tk']}</div></div><div id="nb"><img src="{c['logo']}"><div class="t">WEGWEISER<span>{c['name']}</span></div><div class="h">{c['h']}</div></div><div id="vig"></div><div class="flash" id="flash"></div></div>'''
    js=open('k254-ku.html').read().split('<script>')[1]
    js=re.sub(r'window\.SC=\[\[.*?\]\];',f"window.SC={json.dumps(TM['SC'])};",js)
    js=js.replace("    if(i===10){ $('#url').style.display=TT?'none':''; }\n","").replace("    if(i===11){ $('#lg').style.opacity=TT?0:eo((t-1.5)/0.6); }\n","")
    # phone: scroll the real screenshots (Wohngeld, then Kinderzuschlag)
    js=js.replace("  $('#flash').style.opacity=fl;","""  $('#flash').style.opacity=fl; $('#wm').style.transform=`rotate(${Math.sin(T0*0.3)*4}deg) scale(${1+Math.sin(T0*0.5)*0.02})`;
  { const [a,b]=SC[7]; const t=T0-a, h=(b-a)/2; const i1=$('#s8 .im1'), i2=$('#s8 .im2');
    const k=cl((t-h)/0.5); i1.style.opacity=1-k; i2.style.opacity=k;
    i1.style.transform=`translateY(${-eio((t-1.2)/(h-1.4))*1100}px)`; i2.style.transform=`translateY(${-eio((t-h-0.6)/(h-1.2))*1100}px)`; }""")
    return head+extra+body+'<script>'+js
TIM=json.load(open('hh/timing.json'))
for lang in sys.argv[1:] or ['fa']:
    for tt in (0,1):
        open(f"hh27-{lang}{'-tt' if tt else ''}.html",'w').write(page(lang,tt,TIM[lang]))
print('ok')
