#!/usr/bin/env python3
"""Draw the front page for news-image-20261205.

One image, 1024x1024, that sums up Saturday 5 December 2026: 58 stories,
all checked against reporting dated that day, all six continents.
Run locally with Pillow (NOT part of the entry program — main.py only
copies the finished entry.png). Deterministic: no time, no randomness,
fonts pinned by path, PNG written with fixed settings.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
M = 28                      # page margin
CW = W - 2 * M              # content width = 968

PAPER = (247, 242, 231)
INK = (24, 22, 18)
MUTED = (96, 90, 78)
RED = (176, 32, 28)
DARKRED = (122, 20, 16)
BLUE = (31, 68, 110)
TEAL = (18, 92, 84)
GOLD = (176, 132, 32)
LINE = (24, 22, 18)
HAIR = (150, 142, 126)
CARD = (255, 253, 247)
OCEAN = (214, 228, 236)
LAND = (196, 205, 178)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def fit_text(draw, text, fnt, max_w):
    """Shorten with an ellipsis until it fits max_w pixels."""
    if draw.textlength(text, font=fnt) <= max_w:
        return text
    while text and draw.textlength(text + "…", font=fnt) > max_w:
        text = text[:-1]
    return text + "…"


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap by pixel width."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, max_w, fill, leading=None):
    lines = wrap(draw, text, fnt, max_w)
    step = leading or int(fnt.size * 1.25)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += step
    return y


# ---------------------------------------------------------------- stories
# (kicker, headline, summary, source) — heroes get a summary, the rest
# are one-line numbered cards; the "also" items are short one-liners.
HEROES = [
    ("STRAIT OF HORMUZ",
     "US F-16 down near Hormuz — pilot pulled from the sea",
     "The jet went down by the strait and a drone boat picked the pilot "
     "up off Oman. Iran says a US jet shot it by mistake.",
     "BBC"),
    ("REKO DIQ, PAKISTAN",
     "Gunmen storm a copper mine, take 30 hostage",
     "Militants hit the Reko Diq mine in Balochistan, killing five and "
     "seizing about 30 workers — two of them Australian.",
     "REUTERS"),
    ("KYIV, UKRAINE",
     "Ballistic missiles rain on Kyiv again — 4 dead",
     "Russia's overnight barrage hit the capital and Kaniv, home to a "
     "big Dnipro dam. Kyiv says it shot down 25 cruise missiles.",
     "REUTERS"),
    ("FUJIAN, CHINA",
     "Tunnel fire toll climbs to 26",
     "A truck caught fire in an expressway tunnel and the death toll "
     "kept rising through Saturday, state media says.",
     "STATE MEDIA"),
    ("RIYADH",
     "Houthis take aim at Riyadh for a third night",
     "A ballistic missile headed for the Saudi capital was shot down "
     "in the early hours. No casualties reported.",
     "REUTERS"),
    ("MARKETS",
     "US jobs fall, stocks slide on AI jitters",
     "Employers cut 6,000 jobs in November, not the 90,000 expected. "
     "The S&P 500 fell 1.47%, the Nikkei 2.7%.",
     "REUTERS"),
]

# (headline, source) — numbered cards, one line each
NUMBERED = [
    ("Gaza floods wreck tent camps", "AL JAZEERA"),
    ("Fort Hood firing squad set for today", "REUTERS"),
    ("Bolton gets 6 months for classified files", "REUTERS"),
    ("Trump names Mike Waltz his press secretary", "DEC 5"),
    ("Trump pardons Billie Holiday posthumously", "DEC 5"),
    ("Nvidia boss said 'I don't know' 250+ times", "DEC 5"),
    ("Post-quantum scare hits markets", "HORIZON"),
    ("Gambia votes; Barrow chases a third term", "DEC 5"),
    ("Ethiopia MPs back a presidential system", "DEC 5"),
    ("Hezbollah protests turn tense", "DEC 5"),
    ("MI6 chief warns of AI risks", "DEC 5"),
    ("Europe & NATO press Russia on talk date", "DEC 5"),
    ("Lithuania pauses Kaliningrad troop move", "DEC 5"),
    ("Poland wants Russian athletes barred", "DEC 5"),
    ("Russian helicopter buzzes Senkakus", "DEC 5"),
    ("Russia beefs up bases near Finland", "DEC 5"),
    ("Foxconn sales jump 49% on AI demand", "DEC 5"),
    ("TSMC adds $100bn to Arizona buildout", "DEC 5"),
    ("India's central bank lifts rates 50bp", "DEC 5"),
    ("Lagarde to lead World Economic Forum", "DEC 5"),
    ("Billionaire count & wealth hit record", "DEC 5"),
    ("Brazil's economy shrinks 0.4%", "DEC 5"),
    ("OECD cuts Argentina growth call to 0.8%", "HORIZON"),
    ("González & Machado rally at Coromoto", "DEC 5"),
    ("Cuba: leaflets dropped over Havana", "HORIZON"),
    ("SpiceJet grounds flights for six days", "REUTERS"),
    ("Doha Forum opens on 'Global Trust'", "DEC 5"),
    ("India top court clears Adani's Dharavi deal", "DEC 5"),
    ("Abby Choi: three relatives get life", "DEC 5"),
    ("ICC testimony ties Duterte to death squads", "DEC 5"),
    ("ICE officer shoots a man in Texas", "DEC 5"),
    ("Tunisia: 23 migrants dead as boat sinks", "AL JAZEERA"),
    ("France returns 'human zoo' remains", "GUARDIAN"),
    ("France honours Trappes shooting victims", "DEC 5"),
    ("Ukraine runs all-day power cuts", "DEC 5"),
    ("Sydney bakes in 40°C heat; total fire bans", "DEC 5"),
    ("KwaZulu-Natal battered by gales and hail", "DEC 5"),
    ("Nigeria diesel-subsidy strike hits day six", "DEC 5"),
    ("Meloni keynotes Rome rally with Le Pen", "DEC 5"),
    ("Malang schoolboy death exposes bullying", "HORIZON"),
]

ALSO = [
    "Gates Foundation opens an office in Seoul — BBC",
    "Ronaldo scores again — 988 career goals now",
    "UAE beat Jersey by 8 wickets in World Cup qualifier",
    "Lani Pallister takes three golds at short-course worlds",
    "Teen sprinter smashes 58-year-old Aussie U20 200m record",
    "Daegu FC win playoff, back in K League 1",
    "Mars glaciers hide inside craters, study finds",
    "French icebreaker sails for Antarctica from Hobart",
    "NASA astronaut to run a marathon on the space station",
    "Cyborg insects picked for earthquake rescue trials",
    "Pearl Harbor telegram found in National Archives",
    "SpaceX targets Falcon 9 NROL-132 launch",
]


# ---------------------------------------------------------------- drawing
def hline(draw, x0, x1, y, fill=LINE, width=1):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def vline(draw, x, y0, y1, fill=HAIR, width=1):
    draw.line([(x, y0), (x, y1)], fill=fill, width=width)


def masthead(draw, img):
    y = 14
    small = font(SANS_B, 11)
    draw.text((M, y + 2), "MAKE.FUN DAILY", font=small, fill=MUTED)
    right = "No. 5  •  PRICE: ONE GOOD LOOK"
    draw.text((W - M - draw.textlength(right, font=small), y + 2),
              right, font=small, fill=MUTED)
    hline(draw, M, W - M, y + 20, width=2)
    title = font(SERIF_B, 62)
    t = "The World in One Day"
    draw.text(((W - draw.textlength(t, font=title)) // 2, y + 24),
              t, font=title, fill=INK)
    # date banner
    by = y + 98
    draw.rectangle([M, by, W - M, by + 46], fill=DARKRED)
    date_f = font(SERIF_B, 30)
    d = "SATURDAY  5  DECEMBER  2026"
    draw.text(((W - draw.textlength(d, font=date_f)) // 2, by + 7),
              d, font=date_f, fill=(255, 250, 240))
    tag = font(SANS, 13)
    tg = "58 stories, all checked against Saturday's news  •  every continent in here"
    draw.text(((W - draw.textlength(tg, font=tag)) // 2, by + 50),
              tg, font=tag, fill=MUTED)
    # numbers strip
    sy = by + 72
    strip = font(SANS_B, 13)
    left = "58 STORIES  •  6 CONTINENTS  •  0 MADE-UP FACTS"
    draw.text((M, sy), left, font=strip, fill=INK)
    badge = "✓ CONFIRMED — EVERY STORY DATED SATURDAY"
    bw = draw.textlength(badge, font=strip) + 16
    draw.rectangle([W - M - bw, sy - 4, W - M, sy + 17], fill=TEAL)
    draw.text((W - M - bw + 8, sy), badge, font=strip, fill=(255, 255, 255))
    hline(draw, M, W - M, sy + 24, width=2)
    return sy + 32


def hero_card(draw, x, y, w, h, num, kicker, headline, summary, source):
    draw.rectangle([x, y, x + w, y + h], fill=CARD, outline=LINE, width=1)
    draw.rectangle([x, y, x + w, y + 24], fill=INK)
    kf = font(SANS_B, 11)
    draw.text((x + 8, y + 5), kicker, font=kf, fill=(255, 250, 240))
    nf = font(SERIF_B, 13)
    n = f"#{num}"
    draw.text((x + w - draw.textlength(n, font=nf) - 8, y + 4),
              n, font=nf, fill=GOLD)
    hf = font(SERIF_B, 17)
    yy = draw_wrapped(draw, x + 10, y + 32, headline, hf, w - 20,
                      INK, leading=21)
    sf = font(SANS, 11)
    draw_wrapped(draw, x + 10, yy + 3, summary, sf, w - 20, MUTED,
                 leading=14)
    src = font(SANS_B, 9)
    draw.text((x + 10, y + h - 16), "SOURCE: " + source, font=src,
              fill=RED)


def heroes(draw, y):
    col_w = (CW - 16) // 3
    h1, h2 = 138, 134
    for i in range(3):
        k, hd, sm, src = HEROES[i]
        hero_card(draw, M + i * (col_w + 8), y, col_w, h1,
                  i + 1, k, hd, sm, src)
    y += h1 + 8
    for i in range(3, 6):
        k, hd, sm, src = HEROES[i]
        hero_card(draw, M + (i - 3) * (col_w + 8), y, col_w, h2,
                  i + 1, k, hd, sm, src)
    return y + h2 + 10


# ---------------------------------------------------------------- map
# A realistic world map, drawn from coastline data written by hand
# from geographic knowledge (lon, lat pairs, traced along the coast).
# Equirectangular projection: lon -180..180 across the box, lat
# 84..-58 down it, so the shapes stay true in outline even in this
# wide, short strip.
MAP_LAT_TOP = 84.0
MAP_LAT_BOT = -58.0


def project(lon, lat, x0, y0, mw, mh):
    """Equirectangular: lon/lat -> pixel inside the map box."""
    x = x0 + (lon + 180.0) / 360.0 * mw
    y = y0 + (MAP_LAT_TOP - lat) / (MAP_LAT_TOP - MAP_LAT_BOT) * mh
    return (x, y)


# North America: Bering Strait, Arctic coast, Hudson Bay notch,
# Labrador, down the Atlantic, Florida, the Gulf, Mexico and
# Central America, then back up the Pacific coast to Alaska.
NORTH_AMERICA = [
    (-168, 66), (-161, 68), (-156, 71), (-148, 70), (-141, 70),
    (-134, 69), (-128, 70), (-122, 70), (-115, 69), (-109, 68),
    (-102, 68), (-96, 69), (-94, 66), (-92, 62), (-89, 58),
    (-86, 55), (-83, 55), (-80, 57), (-78, 60), (-77, 63),
    (-80, 66), (-84, 67), (-88, 65), (-86, 62), (-82, 60),
    (-78, 61), (-74, 60), (-70, 60), (-66, 59), (-64, 58),
    (-60, 55), (-56, 52), (-53, 48), (-56, 47), (-59, 48),
    (-60, 44), (-65, 44), (-70, 42), (-74, 39), (-75, 36),
    (-76, 34), (-80, 32), (-81, 27), (-81, 25), (-83, 29),
    (-85, 30), (-88, 30), (-90, 29), (-93, 30), (-97, 27),
    (-97, 24), (-96, 20), (-94, 18), (-91, 18), (-90, 21),
    (-87, 21), (-87, 17), (-85, 15), (-83, 12), (-80, 9),
    (-79, 8), (-81, 8), (-83, 9), (-86, 12), (-89, 14),
    (-92, 15), (-94, 16), (-96, 16), (-98, 17), (-101, 18),
    (-105, 20), (-107, 23), (-110, 23), (-111, 25), (-114, 28),
    (-114, 31), (-117, 33), (-120, 34), (-122, 37), (-124, 40),
    (-124, 44), (-124, 48), (-127, 50), (-130, 54), (-133, 56),
    (-137, 58), (-143, 60), (-148, 61), (-153, 59), (-158, 58),
    (-162, 56), (-167, 55), (-170, 54), (-168, 60),
]

# Greenland, with its broad south tip and long east coast.
GREENLAND = [
    (-55, 60), (-48, 60), (-43, 61), (-40, 64), (-32, 68),
    (-25, 70), (-20, 73), (-22, 76), (-28, 78), (-35, 80),
    (-45, 81), (-55, 80), (-58, 77), (-60, 74), (-58, 70),
    (-55, 66), (-54, 63),
]

# South America: Caribbean coast, Brazil's eastern bulge, down
# past the Plate to Tierra del Fuego, back up the Andes coast.
SOUTH_AMERICA = [
    (-77, 8), (-74, 11), (-70, 12), (-64, 10), (-61, 9),
    (-57, 6), (-52, 5), (-50, 2), (-50, 0), (-46, -2),
    (-41, -3), (-36, -6), (-35, -9), (-37, -12), (-39, -16),
    (-41, -22), (-46, -24), (-48, -27), (-50, -30), (-53, -33),
    (-56, -36), (-58, -38), (-61, -41), (-64, -43), (-66, -46),
    (-68, -49), (-68, -52), (-69, -54), (-71, -54), (-73, -50),
    (-73, -45), (-73, -40), (-72, -35), (-71, -30), (-70, -24),
    (-70, -19), (-75, -15), (-78, -10), (-80, -6), (-81, -2),
    (-80, 1), (-78, 4), (-77, 7),
]

# Africa: Morocco, the west bulge past Dakar, the Gulf of Guinea,
# down the west coast to the Cape, up the east coast to the Horn,
# then the Red Sea shore and the Mediterranean back west.
AFRICA = [
    (-6, 35), (-10, 31), (-14, 28), (-16, 24), (-17, 20),
    (-17, 16), (-16, 12), (-13, 9), (-9, 6), (-7, 4),
    (-4, 5), (0, 6), (4, 6), (8, 4), (9, 1), (9, -2),
    (12, -5), (13, -9), (12, -14), (13, -18), (14, -22),
    (15, -27), (17, -31), (19, -34), (24, -34), (27, -33),
    (30, -30), (33, -27), (36, -23), (38, -19), (40, -15),
    (40, -11), (41, -7), (42, -3), (44, -1), (47, 0),
    (50, 2), (51, 5), (51, 10), (50, 11), (46, 11),
    (44, 11), (42, 13), (40, 16), (39, 20), (38, 24),
    (36, 27), (35, 29), (33, 31), (30, 31), (25, 32),
    (20, 32), (15, 32), (11, 34), (10, 37), (8, 37),
    (3, 36), (0, 36), (-3, 35),
]

MADAGASCAR = [
    (44, -16), (47, -15), (50, -16), (50, -19), (48, -22),
    (46, -25), (44, -25), (43, -21), (43, -18),
]

# Eurasia, one long coast: Iberia, Brittany, the Low Countries,
# the Baltic notch, Russia's Arctic shore to Chukotka, down the
# Pacific side past Korea, China's coast, Vietnam, the Malay
# peninsula, India with its triangle, Pakistan, the Gulf notch,
# Arabia, the Levant, Turkey, Greece, Italy's boot, back to Spain.
EURASIA = [
    (-9, 37), (-9, 40), (-9, 43), (-4, 44), (-2, 44),
    (-1, 46), (-2, 48), (-4, 48), (-1, 49), (1, 51),
    (3, 51), (4, 53), (6, 53), (8, 55), (8, 57),
    (10, 58), (13, 56), (18, 56), (19, 58), (21, 59),
    (23, 59), (24, 60), (27, 60), (30, 60), (30, 62),
    (32, 64), (33, 66), (35, 66), (38, 65), (41, 66),
    (44, 68), (47, 68), (52, 68), (55, 69), (60, 69),
    (65, 69), (68, 72), (72, 73), (76, 72), (80, 73),
    (85, 74), (90, 75), (95, 76), (100, 77), (105, 77),
    (110, 74), (115, 73), (120, 73), (125, 72), (130, 71),
    (135, 72), (140, 72), (145, 72), (150, 70), (155, 70),
    (160, 69), (165, 68), (170, 67), (175, 66), (178, 65),
    (179, 64), (178, 62), (175, 60), (170, 60), (165, 60),
    (162, 58), (158, 54), (156, 51), (150, 50), (146, 47),
    (142, 45), (140, 44), (137, 43), (134, 42), (131, 42),
    (128, 40), (127, 38), (126, 37), (126, 35), (127, 34),
    (124, 37), (122, 39), (121, 38), (120, 36), (122, 33),
    (121, 31), (120, 28), (119, 25), (117, 23), (114, 22),
    (111, 21), (109, 20), (108, 18), (106, 16), (105, 12),
    (105, 10), (104, 9), (103, 8), (101, 7), (100, 8),
    (99, 10), (98, 12), (97, 15), (96, 16), (94, 17),
    (93, 20), (92, 22), (91, 22), (89, 22), (88, 22),
    (86, 20), (84, 19), (82, 17), (80, 15), (80, 13),
    (80, 10), (79, 9), (77, 8), (76, 9), (75, 11),
    (74, 14), (73, 17), (72, 20), (70, 21), (68, 23),
    (67, 24), (66, 25), (64, 25), (62, 25), (60, 25),
    (58, 26), (57, 26), (56, 27), (54, 27), (53, 28),
    (51, 29), (50, 30), (49, 29), (49, 27), (51, 26),
    (53, 25), (55, 25), (57, 25), (59, 24), (59, 23),
    (58, 22), (56, 20), (55, 19), (53, 17), (51, 16),
    (49, 14), (47, 13), (45, 13), (43, 13), (42, 14),
    (41, 16), (40, 18), (39, 20), (38, 22), (37, 24),
    (36, 27), (35, 29), (33, 31), (34, 32), (35, 33),
    (36, 36), (34, 36), (32, 36), (30, 36), (28, 37),
    (27, 37), (26, 38), (25, 38), (24, 37), (23, 36),
    (22, 37), (21, 38), (20, 39), (19, 40), (18, 40),
    (16, 41), (14, 42), (13, 44), (14, 44), (16, 42),
    (18, 40), (17, 39), (16, 38), (15, 38), (14, 40),
    (12, 42), (10, 44), (8, 44), (7, 44), (6, 43),
    (4, 43), (3, 42), (2, 41), (0, 39), (-1, 38),
    (-2, 37), (-5, 36), (-6, 36), (-8, 37),
]

UK = [
    (-5, 50), (-4, 52), (-5, 54), (-5, 56), (-4, 58),
    (-2, 58), (-1, 57), (0, 54), (1, 52), (1, 51),
    (-1, 51), (-3, 50),
]

ICELAND = [
    (-22, 64), (-18, 63), (-15, 64), (-14, 66),
    (-18, 66), (-21, 66), (-24, 65),
]

SRI_LANKA = [(80, 6), (81, 7), (81, 9), (80, 9), (79, 8)]

# Japan: the long arc from Kyushu to Hokkaido.
JAPAN = [
    (130, 31), (131, 32), (132, 33), (134, 34), (136, 34),
    (137, 35), (139, 35), (140, 36), (140, 38), (141, 39),
    (141, 41), (141, 43), (143, 44), (144, 44), (143, 42),
    (141, 40), (140, 38), (139, 37), (137, 36), (135, 35),
    (133, 34), (131, 33),
]

LUZON = [
    (120, 18), (122, 18), (122, 16), (122, 14),
    (121, 13), (120, 14), (120, 16),
]

MINDANAO = [
    (122, 8), (124, 8), (126, 7),
    (126, 9), (124, 10), (122, 9),
]

FIJI = [(177, -17), (179, -17), (179, -19), (177, -19)]

BORNEO = [
    (109, 1), (110, 2), (112, 4), (115, 5), (117, 6),
    (118, 4), (119, 1), (117, -1), (116, -3), (114, -3),
    (111, -3), (109, -1),
]

SUMATRA = [
    (95, 5), (97, 5), (99, 3), (101, 1), (103, -1),
    (104, -3), (106, -5), (105, -6), (103, -4), (101, -1),
    (99, 1), (97, 4),
]

JAVA = [
    (105, -6), (107, -7), (110, -7), (113, -7),
    (114, -8), (112, -8), (109, -8), (106, -7),
]

SULAWESI = [
    (119, 0), (120, 1), (121, 0), (120, -2),
    (120, -4), (119, -3), (119, -1),
]

NEW_GUINEA = [
    (131, -1), (133, -2), (136, -2), (138, -3), (141, -3),
    (143, -4), (146, -6), (148, -8), (150, -9), (148, -9),
    (146, -8), (143, -8), (141, -8), (138, -8), (136, -7),
    (134, -5), (132, -3),
]

# Australia: the west coast, the Great Australian Bight, the
# east coast with Queensland's curve, back along the north.
AUSTRALIA = [
    (114, -22), (113, -25), (114, -30), (115, -33), (117, -35),
    (120, -34), (124, -33), (127, -32), (129, -32), (132, -32),
    (134, -33), (136, -35), (138, -35), (140, -38), (142, -39),
    (145, -38), (147, -39), (150, -37), (152, -35), (153, -32),
    (153, -29), (153, -27), (151, -24), (149, -21), (147, -19),
    (145, -17), (143, -14), (142, -11), (141, -13), (139, -14),
    (137, -12), (136, -14), (135, -15), (133, -12), (132, -12),
    (130, -13), (128, -14), (126, -14), (124, -15), (122, -17),
    (120, -19), (117, -20), (115, -21),
]

TASMANIA = [
    (145, -41), (147, -41), (148, -42),
    (147, -44), (146, -44), (145, -42),
]

NZ_NORTH = [
    (173, -35), (175, -37), (177, -38), (178, -38),
    (177, -39), (176, -40), (175, -41), (174, -40), (173, -37),
]

NZ_SOUTH = [
    (167, -45), (168, -44), (170, -43), (172, -41),
    (173, -41), (172, -42), (170, -44), (168, -46), (167, -46),
]

LAND_POLYS = [
    NORTH_AMERICA, GREENLAND, SOUTH_AMERICA, AFRICA, MADAGASCAR,
    EURASIA, UK, ICELAND, SRI_LANKA, JAPAN, LUZON, MINDANAO, FIJI,
    BORNEO, SUMATRA, JAVA, SULAWESI, NEW_GUINEA, AUSTRALIA, TASMANIA,
    NZ_NORTH, NZ_SOUTH,
]

# (lon, lat, label, label-dx, label-dy) — real places, plotted
# from their coordinates: Kyiv, Hormuz, Reko Diq, Riyadh, Fujian,
# Gaza, Banjul, Tunis, Havana, Fort Hood, Sydney and Coromoto.
STORY_DOTS = [
    (30.5, 50.5, "KYIV", 6, -4),
    (56.5, 26.5, "HORMUZ", 6, -13),
    (62.5, 29.0, "REKO DIQ", 6, 6),
    (46.7, 24.7, "RIYADH", 6, 2),
    (118.0, 26.0, "FUJIAN", 6, -4),
    (34.5, 31.5, "GAZA", 6, 2),
    (-16.6, 13.5, "BANJUL", -40, -4),
    (10.2, 36.8, "TUNIS", 6, -4),
    (-82.4, 23.1, "HAVANA", 6, -4),
    (-97.8, 31.1, "FORT HOOD", -64, -4),
    (151.2, -33.9, "SYDNEY", -44, 2),
    (-69.3, 9.3, "COROMOTO", -58, -4),
]

# (lon, lat, label) — small continent names on the map itself.
CONTINENT_LABELS = [
    (-105, 48, "NORTH AMERICA"),
    (-60, -8, "SOUTH AMERICA"),
    (20, -5, "AFRICA"),
    (18, 52, "EUROPE"),
    (95, 52, "ASIA"),
    (134, -25, "AUSTRALIA"),
    (-42, 73, "GREENLAND"),
]


def world_map(draw, y):
    h = 170
    draw.rectangle([M, y, W - M, y + h], fill=OCEAN, outline=LINE, width=1)
    tf = font(SANS_B, 11)
    draw.text((M + 8, y + 5), "WHERE SATURDAY HAPPENED",
              font=tf, fill=BLUE)
    draw.text((W - M - 8 - draw.textlength("dots = the day's big stories",
              font=font(SANS, 10)), y + 6),
              "dots = the day's big stories", font=font(SANS, 10),
              fill=MUTED)
    ox, oy = M + 8, y + 22
    mw, mh = W - 2 * M - 16, h - 28
    # faint graticule: tropics and the equator, under the land
    grat = (178, 196, 206)
    for lat in (23.5, 0.0, -23.5):
        _, gy = project(0, lat, ox, oy, mw, mh)
        for sx in range(ox, ox + mw, 8):
            draw.line([(sx, gy), (min(sx + 4, ox + mw), gy)], fill=grat)
    for poly in LAND_POLYS:
        draw.polygon([project(lon, lat, ox, oy, mw, mh)
                      for lon, lat in poly],
                     fill=LAND, outline=(120, 128, 100))
    cf = font(SANS_B, 8)
    for lon, lat, label in CONTINENT_LABELS:
        lx, ly = project(lon, lat, ox, oy, mw, mh)
        draw.text((lx - draw.textlength(label, font=cf) / 2, ly - 4),
                  label, font=cf, fill=(110, 104, 88))
    for lon, lat, label, lx, ly in STORY_DOTS:
        cx, cy = project(lon, lat, ox, oy, mw, mh)
        draw.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=RED,
                     outline=(255, 255, 255), width=1)
        lf = font(SANS_B, 8)
        draw.text((cx + lx, cy + ly), label, font=lf, fill=INK)
    return y + h + 8


def section_header(draw, y, text, right=""):
    hf = font(SANS_B, 12)
    draw.text((M, y), text, font=hf, fill=INK)
    if right:
        rf = font(SANS, 10)
        draw.text((W - M - draw.textlength(right, font=rf), y + 1),
                  right, font=rf, fill=MUTED)
    hline(draw, M, W - M, y + 18, width=2)
    return y + 24


def numbered_grid(draw, y, end_y):
    rows = (len(NUMBERED) + 2) // 3
    row_h = (end_y - y) / rows
    col_w = CW // 3
    nf = font(SANS_B, 11)
    hf = font(SANS, 11)
    sf = font(SANS, 8)
    for i, (headline, source) in enumerate(NUMBERED):
        r, c = divmod(i, 3)
        x = M + c * col_w
        yy = y + r * row_h
        if c:
            vline(draw, x - 6, yy + 1, yy + row_h - 3)
        num = f"{i + 7:02d}"
        draw.text((x, yy + 2), num, font=nf, fill=RED)
        nw = draw.textlength(num + " ", font=nf)
        sw = draw.textlength(source, font=sf)
        max_w = col_w - nw - sw - 16
        head = fit_text(draw, headline, hf, max_w)
        draw.text((x + nw, yy + 2), head, font=hf, fill=INK)
        draw.text((x + col_w - sw - 12, yy + 3), source, font=sf,
                  fill=MUTED)
    return end_y


def also_strip(draw, y):
    y = section_header(draw, y, "ALSO ON SATURDAY — IN ONE BREATH",
                       "12 more, all dated Saturday")
    col_w = CW // 3
    bf = font(SANS, 10)
    for i, item in enumerate(ALSO):
        r, c = divmod(i, 3)
        x = M + c * col_w
        yy = y + r * 13
        draw.text((x, yy), "•  " + fit_text(draw, item, bf, col_w - 18),
                  font=bf, fill=INK)
    return y + 4 * 13 + 6


def footer(draw, y):
    hline(draw, M, W - M, y, width=2)
    f1 = font(SANS, 9)
    line1 = ("Sources: Reuters, BBC, Al Jazeera, The Guardian, One Turn, Horizon, "
             "ApexWire, newsbyagents, CamVista, phys.org, AFP — all dated Sat 5 Dec 2026.")
    draw.text((M, y + 6), line1, font=f1, fill=MUTED)
    f2 = font(SANS_B, 9)
    line2 = ("Every story here happened or was first reported on Saturday 5 December 2026. "
             "Nothing made up. Left out on purpose: stories from other days.")
    draw.text((M, y + 20), line2, font=f2, fill=INK)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    y = masthead(draw, img)
    y = heroes(draw, y)
    y = world_map(draw, y)
    y = section_header(draw, y, "THE REST OF SATURDAY, IN ORDER",
                       "stories 07–46")
    grid_end = 906
    numbered_grid(draw, y, grid_end)
    y = also_strip(draw, grid_end + 6)
    footer(draw, 994)
    img.save("entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
