# Sprachkursvisum § 16f — cinematic HyperFrames version (ku)
import re, random
END = 186.29
T = [(0.0, 3.11, 'خزمەکەت دەیەوێت بە ڤیزای زمان بێتە ئەڵمانیا؟'),
 (3.29, 9.81, 'با بە تەواوی بڵێم ئەم ڤیزایە چییە، کێ دەتوانێت وەریبگرێت، چەند خەرجی هەیە و دواتر چ دەرفەتێکت هەیە.'),
 (10.31, 17.73, 'ئێرە Wegweiser کوردییە، هەموو وردەکارییەکان بە تەواوی لە پەیج و ماڵپەڕەکەمان بخوێنەوە.'),
 (18.01, 22.01, 'ناوی ئەم ڤیزایە ڤیزای کۆرسی زمانە و یاساکەی §~16f ـە.'),
 (22.48, 28.28, 'واتە دێیتە ئەڵمانیا تەنها بۆ فێربوونی ئەڵمانی، بێ ئەوەی وەرگیرانی زانکۆ یان کارت هەبێت.'),
 (28.64, 40.55, 'کێ دەتوانێت وەریبگرێت؟ هەر کەسێک لە هەر وڵاتێک کە بۆ هاتنە ئەڵمانیا ڤیزای پێویستە، بۆ نموونە هەرێمی کوردستان و عێراق، ئێران، سووریا، تورکیا یان ئەفغانستان.'),
 (41.04, 45.48, 'تەمەنی دیاریکراو پێویست نییە و بڕوانامەی زمانیش پێشوەختە پێویست نییە.'),
 (45.83, 49.59, 'بەڵام باڵیۆزخانە دەیەوێت ببینێت ئامانجەکەت ڕاستەقینەیە.'),
 (49.89, 55.62, 'بۆیە ئەگەر لە وڵاتی خۆت کەمێک ئەڵمانیت خوێندبێت و پلانێکی ڕوونت هەبێت، دەرفەتت زۆر زیاترە.'),
 (56.67, 62.9, 'مەرجەکان چین؟ کۆرسەکە دەبێت چڕ بێت، واتە هەموو ڕۆژێک و لانیکەم ١٨ سەعات لە هەفتەیەکدا.'),
 (63.07, 65.8, 'کۆرسی شەوانە و کۆتایی هەفتە قبووڵ نییە.'),
 (66.18, 72.75, 'ئەم ڤیزایە لە ٣ مانگەوە تا زۆرترین یەک ساڵە و زیاتر لە یەک ساڵ درێژ ناکرێتەوە.'),
 (73.64, 82.01, 'چەند پارە پێویستە؟ دەبێت پیشانی بدەیت بۆ هەر مانگێک نزیکەی ١١٠٠ یۆرۆ خەرجیی ژیانت هەیە، زۆرجار بە حسابی داخراو یان Sperrkonto.'),
 (82.37, 84.88, 'واتە بۆ ساڵێک نزیکەی ١٣ هەزار یۆرۆ.'),
 (85.32, 90.84, 'پارەی کۆرسەکەش جیایە، زۆرجار لە نێوان ٣٠٠ تا ١٠٠٠ یۆرۆ بۆ هەر مانگێک.'),
 (91.01, 96.88, 'لەگەڵ بلیت و بیمە، کۆی خەرجیی ساڵێک نزیکەی ١٧ تا ٢٧ هەزار یۆرۆ دەبێت.'),
 (97.45, 105.64, 'دەکرێت کار بکەیت؟ بەڵێ. بەم ڤیزایە تا ٢٠ سەعات لە هەفتەیەکدا دەتوانیت وەک کارمەند کار بکەیت، بەڵام کاری سەربەخۆ نا.'),
 (106.24, 110.59, 'ئەم کارە خەرجیی کۆرس و ژیان کەمێک سووک دەکات، بەڵام زۆرجار هەمووی نادات.'),
 (111.68, 118.64, 'دوای کۆرسەکە چ دەرفەتێکت هەیە؟ ئەم ڤیزایە خۆبەخۆ نابێتە ئیقامە، بەڵام دەتوانیت ئامانجی ئیقامەکەت بگۆڕیت.'),
 (118.98, 129.79, 'بۆ نموونە ئەگەر بگەیتە ئاستی B1 و شوێنی Ausbildung بدۆزیتەوە، لە بوارەکانی وەک پەرستاری، چێشتخانە یان کاری تەکنیکی کە پێویستیان بە هێزی کاری زۆرە.'),
 (130.18, 131.83, 'یان ئەگەر زانکۆ وەریگرتیت.'),
 (132.27, 138.97, 'یان ئەگەر بڕوانامەی زانکۆ یان پیشەییت هەیە کە ئەڵمانیا قبووڵی بکات، دەتوانیت بەدوای کاری پسپۆڕیدا بگەڕێیت.'),
 (139.68, 143.75, 'بەڵام ئاگاداربە: بەم ڤیزایە ناتوانیت خێزانەکەت بهێنیت.'),
 (143.85, 147.43, 'و ئەگەر لە ماوەی یەک ساڵدا نەتوانیت ڕێگای دواتر بدۆزیتەوە، دەبێت بگەڕێیتەوە.'),
 (147.77, 156.24, 'داواکارییەکە لە باڵیۆزخانە یان کونسوڵخانەی ئەڵمانیا لە وڵاتی خۆت پێشکەش دەکەیت، بۆ نموونە لە هەولێر یان بەغدا.'),
 (156.62, 160.92, 'پارەی ڤیزا ٧٥ یۆرۆیە و ئەگەر ڕەت بکرێتەوە ناگەڕێتەوە.'),
 (161.84, 163.92, 'لە زۆر وڵاتدا ڕیزی چاوەڕوانی درێژە.'),
 (164.68, 169.85, 'بۆیە متمانە بەو دەزگایانە مەکە کە بەڵێنی ڤیزای مسۆگەر دەدەن و پارەی زۆر وەردەگرن.'),
 (170.15, 175.26, 'زانیاریی دروست تەنها لە ماڵپەڕی فەرمیی باڵیۆزخانەی ئەڵمانیا لە وڵاتی خۆت وەربگرە.'),
 (176.06, 180.68, 'هەموو وردەکارییەکان لە وێب ئەپی Wegweiser News هەیە، لینکەکەی لە بایۆدایە.'),
 (181.3, 182.92, 'ئەم ڤیدیۆیە بۆ خزمەکانت بنێرە.'),
 (183.33, 186.29, 'پرسیارت چییە؟ لە کۆمێنت بۆمان بنووسە.')]

T_OLD = [(0.0, 2.42, 'فامیلت می\u200cخواد با ویزای زبان بیاد آلمان؟'), (2.85, 9.71, 'بذار کامل بگم این ویزا چیه، کی می\u200cتونه بگیره، چقدر خرج داره و بعدش چه شانس\u200cهایی داری.'), (10.43, 15.21, 'اینجا Wegweiser فارسیه، همه\u200cی جزئیات رو کامل توی پیج و سایت ما بخون.'), (16.13, 18.63, 'این ویزا اسمش ویزای دوره\u200cی زبانه و قانونش §~16f هست.'), (18.83, 27.69, 'یعنی میای آلمان که فقط آلمانی یاد بگیری، بدون اینکه وەرگیرانی زانکۆ یا کار داشته باشی.'), (28.48, 36.95, 'کی می\u200cتونه بگیره؟ هر کسی از هر کشوری که برای اومدن به آلمان ویزا لازم داره، مثلاً ایران، افغانستان، عراق، سوریه یا ترکیه.'), (37.17, 39.04, 'تەمەنی دیاریکراوی پێویست نییە و مدرک زبان هم از قبل پێویست نییە.'), (39.6, 41.28, 'ولی سفارت می\u200cخواد ببینه هدفت واقعیه.'), (41.62, 47.15, 'پس اگه لە وڵاتی خۆت · هەولێر / بەغدا یه کم آلمانی خونده باشی و یه برنامه\u200cی روشن داشته باشی، شانست خیلی بیشتره.'), (47.54, 53.85, 'شرط\u200cها چیه؟ کلاس باید فشرده باشه، یعنی هر روز و حداقل ۱۸ ساعت در هفته.'), (55.02, 56.02, 'کۆرسی شەوانە و آخر هفته قبول نیست.'), (56.33, 61.31, 'این ویزا از ۳ ماه تا حداکثر یک ساله و بیشتر از یک سال تمدید نمیشه.'), (61.84, 70.18, 'چقدر پول لازمه؟ باید نشون بدی بۆ هەر مانگێک حدود ۱۱۰۰ یورو خرج زندگی داری، معمولاً با حساب مسدودی یا Sperrkonto.'), (70.92, 74.35, 'یعنی برای یه سال حدود ۱۳ هزار یورو.'), (74.63, 80.02, 'پول کلاس هم جداست، معمولاً بین ۳۰۰ تا ۱۰۰۰ یورو بۆ هەر مانگێک.'), (80.31, 84.8, 'با بلیط و بیمه، کل خرج یه سال حدود ۱۷ تا ۲۷ هزار یورو میشه.'), (85.03, 95.47, 'میشه کار کرد؟ بله. با این ویزا تا ۲۰ ساعت در هفته می\u200cتونی کارمند باشی، ولی کار آزاد نه.'), (95.8, 105.83, 'این کار خرج کلاس و زندگی رو کمی سبک می\u200cکنه، ولی معمولاً همه\u200cش رو نمیده.'), (106.5, 112.74, 'بعد از کلاس چه شانس\u200cهایی داری؟ این ویزا خودبه\u200cخود اقامت نمیشه، ولی می\u200cتونی هدف اقامتت رو عوض کنی.'), (112.98, 121.9, 'مثلاً اگه به سطح B1 برسی و جای Ausbildung پیدا کنی، توی رشته\u200cهایی مثل پرستاری، رستوران یا کارهای فنی که نیروی زیاد لازم دارن.'), (122.05, 124.04, 'یا اگه دانشگاه پذیرشت کرد.'), (124.19, 129.55, 'یا اگه مدرک دانشگاهی یا فنی داری که آلمان قبولش کنه، می\u200cتونی دنبال کاری پسپۆڕی بری.'), (130.56, 134.05, 'ولی حواست باشه: خانواده\u200cت رو با این ویزا نمی\u200cتونی بیاری.'), (134.15, 137.53, 'و اگه توی یک سال نتونی راه بعدی رو پیدا کنی، باید برگردی.'), (138.56, 142.16, 'درخواست رو از باڵیۆزخانە یان کونسوڵخانەی ئەڵمانیا لە وڵاتی خۆت · هەولێر / بەغدا میدی.'), (142.47, 146.44, 'هزینه\u200cی ویزا ۷۵ یوروئه و اگه رد بشه پس نمیدن.'), (146.78, 154.37, 'توی خیلی از کشورها صف انتظار طولانیه، مثلاً بخش ویزای سفارت آلمان توی تهران هنوز خیلی محدود کار می\u200cکنه.'), (154.97, 159.94, 'پس به مؤسسه\u200cهایی که قول ویزای حتمی میدن و پول زیاد می\u200cگیرن اعتماد نکن.'), (160.1, 164.93, 'اطلاعات درست رو فقط از سایت رسمی سفارت آلمان لە وڵاتی خۆت · هەولێر / بەغدا بگیر.'), (165.35, 170.58, 'جزئیات کامل توی وب\u200cاپ Wegweiser News هست، لینکش توی بیوئه.'), (170.76, 172.95, 'این ویدیو رو برای فامیلت بفرست.'), (173.05, 174.82, 'سؤالت چیه؟ توی کامنت بنویس.')]
GROUPS = [((0,1),0,10.43),((2,),10.43,16.13),((3,4),16.13,30.08),((5,6,7,8),30.08,56.41),((9,10,11),56.41,70.92),((12,13,14,15),70.92,94.67),((16,17),94.67,106.50),((18,19,20,21),106.50,130.56),((22,23,24,25,26,27,28),130.56,165.35),((29,30,31),165.35,175.44)]
_PZ=[tuple(map(float,l.split())) for l in open('pauses.txt')]
def _w(txt): return sum(max(2,len(re.sub(r'[^\w]','',w)))+1.2 for w in txt.split())
import functools
NEWT=[None]*len(T)
for idx,A,B in GROUPS:
    # trim leading/trailing silence of the group
    a0=A; b0=B
    for pa,pb in _PZ:
        if pa<=a0+0.05 and pb>a0: a0=pb
    for pa,pb in _PZ:
        if pa<b0 and pb>=b0-0.05: b0=min(b0,pa)
    ws_=[_w(T[k][2]) for k in idx]
    P_=[(pa,pb) for pa,pb in _PZ if pa>a0+0.3 and pb<b0-0.3 and pb-pa>=0.12]
    sp=(b0-a0)-sum(min(pb-pa,0.8) for pa,pb in P_ if pb-pa>=0.25)
    R_=sp/sum(ws_)
    n=len(idx)
    @functools.lru_cache(None)
    def g(j,pe_c):
        pe=pe_c/100
        if j==n-1:
            ex=ws_[j]*R_; return (abs((b0-pe)-ex)/max(ex,.5),())
        best=(9e9,())
        for q,(pa,pb) in enumerate(P_):
            if pa<=pe+0.4: continue
            d=pa-pe; ex=ws_[j]*R_
            if d>ex*2.5+1: break
            c=abs(d-ex)/max(ex,.5)-1.2*min(pb-pa,0.7)
            c1,ch=g(j+1,int(round(pb*100)))
            if c+c1<best[0]: best=(c+c1,((pa,pb),)+ch)
        return best
    ch=g(0,int(round(a0*100)))[1] if n>1 else ()
    st=a0
    for j,k in enumerate(idx):
        en = ch[j][0] if j<len(ch) else b0
        NEWT[k]=(round(st,2),round(en,2),T[k][2])
        if j<len(ch): st=ch[j][1]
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
KEY = set('ڤیزای زمان ئەڵمانیا؟ چییە، کێ چەند دەرفەتێکت Wegweiser §~16f تەنها زانکۆ کارت هەر کوردستان عێراق، ئێران، سووریا، تورکیا ئەفغانستان. تەمەنی بڕوانامەی ڕاستەقینەیە. ئەڵمانیت پلانێکی چڕ ١٨ شەوانە کۆتایی ٣ یەک درێژ ١١٠٠ Sperrkonto. ١٣ ٣٠٠ ١٠٠٠ ١٧ ٢٧ بەڵێ. ٢٠ کارمەند سەربەخۆ سووک هەمووی ئیقامە، بگۆڕیت. B1 Ausbildung پەرستاری، چێشتخانە تەکنیکی وەریگرتیت. پسپۆڕیدا ئاگاداربە: خێزانەکەت بگەڕێیتەوە. باڵیۆزخانە هەولێر بەغدا. ٧٥ ناگەڕێتەوە. درێژە. متمانە مسۆگەر فەرمیی News بنێرە. کۆمێنت'.split())
LAT = r'[A-Za-zÄÖÜäöüß§0-9\-~.]+'
WT = {}
import numpy as np, subprocess
_raw=subprocess.run(['ffmpeg','-loglevel','error','-i','/home/claude/work/svisa/voice-ku.wav','-ac','1','-ar','8000','-f','f32le','-'],capture_output=True).stdout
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
scene('s0', 0, 2.75, f'''
<div id="s0glb" style="position:absolute;left:190px;top:120px;width:700px;height:700px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#2c5bc0,#0d2563 60%,#071640);box-shadow:0 0 120px rgba(80,140,255,.35),inset -40px -40px 120px rgba(0,0,0,.5)"></div>
<svg id="s0arc" viewBox="0 0 1080 1000" style="position:absolute;left:0;top:0;width:1080px;height:1000px"><path id="s0p" d="M180 760 Q540 120 900 420" fill="none" stroke="#f5c451" stroke-width="7" stroke-dasharray="1000" stroke-dashoffset="1000" stroke-linecap="round"/><circle cx="900" cy="420" r="16" fill="#f5c451" id="s0dot"/></svg>
<div id="s0pl" style="position:absolute;left:150px;top:720px;font-size:110px;transform-origin:50% 50%">✈️</div>
<div id="s0de" style="position:absolute;left:840px;top:300px;padding:10px 24px;border-radius:18px;background:#fff;color:#111;font:900 40px I;direction:ltr;box-shadow:0 20px 40px rgba(0,0,0,.4)">DE</div>
<div id="s0t" class="big" style="top:850px;font-size:110px" dir="rtl">ڤیزای <span class="gold">زمان</span></div>''', '''
tl.from("#s0glb",{scale:.6,opacity:0,duration:.8,ease:"expo.out"},0);
tl.to("#s0p",{strokeDashoffset:0,duration:1.6,ease:"power2.inOut"},.3);
tl.to("#s0pl",{motionPath:null},0);
tl.fromTo("#s0pl",{x:0,y:0,rotation:-35},{x:690,y:-330,rotation:15,duration:1.6,ease:"power2.inOut"},.3);
tl.from("#s0de",{scale:0,duration:.4,ease:"back.out(2)"},1.6);
tl.from("#s0t",{opacity:0,y:50,filter:"blur(12px)",duration:.6,ease:"expo.out"},.5);
''')
# s1 agenda
items = [('doc','چییە؟',W(1,'چییە،')),('who','کێ؟',W(1,'کێ')),('euro','چەند؟',W(1,'چەند')),('star','دەرفەتەکان',W(1,'دەرفەتێکت'))]
h = ''.join(f'<div id="s1i{i}" class="card agenda" style="top:{60+i*210}px" dir="rtl">{ico(n)}<div class="tx">{t}</div><div class="num L">0{i+1}</div></div>' for i,(n,t,_) in enumerate(items))
js = ''.join(f'tl.from("#s1i{i}",{{x:{300 if i%2 else -300},opacity:0,filter:"blur(12px)",duration:.6,ease:"expo.out"}},{t});\n' for i,(_,_,t) in enumerate(items))
scene('s1', 2.8, 10.1, h, js)
# s2 promo with real logos
scene('s2', 10.2, 15.8, f'''
<img id="s2logo" src="assets/logo-ku.png" style="position:absolute;left:380px;top:20px;width:320px;height:320px;filter:drop-shadow(0 20px 50px rgba(245,196,81,.35))" />
<div id="s2ring" style="position:absolute;left:350px;top:-10px;width:380px;height:380px;border-radius:50%;border:4px solid var(--gold);opacity:.6"></div>
<div id="s2t" class="big" style="top:390px;font-size:76px" dir="rtl">هەموو وردەکارییەکان <span class="gold">بە تەواوی</span></div>
<div id="s2a" class="card chip" style="top:560px">{WEB}wegweiser-news.de/ku</div>
<div id="s2b" class="card chip" style="top:700px">{IG}@wegweiser_kurdi</div>
<div id="s2c" class="card chip" style="top:840px">{TT}@wegweiser_kurdi.de</div>''', '''
tl.from("#s2logo",{scale:0,rotation:-180,duration:.9,ease:"back.out(1.4)"},10.3);
tl.fromTo("#s2ring",{scale:.6,opacity:.8},{scale:1.5,opacity:0,duration:1.2,ease:"power2.out"},10.7);
tl.from("#s2t",{opacity:0,y:40,filter:"blur(12px)",duration:.6,ease:"expo.out"},10.9);
tl.from(["#s2a","#s2b","#s2c"],{x:-160,opacity:0,duration:.6,ease:"expo.out",stagger:.18},11.4);
tl.from("#s2 .lg",{scale:0,rotation:-30,duration:.5,ease:"back.out(2)",stagger:.18},11.6);
''')
# s3 title
hk = ''.join(f'<span class="lt" style="display:inline-block">{c}</span>' for c in 'Sprachkursvisum')
scene('s3', 16.0, 18.75, f'''
<div id="s3k" style="position:absolute;left:0;right:0;top:250px;text-align:center;font:900 104px I;direction:ltr">{hk}</div>
<div id="s3bar" style="position:absolute;left:190px;right:190px;top:410px;height:4px;background:linear-gradient(90deg,transparent,var(--gold),transparent)"></div>
<div id="s3p" class="badge" style="top:470px">§ 16f<div class="sh" id="s3sh"></div></div>
<div id="s3s" style="position:absolute;left:0;right:0;top:700px;text-align:center;font:900 46px I;direction:ltr;color:var(--muted)">AufenthG</div>''', '''
tl.from("#s3k .lt",{opacity:0,y:60,filter:"blur(10px)",duration:.45,ease:"expo.out",stagger:.03},16.15);
tl.from("#s3bar",{scaleX:0,duration:.8,ease:"expo.out"},16.6);
tl.from("#s3p",{scale:.3,opacity:0,rotationX:70,duration:.7,ease:"back.out(1.5)"},17.0);
tl.fromTo("#s3sh",{x:0},{x:900,duration:.9,ease:"power2.inOut"},17.6);
tl.from("#s3s",{opacity:0,duration:.4},17.4);
''')
# s4 only language
scene('s4', 18.7, 28.2, f'''
<div id="s4b" class="card" style="position:absolute;left:290px;top:30px;width:500px;height:360px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px;border-color:rgba(245,196,81,.6)">{ico("book","ico","width:140px;height:140px")}<div style="font:900 52px V" dir="rtl">تەنها فێربوونی ئەڵمانی</div></div>
<div id="s4x1" class="card row2" style="top:470px" dir="rtl">{ico("uni","ico icr")}<div class="tx">وەرگیرانی زانکۆ</div><div class="no">پێویست نییە</div></div>
<div id="s4x2" class="card row2" style="top:680px" dir="rtl">{ico("job","ico icr")}<div class="tx">گرێبەستی کار</div><div class="no">پێویست نییە</div></div>''', f'''
tl.from("#s4b",{{y:-80,opacity:0,scale:.9,filter:"blur(12px)",duration:.7,ease:"expo.out"}},18.9);
tl.from("#s4x1",{{x:300,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{W(4,'زانکۆ')});
tl.from("#s4x2",{{x:-300,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{W(4,'کارت')});
''')
# s5 countries
cs = [('کوردستان','کوردستان'),('عێراق','عێراق،'),('ئێران','ئێران،'),('سووریا','سووریا،'),('تورکیا','تورکیا'),('ئەفغانستان','ئەفغانستان.')]
h = f'<div id="s5g" style="position:absolute;left:320px;top:0;width:440px;height:440px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#2c5bc0,#0d2563 60%,#071640);box-shadow:0 0 100px rgba(80,140,255,.35)"><svg viewBox="0 0 24 24" style="width:100%;height:100%;fill:none;stroke:rgba(245,196,81,.6);stroke-width:.6">{I["web"]}</svg></div>'
h += f'<div id="s5t" class="big" style="top:470px;font-size:58px" dir="rtl">هەر وڵاتێک کە <span class="gold">ڤیزای پێویستە</span></div>'
pos = [(90,600),(400,600),(710,600),(90,730),(400,730),(710,730)]
h += ''.join(f'<div id="s5c{i}" class="pillc" style="left:{x}px;top:{y}px">{n}</div>' for i,((n,_),(x,y)) in enumerate(zip(cs,pos)))
h += '<div id="s5m" style="position:absolute;left:0;right:0;top:870px;text-align:center;font:900 44px V;color:var(--muted)" dir="rtl">+ هەموو وڵاتانی تر</div>'
js = f'tl.from("#s5g",{{scale:.5,opacity:0,rotation:-60,duration:.9,ease:"expo.out"}},28.6);\ntl.fromTo("#s5g svg",{{rotation:0}},{{rotation:40,duration:8,ease:"none"}},28.6);\ntl.from("#s5t",{{opacity:0,y:40,filter:"blur(12px)",duration:.6,ease:"expo.out"}},{W(5,"هەر")});\n'
js += ''.join(f'tl.from("#s5c{i}",{{scale:.3,opacity:0,y:40,duration:.5,ease:"back.out(1.8)"}},{W(5,k,-.1)});\n' for i,(_,k) in enumerate(cs))
js += 'tl.from("#s5m",{opacity:0,duration:.5},36.0);\n'
scene('s5', 28.4, 37.1, h, js)
# s6 no age / no certificate
scene('s6', 37.05, 39.4, f'''
<div id="s6a" class="card row2 okc" style="top:150px" dir="rtl">{ico("cake","ico icg")}<div class="tx">تەمەنی دیاریکراو</div><div class="ok">گرنگ نییە</div></div>
<div id="s6b" class="card row2 okc" style="top:380px" dir="rtl">{ico("cert","ico icg")}<div class="tx">بڕوانامەی زمان پێشوەختە</div><div class="ok">پێویست نییە</div></div>''', f'''
tl.from("#s6a",{{x:300,opacity:0,filter:"blur(10px)",duration:.5,ease:"expo.out"}},37.15);
tl.from("#s6b",{{x:-300,opacity:0,filter:"blur(10px)",duration:.5,ease:"expo.out"}},{W(6,'بڕوانامەی')});
''')
# s7 embassy checks
scene('s7', 39.4, 41.5, f'''
<div id="s7b" style="position:absolute;left:290px;top:120px;width:500px;height:420px">{ico("bank","ico","width:100%;height:100%;border-radius:60px;background:linear-gradient(160deg,#e9eef8,#9fb0d4)")}</div>
<div id="s7m" style="position:absolute;left:640px;top:420px;width:230px;height:230px">{ico("eye","ico","width:100%;height:100%;border-radius:50%")}</div>
<div id="s7t" class="big" style="top:690px;font-size:84px" dir="rtl">ئامانجەکەت <span class="gold">ڕاستەقینەیە؟</span></div>''', '''
tl.from("#s7b",{y:120,opacity:0,duration:.6,ease:"expo.out"},39.6);
tl.from("#s7m",{scale:0,rotation:-40,duration:.5,ease:"back.out(1.8)"},39.9);
tl.to("#s7m",{x:-120,y:-90,duration:.8,ease:"sine.inOut",yoyo:true,repeat:1},40.3);
tl.from("#s7t",{opacity:0,y:40,filter:"blur(12px)",duration:.5,ease:"expo.out"},40.2);
''')
# s8 tips -> chance meter
scene('s8', 41.5, 47.4, f'''
<div id="s8a" class="card row2" style="top:30px" dir="rtl">{ico("book")}<div class="tx">کەمێک ئەڵمانی پێشوەختە</div><div class="tag2 L">A1</div></div>
<div id="s8b" class="card row2" style="top:240px" dir="rtl">{ico("map")}<div class="tx">پلانێکی ڕوون</div></div>
<div id="s8m" class="card" style="position:absolute;left:140px;right:140px;top:480px;height:300px;padding:40px 50px">
 <div style="font:900 50px V;text-align:right" dir="rtl">دەرفەتی ڤیزا</div>
 <div style="position:relative;margin-top:40px;height:56px;border-radius:28px;background:rgba(255,255,255,.12);overflow:hidden;direction:ltr"><i id="s8bar" style="position:absolute;left:0;top:0;bottom:0;width:22%;border-radius:28px;background:linear-gradient(90deg,#ff7a5a,#f5c451,#2ed47a)"></i></div>
 <div id="s8up" style="text-align:right;margin-top:22px;font:900 46px V;color:var(--green)" dir="rtl">زۆر زیاتر ↑</div>
</div>''', f'''
tl.from("#s8a",{{x:300,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{W(8,'ئەڵمانیت')});
tl.from("#s8b",{{x:-300,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{W(8,'پلانێکی')});
tl.from("#s8m",{{y:100,opacity:0,duration:.6,ease:"expo.out"}},{W(8,'پلانێکی',.4)});
tl.to("#s8bar",{{width:"88%",duration:1.3,ease:"power3.inOut"}},{W(8,'دەرفەتت')});
tl.from("#s8up",{{opacity:0,y:20,duration:.4}},{W(8,'زیاترە.')});
''')
# s9 18h per week
days = ['Mo','Di','Mi','Do','Fr','Sa','So']
h = '<div id="s9w" class="card" style="position:absolute;left:90px;right:90px;top:40px;height:330px;display:flex;gap:16px;padding:40px 36px;direction:ltr">'
for i,d in enumerate(days):
    h += f'<div class="day" style="flex:1"><div class="dn">{d}</div><div class="dc"><i id="s9d{i}"></i></div></div>'
h += '</div><div id="s9c" style="position:absolute;left:0;right:0;top:420px;text-align:center;direction:ltr"><span id="s9n" style="font:900 220px/1 I;color:var(--gold)">0</span></div>'
h += '<div id="s9t" class="big" style="top:670px;font-size:64px" dir="rtl">سەعات لە هەفتەیەکدا · <span class="L">Intensivkurs</span></div>'
js = 'tl.from("#s9w",{y:-80,opacity:0,duration:.6,ease:"expo.out"},47.7);\n'
js += f'tl.to(["#s9d0","#s9d1","#s9d2","#s9d3","#s9d4"],{{scaleY:1,duration:.4,ease:"power2.out",stagger:.25}},{W(9,"ڕۆژێک")});\n'
js += f'tl.from(["#s9c","#s9t"],{{opacity:0,y:40,duration:.5,ease:"expo.out",stagger:.1}},{W(9,"لانیکەم",-.3)});\n'
js += f'const c9={{v:0}};tl.to(c9,{{v:18,duration:1.2,ease:"power2.out",onUpdate:()=>{{document.getElementById("s9n").textContent=Math.round(c9.v)}}}},{W(9,"لانیکەم")});\n'
scene('s9', 47.45, 54.5, h, js)
# s10 no evening/weekend
scene('s10', 54.5, 56.2, f'''
<div id="s10a" class="card tile2" style="left:110px">{ico("moon","ico icr")}<div class="tx">کۆرسی شەوانە</div><div class="xs">✕</div></div>
<div id="s10b" class="card tile2" style="left:570px">{ico("cal","ico icr")}<div class="tx">کۆتایی هەفتە</div><div class="xs">✕</div></div>''', '''
tl.from(["#s10a","#s10b"],{scale:.6,opacity:0,filter:"blur(12px)",duration:.45,ease:"back.out(1.6)",stagger:.25},54.8);
tl.from(".xs",{scale:3,opacity:0,duration:.25,ease:"power4.in",stagger:.25},55.3);
''')
# s11 3..12 months
h = '<div id="s11l" style="position:absolute;left:120px;right:120px;top:300px;height:20px;border-radius:10px;background:rgba(255,255,255,.12);direction:ltr"><i id="s11f" style="position:absolute;left:0;top:0;bottom:0;width:100%;border-radius:10px;background:linear-gradient(90deg,#2ed47a,#f5c451);transform-origin:0 50%"></i></div>'
for i,(m,x) in enumerate([(3,'0%'),(6,'33%'),(9,'66%'),(12,'100%')]):
    h += f'<div class="mk" style="left:calc(120px + (840px * {x[:-1]}/100) - 60px)"><b>{m}</b><span>مانگ</span></div>'
h += '<div id="s11s" style="position:absolute;left:830px;top:100px;width:150px;height:150px;border-radius:50%;background:var(--red);display:grid;place-items:center;font:900 34px I;color:#fff;direction:ltr;box-shadow:0 0 50px rgba(255,71,87,.5)">STOP</div>'
h += '<div id="s11t" class="big" style="top:600px;font-size:72px" dir="rtl">زۆرترین یەک ساڵ · <span style="color:var(--red)">درێژ ناکرێتەوە</span></div>'
js = f'tl.from("#s11l",{{opacity:0,duration:.4}},56.4);\ntl.from("#s11f",{{scaleX:0,duration:2.2,ease:"power2.inOut"}},{W(11,"٣")});\ntl.from(".mk",{{opacity:0,y:30,duration:.4,ease:"expo.out",stagger:.5}},{W(11,"٣")});\n'
js += f'tl.from("#s11s",{{scale:0,rotation:-90,duration:.5,ease:"back.out(2)"}},{W(11,"درێژ",-.4)});\ntl.from("#s11t",{{opacity:0,y:40,filter:"blur(12px)",duration:.5,ease:"expo.out"}},{W(11,"زیاتر")});\n'
scene('s11', 56.25, 61.6, h, js)
# s12 Sperrkonto 1100/month
scene('s12', 61.7, 70.6, f'''
<div id="s12q" class="big" style="top:0;font-size:84px" dir="rtl">چەند <span class="gold">پارە</span> پێویستە؟</div>
<div id="s12c" style="position:absolute;left:180px;top:200px;width:720px;height:440px;border-radius:40px;background:linear-gradient(135deg,#1f7a52,#0a3a28 60%,#2a1d05);border:2px solid rgba(245,196,81,.5);box-shadow:0 50px 100px rgba(0,0,0,.6);padding:46px 54px;direction:ltr">
 <div style="display:flex;justify-content:space-between;align-items:center"><div style="font:900 44px I;letter-spacing:2px">Sperrkonto</div><div style="width:90px;height:66px;border-radius:12px;background:linear-gradient(135deg,#ffe08a,#c99000)"></div></div>
 <div style="margin-top:70px;font:700 30px I;color:var(--muted)">pro Monat</div>
 <div style="font:900 130px/1 I;color:var(--gold)"><span id="s12n">0</span> €</div>
 <div style="position:absolute;right:50px;bottom:40px">{ico("lock","ico","width:80px;height:80px")}</div>
</div>
<div id="s12t" class="big" style="top:720px;font-size:56px" dir="rtl">خەرجیی ژیان · حسابی داخراو</div>''', f'''
tl.from("#s12q",{{opacity:0,y:40,filter:"blur(12px)",duration:.5,ease:"expo.out"}},61.9);
tl.from("#s12c",{{rotationX:60,y:200,opacity:0,duration:.9,ease:"expo.out"}},{W(12,"پیشانی")});
tl.to("#s12c",{{rotationY:-8,rotationX:6,duration:5,ease:"sine.inOut"}},{W(12,"پیشانی",.9)});
const c12={{v:0}};tl.to(c12,{{v:1100,duration:1.4,ease:"power3.out",onUpdate:()=>{{document.getElementById("s12n").textContent=Math.round(c12.v).toLocaleString("de-DE")}}}},{W(12,"١١٠٠",-.3)});
tl.from("#s12t",{{opacity:0,y:30,duration:.5,ease:"expo.out"}},{W(12,"داخراو")});
''')
# s13 x12 = 13k
scene('s13', 70.6, 74.55, '''
<div id="s13r" style="position:absolute;left:0;right:0;top:120px;text-align:center;font:900 84px I;direction:ltr"><span style="color:var(--muted)">12 × 1.100 €</span></div>
<div id="s13bar" style="position:absolute;left:290px;right:290px;top:270px;height:6px;border-radius:3px;background:var(--gold)"></div>
<div id="s13n" style="position:absolute;left:0;right:0;top:330px;text-align:center;font:900 190px/1 I;direction:ltr;color:var(--gold);text-shadow:0 0 60px rgba(245,196,81,.4)">≈ <span id="s13v">0</span> €</div>
<div id="s13t" class="big" style="top:600px;font-size:66px" dir="rtl">بۆ <span class="gold">یەک ساڵ</span></div>''', '''
tl.from("#s13r",{opacity:0,y:-40,filter:"blur(12px)",duration:.5,ease:"expo.out"},71.0);
tl.from("#s13bar",{scaleX:0,duration:.5,ease:"expo.out"},71.4);
tl.from(["#s13n","#s13t"],{opacity:0,y:40,duration:.5,ease:"expo.out",stagger:.15},71.6);
const c13={v:0};tl.to(c13,{v:13000,duration:1.4,ease:"power3.out",onUpdate:()=>{document.getElementById("s13v").textContent=(Math.round(c13.v/100)*100).toLocaleString("de-DE")}},71.7);
''')
# s14 course 300-1000
scene('s14', 74.5, 80.2, f'''
<div id="s14i" style="position:absolute;left:440px;top:20px;width:200px;height:200px">{ico("book","ico","width:100%;height:100%;border-radius:50px")}</div>
<div id="s14t" class="big" style="top:250px;font-size:70px" dir="rtl">پارەی <span class="gold">کۆرس</span> جیایە</div>
<div id="s14r" style="position:absolute;left:140px;right:140px;top:470px;height:60px;border-radius:30px;background:rgba(255,255,255,.1);direction:ltr"><i id="s14f" style="position:absolute;left:12%;right:12%;top:0;bottom:0;border-radius:30px;background:linear-gradient(90deg,#f5c451,#ff9f43);transform-origin:0 50%"></i></div>
<div id="s14a" style="position:absolute;left:130px;top:560px;font:900 70px I;direction:ltr">300 €</div>
<div id="s14b" style="position:absolute;right:130px;top:560px;font:900 70px I;direction:ltr;color:var(--gold)">1.000 €</div>
<div id="s14m" style="position:absolute;left:0;right:0;top:700px;text-align:center;font:900 48px V;color:var(--muted)" dir="rtl">بۆ هەر مانگێک</div>''', f'''
tl.from("#s14i",{{scale:0,rotation:-30,duration:.5,ease:"back.out(1.8)"}},74.75);
tl.from("#s14t",{{opacity:0,y:40,filter:"blur(12px)",duration:.5,ease:"expo.out"}},74.9);
tl.from("#s14r",{{opacity:0,duration:.3}},{W(14,"٣٠٠",-.4)});
tl.from("#s14f",{{scaleX:0,duration:1.4,ease:"power2.inOut"}},{W(14,"٣٠٠")});
tl.from("#s14a",{{opacity:0,y:30,duration:.4}},{W(14,"٣٠٠")});
tl.from("#s14b",{{opacity:0,y:30,duration:.4}},{W(14,"١٠٠٠")});
tl.from("#s14m",{{opacity:0,duration:.4}},{W(14,"مانگێک.",-.3)});
''')
# s15 total 17-27k
scene('s15', 80.15, 84.95, f'''
<div id="s15a" class="mini" style="left:110px">{ico("plane")}<span>بلیت</span></div>
<div id="s15b" class="mini" style="left:420px">{ico("shield")}<span>بیمە</span></div>
<div id="s15c" class="mini" style="left:730px">{ico("euro")}<span>ژیان + کۆرس</span></div>
<div id="s15n" style="position:absolute;left:0;right:0;top:400px;text-align:center;font:900 104px/1 I;white-space:nowrap;direction:ltr;color:var(--gold);text-shadow:0 0 60px rgba(245,196,81,.4)">17.000 – 27.000 €</div>
<div id="s15t" class="big" style="top:600px;font-size:62px" dir="rtl">کۆی خەرجیی <span class="gold">یەک ساڵ</span></div>''', f'''
tl.from("#s15a",{{y:60,opacity:0,duration:.45,ease:"expo.out"}},{W(15,"بلیت")});
tl.from("#s15b",{{y:60,opacity:0,duration:.45,ease:"expo.out"}},{W(15,"بیمە،")});
tl.from("#s15c",{{y:60,opacity:0,duration:.45,ease:"expo.out"}},{W(15,"کۆی")});
tl.from("#s15n",{{scale:.6,opacity:0,filter:"blur(14px)",duration:.6,ease:"back.out(1.5)"}},{W(15,"١٧",-.2)});
tl.from("#s15t",{{opacity:0,y:30,duration:.4}},{W(15,"٢٧")});
''')
# s16 work 20h
scene('s16', 84.9, 95.6, f'''
<div id="s16q" class="big" style="top:0;font-size:84px" dir="rtl">دەکرێت <span class="gold">کار</span> بکەیت؟</div>
<div id="s16y" style="position:absolute;left:0;right:0;top:140px;text-align:center"><span id="s16yi" style="display:inline-block;padding:12px 60px;border-radius:50px;background:var(--green);color:#04220f;font:900 70px V">بەڵێ</span></div>
<div id="s16c" style="position:absolute;left:340px;top:290px;width:400px;height:400px"><svg viewBox="0 0 100 100" style="width:100%;height:100%;transform:rotate(-90deg)"><circle cx="50" cy="50" r="42" fill="none" stroke="rgba(255,255,255,.12)" stroke-width="9"/><circle id="s16r" cx="50" cy="50" r="42" fill="none" stroke="#f5c451" stroke-width="9" stroke-linecap="round" stroke-dasharray="263.9" stroke-dashoffset="263.9"/></svg><div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;direction:ltr"><b id="s16n" style="font:900 140px/1 I">0</b><span style="font:900 26px V">سەعات لە هەفتەیەکدا</span></div></div>
<div id="s16a" class="card half okc" style="left:90px" dir="rtl">{ico("job","ico icg")}<div class="tx">کارمەند</div><div class="ok">✓</div></div>
<div id="s16b" class="card half bad" style="left:560px" dir="rtl">{ico("tool","ico icr")}<div class="tx">کاری سەربەخۆ</div><div class="no">✕</div></div>''', f'''
tl.from("#s16q",{{opacity:0,y:40,filter:"blur(12px)",duration:.5,ease:"expo.out"}},85.1);
tl.from("#s16yi",{{scale:0,duration:.45,ease:"back.out(2)"}},{W(16,"بەڵێ.")});
tl.from("#s16c",{{scale:.6,opacity:0,duration:.6,ease:"expo.out"}},{W(16,"ڤیزایە")});
tl.to("#s16r",{{strokeDashoffset:263.9*(1-20/40),duration:1.3,ease:"power2.out"}},{W(16,"٢٠",-.2)});
const c16={{v:0}};tl.to(c16,{{v:20,duration:1.3,ease:"power2.out",onUpdate:()=>{{document.getElementById("s16n").textContent=Math.round(c16.v)}}}},{W(16,"٢٠",-.2)});
tl.from("#s16a",{{x:-300,opacity:0,filter:"blur(10px)",duration:.55,ease:"expo.out"}},{W(16,"کارمەند")});
tl.from("#s16b",{{x:300,opacity:0,filter:"blur(10px)",duration:.55,ease:"expo.out"}},{W(16,"سەربەخۆ")});
''')
# s17 helps but not all
scene('s17', 95.55, 106.1, f'''
<div id="s17h" class="big" style="top:0;font-size:66px" dir="rtl">داهاتی کار بەرامبەر خەرجییەکان</div>
<div class="barrow" style="top:200px" dir="rtl"><div class="bl">خەرجیی مانگانە</div><div class="bt"><i id="s17c" style="width:100%;background:linear-gradient(90deg,#ff7a85,#e3263a)"></i></div></div>
<div class="barrow" style="top:380px" dir="rtl"><div class="bl">داهاتی کار</div><div class="bt"><i id="s17i" style="width:55%;background:linear-gradient(90deg,#5ee8a0,#16a34a)"></i></div></div>
<div id="s17g" class="card" style="position:absolute;left:140px;right:140px;top:600px;height:170px;display:flex;align-items:center;justify-content:center;font:900 54px V;color:var(--amber)" dir="rtl">یارمەتی دەدات، بەڵام هەمووی نا</div>''', f'''
tl.from("#s17h",{{opacity:0,y:40,filter:"blur(12px)",duration:.5,ease:"expo.out"}},95.9);
tl.from("#s17c",{{scaleX:0,transformOrigin:"100% 50%",duration:1,ease:"power2.out"}},{W(17,"خەرجیی")});
tl.from("#s17i",{{scaleX:0,transformOrigin:"100% 50%",duration:1.2,ease:"power2.out"}},{W(17,"سووک",-.5)});
tl.from("#s17g",{{y:80,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{W(17,"بەڵام")});
''')
# s18 after: change purpose
scene('s18', 106.0, 112.95, f'''
<div id="s18q" class="big" style="top:0;font-size:80px" dir="rtl">دواتر <span class="gold">چی؟</span></div>
<div id="s18a" class="card row2 bad" style="top:220px" dir="rtl">{ico("x","ico icr")}<div class="tx">خۆبەخۆ نابێتە ئیقامە</div></div>
<div id="s18b" class="card row2" style="top:450px;border-color:rgba(245,196,81,.6)" dir="rtl"><div class="ico" id="s18ri"><svg viewBox="0 0 24 24"><path d="M20 12a8 8 0 1 1-2.3-5.7"/><path d="M20 4v5h-5"/></svg></div><div class="tx">گۆڕینی ئامانجی ئیقامە</div></div>''', f'''
tl.from("#s18q",{{opacity:0,y:40,filter:"blur(12px)",duration:.5,ease:"expo.out"}},106.6);
tl.from("#s18a",{{x:300,opacity:0,filter:"blur(10px)",duration:.55,ease:"expo.out"}},{W(18,"خۆبەخۆ")});
tl.from("#s18b",{{x:-300,opacity:0,filter:"blur(10px)",duration:.55,ease:"expo.out"}},{W(18,"ئامانجی",-.3)});
tl.fromTo("#s18ri svg",{{rotation:0}},{{rotation:360,duration:1,ease:"power2.inOut"}},{W(18,"بگۆڕیت.")});
''')
# s19 three roads
scene('s19', 112.85, 130.0, f'''
<div id="r1" class="card road" style="top:0" dir="rtl">{ico("tool")}<div class="tx"><b><span class="L">Ausbildung</span> بە <span class="L">B1</span></b><div class="subs"><span id="f1">پەرستاری</span><span id="f2">چێشتخانە</span><span id="f3">تەکنیکی</span></div></div></div>
<div id="r2" class="card road" style="top:300px" dir="rtl">{ico("uni")}<div class="tx"><b>وەرگیرانی زانکۆ</b><div class="subs"><span class="L">Studium</span></div></div></div>
<div id="r3" class="card road" style="top:600px" dir="rtl">{ico("cert")}<div class="tx"><b>کاری پسپۆڕی</b><div class="subs"><span>بڕوانامەی پەسەندکراو</span></div></div></div>''', f'''
tl.from("#r1",{{x:300,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{W(19,"B1")});
tl.from("#f1",{{scale:0,opacity:0,duration:.4,ease:"back.out(2)"}},{W(19,"پەرستاری،")});
tl.from("#f2",{{scale:0,opacity:0,duration:.4,ease:"back.out(2)"}},{W(19,"چێشتخانە")});
tl.from("#f3",{{scale:0,opacity:0,duration:.4,ease:"back.out(2)"}},{W(19,"تەکنیکی")});
tl.from("#r2",{{x:-300,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{W(20,"زانکۆ")});
tl.from("#r3",{{x:300,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{W(21,"بڕوانامەی")});
tl.to("#r3",{{borderColor:"rgba(245,196,81,.8)",duration:.4}},{W(21,"پسپۆڕیدا")});
''')
# s22 family no
scene('s22', 130.3, 134.2, f'''
<div id="s22w" style="position:absolute;left:390px;top:0;width:300px;height:270px"><svg viewBox="0 0 100 90" style="width:100%;height:100%"><path d="M50 4 96 86H4Z" fill="#ffb020" stroke="#fff3c4" stroke-width="3" stroke-linejoin="round"/><path d="M50 30v28" stroke="#1a1405" stroke-width="9" stroke-linecap="round"/><circle cx="50" cy="72" r="5.5" fill="#1a1405"/></svg></div>
<div id="s22f" style="position:absolute;left:340px;top:320px;width:400px;height:400px">{ico("fam","ico","width:100%;height:100%;border-radius:80px;background:linear-gradient(160deg,#dfe6f5,#9fb0d4)")}</div>
<div id="s22x" class="xbig" style="left:640px;top:600px;width:160px;height:160px">✕</div>
<div id="s22t" style="position:absolute;left:0;right:0;top:790px;text-align:center;font:900 54px I;direction:ltr;color:var(--red)">kein Familiennachzug</div>''', f'''
tl.from("#s22w",{{scale:.2,opacity:0,duration:.4,ease:"back.out(2.2)"}},130.6);
tl.from("#s22f",{{y:120,opacity:0,duration:.6,ease:"expo.out"}},{W(22,"خێزانەکەت")});
tl.from("#s22x",{{scale:3,opacity:0,duration:.25,ease:"power4.in"}},{W(22,"ناتوانیت")});
tl.from("#s22t",{{opacity:0,y:30,duration:.4}},{W(22,"بهێنیت.")});
''')
# s23 one year then return
scene('s23', 134.05, 137.8, f'''
<div id="s23r" style="position:absolute;left:290px;top:40px;width:500px;height:500px"><svg viewBox="0 0 100 100" style="width:100%;height:100%;transform:rotate(-90deg)"><circle cx="50" cy="50" r="44" fill="none" stroke="rgba(255,255,255,.12)" stroke-width="7"/><circle id="s23g" cx="50" cy="50" r="44" fill="none" stroke="#f5c451" stroke-width="7" stroke-linecap="round" stroke-dasharray="276.5" stroke-dashoffset="0"/></svg><div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center"><b style="font:900 64px V">١ ساڵ</b></div></div>
<div id="s23p" style="position:absolute;left:470px;top:600px;font-size:120px">✈️</div>
<div id="s23t" class="big" style="top:760px;font-size:76px" dir="rtl">دەبێت <span style="color:var(--red)">بگەڕێیتەوە</span></div>''', f'''
tl.from("#s23r",{{scale:.5,opacity:0,duration:.5,ease:"expo.out"}},134.2);
tl.to("#s23g",{{strokeDashoffset:276.5,duration:2.2,ease:"none"}},134.4);
tl.to("#s23g",{{stroke:"#ff4757",duration:.5}},135.9);
tl.fromTo("#s23p",{{x:0,y:0,rotation:200,opacity:0}},{{x:-380,y:-60,opacity:1,duration:1,ease:"power2.in"}},{W(23,"بگەڕێیتەوە.",-.4)});
tl.from("#s23t",{{opacity:0,y:40,filter:"blur(12px)",duration:.5,ease:"expo.out"}},{W(23,"بگەڕێیتەوە.",-.3)});
''')
# s24 embassy apply
scene('s24', 138.3, 142.35, f'''
<div id="s24b" style="position:absolute;left:250px;top:20px;width:580px;height:480px">{ico("bank","ico","width:100%;height:100%;border-radius:70px;background:linear-gradient(160deg,#ffe8a8,#e3a024)")}</div>
<div id="s24f" style="position:absolute;left:740px;top:0;width:130px;height:86px;border-radius:10px;overflow:hidden;box-shadow:0 10px 30px rgba(0,0,0,.4)"><div style="height:33.3%;background:#000"></div><div style="height:33.3%;background:#dd0000"></div><div style="height:33.4%;background:#ffce00"></div></div>
<div id="s24t" class="big" style="top:560px;font-size:64px" dir="rtl">باڵیۆزخانە یان کونسوڵخانەی ئەڵمانیا</div>
<div id="s24s" style="position:absolute;left:0;right:0;top:680px;text-align:center;font:900 50px V;color:var(--gold)" dir="rtl">لە وڵاتی خۆت · هەولێر / بەغدا</div>''', f'''
tl.from("#s24b",{{y:160,opacity:0,scale:.9,duration:.7,ease:"expo.out"}},138.6);
tl.from("#s24f",{{scaleY:0,transformOrigin:"50% 100%",duration:.5,ease:"back.out(2)"}},139.1);
tl.from("#s24t",{{opacity:0,y:40,filter:"blur(12px)",duration:.5,ease:"expo.out"}},{W(24,"باڵیۆزخانە")});
tl.from("#s24s",{{opacity:0,y:30,duration:.4}},{W(24,"وڵاتی")});
''')
# s25 fee 75
scene('s25', 142.3, 146.6, '''
<div id="s25r" class="paper" style="left:290px;top:20px;width:500px;height:560px">
 <div class="hd"><b>Gebühr</b><span>Visum<br>national</span></div>
 <div style="margin-top:80px;text-align:center;font:900 150px/1 I;color:#1c2333"><span id="s25n">0</span> €</div>
 <div class="ln" style="width:80%;margin:60px auto 0"></div><div class="ln" style="width:60%;margin:22px auto 0"></div>
 <div class="wm">MUSTER</div>
</div>
<div id="s25s" class="stamp" style="left:250px;top:470px;font-size:50px">NICHT ERSTATTBAR</div>
<div id="s25t" class="big" style="top:680px;font-size:58px" dir="rtl">ئەگەر ڕەت بکرێتەوە <span style="color:var(--red)">ناگەڕێتەوە</span></div>''', f'''
tl.from("#s25r",{{rotationX:50,y:250,opacity:0,duration:.7,ease:"expo.out"}},142.5);
const c25={{v:0}};tl.to(c25,{{v:75,duration:.9,ease:"power3.out",onUpdate:()=>{{document.getElementById("s25n").textContent=Math.round(c25.v)}}}},{W(25,"٧٥",-.4)});
tl.from("#s25s",{{scale:3,opacity:0,rotation:-20,duration:.28,ease:"power4.in"}},{W(25,"ڕەت")});
tl.to("#s25s",{{rotation:-9,duration:.01}},{W(25,"ڕەت",.28)});
tl.from("#s25t",{{opacity:0,y:30,duration:.4}},{W(25,"ناگەڕێتەوە.")});
''')
# s26 queues
h = '<div id="s26q" style="position:absolute;left:80px;right:80px;top:80px;height:300px;direction:ltr">'
for i in range(9):
    h += f'<div class="pp" style="left:{i*100}px;opacity:{1-i*0.08:.2f}"><svg viewBox="0 0 24 24"><circle cx="12" cy="7" r="4"/><path d="M4 22c0-7 16-7 16 0"/></svg></div>'
h += '</div><div id="s26c" style="position:absolute;left:390px;top:300px;width:300px;height:300px">' + ico("clock","ico","width:100%;height:100%;border-radius:50%") + '</div>'
h += '<div id="s26t" class="big" style="top:640px;font-size:70px" dir="rtl">ڕیزی چاوەڕوانی <span class="gold">درێژە</span></div>'
js = f'tl.from("#s26q .pp",{{x:-200,opacity:0,duration:.5,ease:"expo.out",stagger:.08}},146.95);\ntl.from("#s26c",{{scale:0,duration:.5,ease:"back.out(2)"}},147.5);\ntl.fromTo("#s26c svg",{{rotation:0}},{{rotation:720,duration:6,ease:"none"}},147.6);\ntl.from("#s26t",{{opacity:0,y:40,filter:"blur(12px)",duration:.5,ease:"expo.out"}},{W(26,"درێژە.",-.4)});\n'
scene('s26', 146.6, 154.55, h, js)
# s27 scam warning
scene('s27', 154.5, 160.05, f'''
<div id="s27c" class="card" style="position:absolute;left:170px;right:170px;top:60px;height:420px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px">
 <div style="font:900 110px/1 I;color:var(--gold);direction:ltr">100%</div><div style="font:900 56px V" dir="rtl">ڤیزای مسۆگەر!</div><div style="font:900 64px I;direction:ltr;color:#fff">€€€€</div></div>
<div id="s27s" class="stamp" style="left:300px;top:360px;font-size:76px">VORSICHT</div>
<div id="s27t" class="big" style="top:640px;font-size:76px" dir="rtl"><span style="color:var(--red)">متمانە مەکە</span></div>''', f'''
tl.from("#s27c",{{y:120,opacity:0,scale:.9,filter:"blur(12px)",duration:.6,ease:"expo.out"}},{W(27,"دەزگایانە")});
tl.from("#s27s",{{scale:3,opacity:0,rotation:-25,duration:.28,ease:"power4.in"}},{W(27,"متمانە",-.2)});
tl.to("#s27s",{{rotation:-10,duration:.01}},{W(27,"متمانە",.08)});
tl.fromTo("#s27",{{x:0}},{{x:14,duration:.05,yoyo:true,repeat:3,ease:"none"}},{W(27,"متمانە",.08)});
tl.from("#s27t",{{opacity:0,y:40,duration:.4}},{W(27,"مەکە",-.2)});
''')
# s28 official site
scene('s28', 160.0, 165.2, f'''
<div id="s28w" style="position:absolute;left:110px;right:110px;top:40px;height:560px;border-radius:30px;background:#f5f7fb;box-shadow:0 50px 100px rgba(0,0,0,.55);overflow:hidden;direction:ltr;color:#1c2333">
 <div style="height:90px;background:#e3e8f1;display:flex;align-items:center;gap:14px;padding:0 30px"><i style="width:22px;height:22px;border-radius:50%;background:#ff5f57"></i><i style="width:22px;height:22px;border-radius:50%;background:#febc2e"></i><i style="width:22px;height:22px;border-radius:50%;background:#28c840"></i>
 <div style="flex:1;margin-left:20px;height:54px;border-radius:27px;background:#fff;display:flex;align-items:center;gap:12px;padding:0 24px;font:700 30px I">🔒 <span id="s28u">deutsche-botschaft · visum</span></div></div>
 <div style="padding:50px"><div style="height:26px;width:60%;border-radius:13px;background:#1c2333"></div><div style="margin-top:34px;height:18px;width:90%;border-radius:9px;background:#cfd6e3"></div><div style="margin-top:20px;height:18px;width:80%;border-radius:9px;background:#cfd6e3"></div><div style="margin-top:20px;height:18px;width:85%;border-radius:9px;background:#cfd6e3"></div><div style="margin-top:20px;height:18px;width:55%;border-radius:9px;background:#cfd6e3"></div></div>
</div>
<div id="s28k" style="position:absolute;left:780px;top:470px;width:190px;height:190px;border-radius:50%;background:var(--green);display:grid;place-items:center;box-shadow:0 0 60px rgba(46,212,122,.5)"><svg viewBox="0 0 24 24" style="width:60%;height:60%;fill:none;stroke:#fff;stroke-width:3;stroke-linecap:round;stroke-linejoin:round">{I["chk"]}</svg></div>
<div id="s28t" class="big" style="top:700px;font-size:64px" dir="rtl">تەنها لە ماڵپەڕی <span class="gold">فەرمیی باڵیۆزخانە</span></div>''', f'''
tl.from("#s28w",{{rotationX:40,y:200,opacity:0,duration:.8,ease:"expo.out"}},160.2);
tl.from("#s28k",{{scale:0,rotation:-90,duration:.5,ease:"back.out(2)"}},{W(28,"فەرمیی")});
tl.from("#s28t",{{opacity:0,y:40,filter:"blur(12px)",duration:.5,ease:"expo.out"}},{W(28,"ماڵپەڕی")});
''')
# s29 web app
scene('s29', 165.1, 170.9, f'''
<div id="s29p" style="position:absolute;left:330px;top:0;width:420px;height:780px;border-radius:60px;background:#0a0f1f;border:10px solid #2a2f45;box-shadow:0 60px 120px rgba(0,0,0,.6);overflow:hidden">
 <div style="height:100%;background:radial-gradient(500px 600px at 50% 30%,#167a50,#03170f);display:flex;flex-direction:column;align-items:center;padding-top:90px;gap:26px">
  <img src="assets/logo-ku.png" style="width:170px;height:170px" />
  <div style="font:900 40px I;color:var(--gold);direction:ltr;white-space:nowrap">Wegweiser News</div>
  <div style="width:300px;height:70px;border-radius:20px;background:rgba(255,255,255,.12)"></div><div style="width:300px;height:70px;border-radius:20px;background:rgba(255,255,255,.12)"></div><div style="width:300px;height:70px;border-radius:20px;background:rgba(255,255,255,.12)"></div>
 </div></div>
<div id="s29u" class="card chip" style="top:830px;left:150px;right:150px;white-space:nowrap">{WEB}wegweiser-news.de/ku</div>''', '''
tl.from("#s29p",{y:400,rotationX:30,opacity:0,duration:.9,ease:"expo.out"},165.3);
tl.to("#s29p",{rotationY:-10,duration:4.5,ease:"sine.inOut"},166.2);
tl.from("#s29u",{y:60,opacity:0,duration:.5,ease:"expo.out"},166.6);
''')
# s30-31 share + comment
scene('s30', 170.75, END, f'''
<div id="s30s" class="ico" style="position:absolute;left:230px;top:80px;width:230px;height:230px;border-radius:50%"><svg viewBox="0 0 24 24">{I["send"]}</svg></div>
<div id="s30f" style="position:absolute;left:620px;top:80px;width:230px;height:230px">{ico("fam","ico","width:100%;height:100%;border-radius:50%;background:linear-gradient(160deg,#dfe6f5,#9fb0d4)")}</div>
<div id="s30t" class="big" style="top:350px;font-size:64px" dir="rtl">بۆ <span class="gold">خزمەکانت</span> بنێرە</div>
<div id="s30c" class="card" style="position:absolute;left:150px;right:150px;top:560px;height:230px;display:flex;align-items:center;gap:30px;padding:0 44px" dir="rtl">{ico("chat","ico","width:120px;height:120px;flex:none")}<div style="font:900 52px V">پرسیارەکەت لە کۆمێنت بنووسە</div></div>
<div id="s30l" style="position:absolute;left:0;right:0;top:830px;display:flex;justify-content:center;gap:30px;direction:ltr">{IG.replace('class="lg ig"','class="lg ig big2"')}{TT.replace('class="lg tt"','class="lg tt big2"')}{WEB.replace('class="lg wb"','class="lg wb big2"')}</div>''', '''
tl.from("#s30s",{scale:0,rotation:-60,duration:.5,ease:"back.out(1.8)"},170.85);
tl.from("#s30f",{scale:0,duration:.5,ease:"back.out(1.8)"},171.1);
tl.fromTo("#s30s",{x:0},{x:120,duration:.5,ease:"power2.in",yoyo:true,repeat:1},171.6);
tl.from("#s30t",{opacity:0,y:40,filter:"blur(12px)",duration:.5,ease:"expo.out"},171.0);
tl.from("#s30c",{y:80,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"},173.1);
tl.from("#s30l .lg",{scale:0,duration:.5,ease:"back.out(2)",stagger:.15},173.6);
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
for t in [0.3, 1.6, 17.0, 71.7, 79.0]: SFX.append(('ding', SHIFT(t)))
for t in [float(W(25,'ڕەت')[1:]), float(W(27,'متمانە',-.2)[1:]), SHIFT(55.3), SHIFT(55.55), float(W(22,'ناتوانیت')[1:]), float(W(16,'سەربەخۆ')[1:])]: SFX.append(('hit', t + 0.2))
for key in [(1,'چییە،'),(1,'کێ'),(1,'چەند'),(1,'دەرفەتێکت'),(5,'کوردستان'),(5,'عێراق،'),(5,'ئێران،'),(5,'سووریا،'),(5,'تورکیا'),(5,'ئەفغانستان.'),(19,'پەرستاری،'),(19,'چێشتخانە'),(19,'تەکنیکی'),(20,'زانکۆ'),(21,'بڕوانامەی')]:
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
  <div id="src" style="font-size:24px">سەرچاوە: <b class="L">§ 16f AufenthG</b><br><b class="L">Auswärtiges Amt</b> · <span>١٢/٢٠٢٦</span></div>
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
