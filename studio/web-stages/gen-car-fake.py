# Carousel: why fake news about Germany spreads (fa/ku), 8 slides 1080x1350
import sys,os
W=os.path.dirname(os.path.abspath(__file__))
S={
'fa':[
 ('cover','چرا یه خبر ترسناک رو <span class=g>زودتر از حقیقت</span> باور می‌کنیم؟','نگاهی روان‌شناختی به ذهنی که توی غربت، همیشه منتظر یه خبر بده.'),
 ('','ذهنی که هیچ‌وقت کامل آروم نیست',['وقتی مهاجرت می‌کنی، خیلی چیزها به یه نامه، یه قانون یا یه تصمیم بسته‌ست: اقامتت، کارت، آینده‌ی بچه‌هات.','روان‌شناس‌ها به این حالت میگن <b class=g>گوش‌به‌زنگی</b>. ذهن مدام دنبال نشونه‌ی خطره، و هر خبری که بوی خطر بده رو فوراً جدی می‌گیره.','این ضعف نیست. مکانیزم بقاست. ولی دقیقاً همین‌جاست که خبر دروغ راحت راهش رو پیدا می‌کنه.']),
 ('','اول حس می‌کنیم، بعد فکر',['توی مغز ما بخشی به اسم <b class=g>آمیگدال</b> هست؛ زنگ خطر ذهن. این بخش چند صدم ثانیه زودتر از بخش منطقی مغز واکنش نشون میده.','برای همین وقتی یه خبر ترسناک می‌بینیم، اول دلمون می‌لرزه و بعد تازه عقلمون بیدار میشه.','پژوهش دانشگاه MIT روی میلیون‌ها پست نشون داد خبر دروغ تا <b class=g>۷۰٪ بیشتر</b> از خبر راست share میشه. چون خبر دروغ معمولاً عجیب‌تر و ترسناک‌تره.']),
 ('','آشنا، یعنی درست؟',['یه جمله رو یه بار می‌بینیم و شک می‌کنیم. بار دوم کمتر. بار دهم، دیگه به نظرمون یه واقعیت ساده‌ست.','روان‌شناسی به این میگه <b class=g>«اثر حقیقت توهمی»</b>. مغز چیزی رو که آشناست با چیزی که درسته اشتباه می‌گیره.','پس وقتی ده تا پیج یه خبر رو می‌ذارن، حس می‌کنیم «حتماً راسته». در حالی که شاید همه فقط از روی همدیگه کپی کرده باشن.']),
 ('','دنبال تأیید ترس‌هامون',['وقتی از چیزی می‌ترسیم، ناخودآگاه دنبال خبرهایی می‌گردیم که ترسمون رو تأیید کنن، و از کنار خبرهای آرام‌بخش رد میشیم.','به این میگن <b class=g>سوگیری تأیید</b>. ذهن ترجیح میده حق با خودش باشه، حتی اگه اون حق، یه ترس بی‌پایه باشه.','برای همین یه پست ترسناک بیشتر از ده تا توضیح آروم و مستند توی ذهنمون می‌مونه.']),
 ('','ما از سر دلسوزی share می‌کنیم',['بیشتر ما خبر رو برای آزار کسی پخش نمی‌کنیم. پخشش می‌کنیم چون نگران عزیزانمونیم و می‌خوایم زودتر خبردار بشن.','این حس قشنگیه. ولی بعضی پیج‌ها دقیقاً از همین دلسوزی استفاده می‌کنن. چون ترس، بازدید میاره و بازدید یعنی فالوور و پول.','و اینجاست که محبت ما، ناخواسته به ابزار پخش ترس تبدیل میشه.']),
 ('','بهای روانی یه خبر دروغ',['استرس مداوم، بی‌خوابی، تصمیم‌های عجولانه. یکی از ترس Ausbildungش رو ول می‌کنه. یکی درخواستی رو که حقش بود نمیده، چون فکر می‌کنه «فایده نداره».','و آروم‌آروم یه چیز مهم‌تر از دست میره: <b class=g>اعتماد</b>. وقتی بارها فریب بخوریم، دیگه حتی خبر راست و مهم رو هم باور نمی‌کنیم.']),
 ('','یه مکث کوتاه، یه ذهن آزادتر',['بین دیدن یه خبر و share کردنش، یه فاصله‌ی کوچیک هست. همون‌جا قدرت دست خودته.','یه نفس عمیق بکش و از خودت بپرس: منبعش کجاست؟ تاریخش کِیه؟ کل خبره یا فقط یه تیکه‌ش؟ یه رسانه‌ی معتبر دیگه هم همینو گفته؟','اگه جوابی پیدا نکردی، <b class=g>share نکن.</b> این مکث کوچیک، هم از تو محافظت می‌کنه، هم از کسایی که دوستشون داری.']),
 ('end','ترس رو نمیشه کامل حذف کرد، ولی میشه <span class=g>آگاهانه</span> باهاش روبه‌رو شد.',['ما توی <b dir=ltr>Wegweiser</b> برای هر خبر منبع می‌ذاریم، تا خودت بتونی چکش کنی.','خبری دیدی و دلت آروم نیست؟ برامون بفرست. با هم بررسیش می‌کنیم.','تو آخرین بار کِی یه خبر رو باور کردی و بعد فهمیدی دروغ بوده؟ توی کامنت بنویس.']),
],
'ku':[
 ('cover','بۆچی هەواڵێکی ترسناک <span class=g>زووتر لە ڕاستی</span> باوەڕ دەکەین؟','ڕوانینێکی دەروونناسانە بۆ مێشکێک کە لە غەریبیدا هەمیشە چاوەڕێی هەواڵێکی خراپە.'),
 ('','مێشکێک کە هەرگیز بە تەواوی ئارام نییە',['کاتێک کۆچ دەکەیت، زۆر شت بە نامەیەک، یاسایەک یان بڕیارێکەوە بەستراوە: ئیقامەکەت، کارەکەت، داهاتووی منداڵەکانت.','دەروونناسان بەم حاڵەتە دەڵێن <b class=g>ئاگاداریی بەردەوام</b>. مێشک هەمیشە بەدوای نیشانەی مەترسیدا دەگەڕێت، و هەر هەواڵێک بۆنی مەترسی لێبێت، یەکسەر بە جیددی وەریدەگرێت.','ئەمە لاوازی نییە، میکانیزمی مانەوەیە. بەڵام هەر لێرەدایە کە هەواڵی درۆ بە ئاسانی ڕێگای خۆی دەدۆزێتەوە.']),
 ('','یەکەم هەست دەکەین، دواتر بیر',['لە مێشکماندا بەشێک هەیە بە ناوی <b class=g>ئەمیگدالا</b>؛ زەنگی مەترسیی مێشک. ئەم بەشە چەند سەدیەکی چرکە پێش بەشی ژیرانەی مێشک کاردانەوە نیشان دەدات.','بۆیە کاتێک هەواڵێکی ترسناک دەبینین، یەکەم دڵمان دەلەرزێت و دواتر عەقڵمان بەئاگا دێتەوە.','لێکۆڵینەوەی زانکۆی MIT لەسەر ملیۆنان پۆست دەریخست هەواڵی درۆ تا <b class=g>٧٠٪ زیاتر</b> لە هەواڵی ڕاست share دەکرێت، چونکە زۆرجار سەیرتر و ترسناکترە.']),
 ('','ناسراو، واتە ڕاست؟',['ڕستەیەک جارێک دەبینین و گومانمان لێی هەیە. جاری دووەم کەمتر. جاری دەیەم، وەک ڕاستییەکی سادە دەردەکەوێت.','دەروونناسی پێی دەڵێت <b class=g>«کاریگەریی ڕاستیی وەهمی»</b>. مێشک ئەوەی ناسراوە لەگەڵ ئەوەی ڕاستە تێکەڵ دەکات.','بۆیە کاتێک دە پەیج هەواڵێک دادەنێن، هەست دەکەین «دیارە ڕاستە». لە کاتێکدا لەوانەیە هەموویان تەنها لە یەکتری کۆپییان کردبێت.']),
 ('','بەدوای پشتڕاستکردنەوەی ترسەکانماندا',['کاتێک لە شتێک دەترسین، بێ ئاگایی بەدوای ئەو هەواڵانەدا دەگەڕێین کە ترسەکەمان پشتڕاست دەکەنەوە، و بە لای هەواڵە ئارامکەرەوەکاندا تێدەپەڕین.','بەمە دەڵێن <b class=g>لایەنگیریی پشتڕاستکردنەوە</b>. مێشک حەز دەکات خۆی لەسەر حەق بێت، تەنانەت ئەگەر ئەو حەقە ترسێکی بێ بنەما بێت.','بۆیە پۆستێکی ترسناک زیاتر لە دە ڕوونکردنەوەی ئارام و بە سەرچاوە لە مێشکماندا دەمێنێتەوە.']),
 ('','ئێمە لە دڵسۆزییەوە share دەکەین',['زۆربەمان هەواڵ بۆ ئازاردانی کەس بڵاو ناکەینەوە. بڵاوی دەکەینەوە چونکە نیگەرانی خۆشەویستانمانین و دەمانەوێت زووتر ئاگادار بن.','ئەمە هەستێکی جوانە. بەڵام هەندێک پەیج ڕێک ئەم دڵسۆزییە بەکاردەهێنن، چونکە ترس بینەر دەهێنێت و بینەر واتە فۆڵۆوەر و پارە.','و لێرەدایە کە خۆشەویستیی ئێمە بێ ئەوەی بمانەوێت دەبێتە ئامرازی بڵاوکردنەوەی ترس.']),
 ('','باجی دەروونیی هەواڵێکی درۆ',['فشاری دەروونیی بەردەوام، بێخەوی، بڕیاری پەلە. یەکێک لە ترسدا Ausbildung ەکەی جێدەهێڵێت. یەکێک ئەو داواکارییەی کە مافی خۆیەتی نایدات، چونکە وا دەزانێت «سوودی نییە».','و وردە وردە شتێکی گرنگتر لەدەست دەچێت: <b class=g>متمانە</b>. کاتێک چەند جار فریو دەخۆین، تەنانەت هەواڵی ڕاست و گرنگیش باوەڕ ناکەین.']),
 ('','وەستانێکی کورت، مێشکێکی ئازادتر',['لە نێوان بینینی هەواڵێک و share کردنیدا، ماوەیەکی بچووک هەیە. هەر لەوێدا هێز لە دەستی خۆتدایە.','هەناسەیەکی قووڵ هەڵبمژە و لە خۆت بپرسە: سەرچاوەکەی کوێیە؟ مێژووەکەی کەیە؟ هەموو هەواڵەکەیە یان تەنها پارچەیەکی؟ میدیایەکی متمانەپێکراوی تریش هەمان شتی گوتووە؟','ئەگەر وەڵامت نەدۆزییەوە، <b class=g>share ی مەکە.</b> ئەم وەستانە بچووکە هەم تۆ دەپارێزێت، هەم ئەوانەی خۆشت دەوێن.']),
 ('end','ناتوانین ترس بە تەواوی لاببەین، بەڵام دەتوانین <span class=g>بە ئاگاییەوە</span> ڕووبەڕووی ببینەوە.',['ئێمە لە <b dir=ltr>Wegweiser</b> بۆ هەر هەواڵێک سەرچاوە دادەنێین، تا خۆت بتوانیت بیپشکنیت.','هەواڵێکت بینی و دڵت ئارام نییە؟ بۆمانی بنێرە. پێکەوە دەیپشکنین.','دوایین جار کەی هەواڵێکت باوەڕ کرد و دواتر زانیت درۆ بووە؟ لە کۆمێنت بنووسە.']),
]}
def page(L,i,sl):
    K=L=='ku'
    bg='radial-gradient(120% 90% at 50% 15%,#1f7a4a,#0b3a22 60%,#06210f)' if K else 'radial-gradient(120% 90% at 50% 15%,#1d3f8f,#0b1b4d 60%,#050c26)'
    h='@wegweiser_kurdi · wegweiser-news.de/ku' if K else '@wegweiser_farsi · wegweiser-news.de/fa'
    nm='KURDI' if K else 'FARSI'
    hn='@wegweiser_kurdi' if K else '@wegweiser_farsi'
    site='wegweiser-news.de/ku' if K else 'wegweiser-news.de/fa'
    kind,t,body=sl
    css=f'''<meta charset=utf-8><style>
@font-face{{font-family:V;src:url({W}/Vazirmatn-Black.ttf);font-weight:900}}@font-face{{font-family:V;src:url({W}/Vazirmatn-Bold.ttf);font-weight:700}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1350px;background:{bg};color:#fff;font-family:V;direction:rtl;position:relative;overflow:hidden}}
.g{{color:#ffd166}}.wm{{position:absolute;left:50%;top:50%;width:900px;margin:-450px;opacity:.07}}
.hd{{position:absolute;top:34px;left:0;right:0;display:flex;align-items:center;justify-content:center;gap:22px;direction:ltr}}.hd img{{width:118px;filter:drop-shadow(0 6px 18px rgba(0,0,0,.45))}}.hd .nm{{display:flex;flex-direction:column;text-align:left}}.hd b{{font:900 46px/1.05 V;letter-spacing:2px}}.hd b i{{font-style:normal;font-size:26px;letter-spacing:6px;color:#ffd166}}.hd small{{font:700 26px V;opacity:.85;margin-top:6px}}
.pg{{position:absolute;top:44px;left:44px;font:900 26px V;opacity:.6;direction:ltr}}
.ft{{position:absolute;bottom:34px;left:60px;right:60px;text-align:center;direction:ltr;font:900 28px V;padding:16px 20px;border-radius:40px;background:rgba(0,0,0,.28);border:2px solid rgba(255,209,102,.7)}}.ft span{{color:#ffd166}}
.box{{position:absolute;left:80px;right:80px;top:200px;bottom:120px;display:flex;flex-direction:column;justify-content:center}}
.n{{width:110px;height:110px;border-radius:30px;background:#ffd166;color:#1a1405;font:900 64px/110px V;text-align:center;margin-bottom:30px}}
h1{{font:900 66px/1.35 V;margin-bottom:34px}}p{{font:700 37px/1.65 V;margin-bottom:22px}}
.li{{display:flex;gap:24px;align-items:flex-start;font:700 42px/1.5 V;margin-bottom:26px}}.li span{{flex:none;width:62px;height:62px;border-radius:50%;background:rgba(255,209,102,.18);border:3px solid #ffd166;color:#ffd166;font:900 36px/56px V;text-align:center}}
</style>'''
    logo=f'{W}/logo-{L}.png'
    hd=f'<img class=wm src="{logo}"><span class=pg>{i+1}/{len(S[L])}</span><div class=hd><img src="{logo}"><div class=nm><b>WEGWEISER <i>{nm}</i></b><small>{hn}</small></div></div>'
    if kind=='cover':
        inner=f'<h1 style="font-size:82px;text-align:center">{t}</h1><p style="text-align:center;font-size:44px;opacity:.9">{body}</p><p style="text-align:center;margin-top:60px"><span style="background:#ffd166;color:#1a1405;padding:16px 40px;border-radius:50px;font:900 40px V">{"بخوێنەوە 👈" if K else "ورق بزن 👈"}</span></p>'
    elif kind=='list':
        dig='١٢٣٤' if K else '۱۲۳۴'
        inner=f'<h1>{t}</h1>'+''.join(f'<div class=li><span>{dig[j]}</span><div>{x}</div></div>' for j,x in enumerate(body[:4]))+f'<p style="margin-top:20px;font-size:48px">{body[4]}</p>'
    elif kind=='end':
        inner=f'<h1 style="font-size:62px">{t}</h1>'+''.join(f'<p>{x}</p>' for x in body)+f'<p style="margin-top:30px;direction:ltr;text-align:center;font:900 44px V;background:#ffd166;color:#1a1405;border-radius:24px;padding:20px">{"wegweiser-news.de/ku" if K else "wegweiser-news.de/fa"}</p>'
    else:
        lab=('هۆکاری ' if K else 'دلیل ')
        inner=(f'<div class=n>{kind}</div>' if kind else '')+f'<h1>{t}</h1>'+''.join(f'<p>{x}</p>' for x in body)
    src='<div style="position:absolute;bottom:118px;left:0;right:0;text-align:center;direction:ltr;font:700 22px V;opacity:.6">Vosoughi, Roy &amp; Aral, Science 2018</div>' if i==2 else ''
    return css+hd+f'<div class=box>{inner}</div>'+src+f'<div class=ft>IG · TikTok <span>{hn}</span> &nbsp;|&nbsp; {site}</div>'
if __name__=='__main__':
    out=sys.argv[1]
    for L in S:
        for i,sl in enumerate(S[L]): open(f'{out}/car-{L}-{i+1}.html','w').write(page(L,i,sl))
