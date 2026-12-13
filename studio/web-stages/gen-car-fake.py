# Carousel: why fake news about Germany spreads (fa/ku), 8 slides 1080x1350
import sys,os
W=os.path.dirname(os.path.abspath(__file__))
S={
'fa':[
 ('cover','چرا خبرهای دروغ درباره‌ی آلمان این‌قدر زود <span class=g>پخش میشن؟</span>','و چطور گولشون رو نخوریم'),
 ('','هر روز ده‌ها پست می‌بینیم…',['«آلمان فلان قانون رو گذاشته!»','«همه رو دیپورت می‌کنن!»','خیلی‌هاش قدیمی، نصفه یا کاملاً غلطه.','ولی هزاران بار share میشه.']),
 ('۱','احساس سریع‌تر از منطقه',['پژوهش MIT روی میلیون‌ها پست نشون داد خبر دروغ تا <b class=g>۷۰٪ بیشتر</b> از خبر راست share میشه.','چرا؟ چون عجیب‌تره و ترس، خشم یا تعجب درست می‌کنه.','مغز ما اول احساس می‌کنه، بعد فکر.']),
 ('۲','تکرار شبیه حقیقت میشه',['روان‌شناسی بهش میگه <b class=g>«اثر حقیقت توهمی»</b>.','هر چی یه جمله رو بیشتر ببینیم، درست‌تر به نظر میاد، حتی اگه دروغ باشه.','وقتی ۱۰ تا پیج یه خبر رو بذارن، باور میشه.']),
 ('۳','فاصله‌ی زبانی و اعتماد',['خیلی از ما منبع اصلی آلمانی رو نمی‌تونیم بخونیم.','پس به ترجمه‌ی پیج‌ها اعتماد می‌کنیم.','اگه مترجم اشتباه کنه یا عمداً اغراق کنه، همه اشتباه می‌فهمیم.']),
 ('۴','لایک و فالوور',['پست ترسناک بازدید بیشتری می‌گیره.','برای بعضی پیج‌ها مهم نیست خبر درسته یا نه.','مهم اینه که دیده بشه.']),
 ('list','قبل از share، این ۴ سؤال رو بپرس',['منبعش کجاست؟ اسم سایت یا قانون رو گفته؟','تاریخش کِیه؟ جدیده یا مال چند سال پیش؟','همه‌ی خبره یا فقط یه تیکه‌ش؟','یه رسانه‌ی معتبر دیگه هم گفته؟','اگه جواب نداره، <b class=g>share نکن.</b>']),
 ('end','خبر نصفه از بی‌خبری <span class=g>خطرناک‌تره.</span>',['ما توی وگ‌وایزر همیشه منبع می‌ذاریم.','خبری دیدی و مطمئن نیستی؟ برامون بفرست، چکش می‌کنیم.']),
],
'ku':[
 ('cover','بۆچی هەواڵی درۆ دەربارەی ئەڵمانیا ئەوەندە خێرا <span class=g>بڵاو دەبێتەوە؟</span>','و چۆن فریوی نەخۆین'),
 ('','هەموو ڕۆژێک دەیان پۆست دەبینین…',['«ئەڵمانیا فڵان یاسای داناوە!»','«هەمووان دیپۆرت دەکەن!»','زۆربەیان کۆن، نیوەچڵ یان بە تەواوی هەڵەن.','بەڵام هەزاران جار share دەکرێن.']),
 ('١','هەست لە بیرکردنەوە خێراترە',['لێکۆڵینەوەیەکی MIT لەسەر ملیۆنان پۆست دەریخست کە هەواڵی درۆ تا <b class=g>٧٠٪ زیاتر</b> لە هەواڵی ڕاست share دەکرێت.','بۆچی؟ چونکە سەیرترە و ترس، تووڕەیی یان سەرسوڕمان دروست دەکات.','مێشکمان یەکەم هەست دەکات، دواتر بیر دەکاتەوە.']),
 ('٢','دووبارەبوونەوە وەک ڕاستی دەردەکەوێت',['دەروونناسی پێی دەڵێت <b class=g>«کاریگەریی ڕاستیی وەهمی»</b>.','تا ڕستەیەک زیاتر ببینین، ڕاستتر دیارە، تەنانەت ئەگەر درۆش بێت.','کاتێک ١٠ پەیج هەواڵێک دابنێن، باوەڕی پێ دەکرێت.']),
 ('٣','دووریی زمان و متمانە',['زۆرمان ناتوانین سەرچاوە ئەڵمانییەکە بخوێنینەوە.','بۆیە متمانە بە وەرگێڕانی پەیجەکان دەکەین.','ئەگەر وەرگێڕ هەڵە بکات یان بە ئەنقەست زیادەڕۆیی بکات، هەموومان هەڵە تێدەگەین.']),
 ('٤','لایک و فۆڵۆوەر',['پۆستی ترسناک بینەری زیاتری هەیە.','بۆ هەندێک پەیج گرنگ نییە هەواڵەکە ڕاستە یان نا.','گرنگ ئەوەیە ببینرێت.']),
 ('list','پێش share، ئەم ٤ پرسیارە بکە',['سەرچاوەکەی کوێیە؟ ناوی ماڵپەڕ یان یاساکەی گوتووە؟','مێژووەکەی کەیە؟ نوێیە یان هی چەند ساڵ لەمەوبەر؟','هەموو هەواڵەکەیە یان تەنها پارچەیەکی؟','میدیایەکی متمانەپێکراوی تریش گوتوویەتی؟','ئەگەر وەڵامی نییە، <b class=g>share ی مەکە.</b>']),
 ('end','هەواڵی نیوەچڵ لە بێهەواڵی <span class=g>مەترسیدارترە.</span>',['ئێمە لە وێگوایزەر هەمیشە سەرچاوە دادەنێین.','هەواڵێکت بینی و دڵنیا نیت؟ بۆمانی بنێرە، پشکنینی بۆ دەکەین.']),
]}
def page(L,i,sl):
    K=L=='ku'
    bg='radial-gradient(120% 90% at 50% 15%,#1f7a4a,#0b3a22 60%,#06210f)' if K else 'radial-gradient(120% 90% at 50% 15%,#1d3f8f,#0b1b4d 60%,#050c26)'
    h='@wegweiser_kurdi · wegweiser-news.de/ku' if K else '@wegweiser_farsi · wegweiser-news.de/fa'
    nm='KURDI' if K else 'FARSI'
    kind,t,body=sl
    css=f'''<meta charset=utf-8><style>
@font-face{{font-family:V;src:url({W}/Vazirmatn-Black.ttf);font-weight:900}}@font-face{{font-family:V;src:url({W}/Vazirmatn-Bold.ttf);font-weight:700}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;background:{bg};color:#fff;font-family:V;direction:rtl;position:relative;overflow:hidden}}
.g{{color:#ffd166}}.wm{{position:absolute;left:50%;top:50%;width:900px;margin:-450px;opacity:.05}}
.hd{{position:absolute;top:50px;left:60px;right:60px;display:flex;align-items:center;justify-content:space-between;direction:ltr}}.hd img{{width:84px}}.hd b{{font:900 34px V;letter-spacing:2px}}.hd b i{{font-style:normal;font-size:20px;letter-spacing:5px;opacity:.8}}
.pg{{font:900 30px V;opacity:.7}}
.ft{{position:absolute;bottom:46px;left:0;right:0;text-align:center;direction:ltr;font:700 26px V;opacity:.8}}
.box{{position:absolute;left:80px;right:80px;top:210px;bottom:130px;display:flex;flex-direction:column;justify-content:center}}
.n{{width:110px;height:110px;border-radius:30px;background:#ffd166;color:#1a1405;font:900 64px/110px V;text-align:center;margin-bottom:30px}}
h1{{font:900 76px/1.35 V;margin-bottom:40px}}p{{font:700 44px/1.6 V;margin-bottom:26px}}
.li{{display:flex;gap:24px;align-items:flex-start;font:700 42px/1.5 V;margin-bottom:26px}}.li span{{flex:none;width:62px;height:62px;border-radius:50%;background:rgba(255,209,102,.18);border:3px solid #ffd166;color:#ffd166;font:900 36px/56px V;text-align:center}}
</style>'''
    logo=f'{W}/logo-{L}.png'
    hd=f'<img class=wm src="{logo}"><div class=hd><img src="{logo}"><b>WEGWEISER <i>{nm}</i></b><span class=pg>{i+1}/8</span></div>'
    if kind=='cover':
        inner=f'<h1 style="font-size:96px;text-align:center">{t}</h1><p style="text-align:center;font-size:50px;opacity:.9">{body}</p><p style="text-align:center;margin-top:60px"><span style="background:#ffd166;color:#1a1405;padding:16px 40px;border-radius:50px;font:900 40px V">{"بخوێنەوە 👈" if K else "ورق بزن 👈"}</span></p>'
    elif kind=='list':
        dig='١٢٣٤' if K else '۱۲۳۴'
        inner=f'<h1>{t}</h1>'+''.join(f'<div class=li><span>{dig[j]}</span><div>{x}</div></div>' for j,x in enumerate(body[:4]))+f'<p style="margin-top:20px;font-size:48px">{body[4]}</p>'
    elif kind=='end':
        inner=f'<h1 style="font-size:84px">{t}</h1>'+''.join(f'<p>{x}</p>' for x in body)+f'<p style="margin-top:30px;direction:ltr;text-align:center;font:900 44px V;background:#ffd166;color:#1a1405;border-radius:24px;padding:20px">{"wegweiser-news.de/ku" if K else "wegweiser-news.de/fa"}</p>'
    else:
        lab=('هۆکاری ' if K else 'دلیل ')
        inner=(f'<div class=n>{kind}</div>' if kind else '')+f'<h1>{t}</h1>'+''.join(f'<p>{x}</p>' for x in body)
    src='<div style="position:absolute;bottom:90px;left:0;right:0;text-align:center;direction:ltr;font:700 22px V;opacity:.6">Vosoughi, Roy &amp; Aral, Science 2018</div>' if i==2 else ''
    return css+hd+f'<div class=box>{inner}</div>'+src+f'<div class=ft>{h}</div>'
if __name__=='__main__':
    out=sys.argv[1]
    for L in S:
        for i,sl in enumerate(S[L]): open(f'{out}/car-{L}-{i+1}.html','w').write(page(L,i,sl))
