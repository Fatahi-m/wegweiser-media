"""Kurdish stories 17.12.2026 (support / quiz / teaser). Look of story_k3.py, new handle + compass logo (kbase)."""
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

# 1) support request (angle: end of year - the best small gift for a friend new in Germany is correct info)
story2("لە ئێمەوە", [
 fitT("دیارییەکی بچووک", 80, 980, GREEN),
 para("کۆتایی ساڵە. هاوڕێیەکی تازەهاتووت هەیە کە هێشتا لە نامە و فەرمانگەکان سەری لێ شێواوە؟", 45),
 kchip("ئەم پەیجەی بۆ بنێرە", GREEN, W_, 56),
 kchip("فۆڵۆ بکە", KRED, W_, 60),
 kchip("لایک بکە", KRED, W_, 60),
 para("زانیاریی دروست، لە کاتی خۆیدا و بێ بەرامبەر. بە فۆڵۆ و لایکی ئێوە دەگاتە خەڵکی زیاتر.", 45),
 T("سوپاس کە لەگەڵمانیت", 56, INK),
], f"{O}/ku-1.jpg", gap=26, top=240)

# 2) quiz: Kündigungsschutzklage within 3 weeks (par. 4 KSchG; queue reel Kurdi-Krankschreibung)
story2("پرسیاری ئەمڕۆ", [
 T("تۆ دەزانیت؟", 104, KRED),
 kchip("Kündigungsschutzklage", GREEN, W_, 52, latin=True),
 para("نامەی دەرکردن لە کار هات و پێت وایە ناڕەوایە. چەند کاتت هەیە بۆ سکاڵا لە دادگای کار؟", 56, INK, maxw=950),
 T("وەڵامەکەت لە کویزەکەدا هەڵبژێرە!", 42, MUTED, "Bold"),
 gap_box(400),
 lat("Quelle: § 4 KSchG", 30),
], f"{O}/ku-2.jpg", gap=38, top=270)

# 3) teaser of today's 16:00 reel (Kurdi-Inkasso) + space for question box
story2("ڤیدیۆی ئەمڕۆ", [
 kchip("ئەمڕۆ کاتژمێر ١٦:٠٠", KRED, W_, 58),
 kchip("Inkasso", SUN, INK, 60, latin=True),
 fitT("نامەی قەرز هات؟", 96, 980, GREEN),
 fitT("یەک یۆرۆ مەدە!", 84, 980, INK),
 para("پێش پارەدان ئەم ٥ خاڵە بپشکنە. ئەمڕۆ هەموویانت پێ دەڵێین.", 48),
 T("پرسیارەکەت لێرە بنووسە", 50, KRED, "Bold"),
 gap_box(300),
], f"{O}/ku-3.jpg", gap=36, top=262)
