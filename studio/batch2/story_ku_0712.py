"""Kurdish stories 07.12.2026 (support / quiz / teaser). Look of story_k3.py, new handle + compass logo (kbase)."""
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

# 1) support request (angle: free info, three small things cost you nothing)
story2("لە ئێمەوە", [
 fitT("زانیاریی بەخۆڕایی، بە یارمەتیی تۆ", 72, 980, GREEN),
 para("هەموو ڕۆژێک کاتژمێر ١٦ ڤیدیۆیەک بە سەرچاوەی فەرمی دادەنێین، بەخۆڕایی. تەنها سێ کاری بچووکت لێ داوا دەکەین:", 45),
 kchip("١. فۆڵۆ بکە", KRED, W_, 60),
 kchip("٢. لایک بکە", KRED, W_, 60),
 kchip("٣. بۆ هاوڕێیەک بینێرە", GREEN, W_, 60),
 para("هاوڕێیەک کە نامەیەکی فەرمی بۆ هاتووە و نازانێت چی بکات، لەوانەیە وەڵامەکەی لەم ڤیدیۆیەدا بێت.", 45),
 T("سوپاس کە لەگەڵمانیت", 56, INK),
], f"{O}/ku-1.jpg", gap=26, top=240)

# 2) quiz: Mindestlohn 14.60 EUR from 01.01.2027 (laws/updates-2026-12-02 #16, PLAYBOOK new facts)
story2("پرسیاری ئەمڕۆ", [
 T("تۆ دەزانیت؟", 104, KRED),
 kchip("Mindestlohn 2027", GREEN, W_, 56, latin=True),
 para("لە جانیوەری ٢٠٢٧ەوە کەمترین مووچە بۆ هەر کاتژمێرێک کار دەبێتە چەند؟", 56, INK, maxw=950),
 T("وەڵامەکەت لە کویزەکەدا هەڵبژێرە!", 42, MUTED, "Bold"),
 gap_box(400),
 lat("Quelle: Mindestlohn ab 01.01.2027", 30),
], f"{O}/ku-2.jpg", gap=38, top=270)

# 3) teaser of today's 16:00 reel (Kurdi-Minijob-Rechte) + space for question box
story2("ڤیدیۆی ئەمڕۆ", [
 kchip("ئەمڕۆ کاتژمێر ١٦:٠٠", KRED, W_, 58),
 kchip("Minijob", SUN, INK, 56, latin=True),
 fitT("کاری بچووکت هەیە؟", 88, 980, GREEN),
 fitT("ئەمانە مافی خۆتن!", 84, 980, INK),
 para("پشووی بە مووچە، پارەی کاتی نەخۆشی و ڕۆژانی پشووی فەرمی. ئەمڕۆ دەڵێین چۆن.", 48),
 T("پرسیارەکەت لێرە بنووسە", 50, KRED, "Bold"),
 gap_box(300),
], f"{O}/ku-3.jpg", gap=36, top=262)
