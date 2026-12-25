#!/usr/bin/env python3
"""Persian reel cover kit (v2 style). Add one function per reel, register it in JOBS, run: python3 fa_covers.py <name>
New designed covers (1080x1920) for the last 7 Persian reels of @wegweiser.deutschland.
Key content sits inside y=285..1635 so the 4:5 / 3:4 profile-grid crop still reads."""
import math, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S = os.path.dirname(os.path.abspath(__file__))
VZ = S + "/fonts/Vazirmatn-"
INTER = os.path.normpath(S + "/../../../gof/kit/fonts") + "/"
EMOJI = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
OUT = os.environ.get("COVER_OUT", os.path.normpath(S + "/../v2")) + "/"
os.makedirs(OUT, exist_ok=True)
W, H = 1080, 1920

NAVY = (10, 40, 86); NAVY_D = (5, 18, 42); RED = (226, 35, 26); GOLD = (255, 196, 61)
WHITE = (255, 255, 255); SOFT = (196, 212, 236); GREEN = (46, 204, 135); INK = (12, 30, 62)
BLUE = (64, 140, 255); BURG = (122, 24, 42)

def fa(w, s): return ImageFont.truetype(VZ + w + ".ttf", s, layout_engine=ImageFont.Layout.RAQM)
def la(w, s): return ImageFont.truetype(INTER + "InterDisplay-" + w + ".otf", s, layout_engine=ImageFont.Layout.RAQM)
def la_t(w, s): return ImageFont.truetype(INTER + "Inter-" + w + ".otf", s, layout_engine=ImageFont.Layout.RAQM)

def T(text, font, fill, rtl=False, pad=10, stroke=0, sfill=None):
    kw = dict(direction="rtl", language="fa") if rtl else {}
    d = ImageDraw.Draw(Image.new("L", (1, 1)))
    b = d.textbbox((0, 0), text, font=font, stroke_width=stroke, **kw)
    im = Image.new("RGBA", (b[2] - b[0] + 2 * pad, b[3] - b[1] + 2 * pad), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((pad - b[0], pad - b[1]), text, font=font, fill=fill, stroke_width=stroke, stroke_fill=sfill, **kw)
    return im

def F(text, weight, maxw, start, fill, rtl=True, latin=False, **kw):
    s = start
    while True:
        f = la(weight, s) if latin else fa(weight, s)
        sp = T(text, f, fill, rtl=rtl and not latin, **kw)
        if sp.width <= maxw or s < 30: return sp
        s -= 3

def emoji(ch, size):
    f = ImageFont.truetype(EMOJI, 109)
    im = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((10, 10), ch, font=f, embedded_color=True)
    im = im.crop(im.getbbox())
    r = size / max(im.size)
    return im.resize((max(1, int(im.width * r)), max(1, int(im.height * r))), Image.LANCZOS)

def shadow(im, r=28, off=(0, 20), a=150):
    pad = r * 2
    out = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
    blk = Image.new("RGBA", im.size, (0, 0, 0, 255)); blk.putalpha(im.getchannel("A").point(lambda v: v * a // 255))
    sh = Image.new("RGBA", out.size, (0, 0, 0, 0)); sh.paste(blk, (pad + off[0], pad + off[1]), blk)
    out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(r))); out.alpha_composite(im, (pad, pad))
    return out, pad

def place(c, sp, cx, y, sh=False, rot=0, anchor="top"):
    if rot: sp = sp.rotate(rot, resample=Image.BICUBIC, expand=True)
    pad = 0
    if sh: sp, pad = shadow(sp)
    yy = y - pad if anchor == "top" else y - sp.height // 2
    c.alpha_composite(sp, (int(cx - sp.width / 2), int(yy)))
    return int(yy + sp.height - pad)

def pill(sp, bg, px=36, py=16, r=None, outline=None, ow=0):
    b = Image.new("RGBA", (sp.width + 2 * px, sp.height + 2 * py), (0, 0, 0, 0))
    r = r if r is not None else b.height // 2
    ImageDraw.Draw(b).rounded_rectangle((0, 0, b.width - 1, b.height - 1), r, fill=bg, outline=outline, width=ow)
    b.alpha_composite(sp, (px, py)); return b

def hstack(items, gap=16):
    w = sum(i.width for i in items) + gap * (len(items) - 1); h = max(i.height for i in items)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); x = 0
    for i in items: im.alpha_composite(i, (x, (h - i.height) // 2)); x += i.width + gap
    return im

# ---------------- background ----------------
def background(glows):
    bg = Image.new("RGB", (W, H)); d = ImageDraw.Draw(bg)
    for y in range(H):
        k = y / H; d.line((0, y, W, y), fill=tuple(int(NAVY[i] + (NAVY_D[i] - NAVY[i]) * k) for i in range(3)))
    bg = bg.convert("RGBA")
    for (x, y, r, col, a) in glows:
        g = Image.new("RGBA", (4 * r, 4 * r), col + (0,))
        ImageDraw.Draw(g).ellipse((r, r, 3 * r, 3 * r), fill=col + (a,))
        bg.alpha_composite(g.filter(ImageFilter.GaussianBlur(r // 2)), (x - 2 * r, y - 2 * r))
    dots = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dd = ImageDraw.Draw(dots)
    for yy in range(30, H, 54):
        for xx in range(27, W, 54): dd.ellipse((xx - 2, yy - 2, xx + 2, yy + 2), fill=(255, 255, 255, 16))
    bg.alpha_composite(dots)
    return bg

def logo(size):
    s = size * 4; im = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((0, 0, s - 1, s - 1), fill=WHITE)
    m = s * 0.035; d.ellipse((m, m, s - m, s - m), fill=(18, 52, 104))
    m2 = s * 0.25; d.ellipse((m2, m2, s - m2, s - m2), outline=(255, 255, 255, 120), width=int(s * 0.01))
    c = s / 2; L = s * 0.2; w = s * 0.055
    d.polygon([(c, c - L), (c + w, c), (c, c + L), (c - w, c)], fill=WHITE)
    d.polygon([(c - L, c), (c, c - w), (c + L, c), (c, c + w)], fill=WHITE)
    d.polygon([(c, c - L), (c + w, c), (c - w, c)], fill=RED)
    f = la_t("Bold", int(s * 0.085))
    def ring(text, start, end, r, top=True):
        n = len(text)
        for i, ch in enumerate(text):
            a = math.radians(start + (end - start) * (i + 0.5) / n)
            g = T(ch, f, WHITE, pad=2)
            rot = -math.degrees(a) - 90 if top else -math.degrees(a) + 90
            g = g.rotate(rot, resample=Image.BICUBIC, expand=True)
            x = c + r * math.cos(a); y = c + r * math.sin(a)
            im.alpha_composite(g, (int(x - g.width / 2), int(y - g.height / 2)))
    ring("WEGWEISER", 215, 325, s * 0.37, True)
    ring("DEUTSCHLAND"[::-1], 30, 150, s * 0.37, False)
    return im.resize((size, size), Image.LANCZOS)

def frame(c, tag, tag_col=RED, handle="@wegweiser.deutschland"):
    lg = logo(96); c.alpha_composite(lg, (84, 112))
    c.alpha_composite(T("WEGWEISER", la("Black", 40), WHITE, pad=0), (204, 122))
    c.alpha_composite(T("DEUTSCHLAND", la("Medium", 31), SOFT, pad=0), (204, 172))
    tg = pill(T(tag, fa("Bold", 36), WHITE, rtl=True, pad=4), tag_col, 34, 14)
    c.alpha_composite(tg, (W - 84 - tg.width, 160 - tg.height // 2))
    # footer
    h = T(handle, la("Bold", 38), SOFT)
    save = pill(hstack([T("سیو کن", fa("Bold", 36), INK, rtl=True, pad=4), emoji("📌", 40)], 10), GOLD, 28, 12)
    row = hstack([save, h], 30)
    c.alpha_composite(row, ((W - row.width) // 2, 1700))

# ---------------- illustrations ----------------
def passport(w, title="REISEPASS", col=BURG, spine=(100, 18, 34), top=("BUNDESREPUBLIK", "DEUTSCHLAND")):
    h = int(w * 1.38); k = 3; s = Image.new("RGBA", (w * k, h * k), (0, 0, 0, 0)); d = ImageDraw.Draw(s)
    W2, H2 = w * k, h * k
    d.rounded_rectangle((0, 0, W2 - 1, H2 - 1), 34 * k, fill=col)
    d.rounded_rectangle((0, 0, 34 * k, H2 - 1), 20 * k, fill=spine)
    gold = (226, 182, 92)
    f1 = la_t("Bold", int(W2 * 0.06)); f2 = la_t("Bold", int(W2 * 0.095))
    for txt, f, y in [(top[0], f1, 0.12), (top[1], f1, 0.18)]:
        t = T(txt, f, gold, pad=0); s.alpha_composite(t, ((W2 - t.width) // 2 + 10 * k, int(H2 * y)))
    # eagle-ish emblem
    cx, cy, r = W2 // 2 + 10 * k, int(H2 * 0.48), int(W2 * 0.2)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=gold, width=6 * k)
    d.polygon([(cx, cy - r * 0.55), (cx + r * 0.55, cy - r * 0.15), (cx + r * 0.3, cy + r * 0.55), (cx, cy + r * 0.3),
               (cx - r * 0.3, cy + r * 0.55), (cx - r * 0.55, cy - r * 0.15)], fill=gold)
    t = T(title, f2, gold, pad=0); s.alpha_composite(t, ((W2 - t.width) // 2 + 10 * k, int(H2 * 0.75)))
    # biometric chip mark
    cw = int(W2 * 0.1); x0 = (W2 - cw) // 2 + 10 * k; y0 = int(H2 * 0.88)
    d.rounded_rectangle((x0, y0, x0 + cw, y0 + int(cw * 0.6)), 6 * k, outline=gold, width=4 * k)
    d.ellipse((x0 + cw * 0.38, y0 + cw * 0.18, x0 + cw * 0.62, y0 + cw * 0.42), outline=gold, width=3 * k)
    return s.resize((w, h), Image.LANCZOS)

def rcard(w, para="25 Abs. 2", remark=None, highlight=GOLD):
    """German electronic residence permit (stylised)."""
    h = int(w * 0.63); k = 2; s = Image.new("RGBA", (w * k, h * k), (0, 0, 0, 0)); d = ImageDraw.Draw(s)
    W2, H2 = w * k, h * k
    for y in range(H2):
        t = y / H2; d.line((0, y, W2, y), fill=(int(226 + 12 * t), int(236 - 6 * t), int(232 - 18 * t)))
    m = Image.new("L", (W2, H2), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, W2 - 1, H2 - 1), 36 * k, fill=255); s.putalpha(m)
    d = ImageDraw.Draw(s)
    # flag stripe
    for i, col in enumerate([(20, 20, 20), (210, 30, 30), (240, 190, 40)]):
        d.rectangle((0, int(H2 * 0.03) + i * 8 * k, W2, int(H2 * 0.03) + (i + 1) * 8 * k), fill=col)
    t = T("AUFENTHALTSTITEL", la_t("Bold", int(H2 * 0.07)), (40, 60, 90), pad=0); s.alpha_composite(t, (int(W2 * 0.06), int(H2 * 0.13)))
    t = T("D", la_t("Bold", int(H2 * 0.09)), (40, 60, 90), pad=0); s.alpha_composite(t, (W2 - t.width - int(W2 * 0.06), int(H2 * 0.12)))
    # photo
    px, py, pw, ph = int(W2 * 0.06), int(H2 * 0.29), int(W2 * 0.24), int(H2 * 0.5)
    d.rounded_rectangle((px, py, px + pw, py + ph), 14 * k, fill=(176, 192, 206))
    d.ellipse((px + pw * 0.3, py + ph * 0.18, px + pw * 0.7, py + ph * 0.52), fill=(120, 138, 158))
    d.pieslice((px + pw * 0.12, py + ph * 0.58, px + pw * 0.88, py + ph * 1.3), 180, 360, fill=(120, 138, 158))
    # chip
    cx0, cy0 = int(W2 * 0.36), int(H2 * 0.31)
    d.rounded_rectangle((cx0, cy0, cx0 + int(W2 * 0.1), cy0 + int(H2 * 0.13)), 8 * k, fill=(214, 176, 90))
    # field lines
    for i in range(3):
        y = int(H2 * (0.52 + i * 0.09)); d.rounded_rectangle((cx0, y, cx0 + int(W2 * (0.42 - i * 0.08)), y + 9 * k), 5 * k, fill=(170, 186, 200))
    # big paragraph highlight
    sp = T(para, la("Black", int(H2 * 0.16)), INK, pad=0)
    hb = pill(sp, highlight, 22 * k, 10 * k, r=18 * k)
    s.alpha_composite(hb, (W2 - hb.width - int(W2 * 0.05), int(H2 * 0.72) - hb.height // 2 + 10 * k))
    if remark:
        rt = T(remark, ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", int(H2 * 0.065)), (40, 60, 90), pad=0)
        s.alpha_composite(rt, (cx0, int(H2 * 0.87)))
    return s.resize((w, h), Image.LANCZOS)

def coin(r, sym="€"):
    k = 3; R = r * k; co = Image.new("RGBA", (2 * R, 2 * R), (0, 0, 0, 0)); cd = ImageDraw.Draw(co)
    cd.ellipse((0, 0, 2 * R - 1, 2 * R - 1), fill=(214, 150, 24)); cd.ellipse((7 * k, 7 * k, 2 * R - 7 * k, 2 * R - 7 * k), fill=GOLD)
    cd.ellipse((14 * k, 14 * k, 2 * R - 14 * k, 2 * R - 14 * k), outline=(236, 172, 40), width=3 * k)
    e = T(sym, la("Black", int(R * 1.05)), (196, 132, 16), pad=0); co.alpha_composite(e, (R - e.width // 2, R - e.height // 2 - 2 * k))
    return co.resize((2 * r, 2 * r), Image.LANCZOS)

def circle_badge(d_, col, inner, ring=None):
    b = Image.new("RGBA", (d_, d_), (0, 0, 0, 0)); bd = ImageDraw.Draw(b)
    bd.ellipse((0, 0, d_ - 1, d_ - 1), fill=col, outline=ring, width=8 if ring else 0)
    b.alpha_composite(inner, ((d_ - inner.width) // 2, (d_ - inner.height) // 2)); return b

def arrow_down(w, h, col):
    a = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(a)
    d.rectangle((w * 0.38, 0, w * 0.62, h * 0.55), fill=col); d.polygon([(0, h * 0.5), (w, h * 0.5), (w / 2, h)], fill=col)
    return a

# ======================= 1. § 22 / § 23 =======================
def c_22_23():
    c = background([(250, 760, 340, BLUE, 70), (830, 760, 340, GOLD, 60), (540, 1350, 380, RED, 45)])
    frame(c, "اقامت ۲۲ و ۲۳")
    y = 400
    y = place(c, F("روی کارتت کدوم نوشته؟", "Black", 940, 92, WHITE), 540, y) + 40
    L = pill(T("§ 22", la("Black", 150), INK, pad=0), WHITE, 40, 26, r=40)
    R_ = pill(T("§ 23", la("Black", 150), INK, pad=0), GOLD, 40, 26, r=40)
    vs = circle_badge(150, RED, T("VS", la("Black", 66), WHITE, pad=0), ring=WHITE)
    yy = y + 20
    place(c, L, 270, yy, sh=True, rot=4); place(c, R_, 810, yy, sh=True, rot=-4)
    place(c, vs, 540, yy + L.height // 2 - 20, sh=True, anchor="mid")
    y = yy + L.height + 70
    pp = passport(330)
    place(c, pp, 540, y + 10, sh=True, rot=-8)
    q = circle_badge(130, GOLD, T("?", la("Black", 110), INK, pad=0))
    place(c, q, 720, y - 10, sh=True)
    y = y + pp.height + 60
    y = place(c, F("یکی‌شون مستقیم پاسپورت میده!", "Black", 960, 76, GOLD), 540, y, sh=True) + 18
    place(c, pill(F("فرق مهم برای افغان‌ها", "Bold", 700, 48, INK, pad=4), GREEN, 34, 14), 540, y, sh=True)
    return c

# ======================= 2. 5 Hilfen Jobcenter =======================
def c_5_komak():
    c = background([(540, 820, 440, GOLD, 70), (900, 1400, 300, RED, 50)])
    frame(c, "۵ کمک مالی جاب‌سنتر")
    y = 420
    big = T("۵", fa("Black", 520), GOLD, rtl=True, pad=0)
    big, p = shadow(big, r=40, a=170)
    for (x, yy, r) in [(230, 700, 86), (850, 650, 76), (110, 880, 50), (970, 900, 54), (320, 500, 44), (770, 470, 40)]:
        place(c, coin(r), x, yy + 70, sh=True)
    c.alpha_composite(big, (540 - big.width // 2, y - 60 - p))
    y = y + 520
    y = place(c, F("کمک مالی", "Black", 900, 150, WHITE), 540, y - 20) - 10
    y = place(c, F("که جاب‌سنتر بهت میده", "ExtraBold", 900, 76, SOFT), 540, y) + 30
    y = place(c, pill(F("ولی هیچ‌کس بهت نمیگه!", "Black", 820, 68, WHITE, pad=4), RED, 44, 20), 540, y, sh=True, rot=-2) + 40
    place(c, F("شماره‌ی ۱ حتی بدون جاب‌سنتر هم هست", "Bold", 920, 50, GOLD), 540, y)
    return c

# ======================= 3. Besuchsvisum =======================
def c_besuch():
    c = background([(820, 700, 360, BLUE, 80), (260, 1200, 360, GOLD, 55)])
    frame(c, "ویزای دیدار")
    y = 360
    y = place(c, F("پدر و مادرت", "Black", 900, 130, WHITE), 540, y) - 10
    y = place(c, F("بیان آلمان؟", "Black", 900, 150, GOLD), 540, y, sh=True) + 20
    # illustration: passport + visa stamp + plane + parents
    pp = passport(280, "PASS")
    place(c, pp, 330, y + 30, sh=True, rot=10)
    stamp = Image.new("RGBA", (300, 170), (0, 0, 0, 0)); sd = ImageDraw.Draw(stamp)
    sd.rounded_rectangle((0, 0, 299, 169), 22, outline=GREEN, width=10)
    t1 = T("SCHENGEN", la("Black", 50), GREEN, pad=0); t2 = T("VISUM ✓", la("Black", 46), GREEN, pad=0)
    stamp.alpha_composite(t1, ((300 - t1.width) // 2, 28)); stamp.alpha_composite(t2, ((300 - t2.width) // 2, 94))
    place(c, stamp, 720, y + 290, sh=True, rot=-12)
    pl = emoji("✈️", 150); place(c, pl, 880, y + 10, sh=True)
    fam = hstack([emoji("👵", 130), emoji("👴", 130)], 8); place(c, fam, 680, y + 70, sh=True)
    y = y + int(280 * 1.38) + 150
    y = place(c, pill(T("Schengen-Visum", la("Black", 70), INK, pad=0), WHITE, 40, 16), 540, y, sh=True) + 36
    place(c, F("این اشتباه رو نکن!", "Black", 900, 96, GOLD, stroke=0), 540, y, sh=True)
    return c

# ======================= 4. Beschäftigungsduldung =======================
def c_beschaeft():
    c = background([(540, 1000, 460, GREEN, 50), (900, 420, 300, GOLD, 50)])
    frame(c, "Beschäftigungsduldung")
    y = 340
    y = place(c, F("Duldung داری و کار می‌کنی؟", "Black", 960, 84, WHITE), 540, y) + 20
    y = place(c, pill(T("Beschäftigungsduldung", la("Black", 64), INK, pad=0), GOLD, 36, 16), 540, y, sh=True, rot=-2) + 50
    steps = [("Duldung", "کار", SOFT, INK), ("۳۰ ماه", "", WHITE, INK), ("§ 25b", "اقامت", GREEN, INK), ("دائم", "اقامت", BLUE, WHITE), ("پاسپورت", "", GOLD, INK)]
    # vertical timeline
    x_line = 260
    ys = []
    for i, (main, sub, col, tc) in enumerate(steps):
        yy = y + i * 184; ys.append(yy)
    ImageDraw.Draw(c).rounded_rectangle((x_line - 6, ys[0] + 60, x_line + 6, ys[-1] + 60), 6, fill=(255, 255, 255, 90))
    icons = ["💼", "⏳", "🪪", "🏠", "🇩🇪"]
    for i, (main, sub, col, tc) in enumerate(steps):
        yy = ys[i]
        node = circle_badge(120, col, emoji(icons[i], 66), ring=NAVY_D)
        place(c, node, x_line, yy, sh=True)
        lab_txt = main if not sub else (sub + " " + main if sub == "اقامت" else main)
        lat = main.startswith("Duldung") or main.startswith("§")
        if lat and sub:
            parts = [T(main, la("Black", 64), WHITE, pad=2)] + ([T("+", la("Black", 60), SOFT, pad=2)] if sub == "کار" else []) + [T(sub, fa("Black", 60), SOFT, rtl=True, pad=2)]
            lab = hstack(parts, 14)
        elif lat:
            lab = T(main, la("Black", 64), WHITE, pad=2)
        else:
            lab = T(lab_txt, fa("Black", 66), WHITE if i < 4 else GOLD, rtl=True, pad=2)
        c.alpha_composite(lab, (x_line + 100, yy + 60 - lab.height // 2))
    y = ys[-1] + 160
    place(c, pill(F("همه‌ی شرط‌ها اینجاست", "Bold", 700, 48, INK, pad=4), GREEN, 34, 14), 540, y, sh=True)
    return c

# ======================= 5. Karte 25.2 =======================
def c_karte():
    c = background([(540, 900, 460, BLUE, 70), (200, 1400, 300, GOLD, 45)])
    frame(c, "روی کارتت چی نوشته؟")
    y = 300
    y = place(c, F("روی کارتت فقط نوشته", "Black", 940, 92, WHITE), 540, y) + 30
    card = rcard(860, "25 Abs. 2")
    y = place(c, card, 540, y, sh=True, rot=-3) + 50
    q = circle_badge(130, RED, T("?", la("Black", 110), WHITE, pad=0), ring=WHITE)
    a = pill(T("Flüchtling", la("Black", 68), INK, pad=0), WHITE, 34, 16)
    b = pill(T("subsidiär", la("Black", 68), INK, pad=0), GOLD, 34, 16)
    place(c, a, 250, y + 20, sh=True, rot=3); place(c, b, 830, y + 20, sh=True, rot=-3)
    place(c, T("یا", fa("Black", 64), WHITE, rtl=True), 540, y + 20 + a.height // 2, anchor="mid")
    y = y + a.height + 90
    y = place(c, F("کدومشی؟", "Black", 900, 130, GOLD), 540, y, sh=True) + 10
    place(c, pill(F("جواب سوال همه‌تون اینجاست", "Bold", 760, 46, INK, pad=4), GREEN, 34, 14), 540, y, sh=True)
    return c

# ======================= 6. 25.2 subsidiär =======================
def c_25_2():
    c = background([(820, 760, 380, GOLD, 60), (240, 1200, 360, GREEN, 45)])
    frame(c, "اقامت 25.2")
    y = 300
    y = place(c, F("حمایت تکمیلی داری؟", "Black", 940, 104, WHITE), 540, y) + 30
    card = rcard(840, "25 Abs. 2", remark="(4 AsylG)")
    y = place(c, card, 540, y, sh=True, rot=3) + 60
    # two goal tiles
    def tile(icon, txt, col):
        t = Image.new("RGBA", (400, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(t)
        d.rounded_rectangle((0, 0, 399, 299), 40, fill=(255, 255, 255, 26), outline=col, width=5)
        ic = emoji(icon, 110); t.alpha_composite(ic, ((400 - ic.width) // 2, 34))
        tx = F(txt, "Black", 360, 56, WHITE); t.alpha_composite(tx, ((400 - tx.width) // 2, 170)); return t
    place(c, tile("🏠", "اقامت دائم", GREEN), 310, y, sh=True)
    place(c, tile("🇩🇪", "پاسپورت", GOLD), 770, y, sh=True)
    place(c, circle_badge(120, RED, T("?", la("Black", 100), WHITE, pad=0), ring=WHITE), 540, y + 150, sh=True, anchor="mid")
    y += 330
    place(c, F("حالا ۳ ساله!", "Black", 900, 100, GOLD), 540, y, sh=True)
    return c

# ======================= 7. 25.5 / 25a / 25b =======================
def c_25_5ab():
    c = background([(540, 1050, 480, GREEN, 50), (860, 420, 300, RED, 50)])
    frame(c, "اقامت بدون پناهندگی")
    y = 300
    # rejected stamp
    st = T("ABGELEHNT", la("Black", 70), RED, pad=0)
    sb = pill(st, (0, 0, 0, 0), 30, 12, r=18, outline=RED, ow=9)
    y = place(c, F("پناهندگیت رد شده؟", "Black", 940, 108, WHITE), 540, y + 20) + 6
    y = place(c, sb, 540, y, rot=-5) + 6
    y = place(c, F("ولی هنوز ۳ راه هست!", "Black", 960, 130, GOLD), 540, y, sh=True) + 60
    cols = [(WHITE, "§ 25.5", "🚪"), (GOLD, "§ 25a", "🎓"), (GREEN, "§ 25b", "🤝")]
    subs = ["خروج غیرممکن", "جوان‌ها", "ادغام موفق"]
    for i, (col, para, ic) in enumerate(cols):
        x = 200 + i * 340
        t = Image.new("RGBA", (300, 470), (0, 0, 0, 0)); d = ImageDraw.Draw(t)
        d.rounded_rectangle((0, 0, 299, 469), 46, fill=col)
        n = circle_badge(84, INK, T(str(i + 1), la("Black", 54), col, pad=0)); t.alpha_composite(n, (108, 28))
        e = emoji(ic, 120); t.alpha_composite(e, ((300 - e.width) // 2, 138))
        p = F(para, "Black", 260, 74, INK, latin=True); t.alpha_composite(p, ((300 - p.width) // 2, 290))
        s_ = F(subs[i], "Bold", 260, 40, (40, 60, 90)); t.alpha_composite(s_, ((300 - s_.width) // 2, 385))
        place(c, t, x, y + (0 if i == 1 else 30), sh=True, rot=(4 if i == 0 else -4 if i == 2 else 0))
    y += 560
    place(c, pill(F("ببین کدوم مال توئه", "Bold", 700, 50, INK, pad=4), WHITE, 36, 14), 540, y, sh=True)
    return c

# ======================= 8. Familiennachzug (traffic light) =======================
def c_familie():
    c = background([(540, 1050, 460, GREEN, 40), (860, 420, 300, GOLD, 50), (200, 1450, 300, RED, 45)])
    frame(c, "آوردن خانواده")
    y = 300
    fam = hstack([emoji("👨", 116), emoji("👩", 116), emoji("👧", 92)], 6)
    y = place(c, fam, 540, y, sh=True) + 6
    y = place(c, F("می‌خوای خانواده‌ت رو بیاری؟", "Black", 960, 84, WHITE), 540, y) + 4
    y = place(c, F("با کدوم اقامت میشه؟", "Black", 960, 112, GOLD), 540, y, sh=True) + 24
    LIGHT_R = (236, 64, 58); LIGHT_Y = (255, 192, 46)
    rows = [(GREEN, "Flüchtling", "§ 25 Abs. 1 / 2", "میشه", GREEN, INK),
            (LIGHT_Y, "subsidiär", "25.2 (4 AsylG)", "متوقف", LIGHT_Y, INK),
            (LIGHT_R, "§ 25.5", "+ Duldung", "ممنوع", LIGHT_R, WHITE)]
    for i, (lc, main, sub, st, sc, stc) in enumerate(rows):
        card = Image.new("RGBA", (920, 230), (0, 0, 0, 0)); d = ImageDraw.Draw(card)
        d.rounded_rectangle((0, 0, 919, 229), 44, fill=(248, 246, 240))
        d.rounded_rectangle((900, 20, 914, 209), 7, fill=lc)
        # light bulb on the right (RTL start)
        bulb = Image.new("RGBA", (190, 190), (0, 0, 0, 0)); bd = ImageDraw.Draw(bulb)
        bd.ellipse((0, 0, 189, 189), fill=(16, 24, 40))
        g = Image.new("RGBA", (190, 190), (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse((22, 22, 167, 167), fill=lc + (255,))
        bulb.alpha_composite(g.filter(ImageFilter.GaussianBlur(6))); ImageDraw.Draw(bulb).ellipse((30, 30, 159, 159), fill=lc)
        card.alpha_composite(bulb, (690, 20))
        m = F(main, "Black", 460, 72, INK, latin=True, pad=2); card.alpha_composite(m, (650 - m.width, 34))
        s_ = F(sub, "SemiBold", 460, 44, (70, 86, 110), latin=True, pad=2); card.alpha_composite(s_, (650 - s_.width, 136))
        p = pill(T(st, fa("Black", 50), stc, rtl=True, pad=4), sc, 30, 10)
        card.alpha_composite(p, (36, (230 - p.height) // 2))
        place(c, card, 540, y + i * 262, sh=True)
    y += 3 * 262 + 4
    place(c, pill(F("کارت تو کدومه؟ کامنت کن", "Black", 820, 54, WHITE, pad=4), RED, 40, 14), 540, y, sh=True, rot=-2)
    return c

# ======================= 9. Änderungen 2027 =======================
def calendar_page(w, month="JANUAR 2027", day="1"):
    h = int(w * 1.0); k = 2; s = Image.new("RGBA", (w * k, h * k), (0, 0, 0, 0)); d = ImageDraw.Draw(s)
    W2, H2 = w * k, h * k
    d.rounded_rectangle((0, 20 * k, W2 - 1, H2 - 1), 40 * k, fill=(248, 246, 240))
    d.rounded_rectangle((0, 20 * k, W2 - 1, int(H2 * 0.3)), 40 * k, fill=RED)
    d.rectangle((0, int(H2 * 0.2), W2 - 1, int(H2 * 0.3)), fill=RED)
    for x in (0.27, 0.73):
        d.rounded_rectangle((int(W2 * x) - 12 * k, 0, int(W2 * x) + 12 * k, 60 * k), 10 * k, fill=(60, 66, 80))
    t = T(month, la("Black", int(H2 * 0.1)), WHITE, pad=0); s.alpha_composite(t, ((W2 - t.width) // 2, int(H2 * 0.165) - t.height // 2 + 10 * k))
    t = T(day, la("Black", int(H2 * 0.55)), INK, pad=0); s.alpha_composite(t, ((W2 - t.width) // 2, int(H2 * 0.64) - t.height // 2))
    return s.resize((w, h), Image.LANCZOS)

def c_2027():
    c = background([(540, 820, 420, BLUE, 60), (860, 1300, 320, GOLD, 50), (200, 1350, 300, GREEN, 40)])
    frame(c, "تغییرات ۲۰۲۷")
    y = 300
    y = place(c, F("از ژانویه‌ی ۲۰۲۷", "Black", 940, 104, GOLD), 540, y, sh=True) - 6
    y = place(c, F("این ۵ چیز عوض میشه!", "Black", 960, 112, WHITE), 540, y) + 24
    cal = calendar_page(300)
    place(c, cal, 540, y, sh=True, rot=-4)
    place(c, pill(T("NEU", la("Black", 52), INK, pad=0), GOLD, 26, 10), 730, y + 10, sh=True, rot=10)
    y = y + 330 + 40
    def tile(icon, label, val, col, latin_val=True):
        t = Image.new("RGBA", (450, 280), (0, 0, 0, 0)); d = ImageDraw.Draw(t)
        d.rounded_rectangle((0, 0, 449, 279), 42, fill=(255, 255, 255, 24), outline=col, width=5)
        ic = emoji(icon, 76); t.alpha_composite(ic, ((450 - ic.width) // 2, 24))
        lb = F(label, "Bold", 400, 42, SOFT, latin=True, pad=2); t.alpha_composite(lb, ((450 - lb.width) // 2, 112))
        v = F(val, "Black", 400, 80, col, latin=latin_val, pad=2); t.alpha_composite(v, ((450 - v.width) // 2, 168))
        return t
    tiles = [(tile("💶", "Mindestlohn", "14,60 €", GREEN), 300, 0),
             (tile("👶", "Kindergeld", "267 €", GOLD), 780, 0),
             (tile("🚆", "Deutschlandticket", "گرون‌تر", (255, 120, 110), False), 300, 1),
             (tile("🏢", "Jobcenter", "خبرهای جدید", WHITE, False), 780, 1)]
    # RTL reading order: first item on the right
    for (t, x, r) in tiles:
        place(c, t, 1080 - x, y + r * 300, sh=True)
    y += 2 * 300 + 6
    place(c, pill(F("همه‌ی تغییرات اینجاست", "Bold", 760, 50, INK, pad=4), GOLD, 36, 14), 540, y, sh=True)
    return c

# ======================= 10. Pass-Jahre =======================
def c_pass_jahre():
    c = background([(300, 820, 380, BURG, 70), (860, 760, 320, GOLD, 45), (540, 1400, 380, BLUE, 45)])
    frame(c, "سال‌های پاس آلمانی")
    y = 300
    y = place(c, F("۸ سال توی آلمانی؟", "Black", 960, 124, WHITE), 540, y) - 4
    y = place(c, F("شاید فقط ۳ سالش حساب بشه!", "Black", 960, 92, GOLD), 540, y, sh=True) + 30
    # passport (left) + counter 8 -> 3 (right, RTL start)
    pp = passport(250)
    place(c, pp, 270, y + 6, sh=True, rot=7)
    LIGHT_R = (236, 64, 58)
    eight = T("۸ سال", fa("Black", 118), (150, 170, 205), rtl=True, pad=6)
    d = ImageDraw.Draw(eight); d.line((8, eight.height * 0.56, eight.width - 8, eight.height * 0.5), fill=LIGHT_R, width=14)
    yy = place(c, eight, 720, y + 4)
    yy = place(c, arrow_down(70, 74, SOFT), 720, yy + 4) + 6
    three = pill(T("۳ سال", fa("Black", 118), INK, rtl=True, pad=4), GREEN, 40, 6)
    place(c, three, 720, yy, sh=True, rot=-3)
    y += 390
    rows = [("پروسه‌ی پناهندگی: فقط اگه قبول بشی", "Gestattung · § 55 Abs. 3 AsylG", GOLD, "i"),
            ("دولدونگ حساب نمیشه", "Duldung", LIGHT_R, "x"),
            ("سفر بیشتر از ۶ ماه: از صفر", "§ 12b StAG", LIGHT_R, "x")]
    for i, (main, sub, col, ic) in enumerate(rows):
        card = Image.new("RGBA", (940, 158), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
        cd.rounded_rectangle((0, 0, 939, 157), 38, fill=(248, 246, 240))
        if ic == "x":
            inner = Image.new("RGBA", (44, 44), (0, 0, 0, 0)); xd = ImageDraw.Draw(inner)
            xd.line((4, 4, 40, 40), fill=WHITE, width=11); xd.line((40, 4, 4, 40), fill=WHITE, width=11)
        else:
            inner = T(ic, la("Black", 60), INK, pad=0)
        b = circle_badge(104, col, inner); card.alpha_composite(b, (940 - 28 - 104, 27))
        m = F(main, "Black", 740, 52, INK, pad=2); card.alpha_composite(m, (790 - m.width, 14))
        sb = F(sub, "SemiBold", 740, 38, (70, 86, 110), latin=True, pad=2); card.alpha_composite(sb, (790 - sb.width, 92))
        place(c, card, 540, y + i * 176, sh=True)
    y += 3 * 176 + 4
    place(c, pill(F("چند سالت حساب میشه؟ کامنت کن", "Black", 860, 54, INK, pad=4), GOLD, 40, 14), 540, y, sh=True, rot=-2)
    return c

# ======================= 11. Steuer 2022 =======================
def c_steuer2022():
    c = background([(300, 900, 380, GOLD, 55), (860, 820, 320, BLUE, 60), (540, 1450, 360, RED, 40)])
    frame(c, "مالیات")
    y = 330
    y = place(c, F("پول مالیات ۲۰۲۲", "Black", 960, 124, WHITE), 540, y) - 6
    y = place(c, F("رو پس بگیر!", "Black", 960, 140, GOLD), 540, y, sh=True) + 50
    # right (RTL start): average refund; left: calendar deadline + coins
    lab = F("میانگین برگشت", "Bold", 460, 54, SOFT)
    amt = hstack([T("۱۱۷۲", fa("Black", 132), GOLD, rtl=True, pad=4), T("€", la("Black", 112), GOLD, pad=4)], 14)
    yy = place(c, lab, 770, y + 30)
    place(c, amt, 770, yy - 6, sh=True)
    for (x, cy, r) in [(860, y + 250, 52), (700, y + 262, 40)]:
        place(c, coin(r), x, cy, sh=True)
    cal = calendar_page(300, "DEZEMBER 2026", "31")
    place(c, cal, 290, y, sh=True, rot=5)
    y += 420
    y = place(c, pill(F("فقط تا ۳۱ دسامبر ۲۰۲۶", "Black", 840, 72, WHITE, pad=4), RED, 46, 18), 540, y, sh=True, rot=-2) + 60
    card = Image.new("RGBA", (900, 240), (0, 0, 0, 0)); d = ImageDraw.Draw(card)
    d.rounded_rectangle((0, 0, 899, 239), 44, fill=(248, 246, 240))
    m = F("Steuererklärung", "Black", 820, 96, INK, latin=True, pad=2); card.alpha_composite(m, ((900 - m.width) // 2, 26))
    s_ = F("اظهارنامه‌ی مالیاتی", "Bold", 820, 50, (70, 86, 110), pad=2); card.alpha_composite(s_, ((900 - s_.width) // 2, 150))
    place(c, card, 540, y, sh=True)
    return c

# ======================= 12. Chancenkarte =======================
def c_chancenkarte():
    c = background([(820, 760, 360, GOLD, 55), (240, 820, 340, BLUE, 70), (540, 1450, 380, GREEN, 40)])
    frame(c, "Chancenkarte")
    y = 290
    y = place(c, F("بدون پیشنهاد کار", "Black", 960, 120, WHITE), 540, y) - 6
    y = place(c, F("بیا آلمان!", "Black", 960, 150, GOLD), 540, y, sh=True) + 34
    # ticket-style card: Chancenkarte · 1 year job search
    card = Image.new("RGBA", (900, 250), (0, 0, 0, 0)); d = ImageDraw.Draw(card)
    d.rounded_rectangle((0, 0, 899, 249), 44, fill=(248, 246, 240))
    d.rounded_rectangle((0, 0, 899, 92), 44, fill=GOLD); d.rectangle((0, 50, 899, 92), fill=GOLD)
    t = T("CHANCENKARTE", la("Black", 62), INK, pad=0); card.alpha_composite(t, (44, 46 - t.height // 2))
    pl = emoji("✈️", 66); card.alpha_composite(pl, (900 - 44 - pl.width, 46 - pl.height // 2))
    m = F("تا ۱ سال اینجا دنبال کار بگرد", "Black", 820, 64, INK, pad=2)
    card.alpha_composite(m, ((900 - m.width) // 2, 92 + (158 - m.height) // 2))
    y = place(c, card, 540, y, sh=True, rot=-2) + 34
    def tile(icon, top, val, col, latin_val=False):
        t = Image.new("RGBA", (440, 250), (0, 0, 0, 0)); d = ImageDraw.Draw(t)
        d.rounded_rectangle((0, 0, 439, 249), 42, fill=(255, 255, 255, 24), outline=col, width=5)
        ic = emoji(icon, 70); t.alpha_composite(ic, ((440 - ic.width) // 2, 22))
        v = F(val, "Black", 390, 66, col, latin=latin_val, pad=2); t.alpha_composite(v, ((440 - v.width) // 2, 104))
        if top:
            lb = F(top, "Bold", 390, 40, SOFT, pad=2); t.alpha_composite(lb, ((440 - lb.width) // 2, 184))
        return t
    lang = Image.new("RGBA", (440, 250), (0, 0, 0, 0)); d = ImageDraw.Draw(lang)
    d.rounded_rectangle((0, 0, 439, 249), 42, fill=(255, 255, 255, 24), outline=WHITE, width=5)
    ic = emoji("🗣️", 70); lang.alpha_composite(ic, ((440 - ic.width) // 2, 22))
    r1 = hstack([T("A1", la("Black", 62), WHITE, pad=2), T("آلمانی", fa("Black", 54), WHITE, rtl=True, pad=2)], 14)
    r2 = hstack([T("B2", la("Black", 54), GOLD, pad=2), T("انگلیسی", fa("Black", 46), GOLD, rtl=True, pad=2), T("یا", fa("Bold", 40), SOFT, rtl=True, pad=2)], 12)
    lang.alpha_composite(r1, ((440 - r1.width) // 2, 98)); lang.alpha_composite(r2, ((440 - r2.width) // 2, 172))
    eur = Image.new("RGBA", (440, 250), (0, 0, 0, 0)); d = ImageDraw.Draw(eur)
    d.rounded_rectangle((0, 0, 439, 249), 42, fill=(255, 255, 255, 24), outline=GREEN, width=5)
    ic = emoji("💶", 70); eur.alpha_composite(ic, ((440 - ic.width) // 2, 22))
    a = hstack([T("۱۰۹۱", fa("Black", 66), GREEN, rtl=True, pad=2), T("€", la("Black", 58), GREEN, pad=2)], 10)
    eur.alpha_composite(a, ((440 - a.width) // 2, 100))
    lb = F("در ماه", "Bold", 390, 40, SOFT, pad=2); eur.alpha_composite(lb, ((440 - lb.width) // 2, 184))
    tiles = [(tile("🎓", "Abschluss", "مدرک", GOLD), 300, 0),
             (lang, 780, 0),
             (tile("⭐", "Punkte", "۶ امتیاز", (255, 120, 110)), 300, 1),
             (eur, 780, 1)]
    for (t, x, r) in tiles:  # RTL: first item on the right
        place(c, t, 1080 - x, y + r * 268, sh=True)
    y += 2 * 268 + 2
    place(c, pill(F("بعدش اقامت کار، دائم و پاس آلمانی", "Black", 900, 52, INK, pad=4), GOLD, 36, 14), 540, y, sh=True, rot=-1)
    return c

# ======================= 13. DTZ B1 neu =======================
def c_dtz_b1_neu():
    c = background([(540, 1050, 440, GREEN, 40), (220, 700, 320, BLUE, 70), (880, 700, 300, GOLD, 45)])
    frame(c, "امتحان B1")
    y = 300
    y = place(c, F("امتحان B1", "Black", 960, 150, WHITE), 540, y) - 10
    y = place(c, F("سخت‌تر میشه!", "Black", 960, 130, GOLD), 540, y, sh=True) + 40
    CW, RH = 940, 190
    card = Image.new("RGBA", (CW, 120 + 3 * RH), (0, 0, 0, 0)); d = ImageDraw.Draw(card)
    d.rounded_rectangle((0, 0, CW - 1, card.height - 1), 44, fill=(248, 246, 240))
    t = T("DTZ · Ergebnis", la("Black", 58), INK, pad=0); card.alpha_composite(t, (CW - 50 - t.width, 60 - t.height // 2))
    ic = emoji("📝", 62); card.alpha_composite(ic, (50, 60 - ic.height // 2))
    d.line((40, 118, CW - 40, 118), fill=(210, 204, 190), width=4)
    G_D = (24, 150, 96); GOLD_D = (190, 128, 10)
    rows = [("Sprechen", "صحبت کردن · حتماً", "B1", G_D, (220, 246, 232)),
            ("Hören/Lesen  —  Schreiben", "یکی از این دو", "B1", G_D, (220, 246, 232)),
            ("Hören/Lesen  —  Schreiben", "اون یکی · حداقل", "A2", GOLD_D, (255, 240, 206))]
    for i, (de, fa_, lvl, col, bgc) in enumerate(rows):
        y0 = 120 + i * RH
        if i: d.line((40, y0, CW - 40, y0), fill=(226, 220, 208), width=3)
        b = pill(T(lvl, la("Black", 84), col, pad=0), bgc, 30, 14, r=26, outline=col, ow=6)
        card.alpha_composite(b, (44, y0 + (RH - b.height) // 2))
        m = F(de, "Black", 600, 56, INK, latin=True, pad=2); card.alpha_composite(m, (CW - 50 - m.width, y0 + 28))
        f2 = F(fa_, "Bold", 600, 46, (70, 86, 110), pad=2); card.alpha_composite(f2, (CW - 50 - f2.width, y0 + 104))
    y = place(c, card, 540, y, sh=True, rot=-1) + 46
    place(c, pill(F("از ۱ نوامبر", "Black", 800, 76, WHITE, pad=4), RED, 50, 18), 540, y, sh=True, rot=-2)
    return c

# ======================= 14. Fiktionsbescheinigung =======================
def c_fiktion():
    c = background([(540, 1050, 440, BLUE, 60), (860, 520, 300, GOLD, 45), (200, 1450, 300, RED, 45)])
    frame(c, "فیکسیون")
    y = 330
    y = place(c, F("اقامتت تموم شده؟", "Black", 960, 130, WHITE), 540, y) - 8
    y = place(c, F("قبل از سفر اینو ببین!", "Black", 960, 104, GOLD), 540, y, sh=True) + 50
    CW, RH = 940, 200
    LIGHT_R = (236, 64, 58); G_D = (24, 150, 96)
    card = Image.new("RGBA", (CW, 240 + 2 * RH + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(card)
    d.rounded_rectangle((0, 0, CW - 1, card.height - 1), 44, fill=(248, 246, 240))
    for i, col in enumerate([(20, 20, 20), (210, 30, 30), (240, 190, 40)]):
        d.rectangle((44, 26 + i * 10, CW - 44, 26 + (i + 1) * 10), fill=col)
    t = F("Fiktionsbescheinigung", "Black", CW - 220, 64, INK, latin=True, pad=0); card.alpha_composite(t, (CW - 50 - t.width, 82))
    sb = T("§ 81 AufenthG", la("SemiBold", 40), (70, 86, 110), pad=0); card.alpha_composite(sb, (CW - 50 - sb.width, 82 + t.height + 14))
    pl = emoji("✈️", 96); card.alpha_composite(pl, (50, 100))
    d.line((40, 236, CW - 40, 236), fill=(210, 204, 190), width=4)
    rows = [("Absatz 4", "رفت و برگشت: آره", G_D, "ok"), ("Absatz 3", "برگشت: ممنوع!", LIGHT_R, "x")]
    for i, (de, fa_, col, ic) in enumerate(rows):
        y0 = 246 + i * RH
        if i: d.line((40, y0, CW - 40, y0), fill=(226, 220, 208), width=3)
        inner = Image.new("RGBA", (64, 64), (0, 0, 0, 0)); xd = ImageDraw.Draw(inner)
        if ic == "x":
            xd.line((8, 8, 56, 56), fill=WHITE, width=13); xd.line((56, 8, 8, 56), fill=WHITE, width=13)
        else:
            xd.line((4, 34, 24, 54), fill=WHITE, width=13); xd.line((22, 54, 60, 10), fill=WHITE, width=13)
        b = circle_badge(130, col, inner); card.alpha_composite(b, (CW - 44 - 130, y0 + (RH - 130) // 2))
        m = T(de, la("Black", 78), INK, pad=2); card.alpha_composite(m, (CW - 200 - m.width, y0 + 22))
        f2 = F(fa_, "Black", 640, 54, col, pad=2); card.alpha_composite(f2, (CW - 200 - f2.width, y0 + 112))
    y = place(c, card, 540, y, sh=True, rot=-2) + 70
    place(c, pill(F("یه اشتباه = گیر توی مرز!", "Black", 860, 72, WHITE, pad=4), RED, 46, 18), 540, y, sh=True, rot=-2)
    return c

# ======================= 25.5 (weakest permit) =======================
def c_25_5():
    c = background([(820, 820, 380, RED, 50), (240, 1400, 360, GREEN, 45)])
    frame(c, "اقامت 25.5")
    y = 300
    y = place(c, F("روی کارتت 25.5 نوشته؟", "Black", 940, 96, WHITE), 540, y) + 4
    y = place(c, F("ضعیف‌ترین اقامت آلمان!", "Black", 940, 92, GOLD), 540, y, sh=True) + 24
    card = rcard(700, "25 Abs. 5", highlight=(255, 120, 110))
    y = place(c, card, 540, y, sh=True, rot=-3) + 40
    def row(icon, txt, col):
        r = Image.new("RGBA", (860, 116), (0, 0, 0, 0)); d = ImageDraw.Draw(r)
        d.rounded_rectangle((0, 0, 859, 115), 34, fill=(255, 255, 255, 24), outline=col, width=4)
        b = circle_badge(80, col, emoji(icon, 46)); r.alpha_composite(b, (860 - 18 - 80, 18))
        t = F(txt, "Black", 700, 56, WHITE); r.alpha_composite(t, (860 - 18 - 80 - 24 - t.width, (116 - t.height) // 2))
        return r
    for icon, txt, col in [("❌", "لم‌شمل ممنوع", RED), ("❌", "پاس مستقیم نه", RED), ("⚠️", "سفر به کشور خودت = خطر", GOLD)]:
        y = place(c, row(icon, txt, col), 540, y) + 18
    y += 6
    esc = pill(hstack([F("ولی یه راه فرار داره!", "Black", 640, 60, INK, pad=4), emoji("🔑", 58)], 14), GREEN, 40, 16)
    place(c, esc, 540, y, sh=True)
    return c

# ======================= Umzug mit Duldung / Gestattung =======================
def city_map(w, h):
    k = 2; W2, H2 = w * k, h * k
    m = Image.new("RGBA", (W2, H2), (0, 0, 0, 0)); d = ImageDraw.Draw(m)
    d.rounded_rectangle((0, 0, W2 - 1, H2 - 1), 44 * k, fill=(234, 240, 234))
    for x in range(0, W2, 90 * k): d.line((x, 0, x, H2), fill=(218, 226, 218), width=3 * k)
    for y in range(0, H2, 90 * k): d.line((0, y, W2, y), fill=(218, 226, 218), width=3 * k)
    d.polygon([(0, H2 * 0.62), (W2, H2 * 0.48), (W2, H2 * 0.56), (0, H2 * 0.70)], fill=(200, 214, 236))  # river
    mk = Image.new("L", (W2, H2), 0); ImageDraw.Draw(mk).rounded_rectangle((0, 0, W2 - 1, H2 - 1), 44 * k, fill=255); m.putalpha(mk)
    d = ImageDraw.Draw(m)
    A = (int(W2 * 0.18), int(H2 * 0.62)); B = (int(W2 * 0.82), int(H2 * 0.30))
    n = 14
    for i in range(n):
        if i % 2: continue
        t0, t1 = i / n, (i + 1) / n
        p0 = (A[0] + (B[0] - A[0]) * t0, A[1] + (B[1] - A[1]) * t0 - math.sin(t0 * math.pi) * H2 * 0.18)
        p1 = (A[0] + (B[0] - A[0]) * t1, A[1] + (B[1] - A[1]) * t1 - math.sin(t1 * math.pi) * H2 * 0.18)
        d.line((p0, p1), fill=(60, 72, 96), width=9 * k)
    def pin(p, col, lab):
        r = 46 * k; x, y = p
        d.polygon([(x - r * 0.82, y - r * 1.3), (x + r * 0.82, y - r * 1.3), (x, y)], fill=col)
        d.ellipse((x - r, y - r * 2.4, x + r, y - r * 0.4), fill=col)
        d.ellipse((x - r * 0.4, y - r * 1.8, x + r * 0.4, y - r), fill=WHITE)
        t = T(lab, la("Black", 44 * k), INK, pad=0); m.alpha_composite(t, (int(x - t.width / 2), int(y + 14 * k)))
    pin(A, RED, "Stadt A"); pin(B, GREEN, "Stadt B")
    # stop sign mid-route
    cx, cy, R = W2 * 0.5, H2 * 0.40, 92 * k
    pts = [(cx + R * math.cos(math.radians(22.5 + 45 * i)), cy + R * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)]
    d.polygon(pts, fill=WHITE)
    pts2 = [(cx + R * 0.88 * math.cos(math.radians(22.5 + 45 * i)), cy + R * 0.88 * math.sin(math.radians(22.5 + 45 * i))) for i in range(8)]
    d.polygon(pts2, fill=RED)
    t = T("STOP", la("Black", 54 * k), WHITE, pad=0); m.alpha_composite(t, (int(cx - t.width / 2), int(cy - t.height / 2)))
    return m.resize((w, h), Image.LANCZOS)

def c_umzug_duldung():
    c = background([(820, 820, 380, RED, 50), (240, 1400, 360, GREEN, 50), (300, 520, 300, BLUE, 50)])
    frame(c, "عوض کردن شهر")
    y = 300
    y = place(c, F("Duldung یا Gestattung داری؟", "Black", 960, 84, WHITE), 540, y) + 4
    y = place(c, F("می‌خوای بری یه شهر دیگه؟", "Black", 960, 96, GOLD), 540, y, sh=True) + 30
    y = place(c, city_map(900, 400), 540, y, sh=True, rot=-2) + 30
    money = pill(hstack([emoji("💸", 60), F("بدون اجازه = پولت قطع میشه!", "Black", 760, 64, WHITE, pad=4)], 14), RED, 40, 16)
    y = place(c, money, 540, y, sh=True, rot=-1) + 34
    y = place(c, F("ولی راه قانونی داره:", "Black", 900, 62, GREEN), 540, y) + 14
    def tile(icon, txt):
        t = Image.new("RGBA", (290, 220), (0, 0, 0, 0)); d = ImageDraw.Draw(t)
        d.rounded_rectangle((0, 0, 289, 219), 36, fill=(255, 255, 255, 26), outline=GREEN, width=5)
        ic = emoji(icon, 90); t.alpha_composite(ic, ((290 - ic.width) // 2, 26))
        tx = F(txt, "Black", 260, 50, WHITE); t.alpha_composite(tx, ((290 - tx.width) // 2, 134)); return t
    # RTL reading order: first item on the right
    for x, (icon, txt) in zip([850, 540, 230], [("💼", "درآمد خودت"), ("🫂", "خانواده"), ("🏥", "بیماری")]):
        place(c, tile(icon, txt), x, y)
    return c

# ======================= § 16c SGB II (Selbstständigkeit) =======================
def c_16c():
    c = background([(540, 900, 420, GOLD, 65), (220, 1420, 320, GREEN, 45), (880, 520, 280, BLUE, 55)])
    frame(c, "خوداشتغالی", handle="@wegweiser_farsi")
    y = 320
    y = place(c, F("می‌خوای کار خودت رو", "Black", 960, 104, WHITE), 540, y) - 8
    y = place(c, F("راه بندازی؟", "Black", 960, 104, WHITE), 540, y) + 40
    # illustration: shop/briefcase badge surrounded by coins
    iy = y + 150
    for (x, yy, r) in [(200, iy - 70, 70), (880, iy - 40, 80), (300, iy + 120, 52), (790, iy + 140, 56)]:
        place(c, coin(r), x, yy, sh=True, anchor="mid")
    place(c, circle_badge(300, WHITE, emoji("🏪", 190), ring=GOLD), 540, iy, sh=True, anchor="mid")
    y = iy + 175
    y = place(c, F("تا ۵۰۰۰ یورو", "Black", 960, 190, GOLD), 540, y, sh=True) + 10
    y = place(c, F("کمک از جاب‌سنتر", "Black", 940, 86, WHITE), 540, y) + 30
    y = place(c, pill(F("بدون پس دادن!", "Black", 800, 74, WHITE, pad=4), RED, 46, 18), 540, y, sh=True, rot=-2) + 40
    place(c, pill(T("§ 16c SGB II", la("Black", 64), INK, pad=2), WHITE, 40, 14), 540, y, sh=True)
    return c

# ======================= Schwangerschaft: Bundesstiftung Mutter und Kind =======================
def c_schwanger():
    c = background([(540, 860, 420, GOLD, 60), (220, 1380, 320, RED, 45), (870, 520, 280, BLUE, 55)])
    frame(c, "کمک برای زن باردار", handle="@wegweiser_farsi")
    y = 300
    y = place(c, F("بارداری و پولت کمه؟", "Black", 960, 104, WHITE), 540, y) + 2
    y = place(c, F("این کمک رو پس نمیدی!", "Black", 960, 96, GOLD), 540, y, sh=True) + 30
    # illustration: pregnant woman + baby items
    iy = y + 140
    place(c, circle_badge(150, WHITE, emoji("🍼", 92), ring=GOLD), 210, iy + 30, sh=True, anchor="mid")
    place(c, circle_badge(150, WHITE, emoji("👶", 92), ring=GOLD), 870, iy + 30, sh=True, anchor="mid")
    place(c, circle_badge(270, GOLD, emoji("🤰", 180), ring=WHITE), 540, iy, sh=True, anchor="mid")
    y = iy + 160
    # card
    cw, chh = 880, 430
    card = Image.new("RGBA", (cw, chh), (0, 0, 0, 0)); d = ImageDraw.Draw(card)
    d.rounded_rectangle((0, 0, cw - 1, chh - 1), 40, fill=(249, 246, 238))
    d.rounded_rectangle((0, 0, cw - 1, 110), 40, fill=GOLD); d.rectangle((0, 60, cw - 1, 110), fill=GOLD)
    t = F("Bundesstiftung Mutter und Kind", "Black", cw - 80, 50, INK, latin=True, pad=4)
    card.alpha_composite(t, ((cw - t.width) // 2, 55 - t.height // 2))
    yy = 140
    for txt in ["Babykleidung", "Kinderwagen & Bett", "Umstandskleidung"]:
        ck = circle_badge(64, GREEN, T("✓", la_t("Black", 40), WHITE, pad=0))
        card.alpha_composite(ck, (60, yy))
        tx = T(txt, la("Bold", 50), INK, pad=0); card.alpha_composite(tx, (150, yy + 32 - tx.height // 2))
        yy += 92
    y = place(c, card, 540, y, sh=True, rot=-2) + 26
    y = place(c, pill(F("فقط قبل از تولد بچه!", "Black", 760, 72, WHITE, pad=4), RED, 46, 18), 540, y, sh=True, rot=-1) + 6
    return c

# ======================= Untätigkeitsklage (§ 75 VwGO) =======================
def c_untaetigkeit():
    c = background([(540, 900, 420, GOLD, 60), (220, 1420, 320, GREEN, 45), (870, 520, 280, BLUE, 55)])
    frame(c, "اداره جواب نمیده", handle="@wegweiser_farsi")
    y = 300
    y = place(c, F("ماه‌هاست منتظر", "Black", 960, 112, WHITE), 540, y) - 8
    y = place(c, F("جواب اداره‌ای؟", "Black", 960, 112, GOLD), 540, y, sh=True) + 36
    # illustration: hourglass in the middle, empty mailbox (right) and office (left)
    iy = y + 140
    place(c, circle_badge(150, WHITE, emoji("📭", 90), ring=GOLD), 870, iy + 30, sh=True, anchor="mid")
    place(c, circle_badge(150, WHITE, emoji("🏛️", 90), ring=GOLD), 210, iy + 30, sh=True, anchor="mid")
    place(c, circle_badge(270, GOLD, emoji("⏳", 170), ring=WHITE), 540, iy, sh=True, anchor="mid")
    y = iy + 165
    y = place(c, F("بعد از ۳ ماه حق داری:", "Black", 940, 80, WHITE), 540, y) + 26
    # card with the legal term
    cw, chh = 900, 250
    card = Image.new("RGBA", (cw, chh), (0, 0, 0, 0)); d = ImageDraw.Draw(card)
    d.rounded_rectangle((0, 0, cw - 1, chh - 1), 44, fill=(249, 246, 238))
    for i, col in enumerate([(20, 20, 20), (210, 30, 30), (240, 190, 40)]):
        d.rectangle((44, 26 + i * 10, cw - 44, 26 + (i + 1) * 10), fill=col)
    t = F("Untätigkeitsklage", "Black", cw - 90, 104, INK, latin=True, pad=0)
    card.alpha_composite(t, ((cw - t.width) // 2, 80))
    sb = T("§ 75 VwGO", la("SemiBold", 44), (70, 86, 110), pad=0)
    card.alpha_composite(sb, ((cw - sb.width) // 2, 80 + t.height + 18))
    y = place(c, card, 540, y, sh=True, rot=-2) + 44
    place(c, pill(F("اداره رو مجبور به جواب کن!", "Black", 840, 70, INK, pad=4), GREEN, 46, 18), 540, y, sh=True, rot=-1)
    return c

# ======================= 25 Arten (§ 25 Abs. 1-5, 25a, 25b) =======================
def c_25_arten():
    c = background([(540, 860, 420, BLUE, 70), (860, 1380, 320, GOLD, 50), (220, 520, 280, RED, 45)])
    frame(c, "انواع اقامت ۲۵", handle="@wegweiser_farsi")
    y = 300
    y = place(c, F("اقامتت ۲۵ه؟", "Black", 960, 120, WHITE), 540, y) - 6
    y = place(c, F("ولی کدوم ۲۵؟", "Black", 960, 132, GOLD), 540, y, sh=True) + 20
    q = circle_badge(120, RED, T("?", la("Black", 96), WHITE, pad=0), ring=WHITE)
    card = rcard(620, "§ 25 ?")
    y = place(c, card, 540, y, sh=True, rot=-3) + 36
    place(c, q, 190, y - 380, sh=True, anchor="mid")
    f26 = fa("Bold", 27)
    def chip(para, sub, col):
        t = Image.new("RGBA", (236, 168), (0, 0, 0, 0)); d = ImageDraw.Draw(t)
        d.rounded_rectangle((0, 0, 235, 167), 32, fill=(255, 255, 255, 26), outline=col, width=4)
        p_ = F(para, "Black", 210, 60, col, latin=True, pad=2); t.alpha_composite(p_, ((236 - p_.width) // 2, 22))
        s_ = T(sub, f26, WHITE, rtl=True, pad=2)
        t.alpha_composite(s_, ((236 - s_.width) // 2, 112 - s_.height // 2 + 10))
        return t
    row1 = [("Abs. 1", "پناهندگی سیاسی", GOLD), ("Abs. 2", "ژنو / سوبسیدیر", GOLD), ("Abs. 3", "ممنوعیت دیپورت", GOLD), ("Abs. 4", "اقامت موقت", GOLD)]
    row2 = [("Abs. 5", "برگشت ممکن نیست", GOLD), ("25a", "جوون‌ها", GREEN), ("25b", "خوب جاافتاده‌ها", GREEN)]
    # RTL reading order: first item on the right
    for xs, row, yy in [([915, 665, 415, 165], row1, y), ([790, 540, 290], row2, y + 186)]:
        for x, (pa, su, col) in zip(xs, row):
            place(c, chip(pa, su, col), x, yy)
    y += 186 * 2 + 24
    place(c, pill(F("حق‌هاشون با هم فرق داره!", "Black", 820, 64, INK, pad=4), GOLD, 44, 16), 540, y, sh=True, rot=-1)
    return c

# ======================= 25.2 Genf oder subsidiär =======================
def c_25_2_genf():
    c = background([(540, 860, 430, BLUE, 70), (200, 1400, 300, GOLD, 50), (880, 1380, 300, GREEN, 45)])
    frame(c, "اقامت ۲۵.۲", handle="@wegweiser_farsi")
    y = 300
    # headline: "Geneva or subsidiary?" — RTL: Genf on the right, subsidiär on the left
    y = place(c, F("ژنو یا سوبسیدیر؟", "Black", 960, 132, GOLD), 540, y, sh=True) + 4
    y = place(c, F("روی کارت هر دو نوشته:", "Black", 940, 72, WHITE), 540, y) + 26
    card = rcard(720, "§ 25 Abs. 2")
    y = place(c, card, 540, y, sh=True, rot=-3) + 30
    a = pill(T("Genf", la("Black", 72), INK, pad=0), WHITE, 40, 16)
    b = pill(T("subsidiär", la("Black", 72), INK, pad=0), GOLD, 40, 16)
    vs = circle_badge(120, RED, T("?", la("Black", 96), WHITE, pad=0), ring=WHITE)
    place(c, a, 850, y, sh=True, rot=-3); place(c, b, 230, y, sh=True, rot=3)
    place(c, vs, 540, y + a.height // 2, sh=True, anchor="mid")
    y = y + a.height + 40
    # two clues (RTL: first on the right)
    def clue(icon, txt, sub):
        t = Image.new("RGBA", (420, 230), (0, 0, 0, 0)); d = ImageDraw.Draw(t)
        d.rounded_rectangle((0, 0, 419, 229), 40, fill=(255, 255, 255, 26), outline=GOLD, width=4)
        ic = emoji(icon, 76); t.alpha_composite(ic, ((420 - ic.width) // 2, 22))
        tx = F(txt, "Black", 380, 56, WHITE, latin=True, pad=2); t.alpha_composite(tx, ((420 - tx.width) // 2, 112))
        s_ = F(sub, "Bold", 380, 34, SOFT, pad=2); t.alpha_composite(s_, ((420 - s_.width) // 2, 172))
        return t
    place(c, clue("🪪", "Anmerkungen", "روی کارت"), 770, y, sh=True)
    place(c, clue("✉️", "BAMF", "از روی نامه‌ی"), 310, y, sh=True)
    y += 230 + 30
    place(c, pill(F("حق‌هاشون خیلی فرق داره!", "Black", 820, 64, INK, pad=4), GREEN, 44, 16), 540, y, sh=True, rot=-1)
    return c

# ======================= Pass-Farben (blue / grey / own passport) =======================
def c_pass_farben():
    c = background([(820, 860, 360, BLUE, 75), (540, 820, 300, (150, 160, 175), 40), (240, 860, 340, BURG, 70), (540, 1450, 360, RED, 40)])
    frame(c, "رنگ پاس", handle="@wegweiser_farsi")
    y = 300
    y = place(c, F("پاس تو چه رنگیه؟", "Black", 960, 140, WHITE), 540, y) + 6
    y = place(c, F("آبی، خاکستری یا پاس کشور خودت؟", "Black", 960, 66, GOLD), 540, y, sh=True) + 40
    # RTL order: blue (1) on the right, grey (2) middle, own passport (3) on the left
    gold = (226, 182, 92)
    pps = [(passport(250, "REISEAUSWEIS", col=(30, 86, 200), spine=(20, 62, 156), top=("REISEAUSWEIS", "1951")), 830, -7, "آبی", "für Flüchtlinge", BLUE),
           (passport(250, "REISEAUSWEIS", col=(124, 132, 146), spine=(96, 104, 118), top=("REISEAUSWEIS", "FÜR AUSLÄNDER")), 540, 0, "خاکستری", "für Ausländer", (190, 198, 212)),
           (passport(250, "PASSPORT", top=("NATIONAL", "PASSPORT")), 250, 7, "پاس کشور خودت", "Nationalpass", (236, 92, 92))]
    for i, (pp, x, rot, lab, sub, col) in enumerate(pps):
        place(c, pp, x, y + 60 + (0 if i == 1 else 24), sh=True, rot=rot)
        n = circle_badge(84, GOLD, T("۱۲۳"[i], fa("Black", 54), INK, rtl=True, pad=0))
        place(c, n, x, y - 20, sh=True)
    y = y + 60 + int(250 * 1.38) + 80
    for i, (pp, x, rot, lab, sub, col) in enumerate(pps):
        place(c, F(lab, "Black", 320, 60, col), x, y + 46, anchor="mid")
        place(c, F(sub, "SemiBold", 320, 34, SOFT, latin=True), x, y + 100)
    y += 200
    y = place(c, pill(F("یه اشتباه میتونه پناهندگیت رو باطل کنه!", "Black", 900, 56, WHITE, pad=4), RED, 40, 18), 540, y, sh=True, rot=-2) + 30
    place(c, pill(T("§ 72 AsylG", la("Black", 52), INK, pad=0), WHITE, 32, 12), 540, y, sh=True)
    return c

# ======================= BAMF letter after a home-country trip =======================
def envelope(w, stamp="ANHÖRUNG"):
    h = int(w * 0.64); k = 2; s = Image.new("RGBA", (w * k, h * k), (0, 0, 0, 0)); d = ImageDraw.Draw(s)
    W2, H2 = w * k, h * k
    d.rounded_rectangle((0, 0, W2 - 1, H2 - 1), 30 * k, fill=(246, 248, 252))
    d.polygon([(10 * k, 10 * k), (W2 - 10 * k, 10 * k), (W2 // 2, int(H2 * 0.5))], fill=(222, 228, 238))
    t = T("BAMF", la("Black", int(H2 * 0.15)), (24, 52, 104), pad=0); s.alpha_composite(t, (int(W2 * 0.08), int(H2 * 0.58)))
    for i in range(2):
        y = int(H2 * (0.82 + i * 0.07)); d.rounded_rectangle((int(W2 * 0.08), y, int(W2 * (0.62 - i * 0.14)), y + 7 * k), 4 * k, fill=(196, 206, 220))
    st = T(stamp, la("Black", int(H2 * 0.1)), (206, 32, 40), pad=0)
    sb = Image.new("RGBA", (st.width + 44 * k, st.height + 26 * k), (0, 0, 0, 0))
    ImageDraw.Draw(sb).rounded_rectangle((0, 0, sb.width - 1, sb.height - 1), 12 * k, outline=(206, 32, 40), width=6 * k)
    sb.alpha_composite(st, (22 * k, 13 * k)); sb = sb.rotate(8, resample=Image.BICUBIC, expand=True)
    s.alpha_composite(sb, (W2 - sb.width - int(W2 * 0.06), int(H2 * 0.16)))
    return s.resize((w, h), Image.LANCZOS)

def c_bamf_heimatreise():
    c = background([(540, 900, 430, BLUE, 70), (860, 1420, 300, RED, 45), (220, 520, 280, GOLD, 50)])
    frame(c, "سفر به کشورت", handle="@wegweiser_farsi")
    y = 300
    y = place(c, F("بعد از سفر به کشورت", "Black", 960, 92, WHITE), 540, y) - 4
    y = place(c, F("نامه از BAMF اومده؟", "Black", 980, 120, GOLD), 540, y, sh=True) + 80
    # illustration: plane (right, the trip) -> envelope -> home badge
    ey = y
    y = place(c, envelope(700), 540, y, sh=True, rot=-3) + 60
    place(c, circle_badge(150, WHITE, emoji("✈️", 90), ring=GOLD), 900, ey + 10, sh=True, anchor="mid")
    y = place(c, pill(F("نادیده‌ش نگیر!", "Black", 820, 84, WHITE, pad=4), RED, 50, 18), 540, y, sh=True, rot=-2) + 30
    y = place(c, pill(hstack([emoji("📩", 64), F("۵ نکته که باید بدونی", "Black", 740, 64, INK, pad=4)], 18), GOLD, 44, 16), 540, y, sh=True, rot=1) + 40
    place(c, F("BAMF می‌خواد قبل از تصمیم، حرف تو رو بشنوه", "Bold", 900, 42, SOFT), 540, y)
    return c

# ======================= Business-Eintrag (Wegweiser News web app) =======================
def c_business_eintrag():
    c = background([(540, 880, 430, GOLD, 60), (220, 1420, 320, GREEN, 45), (870, 520, 280, BLUE, 60)])
    frame(c, "معرفی رایگان", handle="@wegweiser_farsi")
    y = 300
    y = place(c, F("کسب‌وکار داری", "Black", 960, 112, WHITE), 540, y) - 8
    y = place(c, F("یا ایونت برگزار می‌کنی؟", "Black", 980, 92, GOLD), 540, y, sh=True) + 40
    # illustration: shop (right), event (left), phone with the web app in the middle
    iy = y + 140
    place(c, circle_badge(150, WHITE, emoji("🏪", 90), ring=GOLD), 870, iy + 30, sh=True, anchor="mid")
    place(c, circle_badge(150, WHITE, emoji("🎉", 90), ring=GOLD), 210, iy + 30, sh=True, anchor="mid")
    place(c, circle_badge(270, GOLD, emoji("📱", 170), ring=WHITE), 540, iy, sh=True, anchor="mid")
    y = iy + 165
    # card: Wegweiser News web app
    cw, chh = 880, 230
    card = Image.new("RGBA", (cw, chh), (0, 0, 0, 0)); d = ImageDraw.Draw(card)
    d.rounded_rectangle((0, 0, cw - 1, chh - 1), 44, fill=(249, 246, 238))
    d.rounded_rectangle((44, 28, cw - 44, 40), 6, fill=RED)
    t = T("Wegweiser News", la("Black", 96), INK, pad=0)
    card.alpha_composite(t, ((cw - t.width) // 2, 66))
    sb = F("توی وب‌اپلیکیشن معرفیش کن", "Bold", cw - 120, 44, (70, 86, 110), pad=0)
    card.alpha_composite(sb, ((cw - sb.width) // 2, 66 + t.height + 16))
    y = place(c, card, 540, y, sh=True, rot=-2) + 40
    y = place(c, F("رایگان", "Black", 900, 160, GREEN), 540, y - 10, sh=True) + 10
    place(c, pill(F("فقط برای ۵۰ تای اول", "Black", 820, 68, WHITE, pad=4), RED, 46, 18), 540, y, sh=True, rot=-1)
    return c

# ======================= App promo (Wegweiser News web app) =======================
def c_app_promo():
    c = background([(540, 900, 430, BLUE, 70), (220, 1420, 300, GREEN, 45), (870, 520, 280, GOLD, 50)])
    frame(c, "وب‌اپ رایگان", handle="@wegweiser_farsi")
    y = 300
    y = place(c, F("همه به فارسی", "Black", 960, 130, GOLD), 540, y, sh=True) - 6
    y = place(c, F("یه جا و مجانی", "Black", 960, 100, WHITE), 540, y) + 50
    iy = y + 130
    place(c, circle_badge(260, GOLD, emoji("📲", 160), ring=WHITE), 540, iy, sh=True, anchor="mid")
    place(c, circle_badge(140, WHITE, emoji("🏛️", 84), ring=GOLD), 860, iy - 40, sh=True, anchor="mid")
    place(c, circle_badge(140, WHITE, emoji("📜", 84), ring=GOLD), 220, iy - 40, sh=True, anchor="mid")
    y = iy + 170
    rows = [("🪪", "اقامت"), ("💼", "جاب‌سنتر"), ("🏢", "اداره‌ها"), ("⚖️", "قانون‌های جدید آلمان")]
    for i, (e, t) in enumerate(rows):
        it = pill(hstack([F(t, "Black", 640, 58, INK, pad=4), emoji(e, 56)], 18), WHITE, 40, 12)
        y = place(c, it, 540, y, sh=True, rot=(-1 if i % 2 else 1)) + 6
    y += 24
    place(c, pill(T("www.wegweiser-news.de", la("Black", 56), WHITE, pad=4), RED, 44, 18), 540, y, sh=True, rot=-1)
    return c

# ======================= Heizkosten (remote-readable meters by 31.12.) =======================
def radiator(w, fins=7):
    h = int(w * 0.62); k = 2; s = Image.new("RGBA", (w * k, h * k), (0, 0, 0, 0)); d = ImageDraw.Draw(s)
    W2, H2 = w * k, h * k
    fw = W2 * 0.86 / fins; x0 = W2 * 0.07
    for i in range(fins):
        x = x0 + i * fw
        d.rounded_rectangle((x + 6 * k, 0, x + fw - 6 * k, H2 * 0.9), int(fw * 0.4), fill=(244, 244, 240), outline=(200, 204, 210), width=3 * k)
    d.rectangle((0, H2 * 0.12, W2, H2 * 0.2), fill=(222, 224, 226))
    d.rectangle((0, H2 * 0.72, W2, H2 * 0.8), fill=(222, 224, 226))
    d.rectangle((x0 + 20 * k, H2 * 0.9, x0 + 50 * k, H2), fill=(200, 204, 210))
    return s.resize((w, h), Image.LANCZOS)

def meter(w, val="0815"):
    h = int(w * 0.86); k = 2; s = Image.new("RGBA", (w * k, h * k), (0, 0, 0, 0)); d = ImageDraw.Draw(s)
    W2, H2 = w * k, h * k
    d.rounded_rectangle((0, 0, W2 - 1, H2 - 1), 34 * k, fill=(248, 248, 250), outline=GOLD, width=10 * k)
    d.rounded_rectangle((W2 * 0.12, H2 * 0.16, W2 * 0.88, H2 * 0.52), 16 * k, fill=(22, 34, 30))
    t = T(val, la("Black", int(H2 * 0.26)), GREEN, pad=0); s.alpha_composite(t, ((W2 - t.width) // 2, int(H2 * 0.34) - t.height // 2))
    t = T("((·))", la("Black", int(H2 * 0.2)), RED, pad=0); s.alpha_composite(t, ((W2 - t.width) // 2, int(H2 * 0.62)))
    return s.resize((w, h), Image.LANCZOS)

def c_heizkosten():
    c = background([(540, 960, 430, RED, 55), (860, 520, 280, GOLD, 50), (220, 1420, 300, BLUE, 60)])
    frame(c, "پول گرمایش", handle="@wegweiser_farsi")
    y = 300
    y = place(c, F("پول گرمایش", "Black", 960, 120, WHITE), 540, y) - 6
    y = place(c, F("تا ۱۵٪ کمتر بده!", "Black", 980, 120, GOLD), 540, y, sh=True) + 60
    ry = y + 20
    y = place(c, radiator(760), 540, ry, sh=True) + 50
    place(c, meter(230), 230, ry + 40, sh=True, rot=4, anchor="mid")
    place(c, circle_badge(210, RED, F("۱۵٪", "Black", 160, 96, WHITE, pad=2), ring=WHITE), 860, ry + 330, sh=True, anchor="mid")
    place(c, circle_badge(170, WHITE, emoji("🔥", 100), ring=GOLD), 870, ry + 40, sh=True, anchor="mid")
    y = place(c, pill(F("صاحبخونه تا ۳۱ دسامبر این کارو نکنه؟", "Black", 860, 60, WHITE, pad=4), RED, 40, 18), 540, y, sh=True, rot=-1) + 30
    place(c, pill(hstack([F("کنتورت رو هنوز یکی میاد می‌خونه؟", "Bold", 760, 46, INK, pad=4), emoji("🧾", 48)], 14), GOLD, 36, 14), 540, y, sh=True, rot=1)
    return c

# ======================= Wohngeld =======================
def house(w):
    h = int(w * 0.95); k = 2; s = Image.new("RGBA", (w * k, h * k), (0, 0, 0, 0)); d = ImageDraw.Draw(s)
    W2, H2 = w * k, h * k
    d.polygon([(0, H2 * 0.42), (W2 / 2, 0), (W2, H2 * 0.42)], fill=RED)
    d.rounded_rectangle((W2 * 0.12, H2 * 0.38, W2 * 0.88, H2 - 1), 26 * k, fill=(248, 248, 250))
    d.rounded_rectangle((W2 * 0.68, H2 * 0.06, W2 * 0.8, H2 * 0.3), 6 * k, fill=(180, 26, 20))
    e = T("€", la("Black", int(H2 * 0.42)), NAVY, pad=0); s.alpha_composite(e, ((W2 - e.width) // 2, int(H2 * 0.69) - e.height // 2))
    return s.resize((w, h), Image.LANCZOS)

def c_wohngeld():
    c = background([(540, 900, 430, GOLD, 55), (220, 1420, 300, BLUE, 60), (870, 520, 280, RED, 45)])
    frame(c, "کمک کرایه", handle="@wegweiser_farsi")
    y = 300
    y = place(c, F("کرایه‌ی خونه‌ت سنگینه؟", "Black", 960, 100, WHITE), 540, y) - 4
    y = place(c, F("دولت بخشیش رو می‌ده!", "Black", 980, 110, GOLD), 540, y, sh=True) + 50
    iy = y
    y = place(c, house(330), 540, iy, sh=True) + 40
    place(c, coin(78), 230, iy + 210, sh=True, anchor="mid")
    place(c, coin(62), 860, iy + 250, sh=True, anchor="mid")
    place(c, circle_badge(150, WHITE, emoji("🏠", 90), ring=GOLD), 860, iy + 60, sh=True, anchor="mid")
    sp = T("Wohngeld", la("Black", 150), INK, pad=4)
    y = place(c, pill(sp, WHITE, 50, 16, r=40), 540, y, sh=True, rot=-2) + 40
    y = place(c, pill(F("ماهی چقدر بهت می‌رسه؟", "Black", 760, 64, WHITE, pad=4), BLUE, 46, 18), 540, y, sh=True, rot=1) + 26
    place(c, pill(F("خیلی‌ها خبر ندارن!", "Black", 760, 64, WHITE, pad=4), RED, 46, 18), 540, y, sh=True, rot=-1)
    return c

# ======================= App promo v2b – matches the video's hook (Wohngeld/Kinderzuschlag calculators) =======================
def c_app_promo_rechner():
    c = background([(540, 900, 430, BLUE, 75), (220, 1420, 300, GOLD, 45), (870, 520, 280, GREEN, 40)])
    frame(c, "محاسبه‌گر رایگان", handle="@wegweiser_farsi")
    y = 300
    y = place(c, F("می‌خوای بدونی", "Black", 960, 100, WHITE), 540, y) - 6
    y = place(c, F("چقدر Wohngeld بهت می‌دن؟", "Black", 980, 96, GOLD), 540, y, sh=True) + 70
    iy = y + 120
    place(c, circle_badge(240, GOLD, emoji("📲", 150), ring=WHITE), 540, iy, sh=True, anchor="mid")
    place(c, circle_badge(140, WHITE, emoji("🏠", 84), ring=GOLD), 220, iy + 10, sh=True, anchor="mid")
    place(c, circle_badge(140, WHITE, emoji("💶", 84), ring=GOLD), 860, iy + 10, sh=True, anchor="mid")
    y = iy + 190
    rows = [("🧮", "محاسبه‌گر Wohngeld"), ("👨‍👩‍👧", "محاسبه‌گر Kinderzuschlag"), ("⏳", "پولت کی میاد به حسابت؟")]
    for i, (e, t) in enumerate(rows):
        it = pill(hstack([F(t, "Black", 720, 52, INK, pad=4), emoji(e, 54)], 18), WHITE, 40, 14, r=28)
        y = place(c, it, 540, y, sh=True, rot=(-1 if i % 2 else 1)) + 14
    y += 40
    y = place(c, pill(F("همه‌ش یه جا، به فارسی", "Black", 760, 60, WHITE, pad=4), RED, 46, 16), 540, y, sh=True, rot=-1) + 18
    place(c, T("www.wegweiser-news.de", la("Black", 48), GOLD, pad=4), 540, y)
    return c

# ======================= 31. Dezember – 5 Dinge =======================
def c_31_dez():
    c = background([(540, 880, 430, RED, 55), (860, 1350, 320, GOLD, 45), (200, 1400, 300, BLUE, 60)])
    frame(c, "تا ۳۱ دسامبر", handle="@wegweiser_farsi")
    y = 300
    y = place(c, F("تا ۳۱ دسامبر انجام بده", "Black", 960, 100, WHITE), 540, y) - 6
    y = place(c, F("وگرنه پولت می‌سوزه!", "Black", 980, 110, GOLD), 540, y, sh=True) + 34
    iy = y
    cal = calendar_page(250, month="DEZEMBER", day="31")
    place(c, cal, 540, iy, sh=True, rot=-4)
    place(c, circle_badge(150, WHITE, emoji("⏰", 90), ring=GOLD), 230, iy + 130, sh=True, anchor="mid")
    place(c, circle_badge(150, RED, emoji("🔥", 90), ring=WHITE), 850, iy + 130, sh=True, anchor="mid")
    y = iy + 290
    rows = [("۱", "مرخصی امسال", "Urlaub"), ("۲", "حساب هزینه‌های خونه", "Nebenkosten"),
            ("۳", "بیمه‌ی درمانی", "Krankenkasse"), ("۴", "جابسنتر", "Jobcenter"),
            ("۵", "اظهارنامه‌ی مالیاتی ۲۰۲۲", "Steuer 2022")]
    RW, RH = 900, 92
    for i, (n, fa_t, de_t) in enumerate(rows):
        it = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); d = ImageDraw.Draw(it)
        d.rounded_rectangle((0, 0, RW - 1, RH - 1), 30, fill=WHITE)
        num = circle_badge(66, GOLD, F(n, "Black", 50, 44, INK, pad=2))
        it.alpha_composite(num, (RW - 30 - 66, (RH - 66) // 2))
        txt = F(fa_t, "Black", 500, 46, INK, pad=4)
        it.alpha_composite(txt, (RW - 30 - 66 - 18 - txt.width, (RH - txt.height) // 2))
        de = T(de_t, la("Bold", 32), (70, 90, 120), pad=4)
        it.alpha_composite(de, (30, (RH - de.height) // 2))
        # RTL reading order: number on the right, Persian next, German note on the left
        y = place(c, it, 540, y, sh=True) + 16
    y += 24
    place(c, pill(F("کدوم رو هنوز انجام ندادی؟", "Black", 800, 58, WHITE, pad=4), RED, 46, 18), 540, y, sh=True, rot=-1)
    return c

# ======================= Nebenkostenabrechnung – 4 checks =======================
def nk_bill_check(w):
    h = int(w * 1.3); k = 2; s = Image.new("RGBA", (w * k, h * k), (0, 0, 0, 0)); d = ImageDraw.Draw(s)
    W2, H2 = w * k, h * k
    d.rounded_rectangle((0, 0, W2 - 1, H2 - 1), 22 * k, fill=(250, 250, 252))
    d.rounded_rectangle((0, 0, W2 - 1, int(H2 * 0.2)), 22 * k, fill=NAVY)
    d.rectangle((0, int(H2 * 0.12), W2 - 1, int(H2 * 0.2)), fill=NAVY)
    t = T("Nebenkosten", la("Black", int(H2 * 0.075)), WHITE, pad=0); s.alpha_composite(t, ((W2 - t.width) // 2, int(H2 * 0.04)))
    t = T("abrechnung", la("Bold", int(H2 * 0.05)), SOFT, pad=0); s.alpha_composite(t, ((W2 - t.width) // 2, int(H2 * 0.125)))
    f = la("SemiBold", int(H2 * 0.045)); fb = la("Black", int(H2 * 0.05))
    rows = [("Heizung", "… €"), ("Wasser", "… €"), ("Müll", "… €"), ("Hausmeister", "… €")]
    for i, (a, b) in enumerate(rows):
        yy = int(H2 * (0.26 + i * 0.1))
        s.alpha_composite(T(a, f, (70, 90, 120), pad=0), (int(W2 * 0.08), yy))
        tb = T(b, f, INK, pad=0); s.alpha_composite(tb, (int(W2 * 0.92) - tb.width, yy))
        d.line((W2 * 0.08, yy + H2 * 0.075, W2 * 0.92, yy + H2 * 0.075), fill=(220, 225, 235), width=2 * k)
    d.rounded_rectangle((W2 * 0.06, H2 * 0.7, W2 * 0.94, H2 * 0.82), 12 * k, fill=(255, 236, 234))
    s.alpha_composite(T("Nachzahlung", fb, RED, pad=0), (int(W2 * 0.1), int(H2 * 0.725)))
    tb = T("?", fb, RED, pad=0); s.alpha_composite(tb, (int(W2 * 0.9) - tb.width, int(H2 * 0.725)))
    s.alpha_composite(T("§ 556 BGB", la("Bold", int(H2 * 0.045)), (120, 135, 160), pad=0), (int(W2 * 0.08), int(H2 * 0.88)))
    return s.resize((w, h), Image.LANCZOS)

def c_nebenkosten():
    c = background([(540, 860, 430, GOLD, 50), (860, 1380, 320, RED, 45), (200, 1420, 300, BLUE, 60)])
    frame(c, "هزینه‌های خونه", handle="@wegweiser_farsi")
    y = 290
    y = place(c, F("Nebenkostenabrechnung", "Black", 960, 92, WHITE, latin=True, pad=4), 540, y) - 2
    y = place(c, F("اومده؟ اول چک کن، بعد بپرداز!", "Black", 980, 84, GOLD), 540, y, sh=True) + 28
    iy = y
    place(c, nk_bill_check(360), 540, iy, sh=True, rot=-3)
    place(c, circle_badge(150, WHITE, emoji("🧾", 90), ring=GOLD), 220, iy + 150, sh=True, anchor="mid")
    place(c, circle_badge(150, RED, emoji("🔍", 90), ring=WHITE), 860, iy + 150, sh=True, anchor="mid")
    y = iy + int(360 * 1.3) + 60
    rows = [("📅", "صاحبخونه ۱۲ ماه وقت داره"), ("❌", "تعمیرات جزوش نیست"),
            ("📐", "متراژت درسته؟"), ("✍️", "اعتراض: کتبی، تا ۱۲ ماه")]
    RW, RH = 920, 100
    for i, (e, t) in enumerate(rows):
        it = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); d = ImageDraw.Draw(it)
        d.rounded_rectangle((0, 0, RW - 1, RH - 1), 30, fill=WHITE)
        em = emoji(e, 58); it.alpha_composite(em, (RW - 30 - em.width, (RH - em.height) // 2))
        txt = F(t, "Black", RW - 160, 52, INK, pad=4)
        it.alpha_composite(txt, (RW - 30 - 58 - 22 - txt.width, (RH - txt.height) // 2))
        y = place(c, it, 540, y, sh=True) + 14
    return c

# ======================= Rundfunkbeitrag – Befreiung =======================
def rb_bill(w):
    h = int(w * 0.95); k = 2; s = Image.new("RGBA", (w * k, h * k), (0, 0, 0, 0)); d = ImageDraw.Draw(s)
    W2, H2 = w * k, h * k
    d.rounded_rectangle((0, 0, W2 - 1, H2 - 1), 22 * k, fill=(250, 250, 252))
    d.rounded_rectangle((0, 0, W2 - 1, int(H2 * 0.24)), 22 * k, fill=NAVY)
    d.rectangle((0, int(H2 * 0.14), W2 - 1, int(H2 * 0.24)), fill=NAVY)
    t = T("Rundfunkbeitrag", la("Black", int(H2 * 0.09)), WHITE, pad=0); s.alpha_composite(t, ((W2 - t.width) // 2, int(H2 * 0.07)))
    t = T("18 €", la("Black", int(H2 * 0.30)), INK, pad=0); tx, ty = (W2 - t.width) // 2, int(H2 * 0.33)
    s.alpha_composite(t, (tx, ty))
    t2 = T("/ Monat", la("Bold", int(H2 * 0.075)), (110, 125, 150), pad=0); s.alpha_composite(t2, ((W2 - t2.width) // 2, int(H2 * 0.70)))
    d.line((tx - 20 * k, ty + t.height * 0.85, tx + t.width + 20 * k, ty + t.height * 0.15), fill=RED, width=16 * k)
    t3 = T("§ 4 RBStV", la("Bold", int(H2 * 0.06)), (120, 135, 160), pad=0); s.alpha_composite(t3, ((W2 - t3.width) // 2, int(H2 * 0.85)))
    return s.resize((w, h), Image.LANCZOS)

def c_rundfunk():
    c = background([(540, 860, 430, GOLD, 50), (860, 1380, 320, GREEN, 45), (200, 1420, 300, BLUE, 60)])
    frame(c, "معافیت", handle="@wegweiser_farsi")
    y = 295
    y = place(c, F("هنوز Rundfunkbeitrag میدی؟", "Black", 960, 92, WHITE), 540, y) - 4
    y = place(c, F("شاید معاف باشی!", "Black", 980, 120, GOLD), 540, y, sh=True) + 30
    iy = y
    place(c, rb_bill(440), 540, iy, sh=True, rot=-3)
    place(c, circle_badge(150, WHITE, emoji("📺", 90), ring=GOLD), 205, iy + 200, sh=True, anchor="mid")
    place(c, circle_badge(150, GREEN, emoji("✅", 90), ring=WHITE), 875, iy + 200, sh=True, anchor="mid")
    y = iy + int(440 * 0.95) + 80
    rows = [("✅", "Bürgergeld"), ("✅", "Sozialhilfe"), ("✅", "AsylbLG")]
    RW, RH = 300, 96
    items = []
    for e, t in rows:
        it = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); d = ImageDraw.Draw(it)
        d.rounded_rectangle((0, 0, RW - 1, RH - 1), 30, fill=WHITE)
        em = emoji(e, 50); it.alpha_composite(em, (RW - 22 - em.width, (RH - em.height) // 2))
        txt = T(t, la("Black", 42), INK, pad=4)
        if txt.width > RW - 100: txt = txt.resize((RW - 100, int(txt.height * (RW - 100) / txt.width)), Image.LANCZOS)
        it.alpha_composite(txt, (RW - 22 - 50 - 14 - txt.width, (RH - txt.height) // 2))
        items.append(it)
    y = place(c, hstack(items[::-1], 18), 540, y, sh=True) + 50
    y = place(c, pill(F("درخواست با نامه‌ی Bescheid", "Black", 820, 60, WHITE, pad=4), BLUE, 46, 16), 540, y, sh=True, rot=1) + 34
    place(c, pill(F("فقط Wohngeld یا ALG I؟ معاف نیستی", "Black", 860, 52, WHITE, pad=4), RED, 40, 14), 540, y, sh=True, rot=-1)
    return c

# ======================= Krankschreibung – sick note & dismissal =======================
def ks_note(w):
    h = int(w * 0.95); k = 2; s = Image.new("RGBA", (w * k, h * k), (0, 0, 0, 0)); d = ImageDraw.Draw(s)
    W2, H2 = w * k, h * k
    d.rounded_rectangle((0, 0, W2 - 1, H2 - 1), 22 * k, fill=(250, 250, 252))
    d.rounded_rectangle((0, 0, W2 - 1, int(H2 * 0.24)), 22 * k, fill=RED)
    d.rectangle((0, int(H2 * 0.14), W2 - 1, int(H2 * 0.24)), fill=RED)
    t = T("Krankschreibung", la("Black", int(H2 * 0.09)), WHITE, pad=0); s.alpha_composite(t, ((W2 - t.width) // 2, int(H2 * 0.07)))
    t = T("6 Wochen", la("Black", int(H2 * 0.17)), INK, pad=0); s.alpha_composite(t, ((W2 - t.width) // 2, int(H2 * 0.32)))
    t = T("100 % Lohn", la("Black", int(H2 * 0.11)), GREEN, pad=0); s.alpha_composite(t, ((W2 - t.width) // 2, int(H2 * 0.54)))
    t = T("danach Krankengeld ~70 %", la("Bold", int(H2 * 0.065)), (110, 125, 150), pad=0); s.alpha_composite(t, ((W2 - t.width) // 2, int(H2 * 0.71)))
    t = T("EntgFG · KSchG", la("Bold", int(H2 * 0.06)), (120, 135, 160), pad=0); s.alpha_composite(t, ((W2 - t.width) // 2, int(H2 * 0.85)))
    return s.resize((w, h), Image.LANCZOS)

def c_krankschreibung():
    c = background([(540, 860, 430, RED, 45), (860, 1380, 320, GOLD, 45), (200, 1420, 300, BLUE, 60)])
    frame(c, "کار و بیماری", handle="@wegweiser_farsi")
    y = 295
    y = place(c, F("مریضی، پس اخراجت نمی‌کنن؟", "Black", 960, 92, WHITE), 540, y) - 4
    y = place(c, F("اشتباهه!", "Black", 980, 130, GOLD), 540, y, sh=True) + 28
    iy = y
    place(c, ks_note(420), 540, iy, sh=True, rot=-3)
    place(c, circle_badge(150, WHITE, emoji("🤒", 90), ring=GOLD), 205, iy + 190, sh=True, anchor="mid")
    place(c, circle_badge(150, RED, emoji("⚠️", 90), ring=WHITE), 875, iy + 190, sh=True, anchor="mid")
    y = iy + int(420 * 0.95) + 60
    rows = [("📞", "روز اول، قبل از کار خبر بده"), ("💶", "۶ هفته حقوق کامل"),
            ("⚠️", "اخراج ممکنه، ولی سخته"), ("⏰", "شکایت: فقط ۳ هفته وقت")]
    RW, RH = 920, 96
    for e, t in rows:
        it = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); d = ImageDraw.Draw(it)
        d.rounded_rectangle((0, 0, RW - 1, RH - 1), 30, fill=WHITE)
        em = emoji(e, 56); it.alpha_composite(em, (RW - 30 - em.width, (RH - em.height) // 2))
        txt = F(t, "Black", RW - 160, 50, INK, pad=4)
        it.alpha_composite(txt, (RW - 30 - 56 - 22 - txt.width, (RH - txt.height) // 2))
        y = place(c, it, 540, y, sh=True) + 14
    return c

# ======================= Political asylum? (Siasi) =======================
def c_siasi():
    c = background([(330, 900, 360, BLUE, 75), (760, 900, 320, (150, 160, 175), 45), (860, 420, 260, GOLD, 45), (540, 1480, 340, RED, 40)])
    frame(c, "اقامت سیاسی؟", handle="@wegweiser_farsi")
    y = 300
    y = place(c, F("اقامتت سیاسیه؟", "Black", 960, 150, WHITE), 540, y) - 6
    y = place(c, F("مطمئنی؟", "Black", 960, 140, GOLD), 540, y, sh=True) + 40
    py = y
    place(c, passport(260, "REISEAUSWEIS", col=(30, 86, 200), spine=(20, 62, 156), top=("REISEAUSWEIS", "1951")), 700, py + 20, sh=True, rot=-8)
    place(c, passport(260, "REISEAUSWEIS", col=(124, 132, 146), spine=(96, 104, 118), top=("REISEAUSWEIS", "FÜR AUSLÄNDER")), 380, py + 40, sh=True, rot=7)
    place(c, circle_badge(150, WHITE, emoji("❓", 96), ring=GOLD), 540, py + 150, sh=True)
    y = py + 40 + int(260 * 1.38) + 70
    y = place(c, pill(F("خیلیا اشتباه می‌کنن!", "Black", 860, 84, WHITE, pad=4), RED, 50, 18), 540, y, sh=True, rot=-2) + 34
    y = place(c, pill(hstack([emoji("💬", 60), F("روی کارت تو چی نوشته؟", "Black", 760, 60, INK, pad=4)], 18), GOLD, 44, 16), 540, y, sh=True, rot=1) + 40
    place(c, F("Art. 16a GG · §§ 3, 4 AsylG · §§ 25, 26 AufenthG", "SemiBold", 960, 34, SOFT, latin=True), 540, y)
    return c

# ======================= 5 Briefe – yellow envelope (Mahnbescheid) & co =======================
def yellow_envelope(w):
    h = int(w * 0.62); k = 2; s = Image.new("RGBA", (w * k, h * k), (0, 0, 0, 0)); d = ImageDraw.Draw(s)
    W2, H2 = w * k, h * k
    d.rounded_rectangle((0, 0, W2 - 1, H2 - 1), 26 * k, fill=(250, 208, 46))
    d.polygon([(8 * k, 8 * k), (W2 - 8 * k, 8 * k), (W2 // 2, int(H2 * 0.5))], fill=(232, 186, 22))
    t = T("Förmliche Zustellung", la("Bold", int(H2 * 0.075)), (120, 90, 10), pad=0)
    s.alpha_composite(t, (int(W2 * 0.07), int(H2 * 0.56)))
    lw, lh = int(W2 * 0.62), int(H2 * 0.26); lx, ly = int(W2 * 0.07), int(H2 * 0.68)
    d.rounded_rectangle((lx, ly, lx + lw, ly + lh), 12 * k, fill=(253, 250, 238))
    a = T("Amtsgericht", la("Black", int(lh * 0.36)), INK, pad=0); s.alpha_composite(a, (lx + 18 * k, ly + int(lh * 0.1)))
    m = T("Mahnbescheid", la("Black", int(lh * 0.32)), RED, pad=0); s.alpha_composite(m, (lx + 18 * k, ly + int(lh * 0.55)))
    return s.resize((w, h), Image.LANCZOS)

def c_5_briefe():
    c = background([(540, 820, 430, GOLD, 55), (860, 1380, 320, RED, 45), (200, 1420, 300, BLUE, 60)])
    frame(c, "نامه‌های مهم", handle="@wegweiser_farsi")
    y = 300
    y = place(c, F("پاکت زرد اومده؟", "Black", 960, 110, WHITE), 540, y) - 6
    y = place(c, F("همون روز بازش کن!", "Black", 980, 116, GOLD), 540, y, sh=True) + 40
    iy = y
    place(c, yellow_envelope(500), 540, iy, sh=True, rot=-4)
    place(c, circle_badge(190, RED, F("۲ هفته", "Black", 150, 50, WHITE, pad=2), ring=WHITE), 870, iy + 130, sh=True, anchor="mid")
    place(c, circle_badge(140, WHITE, emoji("⏰", 84), ring=GOLD), 200, iy + 100, sh=True, anchor="mid")
    y = iy + 350
    rows = [("۱", "پاکت زرد دادگاه", "Mahnbescheid"), ("۲", "تصمیم رسمی", "Bescheid"),
            ("۳", "قبل از تصمیم، حرف تو", "Anhörung"), ("۴", "نامه با مهلت", "Ausländerbehörde"),
            ("۵", "واقعیه، کلاهبرداری نیست", "Rundfunkbeitrag")]
    RW, RH = 920, 88
    for i, (n, fa_t, de_t) in enumerate(rows):
        it = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); d = ImageDraw.Draw(it)
        d.rounded_rectangle((0, 0, RW - 1, RH - 1), 30, fill=WHITE)
        num = circle_badge(62, GOLD, F(n, "Black", 48, 42, INK, pad=2))
        it.alpha_composite(num, (RW - 28 - 62, (RH - 62) // 2))
        txt = F(fa_t, "Black", 460, 42, INK, pad=4)
        it.alpha_composite(txt, (RW - 28 - 62 - 16 - txt.width, (RH - txt.height) // 2))
        de = T(de_t, la("Bold", 32), (70, 90, 120), pad=4)
        it.alpha_composite(de, (28, (RH - de.height) // 2))
        y = place(c, it, 540, y, sh=True) + 14
    y += 20
    place(c, pill(F("کدوم از این نامه‌ها برات اومده؟", "Black", 860, 54, WHITE, pad=4), RED, 44, 16), 540, y, sh=True, rot=-1)
    return c

# ======================= § 30 Ehegatte =======================
def c_30_ehegatte():
    c = background([(540, 900, 440, GREEN, 45), (860, 420, 300, GOLD, 50), (220, 1420, 320, RED, 45)])
    frame(c, "اقامت همسر", handle="@wegweiser_farsi")
    y = 300
    rings = hstack([emoji("💍", 110)], 0)
    y = place(c, rings, 540, y, sh=True) + 4
    y = place(c, F("اقامتت به خاطر همسرته؟", "Black", 960, 100, WHITE), 540, y) + 2
    y = place(c, F("اگه جدا بشی چی میشه؟", "Black", 960, 104, GOLD), 540, y, sh=True) + 26
    card = rcard(560, "§ 30 AufenthG")
    place(c, card, 540, y, sh=True, rot=-3)
    y += int(560 * 0.63) + 60
    RW, RH = 900, 112
    rows = [("۱", "جدایی", "§ 31 AufenthG"), ("۲", "اقامت دائم", "§ 9 AufenthG"), ("۳", "پاس آلمانی", "§ 10 StAG")]
    for n, fa_t, de_t in rows:
        it = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); d = ImageDraw.Draw(it)
        d.rounded_rectangle((0, 0, RW - 1, RH - 1), 30, fill=WHITE)
        num = circle_badge(70, GOLD, F(n, "Black", 52, 46, INK, pad=2))
        it.alpha_composite(num, (RW - 24 - 70, (RH - 70) // 2))
        txt = F(fa_t, "Black", 440, 52, INK, pad=4)
        it.alpha_composite(txt, (RW - 24 - 70 - 20 - txt.width, (RH - txt.height) // 2))
        de = T(de_t, la("Bold", 36), (70, 90, 120), pad=4)
        it.alpha_composite(de, (30, (RH - de.height) // 2))
        y = place(c, it, 540, y, sh=True) + 16
    y += 18
    place(c, pill(F("چند ساله با پاراگراف ۳۰ اینجایی؟", "Black", 860, 52, WHITE, pad=4), RED, 40, 16), 540, y, sh=True, rot=-1)
    return c

# ======================= Hinzuverdienst – Jobcenter Freibeträge =======================
def c_hinzuverdienst():
    c = background([(540, 820, 430, RED, 50), (860, 1380, 320, GOLD, 45), (200, 1420, 300, BLUE, 60)])
    frame(c, "کار کنار جاب‌سنتر", handle="@wegweiser_farsi")
    y = 300
    y = place(c, F("۲۰۰ یورو بیشتر کار کردی؟", "Black", 960, 100, WHITE), 540, y) - 6
    y = place(c, F("فقط ۲۰ یورو مال توئه!", "Black", 980, 110, GOLD), 540, y, sh=True) + 36
    iy = y
    # 200 € struck through -> arrow -> 20 € coin
    big = T("200 €", la("Black", 120), (214, 222, 238), pad=6)
    bx = Image.new("RGBA", (big.width + 40, big.height + 20), (0, 0, 0, 0)); bx.alpha_composite(big, (20, 10))
    ImageDraw.Draw(bx).line((10, bx.height * 0.72, bx.width - 10, bx.height * 0.32), fill=RED, width=16)
    # RTL flow: 200 € on the right -> arrow pointing left -> 20 € coin on the left
    place(c, bx, 770, iy + 40, sh=True, rot=-4)
    place(c, arrow_down(80, 100, GOLD).rotate(-90, expand=True), 515, iy + 120, anchor="mid")
    place(c, circle_badge(270, GOLD, T("20 €", la("Black", 90), INK, pad=2), ring=WHITE), 270, iy + 120, sh=True, anchor="mid")
    y = iy + 300
    y = place(c, F("سه پله‌ی حقوق کنار جاب‌سنتر", "Black", 900, 60, WHITE), 540, y) + 16
    rows = [("۱", "کامل مال خودته", "0 – 100 €"), ("۲", "بیست درصد مال خودته", "100 – 520 €"),
            ("۳", "سی درصد مال خودته", "520 – 1.000 €")]
    RW, RH = 920, 112
    for n, fa_t, de_t in rows:
        it = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); d = ImageDraw.Draw(it)
        d.rounded_rectangle((0, 0, RW - 1, RH - 1), 30, fill=WHITE)
        num = circle_badge(66, GOLD, F(n, "Black", 50, 44, INK, pad=2))
        it.alpha_composite(num, (RW - 28 - 66, (RH - 66) // 2))
        txt = F(fa_t, "Black", 470, 46, INK, pad=4)
        it.alpha_composite(txt, (RW - 28 - 66 - 18 - txt.width, (RH - txt.height) // 2))
        de = T(de_t, la("Bold", 36), (70, 90, 120), pad=4)
        it.alpha_composite(de, (30, (RH - de.height) // 2))
        y = place(c, it, 540, y, sh=True) + 20
    y += 34
    place(c, pill(F("تله‌ی جاب‌سنتر + ترفند قانونی", "Black", 860, 58, WHITE, pad=4), RED, 46, 18), 540, y, sh=True, rot=-1)
    return c

# ======================= Minijob-Rechte =======================
def check_badge(d_, col=GREEN):
    k = 3; s = d_ * k; b = Image.new("RGBA", (s, s), (0, 0, 0, 0)); bd = ImageDraw.Draw(b)
    bd.ellipse((0, 0, s - 1, s - 1), fill=col)
    bd.line([(s * 0.27, s * 0.52), (s * 0.44, s * 0.68), (s * 0.74, s * 0.34)], fill=WHITE, width=int(s * 0.11), joint="curve")
    return b.resize((d_, d_), Image.LANCZOS)

def c_minijob_rechte():
    c = background([(540, 760, 420, GOLD, 40), (880, 1400, 320, GREEN, 45), (200, 1250, 300, RED, 45)])
    frame(c, "حقوق Minijob", handle="@wegweiser_farsi")
    y = 300
    top = hstack([emoji("💼", 96), pill(T("Minijob", la("Black", 104), INK, pad=4), GOLD, 40, 8)], 22)
    y = place(c, top, 540, y, sh=True) + 18
    y = place(c, F("رئیست بهت دروغ میگه!", "Black", 960, 104, WHITE), 540, y) + 2
    y = place(c, F("این حق‌ها مال توئه", "Black", 960, 86, GOLD), 540, y, sh=True) + 60
    RW, RH = 920, 150
    rows = [("🏖️", "مرخصی با حقوق"), ("🤒", "پول دوران مریضی"), ("📅", "حقوق تعطیلات رسمی")]
    for em, fa_t in rows:
        it = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); d = ImageDraw.Draw(it)
        d.rounded_rectangle((0, 0, RW - 1, RH - 1), 34, fill=WHITE)
        ck = check_badge(88)
        it.alpha_composite(ck, (RW - 28 - 88, (RH - 88) // 2))
        txt = F(fa_t, "Black", 560, 56, INK, pad=4)
        it.alpha_composite(txt, (RW - 28 - 88 - 24 - txt.width, (RH - txt.height) // 2))
        e = emoji(em, 80)
        it.alpha_composite(e, (36, (RH - e.height) // 2))
        y = place(c, it, 540, y, sh=True) + 36
    y += 50
    place(c, pill(F("حتی با Minijob — حقِ توئه!", "Black", 880, 60, WHITE, pad=4), RED, 46, 18), 540, y, sh=True, rot=-2)
    return c

# ======================= Jobcenter – 5 Fehler =======================
def c_jobcenter_5_fehler():
    c = background([(540, 760, 430, RED, 50), (860, 1400, 320, GOLD, 45), (200, 1420, 300, BLUE, 60)])
    frame(c, "جاب‌سنتر", handle="@wegweiser_farsi")
    y = 300
    y = place(c, F("این ۵ اشتباه رو نکن!", "Black", 960, 108, WHITE), 540, y) - 6
    y = place(c, F("جاب‌سنتر پولت رو قطع می‌کنه!", "Black", 980, 92, GOLD), 540, y, sh=True) + 30
    iy = y
    place(c, circle_badge(200, RED, T("0 €", la("Black", 76), WHITE, pad=2), ring=WHITE), 540, iy + 100, sh=True, anchor="mid")
    place(c, circle_badge(130, WHITE, emoji("✂️", 76), ring=GOLD), 300, iy + 90, sh=True, anchor="mid")
    place(c, circle_badge(130, WHITE, emoji("💶", 76), ring=GOLD), 780, iy + 90, sh=True, anchor="mid")
    y = iy + 230
    rows = [("۱", "جا انداختن قرار ملاقات", "Termin"), ("۲", "رد کردن کار", "Arbeit"),
            ("۳", "ندادن مدارک", "Unterlagen"), ("۴", "خبر ندادن درآمد", "Einkommen"),
            ("۵", "سفر بدون اجازه", "Reise")]
    RW, RH = 920, 96
    for n, fa_t, de_t in rows:
        it = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); d = ImageDraw.Draw(it)
        d.rounded_rectangle((0, 0, RW - 1, RH - 1), 30, fill=WHITE)
        num = circle_badge(64, GOLD, F(n, "Black", 50, 44, INK, pad=2))
        it.alpha_composite(num, (RW - 28 - 64, (RH - 64) // 2))
        txt = F(fa_t, "Black", 500, 46, INK, pad=4)
        it.alpha_composite(txt, (RW - 28 - 64 - 18 - txt.width, (RH - txt.height) // 2))
        de = T(de_t, la("Bold", 34), (70, 90, 120), pad=4)
        it.alpha_composite(de, (30, (RH - de.height) // 2))
        y = place(c, it, 540, y, sh=True) + 16
    y += 24
    place(c, pill(F("شماره‌ی ۴ رو هر روز انجام میدن!", "Black", 860, 56, WHITE, pad=4), RED, 46, 18), 540, y, sh=True, rot=-1)
    return c

# ======================= 7 Aufenthalte ohne Familiennachzug =======================
def no_sign(d_, col=RED):
    k = 3; s = d_ * k; b = Image.new("RGBA", (s, s), (0, 0, 0, 0)); bd = ImageDraw.Draw(b)
    w = int(s * 0.085); bd.ellipse((w // 2, w // 2, s - w // 2, s - w // 2), outline=col, width=w)
    o = s * 0.5 * 0.707 - w * 0.2
    bd.line([(s / 2 - o, s / 2 - o), (s / 2 + o, s / 2 + o)], fill=col, width=w)
    return b.resize((d_, d_), Image.LANCZOS)

def c_7_familiennachzug():
    c = background([(540, 860, 440, RED, 55), (860, 1400, 320, GOLD, 45), (200, 520, 280, BLUE, 60)])
    frame(c, "آوردن خانواده", handle="@wegweiser_farsi")
    y = 300
    y = place(c, F("با این ۷ اقامت", "Black", 960, 124, WHITE), 540, y) - 4
    y = place(c, F("نمی‌تونی خانواده‌ت رو بیاری!", "Black", 980, 92, GOLD), 540, y, sh=True) + 70
    D = 470; iy = y
    disc = Image.new("RGBA", (D, D), (0, 0, 0, 0)); ImageDraw.Draw(disc).ellipse((0, 0, D - 1, D - 1), fill=(255, 255, 255, 30))
    fam = hstack([emoji("👨", 140), emoji("👩", 140), emoji("👧", 108)], 4)
    disc.alpha_composite(fam, ((D - fam.width) // 2, (D - fam.height) // 2 + 10))
    disc.alpha_composite(no_sign(D))
    place(c, disc, 540, iy, sh=True)
    place(c, circle_badge(150, WHITE, emoji("🇩🇪", 84), ring=GOLD), 870, iy + 90, sh=True, anchor="mid")
    y = iy + D + 90
    # 7 numbered badges, RTL order (1 on the right), 7 highlighted
    nums = "۱۲۳۴۵۶۷"; xs = [930 - i * 130 for i in range(7)]
    for i, (x, n) in enumerate(zip(xs, nums)):
        last = i == 6
        b = circle_badge(112 if last else 100, GOLD if last else WHITE,
                         F(n, "Black", 80, 66 if last else 58, INK, pad=2), ring=RED if last else None)
        place(c, b, x, y + 56, sh=last, anchor="mid")
    y += 200
    place(c, pill(F("شماره‌ی ۷ رو خیلیا اشتباه فکر می‌کنن!", "Black", 860, 56, WHITE, pad=4), RED, 46, 18), 540, y, sh=True, rot=-1)
    return c

# ======================= Pass abgelehnt – 5 Gründe =======================
def c_pass_abgelehnt():
    c = background([(540, 820, 430, RED, 55), (860, 1420, 320, GOLD, 45), (200, 560, 280, BLUE, 60)])
    frame(c, "پاس آلمانی", handle="@wegweiser_farsi")
    y = 296
    y = place(c, F("درخواست پاست رد شد؟", "Black", 960, 104, WHITE), 540, y) - 6
    y = place(c, F("۵ دلیل اصلیش اینه!", "Black", 960, 96, GOLD), 540, y, sh=True) + 26
    iy = y
    pp = passport(220)
    place(c, pp, 300, iy, sh=True, rot=6)
    st = pill(T("ABGELEHNT", la("Black", 58), RED, pad=2), WHITE, 26, 10, r=14, outline=RED, ow=8)
    place(c, st, 330, iy + 160, sh=True, rot=14, anchor="mid")
    place(c, circle_badge(150, WHITE, T("5", la("Black", 96), RED, pad=2), ring=GOLD), 690, iy + 90, sh=True, anchor="mid")
    place(c, circle_badge(120, WHITE, emoji("❌", 64), ring=RED), 850, iy + 230, sh=True, anchor="mid")
    y = iy + 340
    rows = [("۱", "جاب‌سنتر", "Jobcenter"), ("۲", "پرونده‌ی کیفری", "Vorstrafe"),
            ("۳", "اقامت اشتباه", "Aufenthalt"), ("۴", "هویت روشن نیست", "Identität"),
            ("۵", "زبان و تست", "Sprache + Test")]
    RW, RH = 920, 96
    for n, fa_t, de_t in rows:
        it = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); d = ImageDraw.Draw(it)
        d.rounded_rectangle((0, 0, RW - 1, RH - 1), 30, fill=WHITE)
        num = circle_badge(64, GOLD, F(n, "Black", 50, 44, INK, pad=2))
        it.alpha_composite(num, (RW - 28 - 64, (RH - 64) // 2))
        txt = F(fa_t, "Black", 480, 46, INK, pad=4)
        it.alpha_composite(txt, (RW - 28 - 64 - 18 - txt.width, (RH - txt.height) // 2))
        de = T(de_t, la("Bold", 34), (70, 90, 120), pad=4)
        it.alpha_composite(de, (30, (RH - de.height) // 2))
        y = place(c, it, 540, y, sh=True) + 16
    y += 18
    place(c, pill(F("شماره‌ی ۴ رو خیلیا نمی‌دونن!", "Black", 860, 56, WHITE, pad=4), RED, 46, 18), 540, y, sh=True, rot=-1)
    return c

# ======================= Inkasso-Brief – 5 Dinge prüfen =======================
def inkasso_letter(w):
    h = int(w * 1.0); k = 2; s = Image.new("RGBA", (w * k, h * k), (0, 0, 0, 0)); d = ImageDraw.Draw(s)
    W2, H2 = w * k, h * k
    d.rounded_rectangle((0, 0, W2 - 1, H2 - 1), 22 * k, fill=(250, 249, 244))
    t = T("INKASSO GmbH", la("Black", int(H2 * 0.085)), (60, 66, 80), pad=0); s.alpha_composite(t, (int(W2 * 0.08), int(H2 * 0.08)))
    d.line((int(W2 * 0.08), int(H2 * 0.21), int(W2 * 0.92), int(H2 * 0.21)), fill=(210, 206, 196), width=3 * k)
    t = T("Zahlungsaufforderung", la("Bold", int(H2 * 0.07)), (60, 66, 80), pad=0); s.alpha_composite(t, (int(W2 * 0.08), int(H2 * 0.27)))
    for i, f in enumerate([0.84, 0.7, 0.78, 0.5]):
        y = int(H2 * (0.45 + i * 0.09)); d.rounded_rectangle((int(W2 * 0.08), y, int(W2 * f), y + 12 * k), 6 * k, fill=(224, 222, 214))
    t = T("Gesamt: ??? €", la("Black", int(H2 * 0.09)), RED, pad=0); s.alpha_composite(t, (int(W2 * 0.08), int(H2 * 0.83)))
    return s.resize((w, h), Image.LANCZOS)

def magnifier(d_):
    k = 3; s = d_ * k; b = Image.new("RGBA", (s, s), (0, 0, 0, 0)); bd = ImageDraw.Draw(b)
    r = int(s * 0.34); cx = cy = int(s * 0.38)
    bd.line((cx + r * 0.7, cy + r * 0.7, s * 0.95, s * 0.95), fill=(70, 44, 20), width=int(s * 0.09))
    bd.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(255, 255, 255, 70), outline=GOLD, width=int(s * 0.06))
    q = T("?", la("Black", int(r * 1.3)), RED, pad=0); b.alpha_composite(q, (cx - q.width // 2, cy - q.height // 2))
    return b.resize((d_, d_), Image.LANCZOS)

def c_inkasso():
    c = background([(540, 800, 430, RED, 50), (860, 1400, 320, GOLD, 45), (200, 1420, 300, BLUE, 60)])
    frame(c, "نامه‌ی Inkasso", handle="@wegweiser_farsi")
    y = 296
    y = place(c, F("نامه‌ی Inkasso اومده؟", "Black", 960, 100, WHITE), 540, y) - 6
    y = place(c, F("یه یورو هم نده!", "Black", 960, 112, GOLD), 540, y, sh=True) + 24
    iy = y
    place(c, inkasso_letter(330), 450, iy, sh=True, rot=-5)
    place(c, magnifier(230), 690, iy + 200, sh=True, anchor="mid")
    place(c, circle_badge(130, WHITE, emoji("✋", 74), ring=RED), 200, iy + 110, sh=True, anchor="mid")
    y = iy + 370
    rows = [("۱", "شرکت واقعیه؟", "Register"), ("۲", "بدهی مال توئه؟", "Forderung"),
            ("۳", "هزینه‌ها سقف قانونی دارن", "Kosten"), ("۴", "بدهی‌ها کهنه میشن", "Verjährung"),
            ("۵", "قسط نده، امضا نکن", "Ratenzahlung")]
    RW, RH = 920, 96
    for n, fa_t, de_t in rows:
        it = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); d = ImageDraw.Draw(it)
        d.rounded_rectangle((0, 0, RW - 1, RH - 1), 30, fill=WHITE)
        num = circle_badge(64, GOLD, F(n, "Black", 50, 44, INK, pad=2))
        it.alpha_composite(num, (RW - 28 - 64, (RH - 64) // 2))
        txt = F(fa_t, "Black", 520, 46, INK, pad=4)
        it.alpha_composite(txt, (RW - 28 - 64 - 18 - txt.width, (RH - txt.height) // 2))
        de = T(de_t, la("Bold", 34), (70, 90, 120), pad=4)
        it.alpha_composite(de, (30, (RH - de.height) // 2))
        y = place(c, it, 540, y, sh=True) + 16
    y += 18
    place(c, pill(F("شماره‌ی ۵ بزرگ‌ترین اشتباهه!", "Black", 860, 56, WHITE, pad=4), RED, 46, 18), 540, y, sh=True, rot=-1)
    return c

# ======================= Schwarzarbeit – nur der Chef profitiert =======================
def balance_scale(w, tilt=11):
    """Simple balance scale; the RIGHT pan hangs low (heavy side)."""
    h = int(w * 0.78); k = 2; s = Image.new("RGBA", (w * k, h * k), (0, 0, 0, 0)); d = ImageDraw.Draw(s)
    W2, H2 = w * k, h * k; cx = W2 // 2; py = int(H2 * 0.16)
    # base + post
    d.polygon([(cx - 26 * k, py), (cx + 26 * k, py), (cx + 70 * k, H2 - 40 * k), (cx - 70 * k, H2 - 40 * k)], fill=WHITE)
    d.rounded_rectangle((cx - 150 * k, H2 - 46 * k, cx + 150 * k, H2 - 6 * k), 20 * k, fill=WHITE)
    # beam
    L = W2 * 0.3; a = math.radians(tilt)
    lx, ly = cx - L * math.cos(a), py - L * math.sin(a); rx, ry = cx + L * math.cos(a), py + L * math.sin(a)
    d.line((lx, ly, rx, ry), fill=WHITE, width=16 * k)
    d.ellipse((cx - 26 * k, py - 26 * k, cx + 26 * k, py + 26 * k), fill=GOLD)
    pans = []
    for (x, y) in [(lx, ly), (rx, ry)]:
        pw = W2 * 0.16; pyy = y + H2 * 0.24
        d.line((x, y, x - pw * 0.8, pyy), fill=WHITE, width=5 * k); d.line((x, y, x + pw * 0.8, pyy), fill=WHITE, width=5 * k)
        d.chord((x - pw, pyy - pw * 0.45, x + pw, pyy + pw * 0.45), 0, 180, fill=WHITE)
        pans.append((x / k, pyy / k, pw / k))
    return s.resize((w, h), Image.LANCZOS), pans

def c_schwarzarbeit():
    c = background([(540, 900, 440, RED, 45), (860, 1420, 320, GOLD, 40), (200, 560, 280, BLUE, 60)])
    frame(c, "کار در آلمان", handle="@wegweiser_farsi")
    y = 296
    y = place(c, F("کار سیاه؟", "Black", 960, 150, WHITE), 540, y) - 10
    y = place(c, F("فقط صاحبکار سود می‌بره!", "Black", 980, 100, GOLD), 540, y, sh=True) + 50
    SW = 880; sc, pans = balance_scale(SW)
    x0 = 540 - SW // 2; iy = y + 40
    # coins on the heavy (right) pan, empty-ish left pan
    (lx, ly, lw), (rx, ry, rw) = pans
    stack = Image.new("RGBA", (240, 190), (0, 0, 0, 0))
    for (cx_, cy_) in [(40, 148), (120, 148), (200, 148), (80, 96), (160, 96), (120, 44)]:
        stack.alpha_composite(coin(40), (cx_ - 40, cy_ - 40 + 2))
    sc.alpha_composite(stack, (int(rx - 120), int(ry - 185)))
    zero = T("0 €", la("Black", 54), RED, pad=2)
    sc.alpha_composite(zero, (int(lx - zero.width / 2), int(ly + 4)))
    place(c, sc, 540, iy, sh=True)
    # labels under pans (RTL: employer on the right)
    place(c, pill(F("صاحبکار", "Black", 300, 52, INK, pad=4), WHITE, 34, 12), x0 + rx, iy + ry + 150, sh=True, anchor="mid")
    place(c, pill(F("تو", "Black", 200, 52, WHITE, pad=4), RED, 40, 12), x0 + lx, iy + ly + 150, sh=True, anchor="mid")
    y = iy + sc.height + 40
    place(c, pill(F("۵ دلیل و راه بهتر", "Black", 860, 64, WHITE, pad=4), RED, 50, 20), 540, y, sh=True, rot=-1)
    return c

# ======================= § 25b – 5 Dinge =======================
def c_25b():
    c = background([(540, 820, 440, GOLD, 40), (860, 1420, 320, RED, 45), (200, 520, 280, BLUE, 60)])
    frame(c, "اقامت 25b", handle="@wegweiser_farsi")
    y = 300
    y = place(c, F("روی کارتت نوشته؟", "Black", 960, 104, WHITE), 540, y) - 4
    y = place(c, T("§ 25b", la("Black", 190), GOLD, pad=6), 540, y, sh=True) + 10
    y = place(c, rcard(720, para="§ 25b", remark="AufenthG"), 540, y, sh=True, rot=-3) + 30
    y = place(c, F("این ۵ چیز رو بدون!", "Black", 960, 96, GOLD), 540, y, sh=True) + 30
    y = place(c, F("کدوم نوعش رو داری؟", "Black", 900, 62, WHITE), 540, y) + 18
    tags = [pill(T(t, la("Black", 60), INK, pad=4), GOLD if i == 2 else WHITE, 34, 8) for i, t in enumerate(["Abs. 6", "Abs. 4", "Abs. 1"])]
    y = place(c, hstack(tags, 24), 540, y, sh=True) + 34
    place(c, pill(F("خانواده، اقامت دائم و پاس آلمانی", "Black", 860, 54, WHITE, pad=4), RED, 46, 18), 540, y, sh=True, rot=-1)
    return c

# ======================= § 25a – Jugendliche mit Duldung =======================
def c_25a():
    c = background([(540, 860, 440, GOLD, 40), (880, 1400, 320, RED, 45), (180, 520, 280, BLUE, 60)])
    frame(c, "اقامت 25a", handle="@wegweiser_farsi")
    y = 300
    y = place(c, F("زیر ۲۷ سالی و Duldung داری؟", "Black", 960, 84, WHITE), 540, y) + 6
    y = place(c, T("§ 25a", la("Black", 200), GOLD, pad=6), 540, y, sh=True) + 6
    cy = y
    y = place(c, rcard(720, para="§ 25a", remark="AufenthG"), 540, y, sh=True, rot=-3)
    st = pill(F("زیر ۲۷ سال!", "Black", 380, 64, WHITE, pad=4), RED, 34, 12, r=18, outline=WHITE, ow=5)
    place(c, st, 790, y - 40, sh=True, rot=8, anchor="mid")
    y += 40
    y = place(c, F("شاید همین الان حق اقامت داری!", "Black", 960, 84, GOLD), 540, y, sh=True) + 22
    tags = [pill(T(t, la("Black", 60), INK, pad=4), GOLD if i == 1 else WHITE, 34, 8) for i, t in enumerate(["Abs. 2", "Abs. 1"])]
    y = place(c, hstack(tags, 24), 540, y, sh=True) + 30
    place(c, pill(F("شرایط رو همین حالا چک کن", "Black", 860, 56, WHITE, pad=4), RED, 46, 18), 540, y, sh=True, rot=-1)
    return c

# ======================= § 25 Abs. 3 – Abschiebungsverbot =======================
def c_25_3():
    c = background([(540, 860, 440, GOLD, 40), (860, 1420, 320, RED, 45), (200, 520, 280, BLUE, 60)])
    frame(c, "اقامت 25.3", handle="@wegweiser_farsi")
    y = 300
    y = place(c, F("پناهندگی رد شد، ولی...", "Black", 960, 100, WHITE), 540, y) - 4
    y = place(c, T("§ 25.3", la("Black", 180), GOLD, pad=6), 540, y, sh=True) + 6
    y = place(c, rcard(720, para="§ 25 Abs. 3"), 540, y + 10, sh=True, rot=-3)
    st = pill(T("Abschiebungsverbot", la("Black", 54), RED, pad=4), WHITE, 30, 12, r=18, outline=RED, ow=8)
    y = place(c, st, 540, y - 6, sh=True, rot=4, anchor="mid") + 50
    y = place(c, F("این ۵ چیز رو بدون!", "Black", 960, 104, GOLD), 540, y, sh=True) + 40
    place(c, pill(F("کار، خانواده، سفر و پاس آلمانی", "Black", 860, 54, WHITE, pad=4), RED, 46, 18), 540, y, sh=True, rot=-1)
    return c

# ======================= Januar 2027 – 3 Dinge teurer + Mindestlohn =======================
def c_januar_2027():
    c = background([(540, 820, 430, RED, 50), (860, 1380, 320, GREEN, 45), (200, 1400, 300, BLUE, 60)])
    frame(c, "از ۱ ژانویه", handle="@wegweiser_farsi")
    y = 300
    y = place(c, F("از ۱ ژانویه", "Black", 960, 104, WHITE), 540, y) - 6
    y = place(c, F("۳ تا چیز گرون میشه!", "Black", 980, 116, GOLD), 540, y, sh=True) + 24
    iy = y
    place(c, calendar_page(230, month="JANUAR 2027", day="1"), 540, iy, sh=True, rot=-4)
    place(c, circle_badge(140, RED, emoji("📈", 84), ring=WHITE), 230, iy + 120, sh=True, anchor="mid")
    place(c, circle_badge(140, WHITE, emoji("💸", 84), ring=GOLD), 850, iy + 120, sh=True, anchor="mid")
    y = iy + 270
    rows = [("⛽", "بنزین و گازوئیل", "+17 ct/l"), ("🚆", "Deutschlandticket", "66,80 €"),
            ("🏥", "Krankenkasse", "Zusatzbeitrag ↑")]
    RW, RH = 920, 104
    for em, fa_t, de_t in rows:
        it = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); d = ImageDraw.Draw(it)
        d.rounded_rectangle((0, 0, RW - 1, RH - 1), 30, fill=WHITE)
        e = emoji(em, 66)
        it.alpha_composite(e, (RW - 30 - e.width, (RH - e.height) // 2))
        latin = all(ord(ch) < 128 for ch in fa_t)
        txt = T(fa_t, la("Black", 46), INK, pad=4) if latin else F(fa_t, "Black", 470, 48, INK, pad=4)
        it.alpha_composite(txt, (RW - 30 - 66 - 20 - txt.width, (RH - txt.height) // 2))
        de = pill(T(de_t, la("Bold", 34), WHITE, pad=2), RED, 18, 8, r=18)
        it.alpha_composite(de, (24, (RH - de.height) // 2))
        # RTL reading order: emoji on the right, item next, price change on the left
        y = place(c, it, 540, y, sh=True) + 16
    y += 22
    good = hstack([T("14,60 €", la("Black", 56), INK, pad=4),
                   F("خبر خوب: Mindestlohn", "Black", 560, 54, INK, pad=4), emoji("💶", 60)], 20)
    y = place(c, pill(good, GREEN, 40, 16, r=30), 540, y, sh=True, rot=1) + 30
    place(c, pill(F("کدومش بیشتر بهت فشار میاره؟", "Black", 860, 56, WHITE, pad=4), RED, 46, 18), 540, y, sh=True, rot=-1)
    return c

# ======================= Weihnachtsgeld + Jobcenter =======================
def c_weihnachtsgeld_jobcenter():
    c = background([(540, 820, 430, RED, 50), (860, 1400, 320, GREEN, 45), (200, 1420, 300, GOLD, 45)])
    frame(c, "جاب‌سنتر", handle="@wegweiser_farsi")
    y = 300
    y = place(c, T("Weihnachtsgeld", la("Black", 112), GOLD, pad=6), 540, y, sh=True) - 2
    y = place(c, F("گرفتی و از جاب‌سنتر پول می‌گیری؟", "Black", 960, 76, WHITE), 540, y) + 30
    iy = y
    place(c, circle_badge(250, WHITE, emoji("🎁", 150), ring=GOLD), 540, iy + 125, sh=True, anchor="mid")
    place(c, circle_badge(140, RED, emoji("🎄", 84), ring=WHITE), 820, iy + 140, sh=True, anchor="mid")
    place(c, circle_badge(140, WHITE, emoji("💶", 84), ring=GOLD), 260, iy + 140, sh=True, anchor="mid")
    y = iy + 290
    RW, RH = 920, 128
    rows = [(check_badge(84), "فقط همون ماهی که پول اومده", "حساب میشه"),
            (no_sign(84), "پخش روی ۶ ماه", "قانون قدیمیه"),
            (emoji("⚠️", 80), "پخش کرد؟ ظرف یک ماه", "Widerspruch")]
    for ic, l1, l2 in rows:
        it = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); d = ImageDraw.Draw(it)
        d.rounded_rectangle((0, 0, RW - 1, RH - 1), 32, fill=WHITE)
        it.alpha_composite(ic, (RW - 26 - ic.width, (RH - ic.height) // 2))
        txt = F(l1, "Black", 560, 48, INK, pad=4)
        it.alpha_composite(txt, (RW - 26 - 84 - 22 - txt.width, (RH - txt.height) // 2))
        latin = all(ord(ch) < 128 for ch in l2)
        lab = T(l2, la("Bold", 34), WHITE, pad=2) if latin else F(l2, "Black", 220, 34, WHITE, pad=2)
        de = pill(lab, RED if latin else (70, 90, 120), 16, 8, r=18)
        it.alpha_composite(de, (22, (RH - de.height) // 2))
        y = place(c, it, 540, y, sh=True) + 18
    y += 26
    place(c, pill(T("§ 11 SGB II", la("Black", 58), WHITE, pad=4), RED, 46, 16), 540, y, sh=True, rot=-1)
    return c

# ======================= Check promo (Niederlassung / Einbürgerung check tool) =======================
def light_dot(d_, col):
    k = 3; s = d_ * k; b = Image.new("RGBA", (s, s), (0, 0, 0, 0)); bd = ImageDraw.Draw(b)
    bd.ellipse((0, 0, s - 1, s - 1), fill=col, outline=WHITE, width=int(s * 0.07))
    bd.ellipse((s * 0.22, s * 0.16, s * 0.46, s * 0.36), fill=(255, 255, 255, 110))
    return b.resize((d_, d_), Image.LANCZOS)

def c_check_promo():
    c = background([(540, 820, 430, GREEN, 50), (860, 1400, 320, GOLD, 45), (200, 1420, 300, RED, 45)])
    frame(c, "ابزار رایگان", handle="@wegweiser_farsi")
    y = 300
    y = place(c, F("کی می‌تونی درخواست بدی؟", "Black", 960, 100, WHITE), 540, y) - 4
    y = place(c, F("اقامت دائم یا پاسپورت", "Black", 960, 92, GOLD), 540, y, sh=True) + 26
    iy = y
    place(c, rcard(380, para="?"), 330, iy + 20, sh=True, rot=6)
    place(c, passport(190), 790, iy, sh=True, rot=-7)
    place(c, circle_badge(150, WHITE, emoji("⏱️", 90), ring=GOLD), 590, iy + 250, sh=True, anchor="mid")
    y = iy + 330
    y = place(c, pill(F("توی ۲ دقیقه خودت چک کن", "Black", 860, 60, INK, pad=4), GOLD, 44, 16), 540, y, sh=True) + 34
    RW, RH = 920, 112
    rows = [((46, 204, 135), "سبز: می‌تونی درخواست بدی"), (GOLD, "زرد: یکی دو شرط کمه"), (RED, "قرمز: هنوز نه")]
    for col, txt_ in rows:
        it = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); d = ImageDraw.Draw(it)
        d.rounded_rectangle((0, 0, RW - 1, RH - 1), 32, fill=WHITE)
        dot = light_dot(78, col)
        it.alpha_composite(dot, (RW - 28 - 78, (RH - 78) // 2))
        txt = F(txt_, "Black", 740, 52, INK, pad=4)
        it.alpha_composite(txt, (RW - 28 - 78 - 24 - txt.width, (RH - txt.height) // 2))
        y = place(c, it, 540, y, sh=True) + 16
    y += 20
    place(c, pill(hstack([T("wegweiser-news.de/fa", la("Bold", 46), WHITE, pad=4), emoji("🔗", 50)], 14), RED, 40, 16), 540, y, sh=True, rot=-1)
    return c

# ======================= Pass – 3 Fehler (5 Jahre, noch kein Pass) =======================
def c_pass_3_fehler():
    c = background([(540, 820, 430, RED, 50), (860, 1420, 320, GOLD, 45), (200, 560, 280, BLUE, 60)])
    frame(c, "پاس آلمانی", handle="@wegweiser_farsi")
    y = 296
    y = place(c, F("۵ ساله آلمانی ولی", "Black", 960, 100, WHITE), 540, y) - 8
    y = place(c, F("هنوز پاسپورت نگرفتی؟", "Black", 960, 100, WHITE), 540, y) - 2
    y = place(c, F("این ۳ اشتباه رو نکن!", "Black", 960, 96, GOLD), 540, y, sh=True) + 24
    iy = y
    place(c, passport(220), 300, iy, sh=True, rot=6)
    place(c, circle_badge(160, WHITE, T("3", la("Black", 104), RED, pad=2), ring=GOLD), 700, iy + 80, sh=True, anchor="mid")
    place(c, circle_badge(120, WHITE, emoji("❌", 64), ring=RED), 860, iy + 230, sh=True, anchor="mid")
    y = iy + 330
    LIGHT_R = (236, 64, 58)
    rows = [("فقط اقامت قانونی حسابه", "Duldung zählt nicht"),
            ("A2 کافی نیست", "mind. B1 + Einbürgerungstest"),
            ("با این اقامت‌ها مستقیم نمیشه", "§ 25 Abs. 3 · § 24 · Studium")]
    for main, sub in rows:
        card = Image.new("RGBA", (940, 150), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
        cd.rounded_rectangle((0, 0, 939, 149), 38, fill=(248, 246, 240))
        inner = Image.new("RGBA", (44, 44), (0, 0, 0, 0)); xd = ImageDraw.Draw(inner)
        xd.line((4, 4, 40, 40), fill=WHITE, width=11); xd.line((40, 4, 4, 40), fill=WHITE, width=11)
        b = circle_badge(100, LIGHT_R, inner); card.alpha_composite(b, (940 - 28 - 100, 25))
        m = F(main, "Black", 740, 52, INK, pad=2); card.alpha_composite(m, (790 - m.width, 12))
        sb = F(sub, "SemiBold", 740, 38, (70, 86, 110), latin=True, pad=2); card.alpha_composite(sb, (790 - sb.width, 88))
        y = place(c, card, 540, y, sh=True) + 16
    y += 16
    place(c, pill(hstack([T("§ 10 StAG", la("Black", 50), WHITE, pad=4), F("منبع:", "Black", 300, 50, WHITE, pad=4)], 16), RED, 44, 16), 540, y, sh=True, rot=-1)
    return c

# ======================= Pass ohne Heimatpass (Identitätsnachweis in Stufen) =======================
def c_pass_ohne_heimatpass():
    c = background([(540, 820, 430, BLUE, 55), (860, 1420, 320, GOLD, 45), (200, 560, 280, GREEN, 50)])
    frame(c, "پاس آلمانی", handle="@wegweiser_farsi")
    y = 296
    y = place(c, F("پاسپورت کشورت رو نداری؟", "Black", 960, 96, WHITE), 540, y) - 6
    y = place(c, F("بازم می‌تونی پاس بگیری!", "Black", 960, 96, GOLD), 540, y, sh=True) + 24
    iy = y
    place(c, passport(200), 300, iy, sh=True, rot=6)
    place(c, circle_badge(150, WHITE, emoji("🪪", 90), ring=GOLD), 690, iy + 80, sh=True, anchor="mid")
    place(c, circle_badge(120, WHITE, emoji("✅", 64), ring=GREEN), 850, iy + 220, sh=True, anchor="mid")
    y = iy + 300
    y = place(c, pill(F("۴ مرحله برای اثبات هویت", "Black", 860, 56, INK, pad=4), GOLD, 44, 16), 540, y, sh=True) + 26
    rows = [("۱", "پاسپورت یا کارت ملی", "Pass / ID-Karte"),
            ("۲", "مدارک رسمی دیگه", "Geburtsurkunde · Führerschein"),
            ("۳", "مدارک غیررسمی", "Zeugnis · Heiratsurkunde"),
            ("۴", "شاهد و حرف خودت", "Zeugen · eigene Angaben")]
    RW, RH = 940, 132
    for n, fa_t, de_t in rows:
        it = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); d = ImageDraw.Draw(it)
        d.rounded_rectangle((0, 0, RW - 1, RH - 1), 34, fill=(248, 246, 240))
        num = circle_badge(80, GOLD, F(n, "Black", 60, 52, INK, pad=2))
        it.alpha_composite(num, (RW - 28 - 80, (RH - 80) // 2))
        m = F(fa_t, "Black", 700, 50, INK, pad=2); it.alpha_composite(m, (RW - 28 - 80 - 22 - m.width, 10))
        sb = F(de_t, "SemiBold", 700, 34, (70, 86, 110), latin=True, pad=2); it.alpha_composite(sb, (RW - 28 - 80 - 22 - sb.width, 76))
        y = place(c, it, 540, y, sh=True) + 10
    y += 2
    place(c, pill(hstack([T("§ 10 StAG · BVerwG 1 C 36.19", la("Black", 40), WHITE, pad=4), F("منبع:", "Black", 300, 40, WHITE, pad=4)], 14), RED, 40, 14), 540, y, sh=True, rot=-1)
    return c

# ======================= Duldung – 4 Arten (§ 60a–60d) =======================
def c_duldung_4_arten():
    c = background([(540, 820, 430, GREEN, 45), (860, 1420, 320, GOLD, 45), (200, 560, 280, RED, 50)])
    frame(c, "دولدونگ", handle="@wegweiser_farsi")
    y = 296
    y = place(c, F("دولدونگ داری؟", "Black", 960, 120, WHITE), 540, y) - 6
    y = place(c, F("۳ تا از ۴ نوعش راه اقامت داره!", "Black", 920, 84, GOLD), 540, y, sh=True) + 40
    iy = y
    place(c, circle_badge(170, WHITE, F("۴", "Black", 120, 120, INK, pad=2), ring=GOLD), 540, iy + 95, sh=True, anchor="mid")
    place(c, circle_badge(130, GREEN, emoji("🪪", 74), ring=WHITE), 290, iy + 95, sh=True, anchor="mid")
    place(c, circle_badge(130, WHITE, emoji("📄", 74), ring=GOLD), 790, iy + 95, sh=True, anchor="mid")
    y = iy + 230
    LIGHT_R = (236, 64, 58)
    def xmark():
        inner = Image.new("RGBA", (40, 40), (0, 0, 0, 0)); xd = ImageDraw.Draw(inner)
        xd.line((4, 4, 36, 36), fill=WHITE, width=10); xd.line((36, 4, 4, 36), fill=WHITE, width=10)
        return circle_badge(84, LIGHT_R, inner)
    rows = [(True, "§ 60a", "دولدونگ معمولی", "6 Jahre (mit Kind 4) → § 25b"),
            (False, "§ 60b", "هویت نامشخص", "keine Arbeit · Zeit zählt nicht"),
            (True, "§ 60c", "دولدونگ آموزشی", "Ausbildung + Arbeit → § 19d"),
            (True, "§ 60d", "دولدونگ کاری", "30 Monate → § 25b Abs. 6")]
    RW, RH = 940, 140
    for ok, para, fa_t, de_t in rows:
        it = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); d = ImageDraw.Draw(it)
        d.rounded_rectangle((0, 0, RW - 1, RH - 1), 34, fill=(248, 246, 240))
        b = check_badge(84) if ok else xmark()
        it.alpha_composite(b, (RW - 26 - 84, (RH - 84) // 2))
        m = F(fa_t, "Black", 470, 52, INK, pad=2); it.alpha_composite(m, (RW - 26 - 84 - 22 - m.width, 12))
        sb = F(de_t, "SemiBold", 600, 34, (70, 86, 110), latin=True, pad=2); it.alpha_composite(sb, (RW - 26 - 84 - 22 - sb.width, 84))
        pp = pill(T(para, la("Black", 50), INK if ok else WHITE, pad=2), GOLD if ok else LIGHT_R, 22, 8, r=22)
        it.alpha_composite(pp, (24, 18))
        y = place(c, it, 540, y, sh=True) + 20
    y += 24
    place(c, pill(hstack([T("§§ 60a–60d AufenthG", la("Black", 44), WHITE, pad=4), F("منبع:", "Black", 300, 44, WHITE, pad=4)], 14), RED, 40, 14), 540, y, sh=True, rot=-1)
    return c

# ======================= Strom + Benzin 2027 =======================
def c_strom_benzin_2027():
    c = background([(540, 820, 430, GOLD, 45), (860, 1420, 320, GREEN, 45), (200, 560, 280, RED, 50)])
    frame(c, "۲۰۲۷", handle="@wegweiser_farsi")
    y = 296
    y = place(c, F("۲۰۲۷ برق ارزون میشه", "Black", 960, 108, WHITE), 540, y) - 6
    y = place(c, F("بنزین چی؟", "Black", 960, 120, GOLD), 540, y, sh=True) + 34
    iy = y
    place(c, circle_badge(220, WHITE, emoji("⚡", 140), ring=GOLD), 330, iy + 115, sh=True, anchor="mid")
    place(c, circle_badge(220, RED, emoji("⛽", 140), ring=WHITE), 750, iy + 115, sh=True, anchor="mid")
    place(c, circle_badge(120, WHITE, emoji("💶", 70), ring=GREEN), 540, iy + 200, sh=True, anchor="mid")
    y = iy + 290
    LIGHT_R = (236, 64, 58)
    def xmark():
        inner = Image.new("RGBA", (40, 40), (0, 0, 0, 0)); xd = ImageDraw.Draw(inner)
        xd.line((4, 4, 36, 36), fill=WHITE, width=10); xd.line((36, 4, 4, 36), fill=WHITE, width=10)
        return circle_badge(84, LIGHT_R, inner)
    rows = [(check_badge(84), "برق: مالیات کم میشه", "≈ 2 ct / kWh", GREEN),
            (check_badge(84), "بنزین: سقف قیمت میاد", "Spritpreisdeckel", GOLD),
            (xmark(), "تخفیف بنزین تموم میشه", "Tankrabatt ≈ 17 ct", LIGHT_R)]
    RW, RH = 940, 140
    for b, fa_t, de_t, col in rows:
        it = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); d = ImageDraw.Draw(it)
        d.rounded_rectangle((0, 0, RW - 1, RH - 1), 34, fill=(248, 246, 240))
        it.alpha_composite(b, (RW - 26 - 84, (RH - 84) // 2))
        m = F(fa_t, "Black", 700, 52, INK, pad=2); it.alpha_composite(m, (RW - 26 - 84 - 22 - m.width, 12))
        sb = F(de_t, "SemiBold", 700, 38, (70, 86, 110), latin=True, pad=2); it.alpha_composite(sb, (RW - 26 - 84 - 22 - sb.width, 82))
        y = place(c, it, 540, y, sh=True) + 20
    y += 16
    y = place(c, pill(F("قیمت برقت رو چک کن!", "Black", 860, 58, INK, pad=4), GOLD, 44, 16), 540, y, sh=True, rot=-1) + 24
    place(c, pill(hstack([T("Bundesregierung", la("Black", 44), WHITE, pad=4), F("منبع:", "Black", 300, 44, WHITE, pad=4)], 14), RED, 40, 14), 540, y, sh=True, rot=1)
    return c

# ======================= Nebenkosten-Nachzahlung – Jobcenter/Sozialamt =======================
def nk_bill(w):
    h = int(w * 1.0); k = 2; s = Image.new("RGBA", (w * k, h * k), (0, 0, 0, 0)); d = ImageDraw.Draw(s)
    W2, H2 = w * k, h * k
    d.rounded_rectangle((0, 0, W2 - 1, H2 - 1), 22 * k, fill=(250, 249, 244))
    t = T("Nebenkosten-", la("Black", int(H2 * 0.08)), (60, 66, 80), pad=0); s.alpha_composite(t, (int(W2 * 0.08), int(H2 * 0.07)))
    t = T("abrechnung", la("Black", int(H2 * 0.08)), (60, 66, 80), pad=0); s.alpha_composite(t, (int(W2 * 0.08), int(H2 * 0.17)))
    d.line((int(W2 * 0.08), int(H2 * 0.3), int(W2 * 0.92), int(H2 * 0.3)), fill=(210, 206, 196), width=3 * k)
    for i, f in enumerate([0.84, 0.7, 0.78, 0.55]):
        y = int(H2 * (0.38 + i * 0.09)); d.rounded_rectangle((int(W2 * 0.08), y, int(W2 * f), y + 12 * k), 6 * k, fill=(224, 222, 214))
    t = T("Nachzahlung: ? €", la("Black", int(H2 * 0.085)), RED, pad=0); s.alpha_composite(t, (int(W2 * 0.08), int(H2 * 0.8)))
    return s.resize((w, h), Image.LANCZOS)

def c_nachzahlung_jobcenter():
    c = background([(540, 800, 430, GOLD, 45), (860, 1400, 320, RED, 45), (200, 1420, 300, BLUE, 60)])
    frame(c, "قبض Nachzahlung", handle="@wegweiser_farsi")
    y = 296
    y = place(c, F("قبض Nachzahlung اومده؟", "Black", 960, 96, WHITE), 540, y) - 6
    y = place(c, F("صبر کن! شاید لازم نباشه خودت بدی", "Black", 980, 70, GOLD), 540, y, sh=True) + 26
    iy = y
    place(c, nk_bill(320), 470, iy, sh=True, rot=-5)
    place(c, circle_badge(170, WHITE, emoji("🏛️", 100), ring=GOLD), 820, iy + 150, sh=True, anchor="mid")
    place(c, coin(70), 190, iy + 120, sh=True, anchor="mid")
    y = iy + 365
    rows = [("Jobcenter", "زیر سن بازنشستگی", GOLD), ("Sozialamt", "بازنشسته", GOLD), ("Wohngeld", "می‌گیری؟ باز هم می‌تونی", GREEN)]
    RW, RH = 940, 112
    for de_t, fa_t, col in rows:
        it = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); d = ImageDraw.Draw(it)
        d.rounded_rectangle((0, 0, RW - 1, RH - 1), 32, fill=(248, 246, 240))
        b = check_badge(72, GREEN); it.alpha_composite(b, (RW - 24 - 72, (RH - 72) // 2))
        m = F(fa_t, "Black", 480, 48, INK, pad=2); it.alpha_composite(m, (RW - 24 - 72 - 20 - m.width, (RH - m.height) // 2))
        dp = pill(T(de_t, la("Black", 40), INK, pad=2), col, 22, 8, r=22); it.alpha_composite(dp, (24, (RH - dp.height) // 2))
        y = place(c, it, 540, y, sh=True) + 16
    y = place(c, F("حتی اگه ازشون پول نمی‌گیری!", "Black", 940, 54, WHITE), 540, y + 2) + 12
    y = place(c, pill(F("همون ماهی که قبض رسید درخواست بده", "Black", 880, 52, WHITE, pad=4), RED, 40, 16), 540, y, sh=True, rot=-1) + 18
    place(c, pill(T("§ 22 SGB II  ·  § 35 SGB XII", la("Bold", 36), INK, pad=4), GOLD, 30, 10), 540, y, sh=True, rot=1)
    return c

# ======================= § 36 – Eltern / Familiennachzug =======================
def c_36_eltern():
    c = background([(540, 880, 440, BLUE, 55), (860, 420, 300, GOLD, 50), (220, 1420, 320, GREEN, 45)])
    frame(c, "آوردن پدر و مادر", handle="@wegweiser_farsi")
    y = 300
    fam = hstack([emoji("👵", 104), emoji("👴", 104)], 16)
    y = place(c, fam, 540, y, sh=True) + 4
    y = place(c, F("پدر و مادرت رو بیاری آلمان؟", "Black", 960, 96, WHITE), 540, y) + 2
    y = place(c, F("سه تا راه قانونی", "Black", 960, 110, GOLD), 540, y, sh=True) + 26
    card = rcard(540, "§ 36 AufenthG")
    place(c, card, 540, y, sh=True, rot=-3)
    y += int(540 * 0.63) + 56
    RW, RH = 920, 112
    rows = [("۱", "والدینِ بچه‌ی پناهنده‌ی زیر ۱۸", "Abs. 1"),
            ("۲", "والدینِ متخصص‌ها", "Abs. 3"),
            ("۳", "بقیه فقط در سختی شدید", "Abs. 2")]
    for n, fa_t, de_t in rows:
        it = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); d = ImageDraw.Draw(it)
        d.rounded_rectangle((0, 0, RW - 1, RH - 1), 30, fill=WHITE)
        num = circle_badge(70, GOLD, F(n, "Black", 52, 46, INK, pad=2))
        it.alpha_composite(num, (RW - 24 - 70, (RH - 70) // 2))
        txt = F(fa_t, "Black", 600, 46, INK, pad=4)
        it.alpha_composite(txt, (RW - 24 - 70 - 20 - txt.width, (RH - txt.height) // 2))
        de = T(de_t, la("Bold", 36), (70, 90, 120), pad=4)
        it.alpha_composite(de, (30, (RH - de.height) // 2))
        y = place(c, it, 540, y, sh=True) + 16
    y += 18
    place(c, pill(F("خرج زندگی و بیمه باید تأمین باشه", "Black", 860, 50, WHITE, pad=4), RED, 40, 16), 540, y, sh=True, rot=-1)
    return c

# ======================= Niederlassung ohne B1 – Krankheit/Behinderung (§ 9 Abs. 2) =======================
def c_behinderung_daimi():
    c = background([(540, 860, 440, GREEN, 45), (860, 420, 300, GOLD, 50), (200, 1420, 320, BLUE, 60)])
    frame(c, "اقامت دائم", handle="@wegweiser_farsi")
    y = 300
    y = place(c, F("بیماری یا معلولیت داری؟", "Black", 960, 104, WHITE), 540, y) - 6
    y = place(c, F("اقامت دائم بدون B1 و تست!", "Black", 960, 96, GOLD), 540, y, sh=True) + 34
    iy = y
    place(c, rcard(460, "§ 9 AufenthG"), 540, iy, sh=True, rot=-3)
    place(c, circle_badge(150, WHITE, emoji("🩺", 86), ring=GOLD), 230, iy + 250, sh=True, anchor="mid")
    place(c, circle_badge(150, BLUE, emoji("♿", 86), ring=WHITE), 860, iy + 40, sh=True, anchor="mid")
    y = iy + int(460 * 0.63) + 60
    LIGHT_R = (236, 64, 58)
    def xmark():
        inner = Image.new("RGBA", (40, 40), (0, 0, 0, 0)); xd = ImageDraw.Draw(inner)
        xd.line((4, 4, 36, 36), fill=WHITE, width=10); xd.line((36, 4, 4, 36), fill=WHITE, width=10)
        return circle_badge(80, LIGHT_R, inner)
    rows = [(xmark(), "مدرک B1 لازم نیست", "kein B1"),
            (xmark(), "تست لازم نیست", "kein Test"),
            (check_badge(80), "اقامت انسانی هم", "§ 26 Abs. 4")]
    RW, RH = 920, 112
    for b, fa_t, de_t in rows:
        it = Image.new("RGBA", (RW, RH), (0, 0, 0, 0)); d = ImageDraw.Draw(it)
        d.rounded_rectangle((0, 0, RW - 1, RH - 1), 30, fill=(248, 246, 240))
        it.alpha_composite(b, (RW - 24 - 80, (RH - 80) // 2))
        txt = F(fa_t, "Black", 520, 50, INK, pad=4)
        it.alpha_composite(txt, (RW - 24 - 80 - 20 - txt.width, (RH - txt.height) // 2))
        de = T(de_t, la("Bold", 36), (70, 90, 120), pad=4)
        it.alpha_composite(de, (30, (RH - de.height) // 2))
        y = place(c, it, 540, y, sh=True) + 16
    y += 14
    y = place(c, pill(hstack([emoji("📄", 52), F("گواهی پزشک یادت نره!", "Black", 760, 54, INK, pad=4)], 14), GOLD, 40, 14), 540, y, sh=True, rot=-1) + 18
    place(c, pill(hstack([T("§ 9 Abs. 2 AufenthG", la("Black", 40), WHITE, pad=4), F("منبع:", "Black", 300, 40, WHITE, pad=4)], 14), RED, 36, 12), 540, y, sh=True, rot=1)
    return c

JOBS = {
    "Wegweiser-Behinderung-Daimi": c_behinderung_daimi,
    "Wegweiser-Nachzahlung-Jobcenter": c_nachzahlung_jobcenter,
    "Wegweiser-Strom-Benzin-2027": c_strom_benzin_2027,
    "Wegweiser-Duldung-4-Arten": c_duldung_4_arten,
    "Wegweiser-Pass-ohne-Heimatpass": c_pass_ohne_heimatpass,
    "Wegweiser-Pass-3-Fehler": c_pass_3_fehler,
    "Wegweiser-Check-Promo": c_check_promo,
    "Wegweiser-Weihnachtsgeld-Jobcenter": c_weihnachtsgeld_jobcenter,
    "Wegweiser-Januar-2027": c_januar_2027,
    "Wegweiser-25a": c_25a,
    "Wegweiser-25b": c_25b,
    "Wegweiser-Schwarzarbeit": c_schwarzarbeit,
    "Wegweiser-Krankschreibung": c_krankschreibung,
    "Wegweiser-Inkasso": c_inkasso,
    "Wegweiser-Pass-Abgelehnt": c_pass_abgelehnt,
    "Wegweiser-7-Familiennachzug": c_7_familiennachzug,
    "Wegweiser-Jobcenter-5-Fehler": c_jobcenter_5_fehler,
    "Wegweiser-Minijob-Rechte": c_minijob_rechte,
    "Wegweiser-Hinzuverdienst": c_hinzuverdienst,
    "Wegweiser-30-Ehegatte": c_30_ehegatte,
    "Wegweiser-36-Eltern": c_36_eltern,
    "Wegweiser-5-Briefe": c_5_briefe,
    "Wegweiser-Siasi": c_siasi,
    "Wegweiser-Nebenkostenabrechnung": c_nebenkosten,
    "Wegweiser-Rundfunkbeitrag-Befreiung": c_rundfunk,
    "Wegweiser-31-Dezember": c_31_dez,
    "Wegweiser-App-Promo": c_app_promo_rechner,
    "Wegweiser-Wohngeld": c_wohngeld,
    "Wegweiser-Heizkosten": c_heizkosten,
    "Wegweiser-Business-Eintrag": c_business_eintrag,
    "Wegweiser-BAMF-Heimatreise": c_bamf_heimatreise,
    "Wegweiser-Pass-Farben": c_pass_farben,
    "Wegweiser-25-2-Genf-Subsidiaer": c_25_2_genf,
    "Wegweiser-25-Arten": c_25_arten,
    "Wegweiser-Untaetigkeitsklage": c_untaetigkeit,
    "Wegweiser-Schwanger-Hilfe": c_schwanger,
    "Wegweiser-16c-Selbststaendig": c_16c,
    "Wegweiser-Umzug-Duldung": c_umzug_duldung,
    "Wegweiser-25-5": c_25_5,
    "Wegweiser-Fiktion": c_fiktion,
    "Wegweiser-DTZ-B1-neu": c_dtz_b1_neu,
    "Wegweiser-Chancenkarte": c_chancenkarte,
    "Wegweiser-Steuer2022": c_steuer2022,
    "Wegweiser-Pass-Jahre": c_pass_jahre,
    "Wegweiser-2027-Aenderungen": c_2027,
    "Wegweiser-Familiennachzug": c_familie,
    "Wegweiser-22-23": c_22_23,
    "Wegweiser-5-Komak": c_5_komak,
    "Wegweiser-Besuchsvisum": c_besuch,
    "Wegweiser-Beschaeftigungsduldung": c_beschaeft,
    "Wegweiser-Karte": c_karte,
    "Wegweiser-25-2": c_25_2,
    "Wegweiser-Aufenthalt-25-5-a-b": c_25_5ab,
    "Wegweiser-25-3": c_25_3,
}

if __name__ == "__main__":
    only = sys.argv[1:]
    for k, f in JOBS.items():
        if only and k not in only: continue
        f().convert("RGB").save(OUT + f"cover-{k}.jpg", quality=93)
        print("ok", k)
