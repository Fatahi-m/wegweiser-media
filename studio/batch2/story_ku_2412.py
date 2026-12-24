"""Kurdish stories 24.12.2026 (support / quiz / teaser). Look of story_k3.py, new handle + compass logo (kbase)."""
import sys; _O = sys.argv[1] if len(sys.argv) > 1 else "../out"; sys.argv = [sys.argv[0]]
exec(open("story_k3.py").read().split("story(\"پەیامێک")[0])

def gap_box(h):
    return Image.new("RGBA", (10, h), (0, 0, 0, 0))

def lat(s, size=40, col=MUTED):
    return text_sprite(s, la("Bold", size), col)

def story2(head, items, out, gap=40, top=250, badge=True):
    bg = make_bg(); header(head).draw(bg, 30)
    y = top
    for im in items: bg.alpha_composite(im, ((W - im.width) // 2, y)); y += im.height + gap
    if badge:
        b = brand_badge(84); bg.alpha_composite(b, ((W - b.width) // 2, 1525))
    print(out, "content ends at", y - gap)
    bg.convert("RGB").save(out, quality=93)

O = _O

# 1) support request (angle: holiday messages - send the page to one more person)
story2("داوایەک لە تۆ", [
 fitT("پەیامێکی تریش بنێرە", 84, 980, GREEN),
 para("لەم ڕۆژانەی پشووەدا کە پەیام بۆ هاوڕێ و خزمەکانت دەنێریت، پەیجەکەمان بۆ یەکێکیان بنێرە کە تازە هاتووەتە ئەڵمانیا یان بە نامە و فەرمانگەکانەوە سەرگەردانە.", 44),
 kchip("پەیجەکە بۆ هاوڕێیەک بنێرە", GREEN, W_, 52),
 kchip("فۆڵۆ بکە", KRED, W_, 60),
 kchip("لایک بکە", KRED, W_, 60),
 para("هەر لایک و ناردنێک بە ئینستاگرام دەڵێت ئەم ڤیدیۆیە بەسوودە؛ بەم شێوەیە زانیاریی دروست دەگاتە ئەوانەی پێویستیان پێیەتی.", 44),
 T("سوپاس کە لەگەڵمانیت", 56, INK),
], f"{O}/ku-1.jpg", gap=26, top=240)

# 2) quiz: voluntary tax return 2022 deadline 31.12.2026 (par. 46 Abs. 2 Nr. 8 EStG, par. 169 Abs. 2 Nr. 2 AO)
story2("پرسیاری ئەمڕۆ", [
 T("تۆ دەزانیت؟", 104, KRED),
 kchip("Steuererklärung 2022", GREEN, W_, 56, latin=True),
 para("ئەگەر ناچار نەبوویت و دەتەوێت پارەی باجەکەت وەربگریتەوە، تا کەی کاتت هەیە؟", 54, INK, maxw=950),
 para("زۆر کەس پارەیان بۆ دەگەڕێتەوە و ئاگایان لێی نییە!", 40),
 T("وەڵامەکەت لە کویزەکەدا هەڵبژێرە!", 42, MUTED, "Bold"),
 gap_box(340),
 lat("Quelle: § 46 Abs. 2 Nr. 8 EStG, § 169 AO", 30),
], f"{O}/ku-2.jpg", gap=36, top=270)

# 3) teaser of today's 16:00 reel (Kurdi-25-5-Serie) + space for question box
story2("ڤیدیۆی ئەمڕۆ", [
 kchip("ئەمڕۆ کاتژمێر ١٦:٠٠", KRED, W_, 58),
 kchip("§ 25 Abs. 5 AufenthG", SUN, INK, 50, latin=True),
 fitT("لەسەر کارتەکەت نووسراوە؟", 88, 980, GREEN),
 fitT("واتای چییە و دواتر چی دەبێت؟", 70, 980, INK),
 para("ئەمڕۆ پێت دەڵێین ئەم ئیقامەیە چییە و ڕێگای ئیقامەی دائیمی چۆنە.", 48),
 T("پرسیارەکەت لێرە بنووسە", 50, KRED, "Bold"),
 gap_box(300),
], f"{O}/ku-3.jpg", gap=36, top=262)
