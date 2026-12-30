# Ausbildung visa § 16a § 16f — cinematic HyperFrames version (ku)
import re, random
END = 171.57
T = [(0.0, 6.11, 'خزمەکەت لە خوار ٣٥ ساڵییە و دەیەوێت بێتە ئەڵمانیا پیشە فێر بێت و هاوکات مووچەش وەربگرێت؟'),
 (6.58, 12.56, 'ئێرە Wegweiser کوردییە، هەموو وردەکارییەکان بە تەواوی لە پەیج و ماڵپەڕەکەمان بخوێنەوە.'),
 (13.08, 18.72, 'ناوی ئەم ڕێگایە ڤیزای Ausbildung ـە، یاساکەی §~16a یە.'),
 (19.37, 27.23, 'Ausbildung واتە فێربوونی پیشەیی: ٢ تا ٣٫٥ ساڵ، هەم لە کۆمپانیا کار دەکەیت، هەم دەچیتە قوتابخانەی پیشەیی.'),
 (27.41, 29.67, 'و لە مانگی یەکەمەوە مووچە وەردەگریت.'),
 (30.15, 35.62, 'کێ دەتوانێت بێت؟ هەر کەسێک لە هەر وڵاتێک کە بۆ هاتنە ئەڵمانیا ڤیزای پێویستە.'),
 (36.62, 40.63, 'مەرجی یەکەم: گرێبەستێکی Ausbildung لەگەڵ کۆمپانیایەک لە ئەڵمانیا.'),
 (41.13, 48.65, 'مەرجی دووەم: زمانی ئەڵمانی زۆرجار لە ئاستی B1. بۆ پەرستاری هەندێک هەرێم B2 دەخوازن.'),
 (48.99, 54.97, 'ئەگەر کۆمپانیاکە ڕازی بێت، دەکرێت بە ئاستێکی نزمتریش بێیت و سەرەتا لە ئەڵمانیا کۆرسی زمان ببینیت.'),
 (55.67, 58.45, 'مەرجی سێیەم: خەرجیی ژیانت دەبێت دابین بێت.'),
 (58.84, 64.73, 'ئەگەر مووچەی Ausbildung لانیکەم ١٠٤٨ یۆرۆی ناپوخت بێت لە مانگێکدا، ئەوە بەسە.'),
 (65.21, 70.47, 'ئەگەر کەمتر بێت، ئەوەی ماوە دەبێت بە حسابی داخراو یان Sperrkonto پیشانی بدەیت.'),
 (71.0, 77.44, 'هێشتا شوێنی Ausbildung ت نەدۆزیوەتەوە؟ ڤیزایەکی تایبەت بۆ گەڕانیش هەیە، §~17.'),
 (77.7, 83.62, 'بەم ڤیزایە تا ٩ مانگ دێیتە ئەڵمانیا بۆ ئەوەی خۆت بەدوای شوێنی Ausbildung دا بگەڕێیت.'),
 (83.91, 90.52, 'مەرجەکەی: خوار ٣٥ ساڵ، زمانی B1، و بڕوانامەی ئامادەیی کە لە وڵاتی خۆت ڕێگەی چوونە زانکۆت پێ بدات.'),
 (91.07, 96.09, 'بۆ ئەم ڤیزایە دەبێت بۆ هەر مانگێک ١٠٩١ یۆرۆ لە Sperrkonto هەبێت.'),
 (96.7, 100.53, 'لە ماوەی گەڕاندا تا ٢٠ سەعات لە هەفتەیەکدا دەتوانیت کار بکەیت.'),
 (100.93, 111.1, 'کام بوارانە پێویستیان بە هێزی کارە؟ پەرستاری، چێشتخانە و هوتێل، کارەبا، دامەزراندنی ئاو و گەرمکردنەوە، نانەوایی و گواستنەوە.'),
 (111.44, 118.12, 'شوێنی Ausbildung لە کوێ بدۆزیتەوە؟ لە ماڵپەڕی Arbeitsagentur و ماڵپەڕی فەرمیی Make~it~in~Germany.'),
 (118.64, 123.31, 'لە ماوەی Ausbildung یشدا تا ٢٠ سەعات لە هەفتەیەکدا دەتوانیت جیا کار بکەیت.'),
 (123.8, 130.95, 'دوای تەواوبوونی Ausbildung چی؟ تا ١٢ مانگ کاتت هەیە کار بدۆزیتەوە و لەم ماوەیەدا هەر کارێک دەتوانیت بکەیت.'),
 (131.18, 136.46, 'کاتێک وەک Fachkraft دامەزرایت، تەنها دوای ٢ ساڵ دەتوانیت ئیقامەی هەمیشەیی وەربگریت.'),
 (136.91, 141.83, 'بەڵام ئاگاداربە: ئیقامەکەت بەستراوە بەو کۆمپانیا و ئەو Ausbildung ـەوە.'),
 (142.0, 147.38, 'ئەگەر وازی لێ بهێنیت، دەبێت زوو شوێنێکی تر بدۆزیتەوە، ئەگینا ئیقامەکەت تووشی کێشە دەبێت.'),
 (147.73, 155.98, 'پارەی ڤیزا ٧٥ یۆرۆیە و داواکارییەکە لە باڵیۆزخانەی ئەڵمانیا لە وڵاتی خۆت پێشکەش دەکەیت، بۆ نموونە لە هەولێر یان بەغدا.'),
 (156.38, 161.43, 'متمانە بەو کەسانە مەکە کە بەڵێنی شوێنی Ausbildung ی مسۆگەر دەدەن و پارەی زۆر وەردەگرن.'),
 (161.96, 166.12, 'هەموو وردەکارییەکان لە وێب ئەپی Wegweiser~News هەیە، لینکەکەی لە بایۆدایە.'),
 (166.6, 170.97, 'ئەم ڤیدیۆیە بۆ ئەو کەسە بنێرە کە دەیەوێت بێتە ئەڵمانیا، پرسیارەکەشت لە کۆمێنت بنووسە.')]

T_OLD = [(0.0, 4.67, 'فامیلت خوار ٣٥ ساڵه و می\u200cخواد بیاد آلمان کار یاد بگیره و همزمان حقوق بگیره؟'),  (5.17, 9.55, 'اینجا Wegweiser فارسیه، همه\u200cی جزئیات رو کامل توی پیج و سایت ما بخون.'),  (10.05, 15.37, 'این راه اسمش ویزای Ausbildung ـه، قانونش §~16a هست.'),  (15.52, 21.75, 'Ausbildung یعنی آموزش حرفه\u200cای: ۲ تا ۳٫۵ سال، هم توی شرکت کار می\u200cکنی، هم به مدرسه\u200cی حرفه\u200cای میری.'),  (21.95, 23.7, 'و از ماه اول حقوق می\u200cگیری.'),  (24.22, 29.04, 'کی می\u200cتونه بیاد؟ هر کسی از هر کشوری که برای اومدن به آلمان ویزا لازم داره.'),  (29.39, 33.41, 'شرط اول: یه قرارداد Ausbildung با یه شرکت توی آلمان.'),  (33.9, 40.14, 'شرط دوم: زمانی ئەڵمانی معمولاً در سطح B1. برای پرستاری بعضی ایالت\u200cها B2 می\u200cخوان.'),  (40.48, 45.3, 'اگه شرکت قبول کنه، میشه با سطح پایین\u200cتر هم اومد و اول توی آلمان کلاس زبان رفت.'),  (45.93, 49.01, 'شرط سوم: خەرجیی ژیان دەبێت دابین بێت.'),  (49.4, 54.35, 'اگه حقوق Ausbildung حداقل ۱۰۴۸ یورو ناخالص در ماه باشه، همین کافیه.'),  (54.77, 59.06, 'اگه کمتر باشه، باقیش رو باید با حساب مسدودی یا Sperrkonto نشون بدی.'),  (59.75, 65.16, 'هنوز جای Ausbildung پیدا نکردی؟ یه ویزای مخصوص جستجو هم هست، §~17.'),  (65.51, 69.59, 'با این ویزا تا ۹ ماه میای آلمان که خودت دنبال جای Ausbildung بگردی.'),  (70.07, 76.32, 'شرطش: خوار ٣٥ ساڵ، زبان B1، و دیپلمی که توی کشور خودت اجازه\u200cی رفتن به دانشگاه رو میده.'),  (76.84, 81.63, 'برای این ویزا باید برای هر ماه ۱۰۹۱ یورو توی Sperrkonto داشته باشی.'),  (81.84, 85.17, 'توی دوران جستجو تا ۲۰ ساعت در هفته می\u200cتونی کار کنی.'),  (85.76, 94.51, 'کدوم رشته\u200cها نیرو لازم دارن؟ پرستاری، رستوران و هتل، برق\u200cکاری، تأسیسات، نانوایی و حمل و نقل.'),  (94.84, 101.81, 'جای Ausbildung رو از کجا پیدا کنی؟ از سایت Arbeitsagentur و سایت رسمی Make~it~in~Germany.'),  (102.15, 106.34, 'توی دوران Ausbildung هم تا ۲۰ ساعت در هفته می\u200cتونی جدا کار کنی.'),  (106.79, 113.42, 'بعد از تموم شدن Ausbildung چی؟ تا ۱۲ ماه وقت داری کار پیدا کنی و توی این مدت هر کاری می\u200cتونی بکنی.'),  (113.67, 119.02, 'وقتی به عنوان Fachkraft کار گرفتی، بعد از فقط ۲ سال می\u200cتونی اقامت دائم بگیری.'),  (119.35, 123.75, 'ولی حواست باشه: اقامتت به هەمان کۆمپانیا و همون Ausbildung بسته\u200cست.'),  (123.93, 128.76, 'اگه ولش کنی، باید زود یه جای دیگه پیدا کنی وگرنه اقامتت مشکل پیدا می\u200cکنه.'),  (129.3, 134.86, 'هزینه\u200cی ویزا ۷۵ یوروئه و درخواست رو از سفارت آلمان توی کشور خودت میدی.'),  (135.17, 140.45, 'به کسایی که قول جای Ausbildung تضمینی میدن و پول زیاد می\u200cگیرن متمانە مەکە.'),  (140.65, 144.88, 'جزئیات کامل توی وب\u200cاپ Wegweiser News هست، لینکش توی بیوئه.'),  (145.24, 149.97, 'این ویدیو رو برای کسی که می\u200cخواد بیاد آلمان بفرست، سؤالت رو هم توی کامنت بنویس.')]
T=[tuple(x) for x in T]  # manual corrected times (NEWT ignored)
_OB=[]; _NB=[]
for o,nn in zip(T_OLD,T): _OB+= [o[0],o[1]]; _NB+=[nn[0],nn[1]]
def SHIFT(x):
    x=float(x)
    if x<=_OB[0]: return x
    for k in range(len(_OB)-1):
        if _OB[k]<=x<=_OB[k+1]:
            f=(x-_OB[k])/max(_OB[k+1]-_OB[k],1e-6); return _NB[k]+f*(_NB[k+1]-_NB[k])
    return x
KEY = set('Make~it~in~Germany. Wegweiser~News ئەڵمانیا مووچەش ٣٥ Wegweiser Ausbildung §~16a ٣٫٥ یەکەمەوە کۆمپانیا B1. B2 ڕازی کۆرسی دابین ١٠٤٨ بەسە. Sperrkonto §~17. ٩ بڕوانامەی ١٠٩١ ٢٠ پەرستاری، چێشتخانە کارەبا، دامەزراندنی نانەوایی Arbeitsagentur ١٢ Fachkraft ٢ هەمیشەیی ئاگاداربە: بەستراوە زوو ٧٥ باڵیۆزخانەی هەولێر بەغدا. مسۆگەر متمانە News بنێرە، کۆمێنت'.split())
LAT = r'[A-Za-zÄÖÜäöüß§0-9\-~.]+'
WT = {}
import numpy as np, subprocess
_raw=subprocess.run(['ffmpeg','-loglevel','error','-i','/home/claude/work/sausb/voice-ku.wav','-ac','1','-ar','8000','-f','f32le','-'],capture_output=True).stdout
_x=np.abs(np.frombuffer(_raw,np.float32)); _n=len(_x)//80*80
ENV=np.convolve(_x[:_n].reshape(-1,80).mean(1),np.ones(3)/3,'same')
PAUSES=[tuple(map(float,l.split())) for l in open('pauses.txt')]
caps = ''; pid = 0; LASTEND=[0.0]
for si, (s, e, txt) in enumerate(T):
    ws = txt.split(); wt = [max(2, len(re.sub(r'[^\w]', '', w))) + 1.2 for w in ws]
    # segments split at punctuation; anchor segment boundaries to real pauses
    segs=[[]]
    for i,w in enumerate(ws):
        segs[-1].append(i)
        if w[-1] in '،؟.:!' and i < len(ws)-1: segs.append([])
    P=[(a,b) for a,b in PAUSES if a>s+0.15 and b<e-0.15]
    tot=sum(wt); cum=0; expb=[]
    for sg in segs[:-1]:
        cum+=sum(wt[i] for i in sg); expb.append(s+(e-s)*cum/tot)
    # DP on segment durations: each segment's speech length should match its text weight
    nb=len(expb); npz=len(P)
    segw=[sum(wt[i] for i in sg) for sg in segs]
    import functools
    R=((e-s)-sum(min(b_-a_,0.8) for a_,b_ in P if b_-a_>=0.15))/tot
    @functools.lru_cache(None)
    def go(j,prev_end_c):
        prev_end=prev_end_c/100
        if j==nb:
            ex=segw[j]*R; return (abs((e-prev_end)-ex)/max(ex,0.4),())
        # option none
        pos=prev_end+segw[j]*R
        c0,ch0=go(j+1,int(round(pos*100)))
        best=(0.5+c0,(None,)+ch0)
        for q in range(npz):
            pa,pb=P[q]
            if pa<=prev_end+0.2 or pb>=e-0.2: continue
            d=pa-prev_end
            if d>segw[j]*R*2.2+0.6: break
            ex=segw[j]*R; c=abs(d-ex)/max(ex,0.4)-1.5*min(pb-pa,0.6)
            c1,ch1=go(j+1,int(round(pb*100)))
            if c+c1<best[0]: best=(c+c1,(q,)+ch1)
        return best
    choice=go(0,int(round(s*100)))[1]
    bnd=[P[q] if q is not None else None for q in choice]
    # recompute expected positions for 'none' boundaries sequentially
    cur_=s
    for j in range(nb):
        if bnd[j]: cur_=bnd[j][1]
        else: expb[j]=cur_+segw[j]*R; cur_=expb[j]
    # build segment time ranges
    rng=[]; cur=s
    for j,sg in enumerate(segs):
        if j<len(expb):
            if bnd[j]: rng.append((cur,bnd[j][0])); cur=bnd[j][1]
            else: rng.append((cur,expb[j])); cur=expb[j]
        else: rng.append((cur,e))
    timed=[]
    for sg,(a0,b0) in zip(segs,rng):
        # inside a segment also skip short inner pauses proportionally (speech-only time)
        tt=sum(wt[i] for i in sg); t=a0; starts=[]
        for i in sg:
            starts.append(t); t+=(b0-a0)*wt[i]/tt
        # snap inner word starts to nearest energy dip (+-0.14s)
        for k in range(1,len(starts)):
            c=int(starts[k]*100); lo=max(c-14,int(starts[k-1]*100)+8); hi=min(c+14,int(b0*100)-6)
            if hi>lo:
                seg=ENV[lo:hi]; m=lo+int(seg.argmin()); starts[k]=m/100+0.02
        for k,i in enumerate(sg):
            st=starts[k]; en=starts[k+1] if k+1<len(starts) else b0
            timed.append((st,en,ws[i])); WT[(si,ws[i])]=st
    pages = []; cur = []
    for it in timed:
        cur.append(it)
        if len(cur) >= 6 or (it[2][-1] in '،.؟:' and len(cur) >= 3):
            pages.append(cur); cur = []
    if cur:
        if pages and len(cur) <= 2: pages[-1] += cur
        else: pages.append(cur)
    for pi_, pg in enumerate(pages):
        p0 = pg[0][0] - 0.08; p1 = pg[-1][1] + 0.12
        if pi_ + 1 < len(pages): p1 = min(p1, pages[pi_+1][0][0] - 0.1)
        elif si + 1 < len(T): p1 = min(p1, T[si+1][0] - 0.1)
        p0 = max(p0, LASTEND[0]); LASTEND[0] = p1
        sp = ''
        for (a, b, w) in pg:
            lat = re.fullmatch(LAT, w.strip('،.؟:')) is not None and not re.fullmatch(r'[۰-۹٠-٩]+', w)
            key = w in KEY or w.strip('،.؟:!') in KEY
            sp += f'<span class="cw{" L" if lat else ""}{" key" if key else ""}" data-a="{a:.2f}" data-b="{b:.2f}">{w.replace("~","&nbsp;")}</span> '
        caps += f'<div id="cp{pid}" class="cap clip" data-start="{p0:.2f}" data-duration="{p1-p0:.2f}" data-track-index="9" dir="rtl">{sp.strip()}</div>\n'
        pid += 1

WARP=[(0.0, 0.0), (2.42, 2.42), (2.85, 2.85), (9.71, 9.71), (10.43, 10.43), (15.21, 15.21), (16.13, 16.13), (18.63, 21.81), (18.83, 22.07), (27.69, 29.63), (28.48, 30.08), (36.95, 39.04), (37.17, 39.6), (39.04, 44.17), (39.6, 44.52), (41.28, 47.15), (41.62, 47.54), (47.15, 56.02), (47.54, 56.33), (53.85, 61.31), (55.02, 61.84), (56.02, 64.45), (56.33, 65.1), (61.31, 70.18), (61.84, 70.92), (70.18, 80.02), (70.92, 80.31), (74.35, 83.32), (74.63, 83.54), (80.02, 88.07), (80.31, 88.44), (84.8, 94.14), (85.03, 94.62), (95.47, 100.8), (95.8, 100.97), (105.83, 106.2), (106.5, 106.5), (112.74, 112.74), (112.98, 112.98), (121.9, 121.9), (122.05, 122.05), (124.04, 124.04), (124.19, 124.19), (129.55, 129.55), (130.56, 130.56), (134.05, 134.05), (134.15, 134.15), (137.53, 137.53), (138.56, 138.56), (142.16, 142.16), (142.47, 142.47), (146.44, 146.44), (146.78, 146.78), (154.37, 154.37), (154.97, 154.97), (159.94, 159.94), (160.1, 160.1), (164.93, 164.93), (165.35, 165.35), (170.58, 170.58), (170.76, 170.76), (172.95, 172.95), (173.05, 173.05), (174.82, 174.82)]
def warp(x):
    x=float(x)
    if x<=WARP[0][0]: return x
    for (a0,b0),(a1,b1) in zip(WARP,WARP[1:]):
        if a0<=x<=a1: return b0+(b1-b0)*(x-a0)/(a1-a0) if a1>a0 else b0
    return x
def Wn(si,w,off=0.0): return WT[(si,w)]+off+0.08
def W(si, w, off=0.0):
    return f'@{WT[(si, w)] + off + 0.08:.2f}'

# ---------- icons ----------
I = dict(
 doc='<path d="M14 3H6a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V9z"/><path d="M14 3v6h6M9 14h6M9 17h4"/>',
 who='<circle cx="12" cy="8" r="4"/><path d="M4 21c1-5 15-5 16 0"/>',
 euro='<path d="M18 6a7 7 0 1 0 0 12M4 10h10M4 14h10"/>',
 star='<path d="M12 3l2.7 5.6 6.3.9-4.5 4.3 1 6.2L12 17l-5.5 3 1-6.2L3 9.5l6.3-.9z"/>',
 book='<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 19a2 2 0 0 1 2-2h13"/>',
 uni='<path d="M2 9l10-5 10 5-10 5z"/><path d="M6 11v5c3 2 9 2 12 0v-5"/>',
 job='<rect x="3" y="8" width="18" height="12" rx="2"/><path d="M9 8V5h6v3M3 13h18"/>',
 cake='<path d="M4 21h16v-8H4zM4 16c2 1 4 1 6 0s4-1 6 0 4 1 4 0M12 13V9M12 6v.01"/>',
 cert='<rect x="3" y="4" width="18" height="13" rx="2"/><circle cx="12" cy="18" r="3"/><path d="M7 8h10M7 11h6"/>',
 bank='<path d="M3 21h18M5 21V10M19 21V10M9 21v-7M15 21v-7M2 10l10-6 10 6z"/>',
 eye='<circle cx="11" cy="11" r="6"/><path d="M20 20l-4.5-4.5"/>',
 map='<path d="M9 4 3 6v14l6-2 6 2 6-2V4l-6 2z"/><path d="M9 4v14M15 6v14"/>',
 moon='<path d="M20 14A8 8 0 1 1 10 4a6 6 0 0 0 10 10z"/>',
 cal='<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
 lock='<rect x="4" y="10" width="16" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>',
 plane='<path d="M2 16l20-8-6 12-3-6z"/>',
 shield='<path d="M12 3l8 3v6c0 5-4 8-8 9-4-1-8-4-8-9V6z"/>',
 clock='<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 nurse='<path d="M12 21s-8-5-8-11a4.5 4.5 0 0 1 8-3 4.5 4.5 0 0 1 8 3c0 6-8 11-8 11z"/><path d="M12 9v5M9.5 11.5h5"/>',
 food='<path d="M7 3v8M5 3v5a2 2 0 0 0 4 0V3M7 11v10M17 3c-2 0-3 3-3 6h3v12"/>',
 tool='<path d="M14 6a4 4 0 0 0 5 5l-8 8a2 2 0 0 1-3-3l8-8a4 4 0 0 0-2-2z"/>',
 fam='<circle cx="7" cy="6" r="2.6"/><circle cx="17" cy="6" r="2.6"/><circle cx="12" cy="12.5" r="2"/><path d="M3 20v-5a4 4 0 0 1 8 0M13 15a4 4 0 0 1 8 0v5M9.5 21a2.5 2.5 0 0 1 5 0"/>',
 back='<path d="M9 14 4 9l5-5"/><path d="M4 9h11a5 5 0 0 1 0 10h-3"/>',
 queue='<circle cx="5" cy="8" r="2"/><circle cx="12" cy="8" r="2"/><circle cx="19" cy="8" r="2"/><path d="M2 18c0-3 6-3 6 0M9 18c0-3 6-3 6 0M16 18c0-3 6-3 6 0"/>',
 web='<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/>',
 send='<path d="M4 12l16-8-6 16-3-6z"/>',
 chat='<path d="M4 5h16v11H9l-5 4z"/><path d="M8 9h8M8 12h5"/>',
 chk='<path d="M5 12l5 5 9-10"/>', x='<path d="M6 6l12 12M18 6 6 18"/>',
)
def ico(n, cls='ico', st=''):
    return f'<div class="{cls}" style="{st}"><svg viewBox="0 0 24 24">{I[n]}</svg></div>'
IG = '<span class="lg ig"><svg viewBox="0 0 24 24"><rect x="3.5" y="3.5" width="17" height="17" rx="5" fill="none" stroke="#fff" stroke-width="2"/><circle cx="12" cy="12" r="4" fill="none" stroke="#fff" stroke-width="2"/><circle cx="17.2" cy="6.8" r="1.2" fill="#fff"/></svg></span>'
TT = '<span class="lg tt"><svg viewBox="0 0 24 24"><path d="M14 3v11.5a3.5 3.5 0 1 1-3.5-3.5" fill="none" stroke="#25f4ee" stroke-width="2.4" transform="translate(-1 1)"/><path d="M14 3v11.5a3.5 3.5 0 1 1-3.5-3.5" fill="none" stroke="#fe2c55" stroke-width="2.4" transform="translate(1 -1)"/><path d="M14 3v11.5a3.5 3.5 0 1 1-3.5-3.5M14 3c.5 2.6 2.4 4.3 5 4.5" fill="none" stroke="#fff" stroke-width="2.4"/></svg></span>'
WEB = '<span class="lg wb"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="8.5" fill="none" stroke="#1a1405" stroke-width="2"/><path d="M3.5 12h17M12 3.5c3 3 3 14 0 17M12 3.5c-3 3-3 14 0 17" fill="none" stroke="#1a1405" stroke-width="2"/></svg></span>'

S = []  # (id, start, end, html, js)
def scene(sid, a, b, html, js=''):
    a2=SHIFT(a) if a>0 else 0; b2=SHIFT(b) if b<END else b
    js=re.sub(r'(?<![@\w./*\-])(\d+\.\d+|\d{2,3})(?=\s*\))', lambda m: f'{SHIFT(m.group(1)):.2f}', js)
    js=js.replace('@','')
    S.append((sid, a2, b2, html, js))

# s0 hook
scene('s0', 0, 4.95, f'''
<div id="s0a" class="card" style="position:absolute;left:110px;top:60px;width:390px;height:380px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:22px">{ico("tool","ico","width:150px;height:150px")}<div style="font:900 50px V">فێربوونی پیشە</div></div>
<div id="s0p" style="position:absolute;left:490px;top:190px;width:100px;text-align:center;font:900 110px I;color:var(--gold)">+</div>
<div id="s0b" class="card" style="position:absolute;left:580px;top:60px;width:390px;height:380px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:22px;border-color:rgba(46,212,122,.6)">{ico("euro","ico icg","width:150px;height:150px")}<div style="font:900 50px V">مووچەی مانگانە</div></div>
<div id="s0age" style="position:absolute;left:0;right:0;top:520px;text-align:center"><span id="s0ai" style="display:inline-block;padding:18px 60px;border-radius:60px;background:linear-gradient(160deg,#ffdf8a,#e3a024);color:#1a1405;font:900 64px V">خوار ٣٥ ساڵ</span></div>
<div id="s0t" class="big" style="top:690px;font-size:96px" dir="rtl">وەرە <span class="gold">ئەڵمانیا</span></div>''', f'''
tl.from("#s0a",{{x:-300,opacity:0,filter:"blur(12px)",duration:.6,ease:"expo.out"}},0.1);
tl.from("#s0b",{{x:300,opacity:0,filter:"blur(12px)",duration:.6,ease:"expo.out"}},{W(0,'مووچەش',-.2)});
tl.from("#s0p",{{scale:0,rotation:-90,duration:.4,ease:"back.out(2)"}},{W(0,'مووچەش',-.3)});
tl.from("#s0ai",{{scale:0,duration:.45,ease:"back.out(2)"}},{W(0,'٣٥')});
tl.from("#s0t",{{opacity:0,y:40,filter:"blur(12px)",duration:.5,ease:"expo.out"}},{W(0,'ئەڵمانیا')});
''')
# s2 promo
scene('s2', 5.05, 9.95, f'''
<img id="s2logo" src="assets/logo-ku.png" style="position:absolute;left:380px;top:20px;width:320px;height:320px;filter:drop-shadow(0 20px 50px rgba(245,196,81,.35))" />
<div id="s2ring" style="position:absolute;left:350px;top:-10px;width:380px;height:380px;border-radius:50%;border:4px solid var(--gold);opacity:.6"></div>
<div id="s2t" class="big" style="top:390px;font-size:76px" dir="rtl">هەموو وردەکارییەکان <span class="gold">بە تەواوی</span></div>
<div id="s2a" class="card chip" style="top:560px">{WEB}wegweiser-news.de/ku</div>
<div id="s2b" class="card chip" style="top:700px">{IG}@wegweiser_kurdi</div>
<div id="s2c" class="card chip" style="top:840px">{TT}@wegweiser_kurdi.de</div>''', '''
tl.from("#s2logo",{scale:0,rotation:-180,duration:.9,ease:"back.out(1.4)"},5.15);
tl.fromTo("#s2ring",{scale:.6,opacity:.8},{scale:1.5,opacity:0,duration:1.2,ease:"power2.out"},5.5);
tl.from("#s2t",{opacity:0,y:40,filter:"blur(12px)",duration:.6,ease:"expo.out"},5.7);
tl.from(["#s2a","#s2b","#s2c"],{x:-160,opacity:0,duration:.6,ease:"expo.out",stagger:.18},6.2);
tl.from("#s2 .lg",{scale:0,rotation:-30,duration:.5,ease:"back.out(2)",stagger:.18},6.4);
''')
# s3 title
hk = ''.join(f'<span class="lt" style="display:inline-block">{c}</span>' for c in 'Ausbildung')
scene('s3', 9.95, 15.45, f'''
<div id="s3k" style="position:absolute;left:0;right:0;top:250px;text-align:center;font:900 130px I;direction:ltr">{hk}</div>
<div id="s3bar" style="position:absolute;left:190px;right:190px;top:420px;height:4px;background:linear-gradient(90deg,transparent,var(--gold),transparent)"></div>
<div id="s3p" class="badge" style="top:480px">§ 16a<div class="sh" id="s3sh"></div></div>
<div id="s3s" style="position:absolute;left:0;right:0;top:710px;text-align:center;font:900 46px I;direction:ltr;color:var(--muted)">AufenthG · Visum zur Berufsausbildung</div>''', f'''
tl.from("#s3k .lt",{{opacity:0,y:60,filter:"blur(10px)",duration:.45,ease:"expo.out",stagger:.04}},{W(2,'Ausbildung',-.2)});
tl.from("#s3bar",{{scaleX:0,duration:.8,ease:"expo.out"}},{W(2,'Ausbildung',.3)});
tl.from("#s3p",{{scale:.3,opacity:0,rotationX:70,duration:.7,ease:"back.out(1.5)"}},{W(2,'§~16a',-.2)});
tl.fromTo("#s3sh",{{x:0}},{{x:900,duration:.9,ease:"power2.inOut"}},{W(2,'§~16a',.5)});
tl.from("#s3s",{{opacity:0,duration:.4}},{W(2,'§~16a',.3)});
''')
# s4 company + school + salary
scene('s4', 15.45, 23.95, f'''
<div id="s4a" class="card" style="position:absolute;left:100px;top:30px;width:410px;height:330px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px">{ico("job","ico","width:130px;height:130px")}<div style="font:900 50px V">کار لە کۆمپانیا</div></div>
<div id="s4b" class="card" style="position:absolute;left:570px;top:30px;width:410px;height:330px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px">{ico("book","ico","width:130px;height:130px")}<div style="font:900 50px V">قوتابخانەی پیشەیی</div></div>
<div id="s4l" style="position:absolute;left:120px;right:120px;top:440px;height:20px;border-radius:10px;background:rgba(255,255,255,.12);direction:ltr"><i id="s4f" style="position:absolute;left:0;top:0;bottom:0;width:100%;border-radius:10px;background:linear-gradient(90deg,#f5c451,#2ed47a);transform-origin:0 50%"></i></div>
<div id="s4y" dir="rtl" style="position:absolute;left:0;right:0;top:490px;text-align:center;font:900 70px V">٢ تا ٣٫٥ <span class="gold">ساڵ</span></div>
<div id="s4c" class="card row2 okc" style="top:640px" dir="rtl">{ico("euro","ico icg")}<div class="tx">مووچە لە مانگی یەکەمەوە</div><div class="ok">✓</div></div>''', f'''
tl.from("#s4a",{{y:80,opacity:0,filter:"blur(12px)",duration:.6,ease:"expo.out"}},{W(3,'کۆمپانیا',-.3)});
tl.from("#s4b",{{y:80,opacity:0,filter:"blur(12px)",duration:.6,ease:"expo.out"}},{W(3,'قوتابخانەی')});
tl.from("#s4l",{{opacity:0,duration:.3}},{W(3,'٢',-.2)});
tl.from("#s4f",{{scaleX:0,duration:1.4,ease:"power2.inOut"}},{W(3,'٢')});
tl.from("#s4y",{{opacity:0,y:30,duration:.5,ease:"expo.out"}},{W(3,'٢')});
tl.from("#s4c",{{x:300,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{W(4,'مانگی')});
tl.fromTo("#s4c .ico",{{scale:1}},{{scale:1.2,duration:.2,yoyo:true,repeat:1}},{W(4,'مووچە')});
''')
# s5 who
scene('s5', 23.95, 29.25, f'''
<div id="s5g" style="position:absolute;left:320px;top:20px;width:440px;height:440px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#2c9a6a,#0d5236 60%,#06281b);box-shadow:0 0 100px rgba(60,200,130,.3)"><svg viewBox="0 0 24 24" style="width:100%;height:100%;fill:none;stroke:rgba(245,196,81,.6);stroke-width:.6">{I["web"]}</svg></div>
<div id="s5q" class="big" style="top:500px;font-size:84px" dir="rtl">کێ دەتوانێت <span class="gold">بێت؟</span></div>
<div id="s5t" class="big" style="top:660px;font-size:56px" dir="rtl">هەر کەسێک لە هەر وڵاتێک کە <span class="gold">ڤیزای پێویستە</span></div>''', f'''
tl.from("#s5g",{{scale:.5,opacity:0,rotation:-60,duration:.9,ease:"expo.out"}},24.1);
tl.fromTo("#s5g svg",{{rotation:0}},{{rotation:40,duration:5,ease:"none"}},24.1);
tl.from("#s5q",{{opacity:0,y:40,filter:"blur(12px)",duration:.5,ease:"expo.out"}},24.3);
tl.from("#s5t",{{opacity:0,y:40,filter:"blur(12px)",duration:.5,ease:"expo.out"}},{W(5,'هەر')});
''')
# s6 conditions 1-2 (+ note)
scene('s6', 29.25, 45.6, f'''
<div id="c1" class="card cond" style="top:0" dir="rtl"><div class="nm">١</div>{ico("doc")}<div class="tx">گرێبەستی <span class="L">Ausbildung</span> لەگەڵ کۆمپانیایەک</div></div>
<div id="c2" class="card cond" style="top:230px" dir="rtl"><div class="nm">٢</div>{ico("chat")}<div class="tx">زمانی ئەڵمانی <span class="L">B1</span><small>پەرستاری: هەندێکجار <span class="L">B2</span></small></div></div>
<div id="c3" class="card" style="position:absolute;left:150px;right:150px;top:520px;height:260px;padding:34px 40px;display:flex;flex-direction:column;justify-content:center;gap:14px;border-color:rgba(245,196,81,.6)" dir="rtl"><div style="font:900 46px V;color:var(--gold)">کۆمپانیا ڕازی بێت؟</div><div style="font:900 44px V">ئاستی نزمتر + کۆرسی زمان لە ئەڵمانیا</div></div>''', f'''
tl.from("#c1",{{x:300,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{W(6,'گرێبەستێکی',-.2)});
tl.from("#c2",{{x:-300,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{W(7,'زمانی',-.2)});
tl.from("#c2 small",{{opacity:0,y:20,duration:.4}},{W(7,'پەرستاری')});
tl.from("#c3",{{y:100,opacity:0,filter:"blur(12px)",duration:.6,ease:"expo.out"}},{W(8,'کۆمپانیاکە',-.2)});
''')
# s7 money
scene('s7', 45.6, 59.4, f'''
<div id="s7h" class="card cond" style="top:0" dir="rtl"><div class="nm">٣</div>{ico("euro")}<div class="tx">خەرجیی ژیان دەبێت دابین بێت</div></div>
<div id="s7m" class="card" style="position:absolute;left:110px;right:110px;top:240px;height:300px;padding:36px 46px;direction:ltr">
 <div style="display:flex;justify-content:space-between;align-items:baseline"><div style="font:900 34px I;color:var(--muted)">Ausbildungsvergütung</div><div style="font:900 80px I;color:var(--gold)"><span id="s7n">0</span> €</div></div>
 <div style="position:relative;margin-top:36px;height:64px;border-radius:32px;background:rgba(255,255,255,.1);overflow:hidden"><i id="s7a" style="position:absolute;left:0;top:0;bottom:0;width:100%;border-radius:32px;background:linear-gradient(90deg,#5ee8a0,#16a34a);transform-origin:0 50%"></i></div>
 <div style="margin-top:18px;font:900 34px V;text-align:right" dir="rtl">لانیکەمی ناپوخت لە مانگێکدا → <span style="color:var(--green)">بەسە ✓</span></div>
</div>
<div id="s7s" class="card" style="position:absolute;left:110px;right:110px;top:600px;height:240px;padding:30px 46px;direction:ltr;border-color:rgba(245,196,81,.6)">
 <div style="font:900 38px V;text-align:right" dir="rtl">کەمترە؟ ئەوەی ماوە بە <span class="L gold">Sperrkonto</span></div>
 <div style="position:relative;margin-top:30px;height:64px;border-radius:32px;background:rgba(255,255,255,.1);overflow:hidden;display:flex"><i id="s7b1" style="display:block;width:62%;height:100%;background:linear-gradient(90deg,#5ee8a0,#16a34a)"></i><i id="s7b2" style="display:block;width:38%;height:100%;background:linear-gradient(90deg,#ffdf8a,#e3a024);transform-origin:0 50%"></i></div>
</div>''', f'''
tl.from("#s7h",{{x:300,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{W(9,'مەرجی',-.1)});
tl.from("#s7m",{{y:120,opacity:0,duration:.6,ease:"expo.out"}},{W(10,'مووچەی',-.2)});
tl.from("#s7a",{{scaleX:0,duration:1.3,ease:"power2.inOut"}},{W(10,'١٠٤٨',-.3)});
const c7={{v:0}};tl.to(c7,{{v:1048,duration:1.3,ease:"power3.out",onUpdate:()=>{{document.getElementById("s7n").textContent=Math.round(c7.v).toLocaleString("de-DE")}}}},{W(10,'١٠٤٨',-.3)});
tl.from("#s7s",{{y:120,opacity:0,duration:.6,ease:"expo.out"}},{W(11,'کەمتر')});
tl.from("#s7b2",{{scaleX:0,duration:1,ease:"power2.out"}},{W(11,'Sperrkonto')});
''')
# s8 search visa
scene('s8', 59.4, 69.85, f'''
<div id="s8q" class="big" style="top:0;font-size:70px" dir="rtl">هێشتا شوێنی <span class="L">Ausbildung</span> ت نییە؟</div>
<div id="s8m" style="position:absolute;left:150px;top:170px;width:300px;height:300px">{ico("eye","ico","width:100%;height:100%;border-radius:50%")}</div>
<div id="s8p" class="badge" style="top:200px;left:auto;right:110px;margin-left:0;width:440px;height:170px;font-size:96px">§ 17<div class="sh" id="s8sh"></div></div>
<div id="s8s" style="position:absolute;right:110px;top:385px;width:440px;text-align:center;font:900 38px V" dir="rtl">ڤیزای گەڕان</div>
<div id="s8c" class="card" style="position:absolute;left:250px;right:250px;top:560px;height:300px;display:flex;flex-direction:column;align-items:center;justify-content:center"><div style="font:900 170px/1 I;color:var(--gold)" id="s8n">0</div><div style="font:900 50px V">مانگ لە ئەڵمانیا</div></div>''', f'''
tl.from("#s8q",{{opacity:0,y:40,filter:"blur(12px)",duration:.5,ease:"expo.out"}},59.6);
tl.from("#s8m",{{scale:0,rotation:-40,duration:.5,ease:"back.out(1.8)"}},{W(12,'ڤیزایەکی',-.3)});
tl.to("#s8m",{{x:40,y:-30,duration:1,ease:"sine.inOut",yoyo:true,repeat:3}},{W(12,'ڤیزایەکی')});
tl.from("#s8p",{{scale:.3,opacity:0,duration:.6,ease:"back.out(1.6)"}},{W(12,'§~17.',-.2)});
tl.fromTo("#s8sh",{{x:0}},{{x:700,duration:.9,ease:"power2.inOut"}},{W(12,'§~17.',.4)});
tl.from("#s8s",{{opacity:0,duration:.4}},{W(12,'گەڕانیش')});
tl.from("#s8c",{{y:100,opacity:0,duration:.6,ease:"expo.out"}},{W(13,'٩',-.4)});
const c8={{v:0}};tl.to(c8,{{v:9,duration:1,ease:"power2.out",onUpdate:()=>{{document.getElementById("s8n").textContent=Math.round(c8.v)}}}},{W(13,'٩',-.3)});
''')
# s9 search conditions
scene('s9', 69.85, 85.5, f'''
<div id="q1" class="pillc2" style="left:90px;top:0">خوار ٣٥ ساڵ</div>
<div id="q2" class="pillc2" style="left:400px;top:0"><span class="L">B1</span> ئەڵمانی</div>
<div id="q3" class="pillc2" style="left:710px;top:0"><span style="font-size:32px">بڕوانامەی ئامادەیی</span></div>
<div id="q4" style="position:absolute;left:180px;top:180px;width:720px;height:340px;border-radius:40px;background:linear-gradient(135deg,#1f7a52,#0a3a28 60%,#2a1d05);border:2px solid rgba(245,196,81,.5);box-shadow:0 50px 100px rgba(0,0,0,.6);padding:40px 50px;direction:ltr">
 <div style="display:flex;justify-content:space-between;align-items:center"><div style="font:900 42px I;letter-spacing:2px">Sperrkonto</div>{ico("lock","ico","width:72px;height:72px")}</div>
 <div style="margin-top:40px;font:700 30px I;color:var(--muted)">pro Monat · 2026</div>
 <div style="font:900 120px/1 I;color:var(--gold)"><span id="s9n">0</span> €</div>
</div>
<div id="q5" class="card row2" style="top:600px" dir="rtl">{ico("clock")}<div class="tx">کار تا ٢٠ سەعات لە هەفتەیەکدا</div></div>''', f'''
tl.from("#q1",{{scale:.3,opacity:0,y:40,duration:.5,ease:"back.out(1.8)"}},{W(14,'٣٥',-.3)});
tl.from("#q2",{{scale:.3,opacity:0,y:40,duration:.5,ease:"back.out(1.8)"}},{W(14,'B1،',-.2)});
tl.from("#q3",{{scale:.3,opacity:0,y:40,duration:.5,ease:"back.out(1.8)"}},{W(14,'بڕوانامەی',-.1)});
tl.from("#q4",{{rotationX:60,y:200,opacity:0,duration:.9,ease:"expo.out"}},{W(15,'ئەم',-.1)});
const c9={{v:0}};tl.to(c9,{{v:1091,duration:1.3,ease:"power3.out",onUpdate:()=>{{document.getElementById("s9n").textContent=Math.round(c9.v).toLocaleString("de-DE")}}}},{W(15,'١٠٩١',-.3)});
tl.from("#q5",{{y:80,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{W(16,'٢٠',-.4)});
''')
# s10 fields
F=[('nurse','پەرستاری','پەرستاری،'),('food','چێشتخانە و هوتێل','چێشتخانە'),('tool','کارەبا','کارەبا،'),('bank','ئاو و گەرمکردنەوە','دامەزراندنی'),('cake','نانەوایی','نانەوایی'),('plane','گواستنەوە','گواستنەوە.')]
h=f'<div id="s10q" class="big" style="top:0;font-size:66px" dir="rtl">کام بوارانە <span class="gold">هێزی کاریان پێویستە؟</span></div>'
for i,(ic,t,_) in enumerate(F):
    x=90+(i%2)*480; y=150+(i//2)*250
    h+=f'<div id="f{i}" class="card ftile" style="left:{x}px;top:{y}px" dir="rtl">{ico(ic)}<div class="tx">{t}</div></div>'
js='tl.from("#s10q",{opacity:0,y:40,filter:"blur(12px)",duration:.5,ease:"expo.out"},85.9);\n'
for i,(_,_,k) in enumerate(F):
    js+=f'tl.from("#f{i}",{{scale:.6,opacity:0,y:40,filter:"blur(10px)",duration:.5,ease:"back.out(1.6)"}},{W(17,k,-.15)});\n'
scene('s10', 85.5, 94.7, h, js)
# s11 where to find
scene('s11', 94.7, 102.0, '''
<div id="s11q" class="big" style="top:0;font-size:66px" dir="rtl">لە کوێ <span class="gold">بیدۆزیتەوە؟</span></div>
<div id="w1" class="brw" style="top:150px"><div class="bar"><i style="background:#ff5f57"></i><i style="background:#febc2e"></i><i style="background:#28c840"></i><div class="u">arbeitsagentur.de · Jobbörse</div></div><div class="bd"><b>Ausbildungsplätze</b><s style="width:85%"></s><s style="width:70%"></s></div></div>
<div id="w2" class="brw" style="top:520px"><div class="bar"><i style="background:#ff5f57"></i><i style="background:#febc2e"></i><i style="background:#28c840"></i><div class="u">make-it-in-germany.com</div></div><div class="bd"><b>Ausbildung in Deutschland</b><s style="width:80%"></s><s style="width:60%"></s></div></div>''', f'''
tl.from("#s11q",{{opacity:0,y:40,filter:"blur(12px)",duration:.5,ease:"expo.out"}},95.0);
tl.from("#w1",{{rotationX:40,y:160,opacity:0,duration:.7,ease:"expo.out"}},{W(18,'Arbeitsagentur',-.2)});
tl.from("#w2",{{rotationX:40,y:160,opacity:0,duration:.7,ease:"expo.out"}},{W(18,'Make~it~in~Germany.',-.2)});
''')
# s12 side job
scene('s12', 102.0, 106.55, f'''
<div id="s12c" style="position:absolute;left:340px;top:60px;width:400px;height:400px"><svg viewBox="0 0 100 100" style="width:100%;height:100%;transform:rotate(-90deg)"><circle cx="50" cy="50" r="42" fill="none" stroke="rgba(255,255,255,.12)" stroke-width="9"/><circle id="s12r" cx="50" cy="50" r="42" fill="none" stroke="#f5c451" stroke-width="9" stroke-linecap="round" stroke-dasharray="263.9" stroke-dashoffset="263.9"/></svg><div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;direction:ltr"><b id="s12n" style="font:900 140px/1 I">0</b><span style="font:900 34px V">سەعات لە هەفتەدا</span></div></div>
<div id="s12t" class="big" style="top:540px;font-size:64px" dir="rtl">کاری لاوەکی لە ماوەی <span class="L gold">Ausbildung</span></div>''', f'''
tl.from("#s12c",{{scale:.6,opacity:0,duration:.6,ease:"expo.out"}},102.2);
tl.to("#s12r",{{strokeDashoffset:263.9*(1-20/40),duration:1.3,ease:"power2.out"}},{W(19,'٢٠',-.3)});
const c12={{v:0}};tl.to(c12,{{v:20,duration:1.3,ease:"power2.out",onUpdate:()=>{{document.getElementById("s12n").textContent=Math.round(c12.v)}}}},{W(19,'٢٠',-.3)});
tl.from("#s12t",{{opacity:0,y:40,filter:"blur(12px)",duration:.5,ease:"expo.out"}},102.5);
''')
# s13 path to permanent residence
P=[('chk','تەواوبوونی Ausbildung','Ausbildung',20),('eye','١٢ مانگ گەڕان بۆ کار','١٢',20),('job','کار وەک Fachkraft','Fachkraft',21),('star','دوای ٢ ساڵ: ئیقامەی هەمیشەیی','٢',21)]
h='<div id="s13l" style="position:absolute;right:180px;top:40px;width:8px;height:880px;border-radius:4px;background:linear-gradient(var(--gold),rgba(245,196,81,.15));transform-origin:50% 0"></div>'
for i,(ic,t,_,_) in enumerate(P):
    t2=t.replace('Ausbildung','<span class="L">Ausbildung</span>').replace('Fachkraft','<span class="L">Fachkraft</span>')
    h+=f'<div id="p{i}" class="card step" style="top:{20+i*225}px" dir="rtl">{ico(ic,"ico"+(" icg" if i==3 else ""))}<div class="tx">{t2}</div></div>'
js='tl.from("#s13l",{scaleY:0,duration:6,ease:"none"},106.9);\n'
for i,(_,_,k,si) in enumerate(P):
    js+=f'tl.from("#p{i}",{{x:-260,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{W(si,k,-.2)});\n'
js+=f'tl.fromTo("#p3",{{boxShadow:"0 0 0 rgba(46,212,122,0)"}},{{boxShadow:"0 0 80px rgba(46,212,122,.6)",duration:.5,yoyo:true,repeat:1}},{W(21,"هەمیشەیی")});\n'
scene('s13', 106.55, 119.2, h, js)
# s14 bound to company
scene('s14', 119.2, 128.95, f'''
<div id="s14w" style="position:absolute;left:410px;top:0;width:260px;height:230px"><svg viewBox="0 0 100 90" style="width:100%;height:100%"><path d="M50 4 96 86H4Z" fill="#ffb020" stroke="#fff3c4" stroke-width="3" stroke-linejoin="round"/><path d="M50 30v28" stroke="#1a1405" stroke-width="9" stroke-linecap="round"/><circle cx="50" cy="72" r="5.5" fill="#1a1405"/></svg></div>
<div id="s14a" class="card" style="position:absolute;left:90px;top:300px;width:380px;height:300px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px">{ico("cert","ico","width:120px;height:120px")}<div style="font:900 44px V">ئیقامەکەت</div></div>
<div id="s14b" class="card" style="position:absolute;left:610px;top:300px;width:380px;height:300px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px">{ico("job","ico","width:120px;height:120px")}<div style="font:900 44px V">هەمان کۆمپانیا</div></div>
<div id="s14k" style="position:absolute;left:470px;top:430px;width:140px;height:40px;display:flex;justify-content:space-between;align-items:center"><i id="k1" style="width:64px;height:34px;border:8px solid var(--gold);border-radius:20px"></i><i id="k2" style="width:64px;height:34px;border:8px solid var(--gold);border-radius:20px;margin-left:-20px"></i></div>
<div id="s14t" class="big" style="top:680px;font-size:58px;color:var(--amber)" dir="rtl">وازت هێنا؟ زوو شوێنێکی نوێ بدۆزەرەوە</div>''', f'''
tl.from("#s14w",{{scale:.2,opacity:0,duration:.4,ease:"back.out(2.2)"}},119.4);
tl.from("#s14a",{{x:-200,opacity:0,duration:.5,ease:"expo.out"}},{W(22,'ئیقامەکەت',-.2)});
tl.from("#s14b",{{x:200,opacity:0,duration:.5,ease:"expo.out"}},{W(22,'کۆمپانیا',-.2)});
tl.from("#s14k",{{scale:0,duration:.4,ease:"back.out(2)"}},{W(22,'ـەوە.',-.2)});
tl.to("#k1",{{x:-50,rotation:-25,duration:.4,ease:"power2.out"}},{W(23,'وازی')});
tl.to("#k2",{{x:50,rotation:25,duration:.4,ease:"power2.out"}},{W(23,'وازی')});
tl.to("#s14b",{{opacity:.35,duration:.4}},{W(23,'وازی')});
tl.from("#s14t",{{opacity:0,y:40,filter:"blur(12px)",duration:.5,ease:"expo.out"}},{W(23,'زوو',-.2)});
''')
# s15 fee
scene('s15', 128.95, 134.95, '''
<div id="s15r" class="paper" style="left:290px;top:20px;width:500px;height:560px">
 <div class="hd"><b>Gebühr</b><span>Visum<br>national</span></div>
 <div style="margin-top:80px;text-align:center;font:900 150px/1 I;color:#1c2333"><span id="s15n">0</span> €</div>
 <div class="ln" style="width:80%;margin:60px auto 0"></div><div class="ln" style="width:60%;margin:22px auto 0"></div>
 <div class="wm">MUSTER</div>
</div>
<div id="s15f" style="position:absolute;left:760px;top:0;width:130px;height:86px;border-radius:10px;overflow:hidden;box-shadow:0 10px 30px rgba(0,0,0,.4)"><div style="height:33.3%;background:#000"></div><div style="height:33.3%;background:#dd0000"></div><div style="height:33.4%;background:#ffce00"></div></div>
<div id="s15t" class="big" style="top:640px;font-size:58px" dir="rtl">لە <span class="gold">باڵیۆزخانەی ئەڵمانیا</span> · هەولێر / بەغدا</div>''', f'''
tl.from("#s15r",{{rotationX:50,y:250,opacity:0,duration:.7,ease:"expo.out"}},129.2);
const c15={{v:0}};tl.to(c15,{{v:75,duration:.9,ease:"power3.out",onUpdate:()=>{{document.getElementById("s15n").textContent=Math.round(c15.v)}}}},{W(24,'٧٥',-.3)});
tl.from("#s15f",{{scaleY:0,transformOrigin:"50% 100%",duration:.5,ease:"back.out(2)"}},{W(24,'باڵیۆزخانەی',-.3)});
tl.from("#s15t",{{opacity:0,y:40,filter:"blur(12px)",duration:.5,ease:"expo.out"}},{W(24,'باڵیۆزخانەی',-.2)});
''')
# s16 scam
scene('s16', 134.95, 140.55, f'''
<div id="s16c" class="card" style="position:absolute;left:150px;right:150px;top:60px;height:420px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px">
 <div style="font:900 100px/1 I;color:var(--gold);direction:ltr">100%</div><div style="font:900 52px V" dir="rtl">شوێنی <span class="L">Ausbildung</span> ی مسۆگەر!</div><div style="font:900 64px I;direction:ltr">€€€€</div></div>
<div id="s16s" class="stamp" style="left:300px;top:360px;font-size:76px">VORSICHT</div>
<div id="s16t" class="big" style="top:640px;font-size:76px" dir="rtl"><span style="color:var(--red)">متمانە مەکە</span></div>''', f'''
tl.from("#s16c",{{y:120,opacity:0,scale:.9,filter:"blur(12px)",duration:.6,ease:"expo.out"}},{W(25,'بەڵێنی',-.4)});
tl.from("#s16s",{{scale:3,opacity:0,rotation:-25,duration:.28,ease:"power4.in"}},{W(25,'مسۆگەر',-.2)});
tl.to("#s16s",{{rotation:-10,duration:.01}},{W(25,'مسۆگەر',.08)});
tl.fromTo("#s16",{{x:0}},{{x:14,duration:.05,yoyo:true,repeat:3,ease:"none"}},{W(25,'مسۆگەر',.08)});
tl.from("#s16t",{{opacity:0,y:40,duration:.4}},{W(25,'وەردەگرن.',-.2)});
''')
# s17 web app
scene('s17', 140.55, 145.1, f'''
<div id="s17p" style="position:absolute;left:330px;top:0;width:420px;height:780px;border-radius:60px;background:#0a0f1f;border:10px solid #2a2f45;box-shadow:0 60px 120px rgba(0,0,0,.6);overflow:hidden">
 <div style="height:100%;background:radial-gradient(500px 600px at 50% 30%,#1d7a52,#06281b);display:flex;flex-direction:column;align-items:center;padding-top:90px;gap:26px">
  <img src="assets/logo-ku.png" style="width:170px;height:170px" />
  <div style="font:900 40px I;color:var(--gold);direction:ltr;white-space:nowrap">Wegweiser News</div>
  <div style="width:300px;height:70px;border-radius:20px;background:rgba(255,255,255,.12)"></div><div style="width:300px;height:70px;border-radius:20px;background:rgba(255,255,255,.12)"></div><div style="width:300px;height:70px;border-radius:20px;background:rgba(255,255,255,.12)"></div>
 </div></div>
<div id="s17u" class="card chip" style="top:830px;left:150px;right:150px;white-space:nowrap">{WEB}wegweiser-news.de/ku</div>''', '''
tl.from("#s17p",{y:400,rotationX:30,opacity:0,duration:.9,ease:"expo.out"},140.75);
tl.to("#s17p",{rotationY:-10,duration:4,ease:"sine.inOut"},141.6);
tl.from("#s17u",{y:60,opacity:0,duration:.5,ease:"expo.out"},141.9);
''')
# s18 share
scene('s18', 145.1, END, f'''
<div id="s18s" class="ico" style="position:absolute;left:230px;top:80px;width:230px;height:230px;border-radius:50%"><svg viewBox="0 0 24 24">{I["send"]}</svg></div>
<div id="s18f" style="position:absolute;left:620px;top:80px;width:230px;height:230px">{ico("who","ico","width:100%;height:100%;border-radius:50%;background:linear-gradient(160deg,#dfe6f5,#9fb0d4)")}</div>
<div id="s18t" class="big" style="top:350px;font-size:60px" dir="rtl">بۆ ئەو کەسەی دەیەوێت بێت <span class="gold">بینێرە</span></div>
<div id="s18c" class="card" style="position:absolute;left:150px;right:150px;top:560px;height:230px;display:flex;align-items:center;gap:30px;padding:0 44px" dir="rtl">{ico("chat","ico","width:120px;height:120px;flex:none")}<div style="font:900 52px V">پرسیارەکەت لە کۆمێنت بنووسە</div></div>
<div id="s18l" style="position:absolute;left:0;right:0;top:830px;display:flex;justify-content:center;gap:30px;direction:ltr">{IG.replace('class="lg ig"','class="lg ig big2"')}{TT.replace('class="lg tt"','class="lg tt big2"')}{WEB.replace('class="lg wb"','class="lg wb big2"')}</div>''', f'''
tl.from("#s18s",{{scale:0,rotation:-60,duration:.5,ease:"back.out(1.8)"}},145.25);
tl.from("#s18f",{{scale:0,duration:.5,ease:"back.out(1.8)"}},145.5);
tl.fromTo("#s18s",{{x:0}},{{x:120,duration:.5,ease:"power2.in",yoyo:true,repeat:1}},146.0);
tl.from("#s18t",{{opacity:0,y:40,filter:"blur(12px)",duration:.5,ease:"expo.out"}},145.4);
tl.from("#s18c",{{y:80,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{W(27,'پرسیارەکەشت',-.2)});
tl.from("#s18l .lg",{{scale:0,duration:.5,ease:"back.out(2)",stagger:.15}},{W(27,'کۆمێنت',-.2)});
''')

# ---------- assemble ----------
css = open('base.css.html').read()
extra = '''<style>
.lg{display:inline-grid;place-items:center;width:78px;height:78px;border-radius:20px;flex:none}
.lg svg{width:66%;height:66%}
.ig{background:radial-gradient(circle at 30% 107%,#fdf497 0%,#fdf497 5%,#fd5949 45%,#d6249f 60%,#285AEB 90%)}
.tt{background:#000;border:1px solid rgba(255,255,255,.25)}
.wb{background:linear-gradient(160deg,#ffdf8a,#e9a92a)}
.lg.big2{width:120px;height:120px;border-radius:30px}
.fl{display:inline-grid;place-items:center;width:44px;height:44px;border-radius:12px;vertical-align:middle;margin-right:10px}
.fl svg{width:66%;height:66%}
#ftr{font-size:24px;white-space:nowrap}#ftr span.it{display:inline-flex;align-items:center;margin:0 9px}
.agenda{position:absolute;left:140px;right:140px;height:170px;display:flex;align-items:center;gap:34px;padding:0 40px}
.agenda .ico{width:110px;height:110px;flex:none}.agenda .tx{font:900 60px V;flex:1}.agenda .num{font:900 54px I;color:rgba(245,196,81,.5)}
.badge{position:absolute;left:50%;width:600px;margin-left:-300px;height:190px;border-radius:40px;background:linear-gradient(160deg,var(--gold2),#e3a024);color:#1a1405;display:grid;place-items:center;font:900 100px I;direction:ltr;box-shadow:0 30px 80px rgba(245,196,81,.35);overflow:hidden}
.badge .sh{position:absolute;top:-50px;left:-200px;width:120px;height:300px;background:linear-gradient(90deg,transparent,rgba(255,255,255,.75),transparent);transform:rotate(20deg)}
.row2{position:absolute;left:110px;right:110px;height:180px;display:flex;align-items:center;gap:30px;padding:0 38px}
.row2 .ico{width:110px;height:110px;flex:none}.row2 .tx{font:900 52px V;flex:1}
.row2 .no,.half .no{font:900 40px V;color:var(--red)}.row2 .ok,.half .ok{font:900 40px V;color:var(--green)}
.row2 .tag2{font:900 46px I;padding:8px 22px;border-radius:16px;background:var(--gold);color:#1a1405}
.icr{background:linear-gradient(160deg,#ff8a93,#e3263a)!important}.icr svg{stroke:#fff!important}
.icg{background:linear-gradient(160deg,#5ee8a0,#16a34a)!important}.icg svg{stroke:#fff!important}
.okc{border-color:rgba(46,212,122,.5)!important}.bad{border-color:rgba(255,71,87,.5)!important}
.pillc{position:absolute;width:280px;height:100px;border-radius:50px;background:linear-gradient(160deg,rgba(255,255,255,.18),rgba(255,255,255,.06));border:2px solid rgba(245,196,81,.55);display:grid;place-items:center;font:900 46px V}
.day{display:flex;flex-direction:column;align-items:center;gap:16px}.day .dn{font:900 32px I;color:var(--muted)}
.day .dc{position:relative;width:100%;height:180px;border-radius:18px;background:rgba(255,255,255,.08);overflow:hidden}
.day .dc i{position:absolute;left:0;right:0;bottom:0;height:100%;border-radius:18px;background:linear-gradient(0deg,#e3a024,#ffdf8a);transform:scaleY(0);transform-origin:50% 100%}
.tile2{position:absolute;top:150px;width:400px;height:420px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:24px}
.tile2 .ico{width:150px;height:150px}.tile2 .tx{font:900 50px V}
.tile2 .xs{position:absolute;top:-30px;right:-30px;width:110px;height:110px;border-radius:50%;background:var(--red);display:grid;place-items:center;font:900 60px I;box-shadow:0 0 40px rgba(255,71,87,.6)}
.mk{position:absolute;top:350px;width:120px;text-align:center;display:flex;flex-direction:column;align-items:center}.mk b{font:900 80px I}.mk span{font:900 32px V;color:var(--muted)}
.mini{position:absolute;top:60px;width:240px;height:260px;border-radius:34px;background:linear-gradient(160deg,rgba(255,255,255,.16),rgba(255,255,255,.04));border:2px solid rgba(255,255,255,.22);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:20px}
.mini .ico{width:110px;height:110px}.mini span{font:900 38px V;text-align:center}
.half{position:absolute;top:740px;width:430px;height:170px;display:flex;align-items:center;gap:22px;padding:0 28px}
.half .ico{width:96px;height:96px;flex:none}.half .tx{font:900 46px V;flex:1}
.barrow{position:absolute;left:110px;right:110px;display:flex;flex-direction:column;gap:18px}
.barrow .bl{font:900 46px V}.barrow .bt{position:relative;height:80px;border-radius:24px;background:rgba(255,255,255,.08);overflow:hidden}
.barrow .bt i{position:absolute;right:0;top:0;bottom:0;border-radius:24px}
.road{position:absolute;left:100px;right:100px;height:250px;display:flex;align-items:center;gap:34px;padding:0 40px}
.road .ico{width:130px;height:130px;flex:none}.road .tx b{font:900 54px V;display:block}
.road .subs{display:flex;gap:14px;margin-top:16px;flex-wrap:wrap}.road .subs span{padding:8px 22px;border-radius:30px;background:rgba(245,196,81,.18);border:2px solid rgba(245,196,81,.5);font:900 34px V}
.road .subs span.L{font-family:I}
.pp{position:absolute;top:60px;width:90px;height:150px}.pp svg{width:100%;height:100%;fill:none;stroke:#cfe0ff;stroke-width:1.6}
.cond{position:absolute;left:100px;right:100px;height:200px;display:flex;align-items:center;gap:26px;padding:0 34px}
.cond .nm{width:80px;height:80px;border-radius:50%;background:var(--gold);color:#1a1405;display:grid;place-items:center;font:900 46px V;flex:none}
.cond .ico{width:104px;height:104px;flex:none}.cond .tx{font:900 50px V;line-height:1.25}.cond small{display:block;font:900 34px V;color:var(--amber)}
.pillc2{position:absolute;width:280px;height:120px;border-radius:60px;background:linear-gradient(160deg,rgba(255,255,255,.18),rgba(255,255,255,.06));border:2px solid rgba(245,196,81,.6);display:grid;place-items:center;font:900 40px V}
.ftile{position:absolute;width:420px;height:210px;display:flex;align-items:center;gap:24px;padding:0 30px}.ftile .ico{width:110px;height:110px;flex:none}.ftile .tx{font:900 46px V}
.brw{position:absolute;left:110px;right:110px;height:320px;border-radius:30px;background:#f5f7fb;box-shadow:0 40px 90px rgba(0,0,0,.55);overflow:hidden;direction:ltr;color:#1c2333}
.brw .bar{height:80px;background:#e3e8f1;display:flex;align-items:center;gap:12px;padding:0 26px}.brw .bar i{width:20px;height:20px;border-radius:50%}
.brw .u{flex:1;margin-left:16px;height:50px;border-radius:25px;background:#fff;display:flex;align-items:center;padding:0 22px;font:700 28px I}
.brw .bd{padding:36px 44px}.brw b{font:900 44px I;display:block}.brw s{display:block;height:18px;border-radius:9px;background:#cfd6e3;margin-top:22px;text-decoration:none}
.step{position:absolute;left:90px;right:230px;height:180px;display:flex;align-items:center;gap:26px;padding:0 34px}.step .ico{width:104px;height:104px;flex:none}.step .tx{font:900 48px V}
</style>'''
random.seed(11)
bks = ''.join(f'<div class="bk" style="left:{random.randint(0,1040)}px;top:{random.randint(200,1900)}px;width:{(w:=random.randint(8,26))}px;height:{w}px;opacity:{random.uniform(.15,.5):.2f}"></div>' for _ in range(30))
def fl(x): return x.replace('class="lg ','class="fl ')
ftr = f'<div id="ftr"><span class="it">{fl(WEB)}<b>wegweiser-news.de/ku</b></span><span class="it">{fl(IG)}@wegweiser_kurdi</span><span class="it">{fl(TT)}@wegweiser_kurdi.de</span></div>'

body = ''
jsall = ''
for i,(sid,a,b,h,js) in enumerate(S):
    body += f'<div id="{sid}" class="clip stage" data-start="{a:.2f}" data-duration="{b-a:.2f}" data-track-index="{1+i%2}" data-layout-allow-overlap data-layout-allow-overflow>{h}</div>\n'
    jsall += f'// {sid}\n{js}\n'
    if b < END - 0.1:
        jsall += f'tl.to("#{sid} > *",{{opacity:0,filter:"blur(16px)",scale:1.06,duration:.28,ease:"power3.in"}},{b-0.3:.2f});\n'
# sfx: whoosh at each scene change, tick on many cues
SFX = [('whoosh', a - 0.1) for (_, a, b, h, js) in S[1:]]
for m in re.finditer(r'stamp" style', ''.join(x[3] for x in S)): pass
for t in [float(W(2,'§~16a')[1:]), float(W(12,'§~17.')[1:]), SHIFT(144.0)]: SFX.append(('ding', t))
for t in [float(W(25,'مسۆگەر',-.2)[1:]), float(W(23,'وازی')[1:])]: SFX.append(('hit', t + 0.2))
for key in [(6,'گرێبەستێکی'),(7,'زمانی'),(9,'مەرجی'),(14,'٣٥'),(14,'B1،'),(14,'بڕوانامەی'),(17,'پەرستاری،'),(17,'چێشتخانە'),(17,'کارەبا،'),(17,'دامەزراندنی'),(17,'نانەوایی'),(17,'گواستنەوە.'),(20,'Ausbildung'),(20,'١٢'),(21,'Fachkraft'),(21,'٢')]:
    SFX.append(('tick', WT[key]))
sfx = ''.join(f'<audio id="sx{i}" class="clip" src="assets/sfx/{n}.wav" data-start="{max(0,t):.2f}" data-duration="0.9" data-track-index="{11+i%8}" data-volume="{0.5 if n=="whoosh" else 0.45}"></audio>\n' for i,(n,t) in enumerate(SFX))

html = f'''<!doctype html>
<html lang="ckb"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="assets/gsap.min.js"></script>
{css}
{extra}
</head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="1080" data-height="1920" data-motion-blur="on">
<div id="world" class="clip" data-start="0" data-duration="{END}" data-track-index="0" data-layout-allow-overlap data-layout-allow-overflow>
  <div id="bg"></div><div id="beam"></div>
  <div id="compass"><img src="assets/logo-ku.png" style="width:100%;height:100%" /></div>
  <div id="grid"></div><div id="bks">{bks}</div><div id="vig"></div>
  <div id="hdr"><img src="assets/logo-ku.png" /><div><b>WEGWEISER</b><i>KURDI</i></div></div>
  <div id="src" style="font-size:24px">سەرچاوە: <b class="L">§§ 16a, 17, 18c AufenthG</b><br><b class="L">Make it in Germany</b> · <span>١٢/٢٠٢٦</span></div>
  <div id="capline"></div>
  {ftr}
</div>
{body}
{caps}
<audio id="vo" class="clip" src="assets/vo.wav" data-start="0" data-track-index="10" data-volume="1"></audio>
{sfx}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
tl.fromTo("#compass",{{rotation:0}},{{rotation:90,duration:{END},ease:"none"}},0);
tl.fromTo("#beam",{{x:-120}},{{x:120,duration:{END/3:.2f},ease:"sine.inOut",yoyo:true,repeat:2}},0);
tl.fromTo("#grid",{{backgroundPosition:"0px 0px"}},{{backgroundPosition:"0px 1400px",duration:{END},ease:"none"}},0);
document.querySelectorAll(".bk").forEach((b,i)=>{{tl.fromTo(b,{{y:0}},{{y:-500-(i%5)*120,duration:{END},ease:"none"}},0)}});
tl.from(["#hdr","#src"],{{opacity:0,y:-30,duration:.6,ease:"expo.out",stagger:.1}},.1);
document.querySelectorAll(".cap").forEach(c=>{{
  const p0=+c.dataset.start;
  tl.from(c,{{opacity:0,y:24,filter:"blur(8px)",duration:.22,ease:"power3.out"}},p0);
  c.querySelectorAll(".cw").forEach(w=>{{
    const a=+w.dataset.a,b=+w.dataset.b,key=w.classList.contains("key");
    tl.to(w,{{opacity:1,color:key?"#f5c451":"#ffffff",scale:key?1.08:1.03,duration:.12,ease:"power2.out"}},a);
    tl.to(w,{{scale:1,duration:.2,ease:"power2.out"}},Math.max(a+.12,b-.05));
  }});
}});
{jsall}
window.__timelines["main"] = tl;
tl.seek(0);
</script></body></html>'''
html = html.replace('tl.to("#s0pl",{motionPath:null},0);\n', '')
open('index.html', 'w').write(html)
print('scenes', len(S), 'pages', pid, 'sfx', len(SFX))
