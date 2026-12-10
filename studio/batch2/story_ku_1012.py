"""Kurdish stories 10.12.2026 (support / quiz / teaser). Look of story_k3.py, new handle + compass logo (kbase)."""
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

# 1) support request (angle: "did a video ever help you? this is how to say thanks")
story2("لە ئێمەوە", [
 fitT("ڤیدیۆیەکمان سوودی پێ گەیاندیت؟", 72, 980, GREEN),
 para("ئەگەر تەنانەت یەک ڤیدیۆمان کێشەیەکی بۆ چارەسەر کردبیت، سوپاسکردنی زۆر سادەیە:", 45),
 kchip("فۆڵۆ بکە", KRED, W_, 60),
 kchip("لایک بکە", KRED, W_, 60),
 kchip("بینێرە بۆ کەسێک کە پێویستیەتی", GREEN, W_, 54),
 para("هەر لایک و هەر ناردنێک وا دەکات ئەم زانیارییانە بگەنە کوردی زیاتر لە ئەڵمانیا.", 45),
 T("دەستت خۆش کە لەگەڵمانیت", 56, INK),
], f"{O}/ku-1.jpg", gap=26, top=240)

# 2) quiz: Schengen visit visa max 90 days in 180 (PLAYBOOK par.6, wissen.html Besuchsvisum)
story2("پرسیاری ئەمڕۆ", [
 T("تۆ دەزانیت؟", 104, KRED),
 kchip("Besuchsvisum", GREEN, W_, 56, latin=True),
 para("بە ڤیزای سەردان، میوانەکەت زۆرترین چەند ڕۆژ دەتوانێت لە ئەڵمانیا بمێنێتەوە؟", 56, INK, maxw=950),
 T("وەڵامەکەت لە کویزەکەدا هەڵبژێرە!", 42, MUTED, "Bold"),
 gap_box(400),
 lat("Quelle: Schengen-Visum, 90 Tage je 180 Tage", 30),
], f"{O}/ku-2.jpg", gap=38, top=270)

# 3) teaser of today's 16:00 reel (Kurdi-7-Familiennachzug) + space for question box
story2("ڤیدیۆی ئەمڕۆ", [
 kchip("ئەمڕۆ کاتژمێر ١٦:٠٠", KRED, W_, 58),
 kchip("Familiennachzug", SUN, INK, 56, latin=True),
 fitT("دەتەوێت خێزانەکەت بهێنیت؟", 84, 980, GREEN),
 fitT("بەم ٧ ئیقامەیە ناتوانیت!", 84, 980, INK),
 para("هاوسەر و منداڵ، کام ئیقامە ڕێگای پێ نادات؟ ژمارە ٧ زۆر کەس بە هەڵە تێی دەگەن.", 48),
 T("پرسیارەکەت لێرە بنووسە", 50, KRED, "Bold"),
 gap_box(300),
], f"{O}/ku-3.jpg", gap=36, top=262)
