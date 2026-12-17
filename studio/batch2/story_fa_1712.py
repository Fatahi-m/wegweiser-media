"""Persian stories 17.12.2026 (support / quiz / teaser). Look of story_fa_dm.py, new handle + compass logo (reel.py header)."""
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

# 1) support request (angle: end of year - the best small gift for a friend new in Germany is correct info)
story("از طرف ما", [
 T_("یه هدیه‌ی کوچیک", 76, GOLD),
 para("آخر ساله. دوستی داری که تازه اومده آلمان و هنوز با نامه‌ها و اداره‌ها سردرگمه؟", 46),
 chip("این پیج رو براش بفرست", fa("Black", 54), GREEN, NAVY_D),
 chip("فالو کن", fa("Black", 58), GOLD, NAVY_D),
 chip("لایک کن", fa("Black", 58), GOLD, NAVY_D),
 para("اطلاعات درست، به‌موقع و رایگان. با فالو و لایک شما به آدم‌های بیشتری می‌رسه.", 46, SOFT),
 T_("ممنون که همراهمونی", 60, GOLD),
], f"{O}/fa-1.jpg", gap=32, top=250)

# 2) quiz: Entgeltfortzahlung 6 weeks (par. 3 Abs. 1 EntgFG; queue reel Wegweiser-Krankschreibung)
story("کوییز امروز", [
 T_("تو می‌دونی؟", 104, GOLD),
 lchip("Lohnfortzahlung", 60, CARD, WHITE),
 para("وقتی مریضی و گواهی دکتر داری، صاحب‌کار تا چند هفته حقوق کامل میده؟", 54, WHITE, maxw=960),
 T_("جوابت رو توی کوییز بزن!", 44, SOFT, "Bold"),
 gap_box(380),
 text_sprite("Quelle: § 3 Abs. 1 EntgFG", la("Bold", 30), SOFT),
], f"{O}/fa-2.jpg", gap=38, top=270)

# 3) teaser of today's 16:00 reel (Wegweiser-Pass-ohne-Heimatpass) + space for question box
story("ویدیوی امروز", [
 chip("امروز ساعت ۱۶:۰۰", fa("Black", 56), RED, WHITE),
 lchip("Einbürgerung", 64, CARD, WHITE),
 T_("پاسپورت کشورت رو نداری؟", 78, GOLD),
 T_("بازم راه داره!", 78, WHITE),
 para("۴ نوع مدرک که می‌تونی نشون بدی. امروز همه‌ش رو بهت میگیم.", 48, SOFT),
 T_("سؤالت رو همین‌جا بپرس", 52, GOLD, "Bold"),
 gap_box(300),
], f"{O}/fa-3.jpg", gap=38, top=265)
