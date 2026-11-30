"""Kurdish stories 30.11.2026 (support / quiz / teaser). Look of story_k3.py, new handle + compass logo (kbase)."""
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

# 1) support request (angle: one second – a like/share tells Instagram the video is useful)
story2("لە ئێمەوە", [
 T("تەنها یەک چرکە", 88, GREEN),
 para("هەر لایک و هەر شێرێک بە ئینستاگرام دەڵێت ئەم ڤیدیۆیە بەسوودە. ئەوسا نیشانی کەسێکی دەدات کە ئێستا بەدوای هەمان وەڵامدا دەگەڕێت.", 45),
 para("ئێمە ئەم زانیارییانە بە خۆڕایی و بە سەرچاوەی دروست ئامادە دەکەین. ئەگەر جارێک سوودی بۆت هەبووە، بە لایکێک پێمان بڵێ.", 45, GREEN),
 kchip("فۆڵۆ بکە و لایک بکە", KRED, W_, 62),
 para("ئەم هەفتەیەش ڤیدیۆیەک لەم پەیجەوە بۆ کەسێک بنێرە کە پێویستی پێیەتی، بۆ نموونە هاوڕێیەکی تازەهاتوو.", 45),
 kchip("بۆ کەسێک بنێرە", GREEN, W_, 60),
 T("زۆر سوپاس", 62, INK),
], f"{O}/ku-1.jpg", gap=24, top=235)

# 2) quiz: Flüchtling NE after 3 years with C1 + mostly self-supporting (§ 26 Abs. 3 S. 3 AufenthG; PLAYBOOK §6 / New verified facts)
story2("پرسیاری ئەمڕۆ", [
 T("تۆ دەزانیت؟", 104, KRED),
 kchip("C1 + § 26 Abs. 3 AufenthG", GREEN, W_, 54, latin=True),
 para("پەنابەری جنێڤ کە بڕوانامەی زمانی ئەم ئاستەی هەیە، دوای چەند ساڵ دەتوانێت ئیقامەی دائیمی وەربگرێت؟", 56, INK, maxw=950),
 T("مەرج: بژێوی ژیانی بە زۆری خۆی دابین بکات", 40, MUTED, "Bold"),
 gap_box(380),
 lat("Quelle: § 26 Abs. 3 S. 3 AufenthG", 30),
], f"{O}/ku-2.jpg", gap=38, top=270)

# 3) teaser of today's 16:00 reel (Kurdi-Heizkosten) + space for question box
story2("ڤیدیۆی ئەمڕۆ", [
 kchip("ئەمڕۆ کاتژمێر ١٦:٠٠", KRED, W_, 58),
 kchip("Heizkosten", SUN, INK, 54, latin=True),
 fitT("پارەی گەرمکردنەوە کەمتر؟", 92, 980, GREEN),
 fitT("تەنها تا ٣١ی دیسەمبەر!", 80, 980, INK),
 para("خاوەن ماڵەکەت تا کۆتایی ساڵ دەبێت کارێک بکات. ئەگەر نەیکات، مافی خۆتە کەمتر بدەیت. ئەمڕۆ دەڵێین چی و چەند.", 48),
 T("پرسیارەکەت لێرە بنووسە", 50, KRED, "Bold"),
 gap_box(300),
], f"{O}/ku-3.jpg", gap=36, top=262)
