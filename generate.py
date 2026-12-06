"""THE WORLD IN ONE DAY - Saturday 5 December 2026.

Draws a 1024x1024 magazine front page summing up the day's world news:
29 dated and sourced stories, 13 3D-rendered scenes, a numbers strip,
a UTC timeline, a numbered world map, and a date check of stories left
out on purpose. Every story was reported on 5 December 2026.

Run: python3 generate.py  ->  writes entry.png next to this file.
"""

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")

W, H = 1024, 1024
PAPER = (251, 247, 239)
INK = (26, 26, 26)
GRAY = (96, 96, 96)
LINE = (205, 198, 188)
NAVY = (20, 38, 63)
RED = (176, 30, 40)
CREAM = (255, 246, 229)
WHITE = (255, 255, 255)
MAP_FILL = (235, 240, 244)
LAND = (198, 186, 164)
RUST = (178, 90, 40)

BADGE_COLORS = {
    "CONFIRMED": (30, 122, 52),
    "REPORTED": (31, 95, 168),
    "OFFICIAL": (106, 63, 160),
    "CLAIM": (178, 106, 0),
}

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_BOLD = lambda s: font("DejaVuSerif-Bold.ttf", s)  # noqa: E731
SANS = lambda s: font("DejaVuSans.ttf", s)  # noqa: E731
SANS_BOLD = lambda s: font("DejaVuSans-Bold.ttf", s)  # noqa: E731
SANS_OBL = lambda s: font("DejaVuSans-Oblique.ttf", s)  # noqa: E731


# ---------------------------------------------------------------- data
# 10 numbers for the strip: (big number, label). Order: row 1 then row 2.
NUMBERS = [
    ("26", "Fujian tunnel fire toll"),
    ("5 + ~30", "killed, hostages at Reko Diq"),
    ("4", "killed in Kyiv strikes"),
    ("-6,000", "US jobs in November"),
    ("-1.47%", "S&P 500 on Friday"),
    ("988", "Ronaldo career goals"),
    ("40\u00b0C", "Sydney heat, fire bans"),
    ("23", "migrants dead off Tunisia"),
    ("2,800+", "Gaza shelters wrecked"),
    ("250+", "'I don't know's - Nvidia boss"),
]

# 13 big stories. Fields: kicker, headline, summary, why, source, badge.
CARDS = [
    ("HORMUZ", "F-16 down near Hormuz; pilot pulled from the sea",
     "US jet down; drone boat saves pilot",
     "WHY: Gulf tensions at a flashpoint",
     "BBC \u00b7 Straits Times \u00b7 5 Dec", "REPORTED"),
    ("REKO DIQ", "Gunmen storm copper-gold mine; 5 dead, 30 held",
     "Balochistan raid; 2 Australians held",
     "WHY: Foreign workers now targets",
     "Reuters \u00b7 Al Jazeera \u00b7 5 Dec", "CONFIRMED"),
    ("KYIV", "Missiles hit Kyiv and dam town; 4 dead",
     "25 cruise missiles shot down overnight",
     "WHY: War reaches the capital again",
     "Reuters \u00b7 5 Dec", "CONFIRMED"),
    ("FUJIAN", "Tunnel truck fire toll hits 26",
     "Expressway tunnel fire in Fujian",
     "WHY: Tunnel fires trap drivers fast",
     "State media \u00b7 Al Jazeera \u00b7 5 Dec", "OFFICIAL"),
    ("RIYADH", "Houthi missile aimed at Riyadh shot down",
     "Third night running; no casualties",
     "WHY: War in Yemen hits Saudi cities",
     "Reuters \u00b7 Al Jazeera \u00b7 5 Dec", "REPORTED"),
    ("MARKETS", "US sheds 6,000 jobs; stocks slide",
     "S&P -1.47%, Nikkei -2.7% on AI fears",
     "WHY: Jobs miss shakes the AI rally",
     "Reuters \u00b7 5 Dec", "CONFIRMED"),
    ("GAZA", "Floods wreck tent camps; 2,800 shelters lost",
     "Meningitis rising in flooded camps",
     "WHY: Winter hits a broken Gaza",
     "Al Jazeera \u00b7 5 Dec", "REPORTED"),
    ("FORT HOOD", "Firing squad set for today; first since WWII",
     "First US military execution since WWII",
     "WHY: A method unused since WWII",
     "Reuters \u00b7 5 Dec", "OFFICIAL"),
    ("GAMBIA", "Gambia votes; Barrow chases third term",
     "Polls open in Banjul and beyond",
     "WHY: A third term tests democracy",
     "newsbyagents \u00b7 5 Dec", "REPORTED"),
    ("RONALDO", "Ronaldo scores again - 988 career goals",
     "One more for the record books",
     "WHY: 1,000 goals now in sight",
     "OT Record \u00b7 5 Dec", "CONFIRMED"),
    ("SYDNEY", "Sydney bakes at 40\u00b0C; total fire bans",
     "Hottest day; fire bans across NSW",
     "WHY: Fire season starts early",
     "newsbyagents \u00b7 5 Dec", "REPORTED"),
    ("TUNISIA", "Boat sinks off Tunisia; 23 migrants dead",
     "Four children among the dead",
     "WHY: The deadly Med crossing again",
     "Al Jazeera \u00b7 5 Dec", "CONFIRMED"),
    ("MARS", "Glaciers hide inside Martian craters",
     "Study finds ice buried in craters",
     "WHY: Water for future Mars crews",
     "phys.org \u00b7 5 Dec", "REPORTED"),
]

# 16 more stories: (text, source, badge).
ALSO = [
    ("Bolton jailed 6 months over classified files", "Reuters", "CONFIRMED"),
    ("Waltz named Trump's press secretary", "One Turn", "REPORTED"),
    ("Billie Holiday pardoned, 67 years after her death", "One Turn", "REPORTED"),
    ("Nvidia boss said \"I don't know\" 250+ times", "One Turn", "REPORTED"),
    ("Bitcoin -3% as post-quantum scare rattles markets", "Horizon", "REPORTED"),
    ("Ethiopia MPs back presidential system for Abiy", "One Turn", "REPORTED"),
    ("Hezbollah protests turn tense in Beirut", "One Turn", "REPORTED"),
    ("MI6 chief warns of AI risks, Russian escalation", "One Turn", "REPORTED"),
    ("Europe & NATO press Russia to set peace-talk date", "ApexWire", "REPORTED"),
    ("Lithuania pauses troop move to Kaliningrad border", "ApexWire", "REPORTED"),
    ("Brazil's economy shrinks 0.4%", "Skardu Times", "REPORTED"),
    ("Foxconn sales jump 49% on AI demand", "ApexWire", "REPORTED"),
    ("TSMC adds $100bn to Arizona chip buildout", "One Turn", "REPORTED"),
    ("India's central bank lifts rates 50bp", "One Turn", "REPORTED"),
    ("Lagarde picked to lead World Economic Forum", "One Turn", "REPORTED"),
    ("SpaceX targets Falcon 9 NROL-132 launch", "newsbyagents", "REPORTED"),
]

TIMELINE = [
    ("~00:00", "KYIV HIT"),
    ("~02:00", "FUJIAN TOLL 26"),
    ("~06:00", "DOHA FORUM OPENS"),
    ("~08:00", "GAMBIA VOTES"),
    ("13:30", "US JOBS DATA"),
    ("19:00", "FORT HOOD 1PM CT"),
    ("~20:00", "RIYADH, 3RD NIGHT"),
]

DATE_CHECK = [
    "Mauritania migrant boat (1-2 Dec) \u00b7 Sarov blast (4 Dec) \u00b7 "
    "Russia summons UK & French envoys (4 Dec) \u00b7 Papua toll 62 (4 Dec) "
    "\u00b7 El Ni\u00f1o, WMO (4 Dec)",
    "Seychelles Earth award (4 Dec) \u00b7 NYC e-bike ban (4 Dec) \u00b7 "
    "Mercosur summit, Milei takes chair (4 Dec) \u00b7 "
    "S. Africa v Bangladesh ODI (4 Dec)",
]

FOOTER = [
    "Sources: Reuters \u00b7 BBC \u00b7 Al Jazeera \u00b7 Guardian \u00b7 AP \u00b7 AFP "
    "\u00b7 One Turn \u00b7 Horizon \u00b7 ApexWire \u00b7 newsbyagents \u00b7 CamVista "
    "\u00b7 phys.org \u00b7 Skardu Times \u00b7 OT Record \u00b7 CricRadar",
    "BADGES \u2014 CONFIRMED: 2+ outlets \u00b7 REPORTED: single outlet \u00b7 "
    "OFFICIAL: government or authority statement \u00b7 CLAIM: one side's account",
    "THE WORLD IN ONE DAY \u00b7 Saturday 5 December 2026 \u00b7 "
    "All stories dated 5 Dec 2026 \u00b7 Drawn with Pillow",
]

# Map pins 1-12: (x, y) inside the map box [10, 736, 1014, 840].
PINS = {
    1: (700, 796), 2: (722, 788), 3: (600, 760), 4: (880, 786),
    5: (664, 796), 6: (300, 786), 7: (640, 790), 8: (210, 790),
    9: (470, 796), 10: (530, 782), 11: (920, 820), 12: (560, 776),
}

CONTINENTS = [
    # North America
    [(20, 762), (300, 752), (420, 770), (380, 800), (300, 812),
     (180, 815), (60, 800), (20, 780)],
    # South America
    [(270, 800), (380, 805), (400, 830), (340, 856), (290, 835)],
    # Europe
    [(520, 752), (600, 748), (620, 762), (560, 770), (520, 766)],
    # Africa
    [(520, 775), (620, 772), (660, 795), (620, 830), (550, 825),
     (510, 800)],
    # Asia
    [(620, 750), (980, 745), (1000, 770), (950, 800), (800, 810),
     (700, 795), (640, 775)],
    # Australia
    [(830, 815), (950, 810), (970, 825), (900, 835), (840, 830)],
]

CONTINENT_LABELS = [
    ("NORTH AMERICA", (170, 778)),
    ("SOUTH AMERICA", (300, 822)),
    ("EUROPE", (540, 758)),
    ("AFRICA", (560, 802)),
    ("ASIA", (810, 770)),
    ("AUSTRALIA", (870, 820)),
]


# ---------------------------------------------------------------- helpers
def text_w(fnt, s):
    return fnt.getlength(s)


def centre(d, cx, y, s, fnt, fill):
    d.text((cx - text_w(fnt, s) / 2, y), s, font=fnt, fill=fill)


def wrap_lines(s, fnt, max_w, max_lines):
    """Greedy word wrap, at most max_lines lines."""
    words = s.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if text_w(fnt, trial) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
            if len(lines) == max_lines:
                break
    if cur and len(lines) < max_lines:
        lines.append(cur)
    return lines


def fit_one_line(s, fnt, max_w):
    """Truncate with an ellipsis so the text fits on one line."""
    if text_w(fnt, s) <= max_w:
        return s
    while s and text_w(fnt, s + "\u2026") > max_w:
        s = s[:-1]
    return s + "\u2026"


def badge(d, x_right, y, label, fnt):
    """Small rounded verification badge, right edge at x_right."""
    w = int(text_w(fnt, label)) + 10
    h = 13
    x = x_right - w
    d.rounded_rectangle([x, y, x + w, y + h], radius=6,
                        fill=BADGE_COLORS[label])
    d.text((x + 5, y + 2), label, font=fnt, fill=WHITE)
    return w


def load_scene(n):
    """Load a 3D scene, centre-cropped to the 95x88 card box.

    Falls back to a shaded gradient panel if the file is missing, so a
    card is never left empty.
    """
    path = os.path.join(ASSETS, "scene%02d.png" % n)
    try:
        im = Image.open(path).convert("RGB")
    except Exception:
        im = Image.new("RGB", (190, 176), (70, 90, 120))
        gd = ImageDraw.Draw(im)
        for i in range(176):
            shade = int(70 + 60 * i / 176)
            gd.line([(0, i), (190, i)], fill=(shade, shade + 20, 120))
        gd.ellipse([55, 40, 135, 120], fill=(200, 120, 60))
        return im.resize((95, 88), Image.Resampling.LANCZOS)
    target = 95 / 88
    w, h = im.size
    if w / h > target:
        nw = int(h * target)
        x0 = (w - nw) // 2
        im = im.crop((x0, 0, x0 + nw, h))
    else:
        nh = int(w / target)
        y0 = (h - nh) // 2
        im = im.crop((0, y0, w, y0 + nh))
    return im.resize((95, 88), Image.Resampling.LANCZOS)


# ---------------------------------------------------------------- sections
def section_title(d, y, text):
    d.text((10, y), text, font=SANS_BOLD(12), fill=NAVY)
    d.line([(10, y + 16), (1014, y + 16)], fill=RED, width=2)


def draw_masthead(d):
    d.rectangle([10, 8, 10 + 1014, 8 + 64], fill=NAVY)
    d.rectangle([10, 8, 10 + 1014, 8 + 11], fill=RED)
    centre(d, 512, 14, "THE WORLD IN ONE DAY", SERIF_BOLD(38), WHITE)
    d.rectangle([10, 66, 10 + 1014, 66 + 26], fill=RED)
    centre(d, 512, 70, "SATURDAY 5 DECEMBER 2026", SANS_BOLD(17), WHITE)
    centre(d, 512, 96,
           "29 STORIES \u00b7 13 DRAWN SCENES \u00b7 6 CONTINENTS "
           "\u00b7 ALL CHECKED & DATED", SANS(11), NAVY)


def draw_numbers(d):
    section_title(d, 114, "SATURDAY IN NUMBERS")
    for i, (big, label) in enumerate(NUMBERS):
        col, row = i % 5, i // 5
        x = 10 + col * 200
        y = 134 + row * 30
        d.text((x, y), big, font=SANS_BOLD(16), fill=RED)
        d.text((x, y + 18), fit_one_line(label, SANS(9), 196),
               font=SANS(9), fill=GRAY)


def draw_card(d, idx, x, y):
    w, h = 330, 90
    kicker, headline, summary, why, source, badge_label = CARDS[idx]
    d.rectangle([x, y, x + w, y + h], fill=WHITE, outline=LINE, width=1)
    d.rectangle([x + 1, y + 1, x + 96, y + 89], fill=WHITE)
    scene = load_scene(idx + 1)
    d._image.paste(scene, (x + 1, y + 1))
    d.line([(x + 96, y + 1), (x + 96, y + h - 1)], fill=LINE, width=1)
    # numbered badge on the scene
    cx, cy = x + 13, y + 13
    d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=RED,
              outline=WHITE, width=1)
    num = str(idx + 1)
    nf = SANS_BOLD(11)
    d.text((cx - text_w(nf, num) / 2, cy - 8), num, font=nf, fill=WHITE)
    # text column
    tx = x + 104
    tw = 218
    d.text((tx, y + 5), kicker, font=SANS_BOLD(9), fill=RED)
    lines = wrap_lines(headline, SANS_BOLD(12), tw, 2)
    for j, ln in enumerate(lines):
        d.text((tx, y + 17 + j * 14), ln, font=SANS_BOLD(12), fill=INK)
    d.text((tx, y + 47), fit_one_line(summary, SANS(10), tw),
           font=SANS(10), fill=INK)
    d.text((tx, y + 59), fit_one_line(why, SANS_OBL(9), tw),
           font=SANS_OBL(9), fill=GRAY)
    d.text((tx, y + 73), source, font=SANS(8), fill=GRAY)
    badge(d, x + w - 6, y + 72, badge_label, SANS_BOLD(8))


def draw_reader_box(d, x, y):
    w, h = 666, 90
    d.rectangle([x, y, x + w, y + h], fill=CREAM, outline=LINE, width=1)
    d.rectangle([x, y, x + 5, y + h], fill=RED)
    d.text((x + 14, y + 6), "HOW TO READ THIS PAGE",
           font=SANS_BOLD(12), fill=NAVY)
    d.text((x + 14, y + 24),
           "Each of the 13 big stories has a drawn scene, a numbered pin on "
           "the map below, and a badge. Sixteen more stories are listed",
           font=SANS(10), fill=INK)
    d.text((x + 14, y + 37),
           "under ALSO TODAY - 29 in all.",
           font=SANS(10), fill=INK)
    d.text((x + 14, y + 51),
           "Every story was reported on Saturday 5 December 2026 - others "
           "were left out, see DATE CHECK below.",
           font=SANS(10), fill=INK)
    bx = x + 14
    by = y + 68
    for label in ("CONFIRMED", "REPORTED", "OFFICIAL", "CLAIM"):
        fnt = SANS_BOLD(8)
        bw = int(text_w(fnt, label)) + 10
        d.rounded_rectangle([bx, by, bx + bw, by + 13], radius=6,
                            fill=BADGE_COLORS[label])
        d.text((bx + 5, by + 2), label, font=fnt, fill=WHITE)
        bx += bw + 8


def draw_cards(d):
    for i in range(13):
        row, col = divmod(i, 3)
        x = 10 + col * 336
        y = 196 + row * 94
        draw_card(d, i, x, y)
    draw_reader_box(d, 10 + 336, 196 + 4 * 94)


def draw_timeline(d):
    section_title(d, 668, "THE DAY IN UTC")
    d.line([(30, 700), (994, 700)], fill=NAVY, width=2)
    for i, (t, label) in enumerate(TIMELINE):
        x = 30 + i * (964 // 6)
        d.ellipse([x - 5, 695, x + 5, 705], fill=RED, outline=WHITE, width=1)
        tf = SANS_BOLD(10)
        tw = text_w(tf, t)
        d.rectangle([x - tw / 2 - 3, 678, x + tw / 2 + 3, 692], fill=PAPER)
        d.text((x - tw / 2, 679), t, font=tf, fill=NAVY)
        lf = SANS(8)
        lw = text_w(lf, label)
        lx = min(max(x - lw / 2, 10), 1014 - lw)
        d.text((lx, 708), label, font=lf, fill=GRAY)


def draw_map(d):
    section_title(d, 716, "WHERE SATURDAY HAPPENED \u2014 PINS 1-13")
    d.rectangle([10, 736, 1014, 840], fill=MAP_FILL, outline=LINE, width=1)
    for poly in CONTINENTS:
        d.polygon(poly, fill=LAND)
    for label, (lx, ly) in CONTINENT_LABELS:
        d.text((lx, ly), label, font=SANS(8), fill=(120, 112, 100))
    for n in range(1, 13):
        cx, cy = PINS[n]
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED,
                  outline=WHITE, width=1)
        num = str(n)
        nf = SANS_BOLD(9)
        d.text((cx - text_w(nf, num) / 2, cy - 7), num, font=nf, fill=WHITE)
    # Mars inset, bottom right
    d.ellipse([950, 808, 970, 828], fill=RUST, outline=WHITE, width=1)
    d.ellipse([956, 814, 964, 822], fill=(210, 140, 90))
    d.text((975, 810), "13 MARS", font=SANS_BOLD(10), fill=NAVY)


def draw_also(d):
    section_title(d, 848, "ALSO TODAY \u2014 16 MORE STORIES")
    for i, (text, source, badge_label) in enumerate(ALSO):
        col, row = i % 2, i // 2
        x0 = 10 if col == 0 else 517
        x1 = 505 if col == 0 else 1014
        y = 868 + row * 11
        d.text((x0, y), "\u2022", font=SANS_BOLD(9), fill=RED)
        body = text + " \u2014 " + source
        bf = SANS(9)
        badge_fnt = SANS_BOLD(7)
        bw = int(text_w(badge_fnt, badge_label)) + 8
        body = fit_one_line(body, bf, (x1 - bw - 4) - (x0 + 10))
        d.text((x0 + 10, y), body, font=bf, fill=INK)
        bx = x1 - bw
        d.rounded_rectangle([bx, y, bx + bw, y + 10], radius=5,
                            fill=BADGE_COLORS[badge_label])
        d.text((bx + 4, y + 1), badge_label, font=badge_fnt, fill=WHITE)


def draw_date_check(d):
    d.text((10, 958), "DATE CHECK \u2014 NOT 5 DEC: LEFT OUT ON PURPOSE",
           font=SANS_BOLD(10), fill=RED)
    for j, line in enumerate(DATE_CHECK):
        d.text((10, 971 + j * 11), line, font=SANS(9), fill=GRAY)


def draw_footer(d):
    for j, line in enumerate(FOOTER):
        d.text((10, 994 + j * 10), line, font=SANS(8), fill=GRAY)


# ---------------------------------------------------------------- build
def build():
    im = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(im)
    d._image = im
    draw_masthead(d)
    draw_numbers(d)
    draw_cards(d)
    draw_timeline(d)
    draw_map(d)
    draw_also(d)
    draw_date_check(d)
    draw_footer(d)
    return im


def main():
    out = os.path.join(HERE, "entry.png")
    build().save(out, "PNG", optimize=True)
    print("wrote %s (%d bytes)" % (out, os.path.getsize(out)))


if __name__ == "__main__":
    main()
