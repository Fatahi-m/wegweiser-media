"""Kurdish stories 03.12.2026 (support / quiz / teaser). Look of story_k3.py, new handle + compass logo (kbase)."""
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

# 1) support request (angle: your questions become our videos)
story2("لە ئێمەوە", [
 fitT("پرسیاری تۆ، ڤیدیۆی سبەینێی ئێمەیە", 74, 980, GREEN),
 para("زۆربەی ڤیدیۆکانی ئەم پەیجە لەو پرسیارانەوە دروست بوون کە ئێوە لە کۆمێنت و نامەدا کردووتانە.", 45),
 para("ئەگەر فۆڵۆمان بکەیت، وەڵامی پرسیاری داهاتووت لەدەست نادەیت. ئەگەر لایک بکەیت، ئینستاگرام ڤیدیۆکە نیشانی خەڵکی زیاتر دەدات.", 45, GREEN),
 kchip("فۆڵۆ بکە و لایک بکە", KRED, W_, 62),
 para("کەسێک دەناسیت کە تازە هاتووەتە ئەڵمانیا؟ ڤیدیۆیەک لەم پەیجەوە بۆی بنێرە.", 45),
 kchip("بۆ کەسێک بنێرە", GREEN, W_, 60),
 T("دەستت خۆش بێت کە لەگەڵمانیت", 56, INK),
], f"{O}/ku-1.jpg", gap=24, top=235)

# 2) quiz: Einstiegsgeld must be applied for BEFORE the first working day (§ 16b SGB II; PLAYBOOK §6)
story2("پرسیاری ئەمڕۆ", [
 T("تۆ دەزانیت؟", 104, KRED),
 kchip("Einstiegsgeld · § 16b SGB II", GREEN, W_, 54, latin=True),
 para("Jobcenter بۆ دەستپێکردنی کار پارەی زیادە دەدات. بەڵام دەبێت کەی داوای بکەیت؟", 56, INK, maxw=950),
 T("وەڵامەکەت لە کویزەکەدا هەڵبژێرە!", 42, MUTED, "Bold"),
 gap_box(400),
 lat("Quelle: § 16b SGB II", 30),
], f"{O}/ku-2.jpg", gap=38, top=270)

# 3) teaser of today's 16:00 reel (Kurdi-Geburt-Fristen) + space for question box
story2("ڤیدیۆی ئەمڕۆ", [
 kchip("ئەمڕۆ کاتژمێر ١٦:٠٠", KRED, W_, 58),
 kchip("Standesamt · Elterngeld · Kindergeld", SUN, INK, 46, latin=True),
 fitT("منداڵەکەت تازە لەدایک بووە؟", 88, 980, GREEN),
 fitT("کاتژمێرەکە دەستی پێکردووە!", 80, 980, INK),
 para("٥ ماوەی گرنگ کە دوای لەدایکبوونی منداڵ نابێت لەبیرت بچێت. ئەمڕۆ دەڵێین کەی و لە کوێ.", 48),
 T("پرسیارەکەت لێرە بنووسە", 50, KRED, "Bold"),
 gap_box(300),
], f"{O}/ku-3.jpg", gap=36, top=262)
