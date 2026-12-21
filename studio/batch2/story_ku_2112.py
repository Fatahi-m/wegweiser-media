"""Kurdish stories 21.12.2026 (support / quiz / teaser). Look of story_k3.py, new handle + compass logo (kbase)."""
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

# 1) support request (angle: one second for you, a lot for us)
story2("داوایەکی بچووک", [
 fitT("تەنها چرکەیەک", 84, 980, GREEN),
 para("هەموو ڕۆژێک کاتژمێر ١٦ ڤیدیۆیەکی نوێ دەربارەی ژیان لە ئەڵمانیا دادەنێین؛ بێ بەرامبەر و بە سەرچاوەوە.", 45),
 kchip("فۆڵۆ بکە", KRED, W_, 60),
 kchip("لایک بکە", KRED, W_, 60),
 kchip("بۆ هاوڕێیەک بنێرە کە پێویستی پێیەتی", GREEN, W_, 48),
 para("بۆ تۆ چرکەیەکە؛ بۆ ئێمە واتە زانیاریی دروست دەگاتە خەڵکی زیاتر.", 45),
 T("سوپاس بۆ پشتگیریت", 56, INK),
], f"{O}/ku-1.jpg", gap=26, top=240)

# 2) quiz: travel health insurance for Schengen visa, min. 30,000 EUR cover (Art. 15 Visakodex)
story2("پرسیاری ئەمڕۆ", [
 T("تۆ دەزانیت؟", 104, KRED),
 kchip("Reiseversicherung", GREEN, W_, 56, latin=True),
 para("بۆ ڤیزای سەردانی بنەماڵەکەت، بیمەی گەشت لانیکەم دەبێت چەند یۆرۆ تێچووی چارەسەر دابپۆشێت؟", 54, INK, maxw=950),
 T("وەڵامەکەت لە کویزەکەدا هەڵبژێرە!", 42, MUTED, "Bold"),
 gap_box(400),
 lat("Quelle: Art. 15 Visakodex (EG) 810/2009", 30),
], f"{O}/ku-2.jpg", gap=38, top=270)

# 3) teaser of today's 16:00 reel (Kurdi-Safar-2) + space for question box
story2("ڤیدیۆی ئەمڕۆ", [
 kchip("ئەمڕۆ کاتژمێر ١٦:٠٠", KRED, W_, 58),
 kchip("Duldung · Gestattung · 25.5 · 25b", SUN, INK, 44, latin=True),
 fitT("دەتوانیت سەفەر بکەیت؟", 92, 980, GREEN),
 fitT("پێش کڕینی بلیت بیبینە!", 78, 980, INK),
 para("کام ئیقامە ڕێگەی سەفەری هەیە و کامیان نا؟ ئەمڕۆ پێت دەڵێین.", 48),
 T("پرسیارەکەت لێرە بنووسە", 50, KRED, "Bold"),
 gap_box(300),
], f"{O}/ku-3.jpg", gap=36, top=262)
