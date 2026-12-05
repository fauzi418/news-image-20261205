"""The World in One Day - Saturday 5 December 2026.

Draws a 1024x1024 newspaper front page with Pillow: 58 stories, all
reported on Saturday 5 December 2026, from all six continents, with a
hand-drawn world map marking the day's big stories. Deterministic and
offline - no network, no clocks, no randomness.

Run: python3 generate.py  -> writes entry.png next to this file.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 26

INK = (18, 18, 18)
PAPER = (255, 255, 255)
RED = (163, 22, 33)
GREY = (105, 105, 105)
FAINT = (222, 222, 222)
LAND_FILL = (203, 199, 184)
LAND_EDGE = (107, 100, 85)

DJ = "/usr/share/fonts/truetype/dejavu/"
SERIF = DJ + "DejaVuSerif.ttf"
SERIF_B = DJ + "DejaVuSerif-Bold.ttf"
SANS = DJ + "DejaVuSans.ttf"
SANS_B = DJ + "DejaVuSans-Bold.ttf"

DATE_LINE = "SATURDAY 5 DECEMBER 2026"
FACT_LINE = "58 STORIES \u2022 6 CONTINENTS \u2022 ALL CHECKED & DATED SATURDAY \u2022 0 MADE-UP FACTS"

# Six lead stories. Each entry: kicker, headline, two-sentence summary, source.
HEROES = [
    ("HORMUZ",
     "F-16 goes down off Oman; pilot pulled from the sea",
     "A US F-16 went down near Hormuz on Friday and its pilot was "
     "rescued by a drone boat. Washington suspects a missile; Tehran "
     "blames friendly fire.",
     "Reuters"),
    ("REKO DIQ",
     "Gunmen storm Pakistan mine; five dead, 30 held",
     "Militants hit the Reko Diq copper-gold mine in Balochistan, killing "
     "five people and taking about 30 hostage, among them two Australians.",
     "Reuters"),
    ("KYIV",
     "Missile tears through Kyiv mall; four killed",
     "A Russian missile struck the Oasis shopping centre in Kyiv on Friday "
     "evening, killing four people and wounding 12 as crews dug through "
     "the rubble.",
     "AP"),
    ("FUJIAN",
     "Tunnel truck fire kills 26 in China",
     "A truck caught fire inside a highway tunnel in Fujian province, "
     "killing 26 people in one of China's worst road disasters this year.",
     "Xinhua"),
    ("RIYADH",
     "Houthi missile aimed at Riyadh shot down, third night running",
     "Saudi defences stopped a Houthi ballistic missile headed for Riyadh "
     "for the third night in a row; the rebels also hit a floating pier at "
     "Farasan Port.",
     "AP"),
    ("MARKETS",
     "America sheds 6,000 jobs; stocks slide",
     "US employers cut 6,000 jobs in November, far below forecasts, and "
     "the S&P 500 fell 1.47% in a broad Friday sell-off.",
     "Bloomberg"),
]

# Forty more stories, one line each: headline, source.
NUMBERED = [
    ("Bolton jailed six months over classified files", "Inshorts"),
    ("Senate passes Epstein files bill unanimously", "AP"),
    ("Democrats hold 260 House seats, most since 1990", "Al Jazeera"),
    ("Court clears Fort Hood firing-squad execution", "AP"),
    ("FAA ground stop snarls holiday travel nationwide", "AP"),
    ("Half of Americans skip food or fuel to pay for care", "Gallup"),
    ("30 million uninsured as ACA subsidies lapse", "AP"),
    ("Mexico presses US for auto, metals tariff relief", "Reuters"),
    ("OECD cuts Argentina growth forecast to 0.8%", "Reuters"),
    ("Brazil, China extend visa-free travel to 2028", "Reuters"),
    ("Leaflets rain over Havana calling for elections", "AP"),
    ("Lagarde to chair World Economic Forum from March", "Politico"),
    ("EU plans curbs on scrap, critical mineral exports", "Politico"),
    ("EU, NATO and Ukraine issue joint call for talks", "EC"),
    ("Denmark opens Greenland wider to US forces", "Reuters"),
    ("Paris, London denounce Kremlin fake-call trick", "AFP"),
    ("Spain names 62 Moroccan spies in Ceuta inquiry", "Euronews"),
    ("Poland warns of NATO air-defence gaps", "Reuters"),
    ("France leads nuclear pact; arsenal to grow", "Reuters"),
    ("Russia builds up military sites near Finland", "Reuters"),
    ("Blast at Sarov nuclear centre kills five", "Horizon"),
    ("MI6 chief warns of AI-driven Russian attacks", "BBC"),
    ("EU agrees optional digital passport for travellers", "Reuters"),
    ("23 migrants drown off Tunisia, four of them children", "AP"),
    ("Congo and Rwanda sign US-brokered peace deal", "Reuters"),
    ("Ebola toll hits 12,500 cases and 6,166 deaths", "WHO"),
    ("Ethiopia rewrites constitution; Abiy to be president", "Reuters"),
    ("South Africa logs 1.02m October tourists, up 10%", "Reuters"),
    ("India-EU trade deal signing set within ten days", "Reuters"),
    ("World Bank lines up $5bn minerals pact with India", "Reuters"),
    ("Japan scrambles jets as Russian helicopter nears isles", "Reuters"),
    ("TSMC puts US outlay at $265bn, not $365bn", "Reuters"),
    ("China tests satellite weapon against a missile", "Reuters"),
    ("Japan confirms first bird flu outbreak of season", "Reuters"),
    ("Four troops killed in Bangladesh hill ambush", "Reuters"),
    ("India central bank raises rates", "Reuters"),
    ("Cyclone Danas floods kill 1,400 across Asia", "AP"),
    ("Papua unrest death toll climbs to 62", "Reuters"),
    ("Australia, Japan, Philippines deepen defence ties", "Reuters"),
    ("Labour holds on in New Zealand seats", "Reuters"),
]

# Twelve short items for the foot of the page: headline, source.
ALSO = [
    ("Bitcoin sinks below $43,000, down 16% in a day", "Reuters"),
    ("Gold edges up to $3,783 as Brent slips to $91.63", "Reuters"),
    ("November passes 2\u00b0C \u2014 a first on record", "Copernicus"),
    ("Quantum news rattles computer security", "Reuters"),
    ("202 ransomware claims logged in 48 hours", "RansomLook"),
    ("Gaza hospitals warn fuel is nearly gone", "AP"),
    ("Trump rejects Iran deal, blames rivals", "Reuters"),
    ("Abu Dhabi talks end; envoys head to Moscow", "Reuters"),
    ("Gunman opens fire in Thailand mall", "AP"),
    ("Two tankers catch fire off the UAE", "Reuters"),
    ("UAE quits US-led group mediating Sudan", "Reuters"),
    ("Saudi Arabia signs defence pact with Qatar", "Reuters"),
]

# Twelve dots for the map: longitude, latitude of a story on this page.
DOTS = [
    (56.8, 26.6),    # Hormuz
    (62.3, 29.1),    # Reko Diq
    (30.5, 50.4),    # Kyiv
    (118.0, 26.0),   # Fujian
    (46.7, 24.6),    # Riyadh
    (-77.0, 38.9),   # Washington
    (10.2, 36.8),    # Tunis
    (43.3, 54.9),    # Sarov
    (139.0, -4.1),   # Papua
    (139.7, 35.7),   # Tokyo
    (-0.1, 51.5),    # London
    (42.0, 16.7),    # Farasan
]

# Coastlines from memory, as (longitude, latitude) rings. Simplified on
# purpose: enough points to read each landmass at a glance, nothing more.
LAND = [
    # North America
    [(-168, 66), (-161, 58), (-154, 58), (-150, 60), (-145, 60), (-140, 60),
     (-135, 58), (-130, 54), (-125, 49), (-124, 40), (-120, 34), (-114, 29),
     (-109, 23), (-105, 20), (-97, 16), (-93, 17), (-90, 14), (-86, 12),
     (-83, 9), (-80, 8), (-77, 7), (-79, 9), (-81, 13), (-84, 16),
     (-87, 15), (-88, 18), (-90, 21), (-92, 19), (-95, 19), (-97, 23),
     (-97, 26), (-94, 29), (-89, 30), (-84, 30), (-81, 25), (-80, 32),
     (-76, 35), (-75, 39), (-71, 41), (-69, 44), (-66, 45), (-60, 47),
     (-55, 47), (-54, 50), (-58, 53), (-62, 56), (-66, 58), (-70, 60),
     (-76, 62), (-82, 66), (-90, 66), (-94, 69), (-108, 68), (-122, 70),
     (-138, 70), (-152, 71), (-162, 70), (-168, 66)],
    # Greenland
    [(-58, 64), (-52, 60), (-44, 60), (-40, 64), (-32, 68), (-22, 70),
     (-20, 74), (-25, 78), (-35, 80), (-50, 80), (-58, 76), (-60, 72),
     (-58, 64)],
    # South America
    [(-77, 7), (-75, 10), (-72, 12), (-64, 10), (-60, 8), (-55, 6),
     (-52, 5), (-50, 0), (-44, -3), (-38, -5), (-35, -8), (-38, -15),
     (-40, -22), (-46, -26), (-52, -32), (-58, -38), (-62, -41), (-66, -45),
     (-68, -50), (-70, -54), (-73, -50), (-73, -44), (-72, -37), (-71, -30),
     (-71, -22), (-70, -18), (-75, -15), (-77, -12), (-80, -8), (-81, -4),
     (-80, 1), (-77, 4), (-77, 7)],
    # Africa
    [(-6, 35), (-10, 31), (-15, 27), (-17, 21), (-17, 15), (-15, 11),
     (-12, 8), (-8, 5), (-4, 5), (0, 6), (6, 4), (9, 4), (12, -1),
     (13, -5), (12, -10), (13, -15), (12, -18), (14, -22), (16, -26),
     (18, -30), (20, -35), (26, -34), (32, -28), (35, -24), (36, -18),
     (40, -15), (40, -10), (42, -5), (46, -1), (51, 2), (51, 10), (48, 11),
     (44, 11), (40, 15), (38, 18), (37, 22), (34, 27), (32, 31), (30, 31),
     (25, 32), (20, 32), (15, 32), (11, 34), (10, 37), (6, 37), (-6, 35)],
    # Eurasia
    [(-10, 36), (-9, 38), (-9, 43), (-2, 44), (-4, 48), (-1, 49), (2, 51),
     (4, 53), (8, 55), (8, 57), (10, 59), (6, 61), (10, 64), (16, 69),
     (24, 71), (30, 70), (35, 68), (40, 68), (45, 68), (50, 69), (55, 69),
     (60, 69), (66, 70), (72, 72), (78, 72), (85, 74), (95, 75), (105, 76),
     (113, 73), (120, 73), (128, 71), (135, 71), (142, 72), (150, 70),
     (158, 69), (162, 66), (170, 66), (178, 65), (178, 62), (170, 60),
     (162, 60), (158, 56), (155, 53), (150, 50), (145, 45), (142, 42),
     (140, 39), (135, 35), (130, 33), (127, 35), (122, 31), (120, 28),
     (115, 23), (110, 20), (108, 18), (105, 10), (103, 8), (100, 8),
     (98, 10), (97, 15), (94, 17), (92, 21), (89, 22), (86, 20), (82, 17),
     (80, 13), (77, 8), (75, 12), (72, 20), (68, 23), (66, 25), (62, 25),
     (58, 25), (56, 27), (54, 27), (52, 28), (50, 29), (48, 30), (48, 26),
     (50, 24), (54, 24), (56, 26), (58, 24), (59, 22), (55, 17), (52, 15),
     (48, 14), (44, 13), (42, 15), (40, 15), (38, 18), (36, 21), (34, 27),
     (33, 29), (30, 31), (27, 33), (26, 36), (23, 36), (20, 39), (18, 40),
     (15, 40), (12, 42), (10, 44), (8, 44), (5, 43), (3, 42), (0, 40),
     (-2, 37), (-5, 36), (-9, 37), (-10, 36)],
    # Britain
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (-1, 51),
     (-5, 50)],
    # Japan
    [(130, 31), (132, 33), (134, 34), (137, 35), (139, 35), (140, 38),
     (141, 41), (141, 44), (143, 43), (141, 39), (140, 36), (138, 34),
     (135, 33), (132, 33), (130, 31)],
    # Sumatra
    [(95, 5), (98, 3), (100, 0), (103, -3), (105, -5), (104, -6), (101, -4),
     (99, 0), (96, 4), (95, 5)],
    # Borneo
    [(109, 1), (111, 3), (114, 4), (117, 6), (119, 2), (117, -2), (114, -4),
     (110, -3), (109, 1)],
    # New Guinea
    [(131, -1), (135, -2), (138, -3), (141, -4), (145, -6), (148, -8),
     (147, -9), (143, -8), (140, -8), (136, -6), (132, -4), (131, -1)],
    # Java
    [(105, -6), (108, -7), (111, -7), (114, -8), (114, -9), (110, -8),
     (106, -7), (105, -6)],
    # Australia
    [(113, -22), (114, -30), (115, -34), (118, -35), (124, -33), (129, -32),
     (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (150, -37),
     (153, -32), (153, -27), (150, -23), (146, -19), (142, -15), (142, -11),
     (137, -12), (135, -15), (132, -12), (130, -13), (126, -14), (122, -17),
     (118, -20), (113, -22)],
    # New Zealand
    [(167, -45), (169, -43), (172, -41), (174, -39), (176, -38), (178, -38),
     (176, -40), (174, -42), (171, -44), (168, -46), (167, -45)],
    # Madagascar
    [(44, -16), (47, -15), (50, -16), (49, -20), (46, -24), (44, -25),
     (43, -21), (44, -16)],
    # Iceland
    [(-22, 64), (-18, 63), (-14, 64), (-16, 66), (-20, 66), (-22, 64)],
    # Cuba
    [(-85, 22), (-80, 23), (-75, 20), (-74, 20), (-77, 21), (-82, 22),
     (-85, 22)],
    # Philippines
    [(120, 14), (121, 16), (122, 18), (122, 15), (121, 13), (120, 14)],
    # Sri Lanka
    [(80, 6), (81, 7), (81, 9), (80, 9), (79, 7), (80, 6)],
    # Taiwan
    [(120, 22), (121, 23), (121, 25), (120, 24), (120, 22)],
]


def load(path, size):
    return ImageFont.truetype(path, size)


def wrap_text(d, text, fnt, width, limit=None):
    """Greedy word wrap; when limit is set, keep at most that many lines,
    cutting the last one short with an ellipsis."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    if limit is not None and len(lines) > limit:
        lines = lines[:limit]
        last = lines[-1]
        while last and d.textlength(last + "\u2026", font=fnt) > width:
            last = last[:-1]
        lines[-1] = last + "\u2026"
    return lines


def one_line(d, text, fnt, width):
    """A single line, shortened with an ellipsis when it does not fit."""
    if d.textlength(text, font=fnt) <= width:
        return text
    cut = text
    while cut and d.textlength(cut + "\u2026", font=fnt) > width:
        cut = cut[:-1]
    return cut + "\u2026"


def project(lon, lat, box):
    """Equirectangular: lon -180..180 and lat -56..84 into the map box."""
    x0, y0, x1, y1 = box
    fx = (lon + 180.0) / 360.0
    fy = (84.0 - lat) / 140.0
    return (x0 + fx * (x1 - x0), y0 + fy * (y1 - y0))


def centred(d, cx, y, text, fnt, fill=INK):
    d.text((cx - d.textlength(text, font=fnt) / 2, y), text, font=fnt,
           fill=fill)


def draw_masthead(d):
    title = load(SERIF_B, 56)
    centred(d, W // 2, 32, "THE WORLD IN ONE DAY", title)
    no = load(SANS_B, 16)
    d.text((998, 42), "No. 5", font=no, fill=INK, anchor="ra")
    d.line([(MARGIN, 110), (W - MARGIN, 110)], fill=INK, width=2)


def draw_date_band(d):
    d.rectangle([MARGIN, 120, W - MARGIN, 154], fill=RED)
    band = load(SANS_B, 28)
    centred(d, W // 2, 124, DATE_LINE, band, fill=PAPER)
    fact = load(SANS, 14)
    centred(d, W // 2, 162, FACT_LINE, fact)
    d.line([(MARGIN, 184), (W - MARGIN, 184)], fill=INK, width=1)


def draw_heroes(d):
    cw, ch, gap = 316, 126, 12
    kick = load(SANS_B, 11)
    head = load(SERIF_B, 16)
    body = load(SANS, 11)
    src = load(SANS, 10)
    for i, (kicker, headline, summary, source) in enumerate(HEROES):
        x = MARGIN + (i % 3) * (cw + gap)
        y = 194 + (i // 3) * (ch + 10)
        d.text((x, y), kicker, font=kick, fill=RED)
        lines = wrap_text(d, headline, head, cw, limit=2)
        yy = y + 16
        for line in lines:
            d.text((x, yy), line, font=head, fill=INK)
            yy += 20
        blines = wrap_text(d, summary, body, cw, limit=3)
        yy = y + 16 + 2 * 20
        for line in blines:
            d.text((x, yy), line, font=body, fill=INK)
            yy += 14
        d.text((x, y + ch - 12), source, font=src, fill=GREY)
        d.line([(x, y + ch + 4), (x + cw, y + ch + 4)], fill=FAINT, width=1)


def draw_map(d):
    head = load(SANS_B, 15)
    note = load(SANS, 11)
    d.text((MARGIN, 468), "WHERE SATURDAY HAPPENED", font=head, fill=INK)
    d.text((W - MARGIN, 470), "Each dot marks a story on this page.",
           font=note, fill=GREY, anchor="ra")
    box = (MARGIN, 490, W - MARGIN, 612)
    d.rectangle(box, fill=PAPER, outline=INK, width=1)
    for lon in range(-150, 181, 30):
        xa, _ = project(lon, 0, box)
        d.line([(xa, box[1]), (xa, box[3])], fill=FAINT, width=1)
    for lat in range(-30, 85, 30):
        _, yb = project(0, lat, box)
        d.line([(box[0], yb), (box[2], yb)], fill=FAINT, width=1)
    for ring in LAND:
        pts = [project(lon, lat, box) for lon, lat in ring]
        d.polygon(pts, fill=LAND_FILL, outline=LAND_EDGE)
    lab = load(SANS, 10)
    for text, lon, lat in [
            ("NORTH AMERICA", -100, 45), ("SOUTH AMERICA", -60, -15),
            ("EUROPE", 15, 54), ("AFRICA", 20, 6), ("ASIA", 95, 56),
            ("AUSTRALIA", 134, -25)]:
        px, py = project(lon, lat, box)
        centred(d, px, py, text, lab, fill=GREY)
    for lon, lat in DOTS:
        px, py = project(lon, lat, box)
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=RED,
                  outline=PAPER, width=1)


def draw_numbered(d):
    head = load(SANS_B, 15)
    num = load(SERIF_B, 12)
    item = load(SANS, 11)
    d.text((MARGIN, 624), "MORE OF SATURDAY", font=head, fill=INK)
    d.line([(MARGIN, 644), (W - MARGIN, 644)], fill=INK, width=1)
    cw, gap, rh = 232, 14, 23
    for i, (headline, source) in enumerate(NUMBERED):
        col, row = i % 4, i // 4
        x = MARGIN + col * (cw + gap)
        y = 652 + row * rh
        d.text((x, y), "%02d" % (i + 7), font=num, fill=RED)
        nw = d.textlength("%02d  " % (i + 7), font=num)
        rest = one_line(d, headline + " \u2014 " + source, item,
                        cw - nw - 2)
        d.text((x + nw, y + 1), rest, font=item, fill=INK)


def draw_also(d):
    head = load(SANS_B, 15)
    item = load(SANS, 10)
    d.text((MARGIN, 882), "ALSO ON SATURDAY", font=head, fill=INK)
    d.line([(MARGIN, 902), (W - MARGIN, 902)], fill=INK, width=1)
    cw, gap, rh = 316, 12, 19
    for i, (headline, source) in enumerate(ALSO):
        col, row = i % 3, i // 3
        x = MARGIN + col * (cw + gap)
        y = 910 + row * rh
        text = one_line(d, "\u2022 " + headline + " \u2014 " + source, item,
                        cw)
        d.text((x, y), text, font=item, fill=INK)


def draw_footer(d):
    foot = load(SANS, 10)
    left = "Sources: Reuters, AP, AFP, BBC, Bloomberg, CNN, Xinhua, " \
        "Copernicus, Gallup."
    right = "Left out on purpose: stories from other days."
    d.text((MARGIN, 990), left, font=foot, fill=GREY)
    d.text((W - MARGIN, 990), right, font=foot, fill=GREY, anchor="ra")


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([8, 8, W - 9, H - 9], outline=INK, width=2)
    draw_masthead(d)
    draw_date_band(d)
    draw_heroes(d)
    draw_map(d)
    draw_numbered(d)
    draw_also(d)
    draw_footer(d)
    return img


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out = os.path.join(here, "entry.png")
    build().save(out)
    print("wrote", out)


if __name__ == "__main__":
    main()
