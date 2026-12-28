"""Persian stories 28.12.2026 (support / quiz / teaser). Look of story_fa_dm.py, new handle + compass logo (reel.py header)."""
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

# 1) support request (angle: before the year ends - 3 small things)
story("قبل از تموم شدن سال", [
 T_("سه تا کار کوچیک", 80, GOLD),
 para("امسال هر روز سعی کردیم اطلاعات درست و به‌روز درباره‌ی اقامت، جاب‌سنتر و زندگی در آلمان برات بیاریم. اگه یه بار به دردت خورده، این سه تا کار رو برامون بکن:", 44),
 chip("۱. فالو کن", fa("Black", 58), GOLD, NAVY_D),
 chip("۲. ویدیوها رو لایک کن", fa("Black", 54), GOLD, NAVY_D),
 chip("۳. برای یه دوست بفرست", fa("Black", 54), GREEN, NAVY_D),
 para("همون دوستی که تازه اومده آلمان یا یه نامه‌ی اداری دستشه و نمی‌دونه چیکار کنه.", 44, SOFT),
 T_("سال ۲۰۲۷ هم کنارتیم", 60, GOLD),
], f"{O}/fa-1.jpg", gap=30, top=250)

# 2) quiz: Untaetigkeitsklage after 3 months (par. 75 VwGO; PLAYBOOK par. 6, wissen.html)
story("کوییز امروز", [
 T_("تو می‌دونی؟", 104, GOLD),
 lchip("Untätigkeitsklage", 60, CARD, WHITE),
 para("درخواستت رو به اداره دادی و هیچ جوابی نمیاد. بعد از چند ماه می‌تونی شکایت کنی؟", 54, WHITE, maxw=960),
 para("خیلیا ماه‌ها منتظر می‌مونن و نمی‌دونن قانون راه داره!", 40, SOFT),
 T_("جوابت رو توی کوییز بزن!", 44, SOFT, "Bold"),
 gap_box(340),
 text_sprite("Quelle: § 75 VwGO", la("Bold", 30), SOFT),
], f"{O}/fa-2.jpg", gap=34, top=265)

# 3) question box: Persian queue empty -> "your question = next video"
story("سؤال از تو", [
 chip("ویدیوی بعدی رو تو انتخاب کن", fa("Black", 54), RED, WHITE),
 T_("سؤالت درباره‌ی", 84, GOLD),
 T_("زندگی در آلمان چیه؟", 80, WHITE),
 para("اقامت، پاس آلمانی، جاب‌سنتر، کار یا نامه‌های اداری؛ پرتکرارترین سؤال‌ها میشه ویدیوی بعدی ما.", 46, SOFT),
 T_("سؤالت رو همین‌جا بنویس", 52, GOLD, "Bold"),
 gap_box(300),
], f"{O}/fa-3.jpg", gap=38, top=265)
