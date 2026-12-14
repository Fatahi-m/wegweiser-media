"""Kurdish stories 14.12.2026 (support / quiz / teaser). Look of story_k3.py, new handle + compass logo (kbase)."""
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

# 1) support request (angle: before 2027 a lot changes - who in your circle doesn't know yet?)
story2("لە ئێمەوە", [
 fitT("تا ٢٠٢٧ شتێکی ئەوتۆ نەماوە", 72, 980, GREEN),
 para("لە جانیوەرییەوە زۆر شت لە ئەڵمانیا دەگۆڕێت. بێگومان کەسێک دەناسیت کە هێشتا ئاگای لێ نییە.", 45),
 kchip("ئەم پەیجەی بۆ بنێرە", GREEN, W_, 56),
 kchip("فۆڵۆ بکە", KRED, W_, 60),
 kchip("لایک بکە", KRED, W_, 60),
 para("هەر لایک و هەر ناردنێک واتە خێزانێکی تریش لە کاتی خۆیدا ئاگادار دەبێت.", 45),
 T("سوپاس کە لەگەڵمانیت", 56, INK),
], f"{O}/ku-1.jpg", gap=26, top=240)

# 2) quiz: tenant notice period 3 months (par. 573c Abs. 1 BGB, PLAYBOOK par.6)
story2("پرسیاری ئەمڕۆ", [
 T("تۆ دەزانیت؟", 104, KRED),
 kchip("Kündigung", GREEN, W_, 56, latin=True),
 para("ئەگەر بتەوێت شوقەکەت بەجێ بهێڵیت، ماوەی ئاگادارکردنەوەی خاوەن خانوو چەندە؟", 56, INK, maxw=950),
 T("وەڵامەکەت لە کویزەکەدا هەڵبژێرە!", 42, MUTED, "Bold"),
 gap_box(400),
 lat("Quelle: § 573c Abs. 1 BGB", 30),
], f"{O}/ku-2.jpg", gap=38, top=270)

# 3) teaser of today's 16:00 reel (Kurdi-Kindergeld-2027) + space for question box
story2("ڤیدیۆی ئەمڕۆ", [
 kchip("ئەمڕۆ کاتژمێر ١٦:٠٠", KRED, W_, 58),
 kchip("Kindergeld 2027", SUN, INK, 56, latin=True),
 fitT("٣٠٠ یۆرۆ بۆنەس؟", 96, 980, GREEN),
 fitT("ڕاستە یان درۆ؟", 84, 980, INK),
 para("ئەم پەیامەت لە گرووپەکان بینیوە؟ ئەمڕۆ ڕاستییەکەیت پێ دەڵێین.", 48),
 T("پرسیارەکەت لێرە بنووسە", 50, KRED, "Bold"),
 gap_box(300),
], f"{O}/ku-3.jpg", gap=36, top=262)
