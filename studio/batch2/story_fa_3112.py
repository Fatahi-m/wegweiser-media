"""Persian stories 31.12.2026 (support / quiz / teaser). Look of story_fa_dm.py, new handle + compass logo (reel.py header)."""
import sys
from reel import *
from render import glow
def para(s, size=40, col=WHITE, maxw=940, w="Bold"):
    words=s.split(); lines=[]; cur=""
    for wd in words:
        t=(cur+" "+wd).strip()
        if T_(t,size,col,w).width>maxw and cur: lines.append(cur); cur=wd
        else: cur=t
    lines.append(cur)
    ims=[T_(l,size,col,w) for l in lines]; lh=int(size*1.55)
    out=Image.new("RGBA",(max(i.width for i in ims), lh*len(ims)),(0,0,0,0))
    for k,i in enumerate(ims): out.alpha_composite(i,((out.width-i.width)//2, k*lh+(lh-i.height)//2))
    return out
def gap_box(h): return Image.new("RGBA", (10, h), (0, 0, 0, 0))
def lchip(s, size, bg, fg): return chip(s, la("Black", size), bg, fg, rtl=False)
def handle_line():
    lg = Image.open(D + "/brand/compass-fa.png").convert("RGBA").resize((80, 80), Image.LANCZOS)
    t = text_sprite("@wegweiser_farsi", la("Bold", 42), SOFT)
    im = Image.new("RGBA", (80 + 18 + t.width, 80), (0, 0, 0, 0)); im.alpha_composite(lg, (0, 0)); im.alpha_composite(t, (98, (80 - t.height) // 2))
    return im
def story(head, items, out, gap=40, top=260):
    bg = R.make_bg().convert("RGBA")
    g1 = glow(RED, 360, 50); bg.alpha_composite(g1, (W - g1.width // 2 - 120, -g1.height // 3))
    g2 = glow((60, 130, 230), 420, 60); bg.alpha_composite(g2, (-g2.width // 2, H - g2.height // 2 - 100))
    header(head).draw(bg, 30)
    y = top
    for im in items: bg.alpha_composite(im, ((W - im.width) // 2, y)); y += im.height + gap
    print(out, "content ends at", y - gap)
    h = handle_line(); bg.alpha_composite(h, ((W - h.width) // 2, 1540))
    bg.convert("RGB").save(out, quality=93)

O = sys.argv[1] if len(sys.argv) > 1 else "../out"

# 1) support request (angle: a promise for 2027 - don't leave a newcomer alone)
story("سال نو مبارک", [
 T_("یه قول برای ۲۰۲۷", 84, GOLD),
 para("امسال با هم صدها سؤال درباره‌ی اقامت، جاب‌سنتر و نامه‌های اداری رو جواب دادیم. هر روز ساعت ۱۶ هم یه ویدیوی تازه برات داریم.", 44),
 para("اگه دوست داری این کار ادامه پیدا کنه، کمکمون کن:", 44, SOFT),
 chip("فالو کن تا چیزی از دستت نره", fa("Black", 50), GOLD, NAVY_D),
 chip("لایک کن تا به بقیه هم برسه", fa("Black", 50), GOLD, NAVY_D),
 chip("پیج رو برای یه دوست بفرست", fa("Black", 50), GREEN, NAVY_D),
 para("یه نفر که تازه اومده آلمان و هنوز راه رو بلد نیست. تنهاش نذار.", 44, SOFT),
 T_("۲۰۲۷ پر از خبر خوب برات", 58, GOLD),
], f"{O}/fa-1.jpg", gap=30, top=250)

# 2) quiz: language requirement for NE can be waived for illness/disability (par. 9 Abs. 2 S. 3 AufenthG; wissen.html NE card)
story("کوییز امروز", [
 T_("تو می‌دونی؟", 104, GOLD),
 lchip("§ 9 Abs. 2 AufenthG", 56, CARD, WHITE),
 para("اگه به خاطر بیماری یا معلولیت نتونی آلمانی یاد بگیری، شرط زبان برای اقامت دائم می‌افته؟", 54, WHITE, maxw=960),
 para("خیلیا فکر می‌کنن بدون B1 هیچ راهی نیست!", 40, SOFT),
 T_("جوابت رو توی کوییز بزن!", 44, SOFT, "Bold"),
 gap_box(340),
 text_sprite("Quelle: § 9 Abs. 2 S. 3 AufenthG", la("Bold", 30), SOFT),
], f"{O}/fa-2.jpg", gap=34, top=265)

# 3) teaser of today's 16:00 reel (Wegweiser-Stromzaehler-31-12) + question box space
story("ویدیوی امروز", [
 chip("امروز ساعت ۱۶:۰۰", fa("Black", 56), RED, WHITE),
 T_("قبل از نیمه‌شب", 84, GOLD),
 para("از کنتور برقت عکس بگیر", 80, WHITE),
 para("چرا امروز مهمه و از ۲۰۲۷ چی توی قبض برقت عوض میشه؟ ساعت ۱۶ کامل بهت میگیم.", 46, SOFT),
 T_("سؤالت رو همین‌جا بنویس", 52, GOLD, "Bold"),
 gap_box(300),
], f"{O}/fa-3.jpg", gap=38, top=265)
