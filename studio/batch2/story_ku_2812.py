"""Kurdish stories 28.12.2026 (support / quiz / teaser). Look of story_k3.py, new handle + compass logo (kbase)."""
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

# 1) support request (angle: before the year ends - 3 small things)
story2("پێش کۆتایی ساڵ", [
 fitT("سێ کاری بچووک", 88, 980, GREEN),
 para("ئەمساڵ هەموو ڕۆژێک هەوڵمان دا زانیاریی دروست و نوێ دەربارەی ئیقامە، Jobcenter و ژیان لە ئەڵمانیا بۆت بهێنین. ئەگەر جارێک سوودی بۆت هەبووە، ئەم سێ کارەمان بۆ بکە:", 44),
 kchip("١. فۆڵۆ بکە", KRED, W_, 60),
 kchip("٢. لایکی ڤیدیۆکان بکە", KRED, W_, 56),
 kchip("٣. بۆ هاوڕێیەک بنێرە", GREEN, W_, 56),
 para("ئەو هاوڕێیەی کە تازە هاتووەتە ئەڵمانیا یان نامەیەکی فەرمی بەدەستەوەیە و نازانێت چی بکات.", 44),
 T("لە ٢٠٢٧ یش لەگەڵتین", 56, INK),
], f"{O}/ku-1.jpg", gap=26, top=240)

# 2) quiz: asylum-procedure (Gestattung) years count for NE par. 26 Abs. 4 (S. 3); Duldung years do not (PLAYBOOK par. 6)
story2("پرسیاری ئەمڕۆ", [
 T("تۆ دەزانیت؟", 104, KRED),
 kchip("§ 26 Abs. 4 AufenthG", GREEN, W_, 56, latin=True),
 para("بۆ ئیقامەی دائیمی، ئەو ساڵانەی کە Gestattung ت هەبوو (کاتی پرۆسەی پەنابەری) حیساب دەکرێن؟", 54, INK, maxw=950),
 para("زۆر کەس وا دەزانن لە سفرەوە دەست پێدەکەنەوە!", 40),
 T("وەڵامەکەت لە کویزەکەدا هەڵبژێرە!", 42, MUTED, "Bold"),
 gap_box(340),
 lat("Quelle: § 26 Abs. 4 S. 3 AufenthG", 30),
], f"{O}/ku-2.jpg", gap=36, top=270)

# 3) teaser of the next 16:00 reel (Kurdi-25-5-Serie) + space for question box
story2("ڤیدیۆی ئەمڕۆ", [
 kchip("ئەمڕۆ کاتژمێر ١٦:٠٠", KRED, W_, 58),
 kchip("§ 25 Abs. 5", SUN, INK, 54, latin=True),
 fitT("ڕێگای ٢٥.٥ بۆ", 88, 980, GREEN),
 fitT("ئیقامەی دائیمی", 92, 980, INK),
 para("ڕێگاکە چەند ساڵ دەخایەنێت و چی پێویستە؟ ئەمڕۆ هەنگاو بە هەنگاو پێت دەڵێین.", 48),
 T("پرسیارەکەت لێرە بنووسە", 50, KRED, "Bold"),
 gap_box(300),
], f"{O}/ku-3.jpg", gap=36, top=262)
