# Generates index.html: Härtefallkommission (fa), cinematic HyperFrames version
import re, json
T = [  # (start, end, display caption)
 (0.00, 3.53, 'ردی خوردی، Duldung داری و میگن باید از آلمان بری؟'),
 (3.83, 7.17, 'هنوز یه در باز مونده که خیلیا ازش خبر ندارن!'),
 (7.43, 12.51, 'اینجا Wegweiser فارسیه، همه‌ی جزئیات رو کامل توی پیج و سایت ما بخون.'),
 (13.33, 16.97, 'اسمش Härtefallkommission هست، §~23a'),
 (17.16, 22.33, 'هر ایالت آلمان یه کمیسیون داره که پرونده‌ی آدم‌های خاص رو بررسی می‌کنه.'),
 (22.47, 29.63, 'اگه کمیسیون قبول کنه، اداره‌ی ایالت اجازه میده بهت اقامت بدن، حتی اگه شرط‌های معمولی رو نداشته باشی.'),
 (30.25, 31.38, 'کی شانس داره؟'),
 (31.61, 43.68, 'کسی که سال‌ها اینجاست، کار می‌کنه یا داره کار پیدا می‌کنه، بچه‌هاش اینجا مدرسه میرن، زبان یاد گرفته، یا بیماری جدی داره و دیگه هیچ ارتباطی با کشور خودش نداره.'),
 (44.82, 46.32, 'چطور درخواست بدی؟'),
 (46.53, 49.13, 'بیشتر وقتا خودت مستقیم نمی‌تونی.'),
 (49.43, 56.65, 'باید از طریق یه مرکز مشاوره، کلیسا یا انجمن کمک به پناهنده‌ها یا یکی از اعضای کمیسیون پرونده‌ت رو ببری.'),
 (57.75, 58.99, 'ولی حواست باشه:'),
 (59.16, 62.51, 'این حق قانونی نیست، کمیسیون خودش تصمیم می‌گیره.'),
 (62.74, 68.67, 'اگه جرم سنگین داری، یا روز دیپورتت مشخص شده، معمولاً پرونده‌ت رو قبول نمی‌کنن.'),
 (68.84, 71.85, 'پس هر چی زودتر اقدام کن، نه دقیقه‌ی آخر.'),
 (72.70, 75.74, 'این ویدیو رو برای کسی بفرست که ممکنه به دردش بخوره.'),
]
END = 76.34
KEY = {'Duldung','آلمان','باز','Wegweiser','Härtefallkommission','§','23a','ایالت','کمیسیون','قبول','اقامت','شانس','سال‌ها','کار','مدرسه','زبان','بیماری','چطور','مستقیم','مشاوره،','کلیسا','پناهنده‌ها','حواست','قانونی','سنگین','دیپورتت','زودتر','بفرست'}
words_all = []  # (t0,t1,word,page)
caps = ''
pid = 0
WT = {}
for (s, e, txt) in T:
    ws = txt.split()
    wt = [max(2, len(re.sub(r'[^\w]', '', w))) + 1.5 for w in ws]
    tot = sum(wt); t = s; timed = []
    for w, k in zip(ws, wt):
        d = (e - s) * k / tot; timed.append((t, t + d, w)); WT.setdefault(w, t); t += d
    # pages of max 6 words, split also after commas
    pages = []; cur = []
    for item in timed:
        cur.append(item)
        if len(cur) >= 6 or (item[2].endswith('،') and len(cur) >= 3):
            pages.append(cur); cur = []
    if cur:
        if pages and len(cur) <= 2: pages[-1] += cur
        else: pages.append(cur)
    for pg in pages:
        p0 = pg[0][0] - 0.08; p1 = pg[-1][1] + 0.12
        spans = ''
        for (a, b, w) in pg:
            lat = re.fullmatch(r'[A-Za-zÄÖÜäöüß§0-9\-~]+', w) is not None
            cls = 'cw' + (' L' if lat else '') + (' key' if w.strip('،.؟!:') in KEY or w in KEY else '')
            spans += f'<span class="{cls}" data-a="{a:.2f}" data-b="{b:.2f}">{w.replace("~","&nbsp;")}</span> '
        caps += f'<div id="cp{pid}" class="cap clip" data-start="{p0:.2f}" data-duration="{p1-p0:.2f}" data-track-index="9" dir="rtl">{spans.strip()}</div>\n'
        pid += 1

svg = open('assets/germany.svg').read()
paths = re.findall(r'<path\s+id="(\w+)"\s+aria-label="([^"]+)"\s+d="([^"]+)"', svg)
mp = ''.join(f'<path id="st-{i}" class="st" d="{d}"/>' for i, n, d in paths)

html = open('template.tpl').read()
hk=''.join(f'<span class="lt" style="display:inline-block">{c}</span>' for c in 'Härtefallkommission')
import random
random.seed(7)
bks=''.join(f'<div class="bk" style="left:{random.randint(0,1040)}px;top:{random.randint(200,1900)}px;width:{(w:=random.randint(8,26))}px;height:{w}px;opacity:{random.uniform(.15,.55):.2f}"></div>' for _ in range(28))
SFX=[('whoosh',3.5),('hit',0.95),('whoosh',1.7),('whoosh',7.1),('ding',7.5),('whoosh',12.9),('tick',13.3),('ding',15.2),('whoosh',16.95),('whoosh',22.3),('tick',22.5),('whoosh',29.9),('hit',30.2),('whoosh',31.4),('whoosh',44.45),('whoosh',46.3),('hit',WT['مستقیم']),('whoosh',49.2),('ding',WT['ببری.']),('whoosh',57.5),('hit',57.75),('whoosh',59.0),('hit',WT['قانونی']+0.25),('whoosh',62.5),('tick',WT['جرم']),('tick',WT['دیپورتت']),('whoosh',68.7),('whoosh',72.0),('ding',73.4)]
for i,(c,t) in enumerate(WT.items()): pass
for w in ['سال‌ها','کار','بچه‌هاش','زبان','بیماری','ارتباطی','مشاوره،','کلیسا','پناهنده‌ها','اعضای']: SFX.append(('tick',WT[w]))
sfx=''.join(f'<audio id="sx{i}" class="clip" src="assets/sfx/{n}.wav" data-start="{t:.2f}" data-duration="0.9" data-track-index="{11+i%8}" data-volume="{0.55 if n=="whoosh" else 0.5}"></audio>\n' for i,(n,t) in enumerate(SFX))
html = html.replace('%%HK%%',hk).replace('%%SFX%%',sfx).replace('<div id="bks"></div>','<div id="bks">'+bks+'</div>')
html = re.sub(r'%%T:([^%]+)%%', lambda m: f"{WT[m.group(1)]:.2f}", html)
html = html.replace('%%CAPS%%', caps).replace('%%MAP%%', mp).replace('%%END%%', str(END))
open('index.html', 'w').write(html)
print('pages', pid, 'states', len(paths))
