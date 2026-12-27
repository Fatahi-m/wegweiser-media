"""Kurdish stories 27.12.2026: one story per new website article (18.-25.12.2026). Base: story_ku_2412.py."""
import sys
_O2 = sys.argv[1] if len(sys.argv) > 1 else "../out"
exec(open("story_ku_2412.py").read().split("O = _O")[0])
from PIL import ImageDraw
KB = "/home/claude/wegweiser-news/public/img/kb/"
def pic(slug, w=900, h=430, r=36):
    im = Image.open(KB + slug + ".jpg").convert("RGBA"); s = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    l, t = (im.width - w) // 2, (im.height - h) // 2; im = im.crop((l, t, l + w, t + h))
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), r, fill=255); im.putalpha(m); return im
A = [
 ("silvester-feuerwerk-regeln-2026", "31.12.", "تەقەمەنیی شەوی سەری ساڵ: یاساکەی چییە؟", ["کڕین تەنها ٢٩ تا ٣١ی دیسەمبەر و لە ١٨ ساڵییەوە", "تەقاندن تەنها ٣١ی دیسەمبەر و ١ی جانیوەری", "تەقەمەنیی بێ نیشانەی CE تاوانە"]),
 ("januar-2027-was-sich-aendert", "01.01.2027", "لە ١ی جانیوەرییەوە چی دەگۆڕێت؟", ["Grundsicherungsgeld و Wohngeld زیاد ناکەن", "کەمترین مووچە ١٤٫٦٠ یۆرۆ لە سەعاتێکدا", "Kindergeld ٢٦٧ یۆرۆ هێشتا نەبووە بە یاسا"]),
 ("pflegefachassistenz-ausbildung-2027", "Pflegefachassistenz", "ڕاهێنانی نوێی یاریدەدەری پەرستاری", ["١٨ مانگ، بە مووچە و بێ کرێی خوێندن", "تەنانەت بێ بڕوانامەی قوتابخانەش دەکرێت", "ڕێگایەکی خێرا بەرەو کاری جێگیر"]),
 ("widerruf-bamf-brief-was-tun", "§ 73b AsylG", "نامەی Widerruf لە BAMF ـەوە بۆت هاتووە؟", ["هەنگاو بە هەنگاو: چۆن وەڵام بدەیتەوە", "ماوەی سکاڵا چەندە", "کارتی ئیقامەکەت خۆبەخۆ پووچەڵ نابێتەوە"]),
 ("familiennachzug-subsidiaer-juli-2027", "23.07.2027", "subsidiär ـت هەیە و چاوەڕێی خێزانەکەتی؟", ["بەپێی یاسا ڕاگرتنەکە ٢٣ی جولای ٢٠٢٧ تەواو دەبێت", "بەڵام لەوانەیە حکومەت درێژی بکاتەوە", "لە ئێستاوە چی ئامادە بکەیت"]),
 ("elternnachzug-eingebuergert-bverwg", "BVerwG 17.12.2026", "منداڵەکەت جنسیەی ئەڵمانی وەرگرت؟", ["دایک و باوک ئیتر مافی لەمشەملیان نییە", "بۆ ئەو پەنابەرانەی بە منداڵی هاتوون", "دۆسیە کراوەیە؟ پێش جنسیە ڕاوێژ وەربگرە"]),
 ("asylblg-saetze-april-2027", "AsylbLG 2027", "پارەی AsylbLG لە جانیوەری زیاد ناکات", ["٢٥ یۆرۆی زیادەی منداڵان تەواو دەبێت", "پڕۆژەیاسا: لە ئەپریلەوە گەورەی تەنها لە ٤٥٥ بۆ ٤٤٦ یۆرۆ", "ئەم بەشە هێشتا نەبووە بە یاسا"]),
 ("organspende-widerspruch-2030", "Organspende 2030", "لە ٢٠٣٠ەوە هەموو کەس بەخشەری ئەندامە", ["مەگەر ڕەتکردنەوەکەت تۆمار کردبێت", "خوار ١٨ ساڵ ناگرێتەوە", "چۆن «بەڵێ» یان «نا»ی خۆت تۆمار بکەیت"]),
]
for i, (slug, badge, title, pts) in enumerate(A, 1):
    items = [pic(slug), kchip(badge, KRED, W_, 46, latin=True), para(title, 62, GREEN, maxw=960)]
    items += [para(p, 44, INK, maxw=960) for p in pts]
    items += [kchip("دەقی تەواو لە ماڵپەڕ · لینک لە بایۆ", GREEN, W_, 44), lat("wegweiser-news.de/ku", 40)]
    story2("بابەتی نوێی ماڵپەڕ", items, f"{_O2}/ku-{i}.jpg", gap=22, top=250)
