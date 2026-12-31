"""Kurdish stories 31.12.2026 (support / quiz / teaser). Look of story_k3.py, new handle + compass logo (kbase)."""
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

# 1) support request (angle: a promise for 2027 - don't leave a newcomer alone)
story2("ساڵی نوێ پیرۆز", [
 fitT("بەڵێنێک بۆ ٢٠٢٧", 88, 980, GREEN),
 para("ئەمساڵ پێکەوە وەڵامی سەدان پرسیارمان دایەوە دەربارەی ئیقامە، Jobcenter و نامە فەرمییەکان. هەموو ڕۆژێک کاتژمێر ١٦ یش ڤیدیۆیەکی نوێت بۆ دادەنێین.", 44),
 para("ئەگەر دەتەوێت بەردەوام بین، یارمەتیمان بدە:", 44),
 kchip("فۆڵۆ بکە تا هیچت لەدەست نەچێت", KRED, W_, 50),
 kchip("لایک بکە تا بگاتە کەسانی تر", KRED, W_, 50),
 kchip("پەیجەکە بۆ هاوڕێیەک بنێرە", GREEN, W_, 50),
 para("کەسێک کە تازە هاتووەتە ئەڵمانیا و هێشتا ڕێگاکان نازانێت. بە تەنها جێی مەهێڵە.", 44),
 T("ساڵێکی پڕ لە هەواڵی خۆش", 54, INK),
], f"{O}/ku-1.jpg", gap=26, top=240)

# 2) quiz: par. 25b Abs. 1 S. 2 Nr. 1 AufenthG - 6 years, 4 with a minor child in the household (PLAYBOOK par. 6, wissen.html 25b card)
story2("پرسیاری ئەمڕۆ", [
 T("تۆ دەزانیت؟", 104, KRED),
 kchip("§ 25b AufenthG", GREEN, W_, 56, latin=True),
 para("بۆ ئەم ئیقامەیە، ئەگەر منداڵێکی بچووکت لەگەڵ بژی، چەند ساڵ مانەوە لە ئەڵمانیا پێویستە؟", 54, INK, maxw=950),
 para("زۆر خێزان ئەم مافە نازانن!", 40),
 T("وەڵامەکەت لە کویزەکەدا هەڵبژێرە!", 42, MUTED, "Bold"),
 gap_box(340),
 lat("Quelle: § 25b Abs. 1 S. 2 Nr. 1 AufenthG", 30),
], f"{O}/ku-2.jpg", gap=36, top=270)

# 3) teaser of today's 16:00 reel (Kurdi-Stromzaehler-31-12) + question box space
story2("ڤیدیۆی ئەمڕۆ", [
 kchip("ئەمڕۆ کاتژمێر ١٦:٠٠", KRED, W_, 58),
 fitT("پێش نیوەشەو", 88, 980, GREEN),
 para("وێنەی کۆنتەری کارەبا بگرە", 78, INK),
 para("بۆچی ئەمڕۆ گرنگە و لە ٢٠٢٧ دا چی لە پسوولەی کارەباکەت دەگۆڕێت؟ کاتژمێر ١٦ هەمووی پێت دەڵێین.", 48),
 T("پرسیارەکەت لێرە بنووسە", 50, KRED, "Bold"),
 gap_box(300),
], f"{O}/ku-3.jpg", gap=36, top=262)
