"""Render one 1024x1024 PNG summing up world news of Sunday 6 December 2026.
Draws everything with Pillow shapes/text only. No network, no external images.
Output: entry.png next to this file.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def f(size, bold=True):
    return ImageFont.truetype(FB if bold else FR, size)


BG = (13, 22, 38)
PANEL = (22, 36, 58)
CARD = (247, 243, 233)
INK = (18, 24, 34)
WHITE = (245, 247, 250)
GOLD = (255, 196, 64)
RED = (214, 48, 49)
GREEN = (0, 150, 100)
BLUE = (30, 110, 200)
GREY = (150, 165, 185)

TAGC = {"OFFICIAL": GREEN, "CONFIRMED": BLUE, "REPORTED": (200, 120, 20)}

# num, big number, headline, source, tag, region, pin(x,y in map 0..1), icon kind
CARDS = [
    (1, "1961", "US military executes Fort Hood\nattacker by firing squad — first\nmilitary execution since 1961", "BBC / CNN", "CONFIRMED", "TEXAS, USA", (0.20, 0.38), "star"),
    (2, "8 dead", "Militants attack Reko Diq mine,\nBalochistan: 8 killed incl. 3\nforeigners, dozens held hostage", "BBC", "CONFIRMED", "PAKISTAN", (0.65, 0.40), "mine"),
    (3, "5 ships", "Five tankers ablaze in Strait of\nHormuz; IRGC says blockade\nviolated — claim unverified", "UKMTO / tafs.uz", "REPORTED", "HORMUZ", (0.62, 0.44), "ship"),
    (4, "80+ hurt", "Hezbollah calls indefinite\nprotests in Lebanon; 80+ soldiers\n& security injured in Beirut", "PM Salam", "CONFIRMED", "LEBANON", (0.57, 0.38), "flag"),
    (5, "OFFLINE", "Greece shuts tax portal for hours\nafter cyberattack on government\ndigital system", "BBC / tafs.uz", "CONFIRMED", "GREECE", (0.54, 0.34), "lock"),
    (6, "2 launchers", "Saudi-led coalition says it struck\n2 ballistic-missile launchers in\nSanaa & Dhamar, Yemen", "Coalition stmt", "OFFICIAL", "YEMEN", (0.60, 0.48), "rocket"),
    (7, "Age 18", "Israeli forces kill 18-year-old\nPalestinian in Beit Fajjar raid,\nsouth of Bethlehem", "Pal. Health Min.", "REPORTED", "WEST BANK", (0.57, 0.41), "pin"),
    (8, "5th card", "King Charles III & Queen Camilla\nunveil 2026 Christmas card —\n5th since accession in 2022", "Buckingham Palace", "OFFICIAL", "UK", (0.48, 0.28), "crown"),
    (9, "0 casualties", "Machado convoy attacked with\nstones & sticks in Portuguesa,\nVenezuela; press cars damaged", "Local media", "REPORTED", "VENEZUELA", (0.27, 0.55), "car"),
    (10, "227,642", "Northern Cyprus votes today:\n50 assembly seats, 18 mayors,\n998 polling stations", "Supreme Election Bd", "OFFICIAL", "CYPRUS", (0.56, 0.36), "ballot"),
    (11, "Drones", "India's drone makers race to\nbuild home-grown attack fleet\namid Pakistan build-up", "SCMP", "REPORTED", "INDIA", (0.68, 0.45), "drone"),
    (12, "61st", "PM Modi attends 61st All-India\nDGP/IGP conference at IISER\nTirupati, Andhra Pradesh", "Daily Jagran", "OFFICIAL", "INDIA", (0.70, 0.48), "badge"),
    (13, "P1", "Hadjar takes maiden F1 pole in\nAbu Dhabi ahead of Antonelli &\nRussell; Grand Prix today", "Dailyworld", "CONFIRMED", "UAE", (0.61, 0.46), "car"),
]

BRIEFS = [
    ("IAEA: Russia & Ukraine agree local ceasefire for ZNPP repairs", "IAEA", "OFFICIAL"),
    ("Czech PM Babis begins official visit to Vietnam (to 9 Dec)", "Reuters diary", "OFFICIAL"),
    ("Indonesia shows $194bn pipeline at New Asia Forum, Bali", "Jagran", "REPORTED"),
    ("Henna joins UNESCO heritage list; India's total reaches 17", "UNESCO/Jagran", "OFFICIAL"),
    ("India & Angola sign 7 MoUs after Joint Commission", "Jagran", "OFFICIAL"),
    ("India ranks 52nd in first governance index", "Jagran", "REPORTED"),
    ("KL Rahul named India ODI vice-captain, replaces Iyer", "Jagran", "CONFIRMED"),
    ("Gukesh draws Game 8 vs Sindarov, World Chess Champs", "Jagran", "CONFIRMED"),
    ("Akhil Sheoran wins gold, 69th National Shooting, Pune", "Jagran", "CONFIRMED"),
    ("Kuwait historic 1st ODI win v Canada; UAE beat Jersey by 8 wkts", "Dailyworld", "CONFIRMED"),
    ("India A women sweep England A 3-0; Vrinda 83 off 27", "Dailyworld", "CONFIRMED"),
    ("SMAT final today: Baroda v Andhra, 16:30 IST, Nagpur", "Cricfacts", "OFFICIAL"),
    ("Regina Humane Society 'on track' for 2026 volunteer record", "CTV", "REPORTED"),
    ("Search for swimmer missing after suspected shark attack, Narooma", "ABC via take.news", "REPORTED"),
    ("Back-burning planned for Tasmanian bushfire before severe winds", "take.news", "REPORTED"),
    ("Sightsavers to train 3,500 young Nigerians with disabilities", "Punch", "REPORTED"),
    ("Lagos APC sets 10 Dec primary to replace late Sen. Adebule", "Punch", "REPORTED"),
    ("Ghana ranks among priciest Christmas destinations", "take.news", "REPORTED"),
    ("Bondi victim's father embraces officer who shot gunman", "take.news", "REPORTED"),
    ("NZ tightens golden-visa integrity rules", "take.news", "REPORTED"),
]

TIMELINE = [
    ("00:00", "SCMP India drones"),
    ("00:20", "Hormuz tankers"),
    ("00:25", "Machado convoy"),
    ("00:34", "Beirut protests"),
    ("01:33", "Greece cyberattack"),
    ("01:35", "Yemen strikes"),
    ("03:10", "Royal card / Beit Fajjar"),
    ("TODAY", "Cyprus vote · F1 GP · SMAT final"),
]

NUMBERS = [
    ("227,642", "Cyprus voters"),
    ("80+", "injured, Beirut"),
    ("8", "killed, Reko Diq"),
    ("5", "tankers ablaze"),
    ("$194bn", "Bali pipeline"),
    ("3,500", "to train, Nigeria"),
]

EXCLUDED = ("DATE CHECK — deliberately excluded (other days): Warren Buffett dies at 96 (4 Dec) · "
            "Nvidia delays 10-Q (5 Dec) · Sarov nuclear-centre fire, 5 dead (4 Dec) · "
            "Trump picks Mike Waltz (5 Dec) · Bolton jailed 6 months (5 Dec) · "
            "China tunnel fire kills 26 (5 Dec) · Cuba leaflet plane (5 Dec) · F-16 pilot rescued (5 Dec)")


def wrap(draw, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_icon(d, kind, cx, cy, s, col):
    if kind == "star":
        d.polygon([(cx, cy - s), (cx + s * .3, cy - s * .3), (cx + s, cy - s * .25),
                   (cx + s * .45, cy + s * .25), (cx + s * .6, cy + s), (cx, cy + s * .55),
                   (cx - s * .6, cy + s), (cx - s * .45, cy + s * .25), (cx - s, cy - s * .25),
                   (cx - s * .3, cy - s * .3)], fill=col)
    elif kind == "ship":
        d.polygon([(cx - s, cy + s * .3), (cx + s, cy + s * .3), (cx + s * .6, cy + s), (cx - s * .6, cy + s)], fill=col)
        d.rectangle([cx - s * .5, cy - s * .5, cx + s * .2, cy + s * .3], fill=col)
        d.line([cx + s * .5, cy - s, cx + s * .5, cy + s * .3], fill=col, width=4)
    elif kind == "crown":
        d.polygon([(cx - s, cy + s * .6), (cx - s, cy - s * .4), (cx - s * .4, cy + s * .1),
                   (cx, cy - s * .8), (cx + s * .4, cy + s * .1), (cx + s, cy - s * .4),
                   (cx + s, cy + s * .6)], fill=col)
    elif kind == "lock":
        d.rectangle([cx - s * .7, cy - s * .1, cx + s * .7, cy + s * .8], fill=col)
        d.arc([cx - s * .5, cy - s * .9, cx + s * .5, cy + s * .2], 180, 360, fill=col, width=5)
    elif kind == "rocket":
        d.polygon([(cx, cy - s), (cx + s * .45, cy + s * .2), (cx + s * .2, cy + s), (cx - s * .2, cy + s), (cx - s * .45, cy + s * .2)], fill=col)
    elif kind == "ballot":
        d.rectangle([cx - s * .8, cy - s * .2, cx + s * .8, cy + s * .8], fill=col)
        d.rectangle([cx - s * .4, cy - s, cx + s * .4, cy - s * .1], outline=col, width=4)
    elif kind == "drone":
        d.ellipse([cx - s * .3, cy - s * .3, cx + s * .3, cy + s * .3], fill=col)
        for dx, dy in [(-1, -1), (1, -1), (-1, 1), (1, 1)]:
            d.line([cx, cy, cx + dx * s * .8, cy + dy * s * .8], fill=col, width=4)
            d.ellipse([cx + dx * s * .8 - 5, cy + dy * s * .8 - 5, cx + dx * s * .8 + 5, cy + dy * s * .8 + 5], fill=col)
    elif kind == "car":
        d.rounded_rectangle([cx - s, cy - s * .1, cx + s, cy + s * .5], 6, fill=col)
        d.rounded_rectangle([cx - s * .5, cy - s * .6, cx + s * .4, cy], 6, fill=col)
        for dx in (-0.55, 0.55):
            d.ellipse([cx + dx * s - 7, cy + s * .4, cx + dx * s + 7, cy + s * .4 + 14], fill=INK)
    elif kind in ("mine", "badge", "flag", "pin"):
        d.polygon([(cx, cy - s), (cx + s * .7, cy), (cx, cy + s), (cx - s * .7, cy)], fill=col)
        d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=WHITE)
    else:
        d.ellipse([cx - s * .7, cy - s * .7, cx + s * .7, cy + s * .7], fill=col)


def draw_map(d, x0, y0, x1, y1):
    d.rounded_rectangle([x0, y0, x1, y1], 12, fill=(28, 52, 86), outline=GREY, width=2)
    land = (58, 96, 140)
    mw, mh = x1 - x0, y1 - y0

    def P(px, py):
        return (x0 + px * mw, y0 + py * mh)

    blobs = [
        [(0.05, 0.30), (0.28, 0.22), (0.30, 0.45), (0.18, 0.55), (0.06, 0.48)],          # N America
        [(0.24, 0.58), (0.34, 0.60), (0.32, 0.85), (0.26, 0.90), (0.23, 0.70)],          # S America
        [(0.46, 0.28), (0.58, 0.24), (0.60, 0.38), (0.50, 0.42), (0.45, 0.36)],          # Europe
        [(0.48, 0.45), (0.60, 0.44), (0.62, 0.68), (0.54, 0.78), (0.48, 0.60)],          # Africa
        [(0.58, 0.22), (0.88, 0.20), (0.90, 0.45), (0.74, 0.55), (0.62, 0.42)],          # Asia
        [(0.78, 0.62), (0.90, 0.62), (0.90, 0.78), (0.79, 0.78)],                        # Australia
    ]
    for b in blobs:
        d.polygon([P(px, py) for px, py in b], fill=land)
    for c in CARDS:
        px, py = P(c[6][0], c[6][1])
        d.ellipse([px - 11, py - 11, px + 11, py + 11], fill=RED, outline=WHITE, width=2)
        t = str(c[0])
        d.text((px - d.textlength(t, font=f(13)) / 2, py - 8), t, font=f(13), fill=WHITE)
    d.text((x0 + 10, y0 + 8), "WORLD MAP — pins match card numbers", font=f(13), fill=WHITE)


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # Header
    d.rectangle([0, 0, W, 86], fill=(8, 14, 26))
    d.text((24, 10), "THE WORLD IN ONE IMAGE", font=f(17), fill=GOLD)
    d.text((24, 34), "Sunday 6 December 2026", font=f(40), fill=WHITE)
    d.text((640, 14), "33 verified stories", font=f(20), fill=WHITE)
    d.text((640, 42), "v1 — early Sunday UTC", font=f(15, False), fill=GREY)
    d.text((640, 62), "Sources on every card", font=f(15, False), fill=GREY)

    # Map left, day-in-numbers right of it
    draw_map(d, 16, 96, 620, 262)
    d.rounded_rectangle([632, 96, 1008, 262], 12, fill=PANEL, outline=GREY, width=2)
    d.text((646, 106), "DAY IN NUMBERS", font=f(16), fill=GOLD)
    yy = 134
    for num, lab in NUMBERS:
        d.text((646, yy), num, font=f(19), fill=WHITE)
        d.text((646 + d.textlength(num, font=f(19)) + 10, yy + 3), lab, font=f(14, False), fill=GREY)
        yy += 21

    # Cards grid 4 cols x 4 rows (13 cards)
    gx, gy, cw, ch, gap = 16, 272, 240, 108, 8
    for i, c in enumerate(CARDS):
        col, row = i % 4, i // 4
        x, y = gx + col * (cw + gap), gy + row * (ch + gap)
        d.rounded_rectangle([x, y, x + cw, y + ch], 10, fill=CARD)
        d.ellipse([x + 8, y + 8, x + 34, y + 34], fill=RED)
        t = str(c[0])
        d.text((x + 21 - d.textlength(t, font=f(15)) / 2, y + 13), t, font=f(15), fill=WHITE)
        draw_icon(d, c[7], x + cw - 30, y + 26, 15, BLUE)
        d.text((x + 42, y + 8), c[1], font=f(21), fill=INK)
        ly = y + 40
        for line in c[2].split("\n"):
            d.text((x + 10, ly), line, font=f(12, False), fill=INK)
            ly += 15
        tag = c[4]
        tw = d.textlength(tag, font=f(10)) + 12
        d.rounded_rectangle([x + 10, y + ch - 22, x + 10 + tw, y + ch - 6], 4, fill=TAGC[tag])
        d.text((x + 16, y + ch - 20), tag, font=f(10), fill=WHITE)
        d.text((x + 16 + tw, y + ch - 20), f"{c[3]} · {c[5]}", font=f(10, False), fill=(90, 90, 90))

    # Briefs strip
    by = gy + 4 * (ch + gap) + 4
    d.rounded_rectangle([16, by, 1008, by + 138], 10, fill=PANEL, outline=GREY, width=2)
    d.text((28, by + 7), "ALSO TODAY — 20 MORE VERIFIED STORIES", font=f(15), fill=GOLD)
    colw = 486
    for i, (h, src, tag) in enumerate(BRIEFS):
        col = 0 if i < 10 else 1
        r = i if i < 10 else i - 10
        x = 28 + col * colw
        y = by + 30 + r * 11
        d.ellipse([x, y + 2, x + 7, y + 9], fill=TAGC[tag])
        txt = f"{h} ({src})"
        d.text((x + 12, y), txt, font=f(9, False), fill=WHITE)

    # Timeline
    ty = by + 146
    d.text((16, ty), "UTC TIMELINE — 6 DEC 2026", font=f(14), fill=GOLD)
    tx = 16
    for time, lab in TIMELINE:
        d.ellipse([tx, ty + 24, tx + 10, ty + 34], fill=GOLD)
        d.text((tx, ty + 38), time, font=f(11), fill=WHITE)
        for j, ln in enumerate(wrap(d, lab, f(10, False), 110)):
            d.text((tx, ty + 54 + j * 12), ln, font=f(10, False), fill=GREY)
        tx += 124
    d.line([16, ty + 29, 1008, ty + 29], fill=GREY, width=2)

    # DATE CHECK footer
    fy = ty + 92
    d.rounded_rectangle([16, fy, 1008, fy + 52], 8, fill=(40, 30, 18), outline=GOLD, width=2)
    for j, ln in enumerate(wrap(d, EXCLUDED, f(11, False), 960)):
        d.text((28, fy + 7 + j * 14), ln, font=f(11, False), fill=(255, 230, 170))

    img.save(OUT, optimize=True)
    print(f"wrote {OUT} {os.path.getsize(OUT)} bytes")


if __name__ == "__main__":
    main()
