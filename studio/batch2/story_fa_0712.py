"""Persian stories 07.12.2026 (support / quiz / teaser). Look of story_fa_dm.py, new handle + compass logo (reel.py header)."""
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

# 1) support request (angle: free info, three small things cost you nothing)
story("از طرف ما", [
 T_("اطلاعات رایگان، با کمک تو", 70, GOLD),
 para("هر روز ساعت ۱۶ یه ویدیو با منبع رسمی میذاریم، کاملاً رایگان. فقط سه کار کوچیک ازت می‌خوایم:", 46),
 chip("۱. فالو کن", fa("Black", 58), GOLD, NAVY_D),
 chip("۲. لایک کن", fa("Black", 58), GOLD, NAVY_D),
 chip("۳. برای یه دوست بفرست", fa("Black", 58), GREEN, NAVY_D),
 para("دوستی که تازه یه نامه‌ی اداری گرفته و نمی‌دونه چیکار کنه، شاید جوابش همین ویدیو باشه.", 46, SOFT),
 T_("ممنون که هستی", 60, GOLD),
], f"{O}/fa-1.jpg", gap=32, top=250)

# 2) quiz: Minijob cap 633 EUR from 01.01.2027 (Mindestlohn 14.60; laws/updates-2026-12-02 #16, PLAYBOOK new facts)
story("کوییز کار", [
 T_("تو می‌دونی؟", 104, GOLD),
 lchip("Minijob 2027", 56, CARD, WHITE),
 para("از ژانویه ۲۰۲۷ حداقل دستمزد بالا میره. سقف درآمد مینی‌جاب چقدر میشه؟", 56, WHITE, maxw=960),
 T_("جوابت رو توی کوییز بزن!", 44, SOFT, "Bold"),
 gap_box(400),
 text_sprite("Quelle: Mindestlohn 14,60 € ab 01.01.2027", la("Bold", 30), SOFT),
], f"{O}/fa-2.jpg", gap=38, top=270)

# 3) teaser of today's 16:00 reel (Wegweiser-Schwarzarbeit) + space for question box
story("ویدیوی امروز", [
 chip("امروز ساعت ۱۶:۰۰", fa("Black", 56), RED, WHITE),
 lchip("Schwarzarbeit", 58, CARD, WHITE),
 T_("کار سیاه؟", 96, GOLD),
 T_("فقط صاحبکار سود می‌بره!", 76, WHITE),
 T_("چرا کار بدون قرارداد به ضرر خودته؟", 48, SOFT, "Bold"),
 T_("۵ دلیل و یه راه بهتر", 48, SOFT, "Bold"),
 T_("سؤالت رو همین‌جا بپرس", 52, GOLD, "Bold"),
 gap_box(300),
], f"{O}/fa-3.jpg", gap=38, top=265)
