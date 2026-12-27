"""Persian stories 27.12.2026: one story per new website article (18.-25.12.2026). Base: story_fa_2412.py."""
import sys
_O = sys.argv[1] if len(sys.argv) > 1 else "../out"
exec(open("story_fa_2412.py").read().split("O = sys.argv[1]")[0])
from PIL import ImageDraw
KB = "/home/claude/wegweiser-news/public/img/kb/"
def pic(slug, w=900, h=430, r=36):
    im = Image.open(KB + slug + ".jpg").convert("RGBA"); s = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    l, t = (im.width - w) // 2, (im.height - h) // 2; im = im.crop((l, t, l + w, t + h))
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), r, fill=255); im.putalpha(m); return im
A = [
 ("silvester-feuerwerk-regeln-2026", "31.12.", "ترقه‌ی شب سال نو: قانونش چیه؟", ["خرید فقط ۲۹ تا ۳۱ دسامبر و از ۱۸ سالگی", "زدن فقط ۳۱ دسامبر و ۱ ژانویه", "ترقه‌ی بدون علامت CE جرمه"]),
 ("januar-2027-was-sich-aendert", "01.01.2027", "از ۱ ژانویه چی عوض میشه؟", ["Grundsicherungsgeld و Wohngeld افزایش ندارن", "حداقل دستمزد ۱۴٫۶۰ یورو در ساعت", "Kindergeld ۲۶۷ یورو هنوز قانون نشده"]),
 ("pflegefachassistenz-ausbildung-2027", "Pflegefachassistenz", "آموزش جدید پرستاری کمکی از ژانویه", ["۱۸ ماه، با حقوق و بدون شهریه", "حتی بدون مدرک مدرسه ممکنه", "یه راه سریع به کار ثابت"]),
 ("widerruf-bamf-brief-was-tun", "§ 73b AsylG", "نامه‌ی Widerruf از BAMF گرفتی؟", ["قدم به قدم: چطور جواب بدی", "مهلت شکایت چقدره", "کارت اقامتت خودبه‌خود باطل نمیشه"]),
 ("familiennachzug-subsidiaer-juli-2027", "23.07.2027", "subsidiär داری و منتظر خانواده‌تی؟", ["توقف لم‌شمل طبق قانون ۲۳ ژوئیه ۲۰۲۷ تموم میشه", "ولی دولت ممکنه تمدیدش کنه", "از الان چی رو آماده کنی"]),
 ("elternnachzug-eingebuergert-bverwg", "BVerwG 17.12.2026", "بچه‌ت پاسپورت آلمانی گرفت؟", ["پدر و مادر دیگه حق لم‌شمل ندارن", "برای پناهنده‌هایی که زیر ۱۸ سال اومدن", "پرونده بازه؟ قبل از پاسپورت مشاوره بگیر"]),
 ("asylblg-saetze-april-2027", "AsylbLG 2027", "پول AsylbLG ژانویه زیاد نمیشه", ["۲۵ یوروی اضافه‌ی بچه‌ها تموم میشه", "لایحه: از آوریل بزرگسال تنها از ۴۵۵ به ۴۴۶ یورو", "این بخش هنوز قانون نشده"]),
 ("organspende-widerspruch-2030", "Organspende 2030", "از ۲۰۳۰ همه اهداکننده‌ی عضو حساب میشن", ["مگه مخالفتت رو ثبت کرده باشی", "زیر ۱۸ سال شامل نمیشه", "چطور «آره» یا «نه»ت رو ثبت کنی"]),
]
for i, (slug, badge, title, pts) in enumerate(A, 1):
    items = [pic(slug), lchip(badge, 46, RED, WHITE), para(title, 64, GOLD, maxw=960)]
    items += [para(p, 46, WHITE, maxw=960) for p in pts]
    items += [chip("متن کامل توی سایت · لینک توی بیو", fa("Black", 44), GREEN, NAVY_D), text_sprite("wegweiser-news.de/fa", la("Bold", 40), SOFT)]
    story("مقاله‌ی جدید سایت", items, f"{_O}/fa-{i}.jpg", gap=24, top=255)
