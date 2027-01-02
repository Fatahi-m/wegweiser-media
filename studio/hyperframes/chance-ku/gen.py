# Ausbildung visa § 16a § 16f — cinematic HyperFrames version (ku)
import re, random
END = 160.21
T = [(0.0, 5.3, 'هێشتا لە ئەڵمانیا گرێبەستی کارت نییە، بەڵام دەتەوێت بێیتە ئێرە و خۆت بەدوای کاردا بگەڕێیت؟'),
 (5.59, 10.52, 'ئێرە Wegweiser کوردییە، هەموو وردەکارییەکان بە تەواوی لە پەیج و ماڵپەڕەکەمان بخوێنەوە.'),
 (10.9, 17.19, 'ناوی ئەم ڤیزایە Chancenkarte ـە، واتە کارتی دەرفەت، یاساکەی §~20a یە.'),
 (17.6, 21.9, 'بەم کارتە تا ساڵێک دێیتە ئەڵمانیا و بە ئامادەبوونی خۆت بەدوای کاردا دەگەڕێیت.'),
 (22.37, 23.97, 'دوو ڕێگا هەیە بۆ وەرگرتنی.'),
 (24.34, 31.0, 'ڕێگای یەکەم: ئەگەر بڕوانامەکەت لە ئەڵمانیا بە تەواوی ناسێنرابێت، بەبێ خاڵ و بەبێ بڕوانامەی زمان وەریدەگریت.'),
 (31.39, 35.64, 'ڕێگای دووەم: سیستەمی خاڵ. سەرەتا سێ مەرجی بنەڕەتی پێویستە.'),
 (36.0, 41.89, 'مەرجی یەکەم: بڕوانامەی زانکۆ، یان بڕوانامەی پیشەیی لانیکەم ٢ ساڵە کە لە وڵاتی خۆت فەرمی بێت.'),
 (42.34, 47.4, 'مەرجی دووەم: زمانی ئەڵمانی لانیکەم A1، یان ئینگلیزی لانیکەم B2.'),
 (47.8, 57.97, 'مەرجی سێیەم: خەرجیی ژیان؛ بۆ هەر مانگێک ١٠٩١ یۆرۆ لە حسابی داخراو یان Sperrkonto، یان کەسێک لە ئەڵمانیا Verpflichtungserklärung ت بۆ واژۆ بکات.'),
 (58.32, 62.42, 'پاشان دەبێت لانیکەم ٦ خاڵ کۆ بکەیتەوە. خاڵەکان لێرەوە دێن:'),
 (62.74, 66.13, 'ئەگەر بڕوانامەکەت لە ئەڵمانیا بە بەشێکی ناسێنرابێت: ٤ خاڵ.'),
 (66.35, 71.99, 'ئەزموونی کار: ٢ ساڵ لە ٥ ساڵی ڕابردوودا، ٢ خاڵ؛ ٥ ساڵ لە ٧ ساڵی ڕابردوودا، ٣ خاڵ.'),
 (72.18, 77.91, 'زمانی ئەڵمانی: A2 یەک خاڵ، B1 دوو خاڵ، B2 سێ خاڵ. ئینگلیزیی C1 یش خاڵێکی زیادە.'),
 (78.36, 83.3, 'تەمەن: خوار ٣٥ ساڵ ٢ خاڵ، لە نێوان ٣٥ بۆ ٤٠ ساڵ ١ خاڵ.'),
 (83.66, 95.58, 'پیشەی کەمبوونی هێزی کار ١ خاڵ، لانیکەم ٦ مانگ مانەوەی یاسایی پێشوو لە ئەڵمانیا ١ خاڵ، و ئەگەر هاوسەرەکەشت مەرجەکانی هەبێت ١ خاڵ.'),
 (95.93, 105.14, 'بۆ نموونە کەسێکی ٣٠ ساڵ بە ٣ ساڵ ئەزموونی کار و ئەڵمانیی B1: ٢ خاڵ تەمەن، ٢ خاڵ ئەزموون، ٢ خاڵ زمان؛ واتە ٦ خاڵ. قبوڵە.'),
 (105.43, 113.24, 'لەم ساڵەدا تا ٢٠ سەعات لە هەفتەیەکدا دەتوانیت کاری لاوەکی بکەیت، و لای هەر خاوەنکارێک تا ٢ هەفتە کاری تاقیکردنەوە.'),
 (113.46, 121.07, 'کاتێک کاری گونجاوت دۆزییەوە، لە ناو ئەڵمانیا ڤیزاکەت دەگۆڕیت بۆ ئیقامەی کار، بۆ نموونە Blaue~Karte یان ئیقامەی Fachkraft.'),
 (121.22, 127.38, 'ئەگەر کاری پسپۆڕیت دۆزییەوە بەڵام مەرجی ئەو ئیقامانەت نەبوو، Chancenkarte تا ٢ ساڵی تر درێژ دەکرێتەوە.'),
 (127.61, 135.5, 'داواکارییەکە لە باڵیۆزخانەی ئەڵمانیا لە وڵاتی خۆت پێشکەش دەکەیت، بۆ نموونە لە هەولێر یان بەغدا، و پارەی ڤیزا ٧٥ یۆرۆیە.'),
 (135.84, 141.75, 'لە ماڵپەڕی فەرمیی Make~it~in~Germany تاقیکردنەوەیەکی بێبەرامبەر هەیە بۆ ئەوەی بزانیت خاڵەکانت بەسن یان نا.'),
 (142.38, 148.65, 'ئاگاداربە: کەس ناتوانێت Chancenkarte ت بۆ مسۆگەر بکات؛ متمانە بەو کەسانە مەکە کە پارەی زۆر وەردەگرن.'),
 (149.02, 154.19, 'هەموو وردەکارییەکان و لینکەکان لە وێب ئەپی Wegweiser~News هەیە، لینکەکەی لە بایۆدایە.'),
 (154.74, 159.6, 'ئەم ڤیدیۆیە بۆ ئەو کەسە بنێرە کە دەیەوێت بێتە ئەڵمانیا، خاڵەکانی خۆشت لە کۆمێنت بنووسە.')]

T_OLD = [tuple(x) for x in T]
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
KEY = set('Chancenkarte §~20a ساڵێک ڕێگا دوو یەکەم: ناسێنرابێت، دووەم: خاڵ. A1، B2. ١٠٩١ Sperrkonto، Verpflichtungserklärung ٦ ٤ ٢ ٣ ٥ ٧ A2 B1 C1 ٣٥ ٤٠ ١ ٣٠ قبوڵە. ٢٠ Blaue~Karte Fachkraft. هەولێر بەغدا، ٧٥ Make~it~in~Germany بێبەرامبەر مسۆگەر متمانە Wegweiser~News بنێرە، کۆمێنت Wegweiser'.split())
LAT = r'[A-Za-zÄÖÜäöüß§0-9\-~.]+'
WT = {}
import numpy as np, subprocess
_raw=subprocess.run(['ffmpeg','-loglevel','error','-i','/home/claude/work/schance/voice-ku.wav','-ac','1','-ar','8000','-f','f32le','-'],capture_output=True).stdout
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

def A(i, f=0.0): return round(T[i][0] + f * (T[i][1] - T[i][0]), 2)
# s0 hook
scene('s0', 0, 5.45, f'''
<div id="s0a" class="card" style="position:absolute;left:150px;top:40px;width:780px;height:330px;display:flex;align-items:center;gap:34px;padding:0 50px" dir="rtl">{ico("doc","ico","width:150px;height:150px;flex:none")}<div style="font:900 60px V">گرێبەستی کار؟</div><div id="s0x" style="position:absolute;left:40px;top:70px;width:190px;height:190px;border-radius:50%;background:#e0364a;display:grid;place-items:center;font:900 130px/1 I;color:#fff">✗</div></div>
<div id="s0m" style="position:absolute;left:390px;top:430px;width:300px;height:300px">{ico("eye","ico","width:100%;height:100%;border-radius:50%")}</div>
<div id="s0t" class="big" style="top:780px;font-size:84px" dir="rtl">خۆت <span class="gold">بەدوای کاردا</span> بگەڕێ</div>''', f'''
tl.from("#s0a",{{y:-120,opacity:0,filter:"blur(12px)",duration:.6,ease:"expo.out"}},0.1);
tl.from("#s0x",{{scale:0,rotation:-90,duration:.45,ease:"back.out(2.2)"}},{A(0,.3)});
tl.from("#s0m",{{scale:0,rotation:-40,duration:.55,ease:"back.out(1.8)"}},{A(0,.55)});
tl.to("#s0m",{{x:60,y:-30,duration:.9,ease:"sine.inOut",yoyo:true,repeat:2}},{A(0,.65)});
tl.from("#s0t",{{opacity:0,y:40,filter:"blur(12px)",duration:.5,ease:"expo.out"}},{A(0,.7)});
''')
# s2 promo
scene('s2', 5.45, 10.75, f'''
<img id="s2logo" src="assets/logo-ku.png" style="position:absolute;left:380px;top:20px;width:320px;height:320px;filter:drop-shadow(0 20px 50px rgba(245,196,81,.35))" />
<div id="s2ring" style="position:absolute;left:350px;top:-10px;width:380px;height:380px;border-radius:50%;border:4px solid var(--gold);opacity:.6"></div>
<div id="s2t" class="big" style="top:390px;font-size:76px" dir="rtl">هەموو وردەکارییەکان <span class="gold">بە تەواوی</span></div>
<div id="s2a" class="card chip" style="top:560px">{WEB}wegweiser-news.de/ku</div>
<div id="s2b" class="card chip" style="top:700px">{IG}@wegweiser_kurdi</div>
<div id="s2c" class="card chip" style="top:840px">{TT}@wegweiser_kurdi.de</div>''', '''
tl.from("#s2logo",{scale:0,rotation:-180,duration:.9,ease:"back.out(1.4)"},5.55);
tl.fromTo("#s2ring",{scale:.6,opacity:.8},{scale:1.5,opacity:0,duration:1.2,ease:"power2.out"},5.9);
tl.from("#s2t",{opacity:0,y:40,filter:"blur(12px)",duration:.6,ease:"expo.out"},6.1);
tl.from(["#s2a","#s2b","#s2c"],{x:-160,opacity:0,duration:.6,ease:"expo.out",stagger:.18},6.6);
tl.from("#s2 .lg",{scale:0,rotation:-30,duration:.5,ease:"back.out(2)",stagger:.18},6.8);
''')
# s3 title
hk = ''.join(f'<span class="lt" style="display:inline-block">{c}</span>' for c in 'Chancenkarte')
scene('s3', 10.75, 17.4, f'''
<div id="s3card" style="position:absolute;left:190px;top:10px;width:700px;height:420px;border-radius:40px;background:linear-gradient(135deg,#1f7a52,#0a3a28 60%,#2a1d05);border:2px solid rgba(245,196,81,.55);box-shadow:0 50px 100px rgba(0,0,0,.6);direction:ltr;padding:44px 50px">
 <div style="display:flex;justify-content:space-between;align-items:center"><div style="font:900 34px I;letter-spacing:3px;color:var(--gold)">DEUTSCHLAND</div><div style="width:120px;height:80px;border-radius:10px;overflow:hidden"><div style="height:33.3%;background:#000"></div><div style="height:33.3%;background:#dd0000"></div><div style="height:33.4%;background:#ffce00"></div></div></div>
 <div id="s3k" style="margin-top:70px;font:900 80px I;white-space:nowrap">{hk}</div>
 <div style="margin-top:20px;font:700 32px I;color:var(--muted)">Opportunity Card · 12 Monate</div>
 <div class="sh" id="s3sh"></div>
</div>
<div id="s3s" class="big" style="top:490px;font-size:62px" dir="rtl">کارتی <span class="gold">دەرفەت</span></div>
<div id="s3p" class="badge" style="top:640px">§ 20a<div class="sh" id="s3sh2"></div></div>''', f'''
tl.from("#s3card",{{rotationX:60,y:200,opacity:0,duration:.9,ease:"expo.out"}},{A(2,.0)});
tl.from("#s3k .lt",{{opacity:0,y:50,filter:"blur(10px)",duration:.4,ease:"expo.out",stagger:.04}},{A(2,.15)});
tl.fromTo("#s3sh",{{x:-200}},{{x:900,duration:1,ease:"power2.inOut"}},{A(2,.35)});
tl.from("#s3s",{{opacity:0,y:40,filter:"blur(12px)",duration:.5,ease:"expo.out"}},{A(2,.45)});
tl.from("#s3p",{{scale:.3,opacity:0,rotationX:70,duration:.7,ease:"back.out(1.5)"}},{A(2,.72)});
tl.fromTo("#s3sh2",{{x:0}},{{x:900,duration:.9,ease:"power2.inOut"}},{A(2,.85)});
''')
# s4 one year
scene('s4', 17.4, 22.25, f'''
<div id="s4c" style="position:absolute;left:290px;top:20px;width:500px;height:500px"><svg viewBox="0 0 100 100" style="width:100%;height:100%;transform:rotate(-90deg)"><circle cx="50" cy="50" r="42" fill="none" stroke="rgba(255,255,255,.12)" stroke-width="8"/><circle id="s4r" cx="50" cy="50" r="42" fill="none" stroke="#f5c451" stroke-width="8" stroke-linecap="round" stroke-dasharray="263.9" stroke-dashoffset="263.9"/></svg><div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center"><b id="s4n" style="font:900 170px/1 I">0</b><span style="font:900 44px V">مانگ</span></div></div>
<div id="s4t" class="card row2" style="top:620px" dir="rtl">{ico("eye")}<div class="tx">لە ئەڵمانیا بەدوای کاردا بگەڕێ</div></div>''', f'''
tl.from("#s4c",{{scale:.6,opacity:0,duration:.6,ease:"expo.out"}},{A(3,0)});
tl.to("#s4r",{{strokeDashoffset:0,duration:1.6,ease:"power2.out"}},{A(3,.15)});
const c4={{v:0}};tl.to(c4,{{v:12,duration:1.6,ease:"power2.out",onUpdate:()=>{{document.getElementById("s4n").textContent=Math.round(c4.v)}}}},{A(3,.15)});
tl.from("#s4t",{{x:300,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{A(3,.5)});
''')
# s5 two routes + route 1
scene('s5', 22.25, 31.2, f'''
<div id="s5n" class="big" style="top:0;font-size:120px" dir="rtl"><span class="gold">٢</span> ڕێگا</div>
<div id="r1" class="card" style="position:absolute;left:100px;right:100px;top:230px;height:300px;padding:34px 44px;border-color:rgba(46,212,122,.7)" dir="rtl">
 <div style="display:flex;align-items:center;gap:24px"><div class="nm" style="width:80px;height:80px;border-radius:50%;background:var(--gold);color:#1a1405;display:grid;place-items:center;font:900 46px V;flex:none">١</div><div style="font:900 50px V">بڕوانامەی ناسێنراو لە ئەڵمانیا</div></div>
 <div style="margin-top:30px;display:flex;gap:20px;justify-content:center"><span class="okp">بێ خاڵ ✓</span><span class="okp">بێ بڕوانامەی زمان ✓</span></div></div>
<div id="r2" class="card" style="position:absolute;left:100px;right:100px;top:590px;height:170px;padding:0 44px;display:flex;align-items:center;gap:24px;opacity:.55" dir="rtl"><div style="width:80px;height:80px;border-radius:50%;background:rgba(255,255,255,.2);display:grid;place-items:center;font:900 46px V;flex:none">٢</div><div style="font:900 50px V">سیستەمی خاڵ</div></div>''', f'''
tl.from("#s5n",{{opacity:0,scale:.6,filter:"blur(12px)",duration:.6,ease:"back.out(1.6)"}},{A(4,0)});
tl.from("#r1",{{x:300,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{A(5,0)});
tl.from("#r1 .okp",{{scale:0,duration:.45,ease:"back.out(2)",stagger:.35}},{A(5,.55)});
tl.from("#r2",{{x:-300,opacity:0,duration:.6,ease:"expo.out"}},{A(5,.8)});
''')
# s6 route 2 conditions 1-2
scene('s6', 31.2, 47.6, f'''
<div id="s6h" class="big" style="top:0;font-size:64px" dir="rtl">ڕێگای ٢: <span class="gold">٣ مەرجی بنەڕەتی</span></div>
<div id="c1" class="card cond" style="top:170px" dir="rtl"><div class="nm">١</div>{ico("uni")}<div class="tx">بڕوانامەی زانکۆ یان پیشەیی<small>لانیکەم ٢ ساڵ · فەرمی لە وڵاتی خۆت</small></div></div>
<div id="c2" class="card cond" style="top:410px" dir="rtl"><div class="nm">٢</div>{ico("chat")}<div class="tx">ئەڵمانی <span class="L">A1</span> یان ئینگلیزی <span class="L">B2</span></div></div>
<div id="c3" class="card cond" style="top:650px;opacity:.45" dir="rtl"><div class="nm">٣</div>{ico("euro")}<div class="tx">خەرجیی ژیان</div></div>''', f'''
tl.from("#s6h",{{opacity:0,y:40,filter:"blur(12px)",duration:.5,ease:"expo.out"}},{A(6,0)});
tl.from("#c1",{{x:300,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{A(7,0)});
tl.from("#c1 small",{{opacity:0,y:20,duration:.4}},{A(7,.5)});
tl.from("#c2",{{x:-300,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{A(8,0)});
tl.from("#c3",{{y:60,opacity:0,duration:.5}},{A(8,.6)});
''')
# s7 money
scene('s7', 47.6, 58.15, f'''
<div id="s7h" class="card cond" style="top:0" dir="rtl"><div class="nm">٣</div>{ico("euro")}<div class="tx">خەرجیی ژیان</div></div>
<div id="q4" style="position:absolute;left:180px;top:250px;width:720px;height:340px;border-radius:40px;background:linear-gradient(135deg,#1f7a52,#0a3a28 60%,#2a1d05);border:2px solid rgba(245,196,81,.5);box-shadow:0 50px 100px rgba(0,0,0,.6);padding:40px 50px;direction:ltr">
 <div style="display:flex;justify-content:space-between;align-items:center"><div style="font:900 42px I;letter-spacing:2px">Sperrkonto</div>{ico("lock","ico","width:72px;height:72px")}</div>
 <div style="margin-top:40px;font:700 30px I;color:var(--muted)">pro Monat</div>
 <div style="font:900 120px/1 I;color:var(--gold)"><span id="s7n">0</span> €</div></div>
<div id="s7o" class="big" style="top:660px;font-size:54px" dir="rtl">یان</div>
<div id="s7v" class="card row2" style="top:760px" dir="rtl">{ico("doc")}<div class="tx L" style="font-size:44px">Verpflichtungserklärung</div></div>''', f'''
tl.from("#s7h",{{x:300,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{A(9,0)});
tl.from("#q4",{{rotationX:60,y:200,opacity:0,duration:.9,ease:"expo.out"}},{A(9,.15)});
const c7={{v:0}};tl.to(c7,{{v:1091,duration:1.4,ease:"power3.out",onUpdate:()=>{{document.getElementById("s7n").textContent=Math.round(c7.v).toLocaleString("de-DE")}}}},{A(9,.25)});
tl.from("#s7o",{{opacity:0,duration:.4}},{A(9,.62)});
tl.from("#s7v",{{y:80,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{A(9,.7)});
''')
# s8 six points target
dots = ''.join(f'<div class="pd" id="pd{k}"></div>' for k in range(6))
scene('s8', 58.15, 62.6, f'''
<div id="s8n" style="position:absolute;left:0;right:0;top:40px;text-align:center;font:900 300px/1 I;color:var(--gold);text-shadow:0 0 80px rgba(245,196,81,.6)">6</div>
<div id="s8l" class="big" style="top:400px;font-size:80px" dir="rtl">لانیکەم ٦ <span class="gold">خاڵ</span></div>
<div id="s8d" style="position:absolute;left:0;right:0;top:600px;display:flex;justify-content:center;gap:26px">{dots}</div>''', f'''
tl.from("#s8n",{{scale:.3,opacity:0,filter:"blur(20px)",duration:.8,ease:"back.out(1.6)"}},{A(10,0)});
tl.from("#s8l",{{opacity:0,y:40,duration:.5}},{A(10,.2)});
tl.from("#s8d .pd",{{scale:0,duration:.35,ease:"back.out(2)",stagger:.12}},{A(10,.35)});
tl.to("#s8d .pd",{{background:"#f5c451",duration:.2,stagger:.12}},{A(10,.6)});
''')
def prow(id_, icon, label, pts, top, sub=''):
    return f'<div id="{id_}" class="card prow" style="top:{top}px" dir="rtl">{ico(icon)}<div class="tx">{label}{f"<small>{sub}</small>" if sub else ""}</div><div class="pts">+{pts}</div></div>'
# s9 points: recognition + experience
scene('s9', 62.6, 72.1, prow('p1','cert','بڕوانامە بە بەشێکی ناسێنراو','4',0) +
      prow('p2','job','ئەزموونی کار','2',250,'٢ ساڵ لە ٥ ساڵی ڕابردوودا') +
      prow('p3','job','ئەزموونی کار','3',500,'٥ ساڵ لە ٧ ساڵی ڕابردوودا'), f'''
tl.from("#p1",{{x:300,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{A(11,.05)});
tl.from("#p1 .pts",{{scale:0,duration:.4,ease:"back.out(2.5)"}},{A(11,.7)});
tl.from("#p2",{{x:300,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{A(12,.1)});
tl.from("#p2 .pts",{{scale:0,duration:.4,ease:"back.out(2.5)"}},{A(12,.4)});
tl.from("#p3",{{x:300,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{A(12,.55)});
tl.from("#p3 .pts",{{scale:0,duration:.4,ease:"back.out(2.5)"}},{A(12,.85)});
''')
# s10 language + age
scene('s10', 72.1, 83.5, f'''
<div id="lg1" class="lrow" style="top:0" dir="rtl"><div class="lv L">A2</div><div class="lbar"><i style="width:33%"></i></div><div class="pts">+1</div></div>
<div id="lg2" class="lrow" style="top:140px" dir="rtl"><div class="lv L">B1</div><div class="lbar"><i style="width:66%"></i></div><div class="pts">+2</div></div>
<div id="lg3" class="lrow" style="top:280px" dir="rtl"><div class="lv L">B2</div><div class="lbar"><i style="width:100%"></i></div><div class="pts">+3</div></div>
<div id="lg4" class="pillc2" style="left:290px;top:430px;width:500px;white-space:nowrap;display:flex;justify-content:center;align-items:center;flex-direction:row;gap:14px" dir="rtl"><span>ئینگلیزی</span><span class="L">C1</span><span class="L">+1</span></div>
{prow('ag1','who','تەمەن خوار ٣٥ ساڵ','2',600)}
{prow('ag2','who','تەمەن ٣٥ بۆ ٤٠ ساڵ','1',820)}''', f'''
tl.from("#lg1",{{x:300,opacity:0,duration:.5,ease:"expo.out"}},{A(13,.1)});
tl.from("#lg1 i",{{scaleX:0,transformOrigin:"100% 50%",duration:.6}},{A(13,.15)});
tl.from("#lg2",{{x:300,opacity:0,duration:.5,ease:"expo.out"}},{A(13,.3)});
tl.from("#lg2 i",{{scaleX:0,transformOrigin:"100% 50%",duration:.6}},{A(13,.35)});
tl.from("#lg3",{{x:300,opacity:0,duration:.5,ease:"expo.out"}},{A(13,.5)});
tl.from("#lg3 i",{{scaleX:0,transformOrigin:"100% 50%",duration:.6}},{A(13,.55)});
tl.from("#lg4",{{scale:.3,opacity:0,duration:.5,ease:"back.out(1.8)"}},{A(13,.75)});
tl.from("#ag1",{{x:300,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{A(14,.05)});
tl.from("#ag2",{{x:300,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{A(14,.55)});
''')
# s11 extra points
scene('s11', 83.5, 95.75, prow('x1','tool','پیشەی کەمبوونی هێزی کار','1',60) +
      prow('x2','map','٦ مانگ مانەوەی یاسایی پێشوو لە ئەڵمانیا','1',330) +
      prow('x3','fam','هاوسەرەکەت مەرجەکانی هەیە','1',600), f'''
tl.from("#x1",{{x:300,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{A(15,.02)});
tl.from("#x2",{{x:300,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{A(15,.3)});
tl.from("#x3",{{x:300,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{A(15,.72)});
''')
# s12 example
scene('s12', 95.75, 105.3, f'''
<div id="e0" class="card" style="position:absolute;left:100px;right:100px;top:0;height:170px;display:flex;align-items:center;gap:26px;padding:0 40px" dir="rtl">{ico("who","ico","width:110px;height:110px;flex:none")}<div style="font:900 44px V">٣٠ ساڵ · ٣ ساڵ ئەزموون · <span class="L">B1</span></div></div>
<div id="e1" class="erow" style="top:240px" dir="rtl"><span>تەمەن</span><b>+2</b></div>
<div id="e2" class="erow" style="top:370px" dir="rtl"><span>ئەزموون</span><b>+2</b></div>
<div id="e3" class="erow" style="top:500px" dir="rtl"><span>زمان</span><b>+2</b></div>
<div id="eline" style="position:absolute;left:180px;right:180px;top:630px;height:6px;border-radius:3px;background:var(--gold)"></div>
<div id="etot" class="erow tot" style="top:660px" dir="rtl"><span>کۆ</span><b><span id="en">0</span> ✓</b></div>
<div id="eok" class="stamp" style="left:560px;top:820px;font-size:70px;color:#2ed47a;border-color:#2ed47a">قبوڵە</div>''', f'''
tl.from("#e0",{{y:-80,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{A(16,0)});
tl.from("#e1",{{x:300,opacity:0,duration:.5,ease:"expo.out"}},{A(16,.42)});
tl.from("#e2",{{x:300,opacity:0,duration:.5,ease:"expo.out"}},{A(16,.55)});
tl.from("#e3",{{x:300,opacity:0,duration:.5,ease:"expo.out"}},{A(16,.68)});
tl.from("#eline",{{scaleX:0,duration:.4}},{A(16,.78)});
tl.from("#etot",{{opacity:0,y:30,duration:.4}},{A(16,.8)});
const ce={{v:0}};tl.to(ce,{{v:6,duration:.8,ease:"power2.out",onUpdate:()=>{{document.getElementById("en").textContent=Math.round(ce.v)}}}},{A(16,.8)});
tl.from("#eok",{{scale:3,opacity:0,rotation:-25,duration:.3,ease:"power4.in"}},{A(16,.9)});
tl.to("#eok",{{rotation:-10,duration:.01}},{A(16,.93)});
''')
# s13 work
scene('s13', 105.3, 113.35, f'''
<div id="w0" style="position:absolute;left:150px;top:30px;width:380px;height:380px"><svg viewBox="0 0 100 100" style="width:100%;height:100%;transform:rotate(-90deg)"><circle cx="50" cy="50" r="42" fill="none" stroke="rgba(255,255,255,.12)" stroke-width="9"/><circle id="wr" cx="50" cy="50" r="42" fill="none" stroke="#f5c451" stroke-width="9" stroke-linecap="round" stroke-dasharray="263.9" stroke-dashoffset="263.9"/></svg><div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center"><b id="wn" style="font:900 130px/1 I">0</b><span style="font:900 30px V">سەعات/هەفتە</span></div></div>
<div id="w1" class="card" style="position:absolute;left:580px;top:60px;width:360px;height:320px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px" dir="rtl">{ico("cal","ico","width:110px;height:110px")}<div style="font:900 40px V;text-align:center">٢ هەفتە<br>کاری تاقیکردنەوە</div></div>
<div id="w2" class="big" style="top:520px;font-size:58px" dir="rtl">کاری لاوەکی + <span class="gold">تاقیکردنەوە</span></div>''', f'''
tl.from("#w0",{{scale:.6,opacity:0,duration:.6,ease:"expo.out"}},{A(17,0)});
tl.to("#wr",{{strokeDashoffset:263.9*(1-20/40),duration:1.3,ease:"power2.out"}},{A(17,.12)});
const cw={{v:0}};tl.to(cw,{{v:20,duration:1.3,ease:"power2.out",onUpdate:()=>{{document.getElementById("wn").textContent=Math.round(cw.v)}}}},{A(17,.12)});
tl.from("#w1",{{x:-260,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{A(17,.6)});
tl.from("#w2",{{opacity:0,y:40,duration:.5}},{A(17,.7)});
''')
# s14 path
scene('s14', 113.35, 127.5, f'''
<div id="pa" class="card" style="position:absolute;left:290px;top:0;width:500px;height:150px;display:flex;align-items:center;justify-content:center;font:900 52px I;direction:ltr">Chancenkarte</div>
<div id="parr" style="position:absolute;left:530px;top:170px;width:20px;height:90px;background:linear-gradient(var(--gold),rgba(245,196,81,.2));border-radius:10px"></div>
<div id="pj" class="card row2 okc" style="top:280px" dir="rtl">{ico("job","ico icg")}<div class="tx">کاری گونجاو دۆزرایەوە</div><div class="ok">✓</div></div>
<div id="pb1" class="pillc2" style="left:120px;top:480px;width:400px;height:130px;font-size:42px"><span class="L">Blaue Karte</span></div>
<div id="pb2" class="pillc2" style="left:560px;top:480px;width:400px;height:130px;font-size:38px;white-space:nowrap;display:flex;justify-content:center;align-items:center;flex-direction:row;gap:12px" dir="rtl"><span>ئیقامەی</span><span class="L">Fachkraft</span></div>
<div id="pf" class="card" style="position:absolute;left:120px;right:120px;top:680px;height:200px;padding:30px 40px;border-color:rgba(245,196,81,.6)" dir="rtl"><div style="font:900 40px V;color:var(--amber)">مەرجەکانت نییە؟</div><div style="font:900 50px V;margin-top:10px"><span class="L">Folge-Chancenkarte</span> · +٢ ساڵ</div></div>''', f'''
tl.from("#pa",{{y:-100,opacity:0,duration:.6,ease:"expo.out"}},{A(18,0)});
tl.from("#parr",{{scaleY:0,transformOrigin:"50% 0",duration:.5}},{A(18,.15)});
tl.from("#pj",{{x:300,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{A(18,.2)});
tl.from("#pb1",{{scale:.3,opacity:0,duration:.5,ease:"back.out(1.8)"}},{A(18,.72)});
tl.from("#pb2",{{scale:.3,opacity:0,duration:.5,ease:"back.out(1.8)"}},{A(18,.88)});
tl.from("#pf",{{y:100,opacity:0,filter:"blur(12px)",duration:.6,ease:"expo.out"}},{A(19,.1)});
''')
# s15 fee
scene('s15', 127.5, 135.7, '''
<div id="s15r" class="paper" style="left:290px;top:20px;width:500px;height:560px">
 <div class="hd"><b>Gebühr</b><span>Visum<br>national</span></div>
 <div style="margin-top:80px;text-align:center;font:900 150px/1 I;color:#1c2333"><span id="s15n">75</span> €</div>
 <div class="ln" style="width:80%;margin:60px auto 0"></div><div class="ln" style="width:60%;margin:22px auto 0"></div>
 <div class="wm">MUSTER</div>
</div>
<div id="s15f" style="position:absolute;left:760px;top:0;width:130px;height:86px;border-radius:10px;overflow:hidden;box-shadow:0 10px 30px rgba(0,0,0,.4)"><div style="height:33.3%;background:#000"></div><div style="height:33.3%;background:#dd0000"></div><div style="height:33.4%;background:#ffce00"></div></div>
<div id="s15t" class="big" style="top:640px;font-size:58px" dir="rtl"><span class="gold">باڵیۆزخانەی ئەڵمانیا</span> · هەولێر / بەغدا</div>''', f'''
tl.from("#s15r",{{rotationX:50,y:250,opacity:0,duration:.7,ease:"expo.out"}},{A(20,0)});
tl.from("#s15f",{{scaleY:0,transformOrigin:"50% 100%",duration:.5,ease:"back.out(2)"}},{A(20,.1)});
tl.from("#s15t",{{opacity:0,y:40,filter:"blur(12px)",duration:.5,ease:"expo.out"}},{A(20,.3)});
const c15={{v:0}};tl.set("#s15n",{{textContent:"0"}},127.5);tl.to(c15,{{v:75,duration:.9,ease:"power3.out",onUpdate:()=>{{document.getElementById("s15n").textContent=Math.round(c15.v)}}}},{A(20,.25)});
''')
# s16 self-check
scene('s16', 135.7, 142.2, f'''
<div id="bw" class="brw" style="top:60px;height:520px"><div class="bar"><i style="background:#ff5f57"></i><i style="background:#febc2e"></i><i style="background:#28c840"></i><div class="u">make-it-in-germany.com</div></div><div class="bd"><b>Self-Check: Chancenkarte</b><s style="width:85%"></s><s style="width:70%"></s><div id="bwb" style="margin-top:40px;display:inline-block;padding:18px 44px;border-radius:14px;background:#1f7a52;color:#fff;font:900 34px I">Start ✓</div></div></div>
<div id="s16t" class="big" style="top:680px;font-size:60px" dir="rtl">تاقیکردنەوەی <span class="gold">بێبەرامبەر</span></div>''', f'''
tl.from("#bw",{{rotationX:40,y:160,opacity:0,duration:.7,ease:"expo.out"}},{A(21,0)});
tl.from("#bwb",{{scale:0,duration:.45,ease:"back.out(2)"}},{A(21,.35)});
tl.from("#s16t",{{opacity:0,y:40,duration:.5}},{A(21,.45)});
''')
# s17 scam
scene('s17', 142.2, 148.85, f'''
<div id="s17c" class="card" style="position:absolute;left:150px;right:150px;top:60px;height:420px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px">
 <div style="font:900 100px/1 I;color:var(--gold);direction:ltr">100%</div><div style="font:900 50px V" dir="rtl"><span class="L">Chancenkarte</span> ی مسۆگەر!</div><div style="font:900 64px I;direction:ltr">€€€€</div></div>
<div id="s17s" class="stamp" style="left:300px;top:500px;font-size:76px">VORSICHT</div>
<div id="s17t" class="big" style="top:700px;font-size:76px" dir="rtl"><span style="color:var(--red)">متمانە مەکە</span></div>''', f'''
tl.from("#s17c",{{y:120,opacity:0,scale:.9,filter:"blur(12px)",duration:.6,ease:"expo.out"}},{A(22,.1)});
tl.from("#s17s",{{scale:3,opacity:0,rotation:-25,duration:.28,ease:"power4.in"}},{A(22,.5)});
tl.to("#s17s",{{rotation:-10,duration:.01}},{A(22,.53)});
tl.fromTo("#s17",{{x:0}},{{x:14,duration:.05,yoyo:true,repeat:3,ease:"none"}},{A(22,.53)});
tl.from("#s17t",{{opacity:0,y:40,duration:.4}},{A(22,.6)});
''')
# s18 web app
scene('s18', 148.85, 154.5, f'''
<div id="s18p" style="position:absolute;left:330px;top:0;width:420px;height:780px;border-radius:60px;background:#0a0f1f;border:10px solid #2a2f45;box-shadow:0 60px 120px rgba(0,0,0,.6);overflow:hidden">
 <div style="height:100%;background:radial-gradient(500px 600px at 50% 30%,#1d7a52,#06281b);display:flex;flex-direction:column;align-items:center;padding-top:90px;gap:26px">
  <img src="assets/logo-ku.png" style="width:170px;height:170px" />
  <div style="font:900 40px I;color:var(--gold);direction:ltr;white-space:nowrap">Wegweiser News</div>
  <div style="width:300px;height:70px;border-radius:20px;background:rgba(255,255,255,.12)"></div><div style="width:300px;height:70px;border-radius:20px;background:rgba(255,255,255,.12)"></div><div style="width:300px;height:70px;border-radius:20px;background:rgba(255,255,255,.12)"></div>
 </div></div>
<div id="s18u" class="card chip" style="top:830px;left:150px;right:150px;white-space:nowrap">{WEB}wegweiser-news.de/ku</div>''', f'''
tl.from("#s18p",{{y:400,rotationX:30,opacity:0,duration:.9,ease:"expo.out"}},{A(23,0)});
tl.to("#s18p",{{rotationY:-10,duration:4,ease:"sine.inOut"}},{A(23,.15)});
tl.from("#s18u",{{y:60,opacity:0,duration:.5,ease:"expo.out"}},{A(23,.25)});
''')
# s19 share
scene('s19', 154.5, END, f'''
<div id="s19s" class="ico" style="position:absolute;left:230px;top:80px;width:230px;height:230px;border-radius:50%"><svg viewBox="0 0 24 24">{I["send"]}</svg></div>
<div id="s19f" style="position:absolute;left:620px;top:80px;width:230px;height:230px">{ico("who","ico","width:100%;height:100%;border-radius:50%;background:linear-gradient(160deg,#dfe6f5,#9fb0d4)")}</div>
<div id="s19t" class="big" style="top:350px;font-size:60px" dir="rtl">بۆ ئەو کەسەی دەیەوێت بێت <span class="gold">بینێرە</span></div>
<div id="s19c" class="card" style="position:absolute;left:150px;right:150px;top:560px;height:230px;display:flex;align-items:center;gap:30px;padding:0 44px" dir="rtl">{ico("chat","ico","width:120px;height:120px;flex:none")}<div style="font:900 50px V">خاڵەکانت لە کۆمێنت بنووسە</div></div>
<div id="s19l" style="position:absolute;left:0;right:0;top:830px;display:flex;justify-content:center;gap:30px;direction:ltr">{IG.replace('class="lg ig"','class="lg ig big2"')}{TT.replace('class="lg tt"','class="lg tt big2"')}{WEB.replace('class="lg wb"','class="lg wb big2"')}</div>''', f'''
tl.from("#s19s",{{scale:0,rotation:-60,duration:.5,ease:"back.out(1.8)"}},{A(24,0)+0.1});
tl.from("#s19f",{{scale:0,duration:.5,ease:"back.out(1.8)"}},{A(24,0)+0.3});
tl.fromTo("#s19s",{{x:0}},{{x:120,duration:.5,ease:"power2.in",yoyo:true,repeat:1}},{A(24,.2)});
tl.from("#s19t",{{opacity:0,y:40,filter:"blur(12px)",duration:.5,ease:"expo.out"}},{A(24,.1)});
tl.from("#s19c",{{y:80,opacity:0,filter:"blur(10px)",duration:.6,ease:"expo.out"}},{A(24,.55)});
tl.from("#s19l .lg",{{scale:0,duration:.5,ease:"back.out(2)",stagger:.15}},{A(24,.7)});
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
.okp{display:inline-block;padding:14px 30px;border-radius:40px;background:rgba(46,212,122,.18);border:2px solid rgba(46,212,122,.7);font:900 40px V}
.pd{width:70px;height:70px;border-radius:50%;border:5px solid var(--gold);background:transparent}
.prow{position:absolute;left:90px;right:90px;height:200px;display:flex;align-items:center;gap:26px;padding:0 34px}.prow .ico{width:104px;height:104px;flex:none}.prow .tx{font:900 46px V;flex:1;line-height:1.25}.prow small{display:block;font:900 32px V;color:var(--muted)}
.pts{flex:none;min-width:130px;height:110px;border-radius:30px;background:linear-gradient(160deg,#ffdf8a,#e3a024);color:#1a1405;display:grid;place-items:center;font:900 60px I;direction:ltr}
.lrow{position:absolute;left:90px;right:90px;height:120px;display:flex;align-items:center;gap:26px}.lrow .lv{width:140px;font:900 60px I;text-align:center}.lbar{flex:1;height:34px;border-radius:17px;background:rgba(255,255,255,.12);overflow:hidden;direction:rtl}.lbar i{display:block;height:100%;border-radius:17px;background:linear-gradient(270deg,#5ee8a0,#16a34a)}.lrow .pts{min-width:120px;height:96px;font-size:52px}
.erow{position:absolute;left:180px;right:180px;height:110px;display:flex;justify-content:space-between;align-items:center;font:900 52px V;padding:0 20px}.erow b{font:900 64px I;color:var(--gold);direction:ltr}.erow.tot b{font-size:80px;color:#2ed47a}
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
for t in [A(2,.72), A(16,.8), A(23,.1)]: SFX.append(('ding', t))
for t in [A(22,.5), A(16,.9)]: SFX.append(('hit', t + 0.2))
for tt in [A(7,0),A(8,0),A(9,0),A(11,.7),A(12,.4),A(12,.85),A(13,.1),A(13,.3),A(13,.5),A(14,.05),A(14,.55),A(15,.02),A(15,.3),A(15,.72),A(16,.42),A(16,.55),A(16,.68)]:
    SFX.append(('tick', tt))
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
  <div id="src" style="font-size:24px">سەرچاوە: <b class="L">§§ 20a, 20b AufenthG</b><br><b class="L">Make it in Germany</b> · <span>١/٢٠٢٧</span></div>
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
