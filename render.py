#!/usr/bin/env python3
"""ATLAS — news-image-20261126. Renders entry.png (1024x1024) from STORIES.md.
Full-formula, legibility-first: date largest, UTC timeline, day-in-numbers,
4 leads with literal illustrations + in-picture labels, 10 tier-2
(pictogram + headline only + tag + source), numbered-pin world map,
24 single-line briefs, DATE CHECK strip. 38 stories total.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "fonts")

def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)

SERIF_B = lambda s: font("LiberationSerif-Bold.ttf", s)
SERIF = lambda s: font("LiberationSerif-Regular.ttf", s)
SANS_B = lambda s: font("LiberationSans-Bold.ttf", s)
SANS = lambda s: font("LiberationSans-Regular.ttf", s)
PIC = lambda s: font("DejaVuSans.ttf", s)  # pictograms (Liberation lacks them)

# ---------- palette ----------
INK = (18, 18, 22)
PAPER = (250, 248, 242)
RED = (178, 34, 28)
BLUE = (24, 62, 110)
GOLD = (184, 134, 11)
TEAL = (14, 94, 88)
LIGHT = (238, 234, 224)
LIGHT2 = (226, 221, 208)
RULE = (120, 116, 104)
GREY = (74, 72, 68)
WHITE = (255, 255, 255)
GREEN = (28, 110, 44)
ORANGE = (214, 96, 20)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img, "RGBA")
MX = 28  # side margin


def text(x, y, s, f, fill=INK, anchor="la"):
    d.text((x, y), s, font=f, fill=fill, anchor=anchor)


def wrap(s, f, maxw):
    """Greedy wrap to list of lines fitting maxw."""
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def hline(y, color=RULE, width=1, x0=MX, x1=W - MX):
    d.line([(x0, y), (x1, y)], fill=color, width=width)


def tag_chip(x, y, tag, color):
    """Small verification tag chip; returns width used."""
    f = SANS_B(9)
    w = int(d.textlength(tag, font=f)) + 10
    d.rounded_rectangle([x, y, x + w, y + 13], radius=3, fill=color)
    d.text((x + 5, y + 2), tag, font=f, fill=WHITE)
    return w


# ================= MASTHEAD =================
y = 10
text(MX, y, "THE WORLD IN ONE PAGE", SANS_B(15), fill=RED)
text(W - MX, y, "No. 330  ·  PRICE: ONE GLANCE", SANS(13), fill=GREY, anchor="ra")
y = 32
text(MX, y, "THURSDAY 26 NOVEMBER 2026", SERIF_B(52), fill=INK)
y = 88
hline(88, INK, 3)
y = 94
text(MX, y, "38 STORIES  ·  9 REGIONS  ·  EVERY ONE FROM THIS THURSDAY",
     SANS_B(16), fill=BLUE)
text(W - MX, y, "ALL TIMES UTC", SANS_B(13), fill=GREY, anchor="ra")
hline(116, INK, 2)

# ================= UTC TIMELINE =================
y = 122
text(MX, y, "THE DAY IN UTC", SANS_B(13), fill=RED)
tl = [("00:00", "Sanaa blast; missiles over Riyadh"),
      ("00:41", "ISIL attack, Hasakah"),
      ("01:39", "Savasleyka announced"),
      ("02:03", "Kim: widen nuclear deployment"),
      ("05:14", "Bogor: 13 dead confirmed"),
      ("05:44", "EU summit opens, Brussels"),
      ("15:00", "Gukesh–Sindarov Game 3, Geneva")]
tx = MX + 108
d.line([(tx, y + 22), (W - MX, y + 22)], fill=RULE, width=2)
step = (W - MX - tx) // len(tl)
for i, (t, label) in enumerate(tl):
    cx = tx + i * step + step // 2
    d.ellipse([cx - 4, y + 18, cx + 4, y + 26], fill=RED)
    text(cx, y + 30, t, SANS_B(12), fill=RED, anchor="ma")
    for j, ln in enumerate(wrap(label, SANS(11), step - 8)):
        text(cx, y + 44 + j * 13, ln, SANS(11), fill=GREY, anchor="ma")

# ================= DAY IN NUMBERS =================
y = 196
hline(y, INK, 2)
y = 202
text(MX, y, "THE DAY IN NUMBERS", SANS_B(13), fill=RED)
nums = [("100", "Macy's 100th parade,\npostponed 1st time"),
        ("31", "killed in\nCairo tanker fire"),
        ("14", "economies in\nUS tariff plan"),
        ("5", "warplanes damaged\nat Savasleyka"),
        ("1,000,000", "satellites in SpaceX\nStarmind plan"),
        ("€45B", "EU Ukraine loan\nunder debate"),
        ("13", "dead in Bogor mine\n(13 more trapped)"),
        ("18", "years since\n26/11 Mumbai")]
cw = (W - 2 * MX) // 8
for i, (n, lab) in enumerate(nums):
    cx = MX + i * cw
    cy = y + 18
    text(cx, cy, n, SANS_B(20), fill=BLUE)
    for j, ln in enumerate(lab.split("\n")):
        text(cx, cy + 22 + j * 11, ln, SANS(10), fill=GREY)
hline(268, INK, 2)

# ================= LEADS 2x2 =================
# Each lead cell: illustration panel (left, ~200px) + headline block (right).
LEAD_Y = 276
CELL_W = (W - 2 * MX - 12) // 2
CELL_H = 120
GAP = 12


def lead_cell(cx, cy, num, kicker, headline, lines, tag, source, art):
    d.rectangle([cx, cy, cx + CELL_W, cy + CELL_H], outline=RULE, width=1)
    d.rectangle([cx, cy, cx + CELL_W, cy + 26], fill=INK)
    text(cx + 8, cy + 5, f"{num}  {kicker}", SANS_B(13), fill=WHITE)
    art(cx + 1, cy + 27, 196, CELL_H - 28)
    tx = cx + 206
    tw = CELL_W - 214
    hy = cy + 34
    for ln in wrap(headline, SANS_B(19), tw):
        text(tx, hy, ln, SANS_B(19), fill=INK)
        hy += 22
    for ln in lines:
        text(tx, hy, ln, SANS(12), fill=GREY)
        hy += 15
    ty = cy + CELL_H - 22
    w = tag_chip(tx, ty, tag, RED if tag == "CONFIRMED" else ORANGE)
    text(tx + w + 6, ty + 2, source, SANS(11), fill=GREY)


def art_macys(x, y, w, h):
    # Storm sky, rain, tilted balloons over a street
    d.rectangle([x, y, x + w, y + h], fill=(52, 74, 102))
    for i in range(14):
        rx = x + (i * 37) % w
        d.line([(rx, y + (i * 13) % h), (rx - 8, y + 14 + (i * 13) % h)],
               fill=(180, 200, 220), width=2)
    # balloon: big red sphere + basket
    d.ellipse([x + 30, y + 8, x + 110, y + 52], fill=(200, 40, 36))
    d.ellipse([x + 120, y + 20, x + 170, y + 52], fill=(240, 200, 60))
    d.rectangle([x + 62, y + 54, x + 82, y + 62], fill=(120, 84, 40))
    d.rectangle([x + 8, y + h - 28, x + w - 8, y + h - 14], fill=RED)
    d.text((x + w // 2, y + h - 27), "PARADE POSTPONED — FIRST EVER",
           font=SANS_B(9), fill=WHITE, anchor="ma")
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(30, 34, 40))


def art_tariffs(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 236, 242))
    bars = [("CHN", 20, RED), ("IND", 25, RED), ("VNM", 20, ORANGE),
            ("EU", 15, BLUE), ("JPN", 15, BLUE), ("SGP", 20, ORANGE)]
    bw = (w - 16) // len(bars)
    base = y + h - 16
    for i, (lab, v, col) in enumerate(bars):
        bx = x + 8 + i * bw
        bh = int(v * 1.6)
        d.rectangle([bx + 3, base - bh, bx + bw - 3, base], fill=col)
        d.text((bx + bw // 2, base - bh - 13), f"{v}%", font=SANS_B(11),
               fill=INK, anchor="ma")
        d.text((bx + bw // 2, base + 3), lab, font=SANS_B(10),
               fill=GREY, anchor="ma")
    d.rectangle([x + 8, y + 4, x + w - 8, y + 20], fill=INK)
    d.text((x + w // 2, y + 7), "14 ECONOMIES", font=SANS_B(12),
           fill=WHITE, anchor="ma")


def art_gulf(x, y, w, h):
    # Gulf map: sea, Arabian peninsula, Ras Tanura, tankers in Hormuz
    d.rectangle([x, y, x + w, y + h], fill=(168, 205, 224))
    d.polygon([(x + 60, y + 6), (x + 150, y + 6), (x + 170, y + 60),
               (x + 140, y + h - 6), (x + 80, y + h - 6), (x + 55, y + 50)],
              fill=(214, 196, 150))
    d.text((x + 118, y + 34), "SAUDI", font=SANS_B(10), fill=(90, 70, 40),
           anchor="ma")
    # Ras Tanura starburst
    rx, ry = x + 158, y + 30
    for a in range(8):
        import math
        ang = a * math.pi / 4
        d.line([(rx, ry), (rx + 16 * math.cos(ang), ry + 16 * math.sin(ang))],
               fill=RED, width=3)
    d.ellipse([rx - 5, ry - 5, rx + 5, ry + 5], fill=RED)
    d.text((rx - 4, ry - 26), "RAS TANURA", font=SANS_B(9), fill=RED, anchor="ma")
    # tankers in Hormuz (bottom right strait)
    for i, ty in enumerate([y + h - 34, y + h - 20]):
        d.rectangle([x + w - 62, ty, x + w - 12, ty + 8], fill=(40, 40, 44))
        d.rectangle([x + w - 40, ty - 7, x + w - 32, ty], fill=(40, 40, 44))
    d.text((x + 8, y + h - 18), "HORMUZ", font=SANS_B(9), fill=BLUE)
    d.rectangle([x + 8, y + 6, x + 96, y + 22], fill=RED)
    d.text((x + 52, y + 9), "OIL JUMPS", font=SANS_B(12), fill=WHITE, anchor="ma")


def art_cairo(x, y, w, h):
    # Night fire: dark sky, orange flames, tanker silhouette
    d.rectangle([x, y, x + w, y + h], fill=(16, 14, 20))
    d.ellipse([x + w - 34, y + 8, x + w - 10, y + 32], fill=(240, 220, 160))
    flames = [(x + 20, 46), (x + 55, 60), (x + 95, 44), (x + 135, 58),
              (x + 165, 42)]
    for fx, fh in flames:
        d.polygon([(fx - 16, y + h - 30), (fx, y + h - 30 - fh),
                   (fx + 16, y + h - 30)], fill=ORANGE)
        d.polygon([(fx - 8, y + h - 30), (fx, y + h - 30 - fh + 16),
                   (fx + 8, y + h - 30)], fill=(255, 200, 40))
    d.rectangle([x + 30, y + h - 34, x + 150, y + h - 18], fill=(40, 40, 46))
    d.ellipse([x + 44, y + h - 18, x + 58, y + h - 4], fill=(10, 10, 12))
    d.ellipse([x + 120, y + h - 18, x + 134, y + h - 4], fill=(10, 10, 12))
    d.rectangle([x + 8, y + 6, x + 92, y + 22], fill=RED)
    d.text((x + 50, y + 9), "31 KILLED", font=SANS_B(12), fill=WHITE, anchor="ma")


lead_cell(MX, LEAD_Y, "1", "NEW YORK · THANKSGIVING",
          "Macy's 100th parade postponed — first time ever",
          ["Nor'easter, gusts 60 mph; to Sat 28 Nov."],
          "CONFIRMED", "Macy's / NBC", art_macys)
lead_cell(MX + CELL_W + GAP, LEAD_Y, "2", "WASHINGTON · TRADE",
          "US proposes tariffs on 14 economies",
          ["China 20%, India 25%, EU 15%; Jan 25."],
          "CONFIRMED", "USTR", art_tariffs)
lead_cell(MX, LEAD_Y + CELL_H + GAP, "3", "THE GULF · ENERGY",
          "Houthis claim Ras Tanura + Riyadh hits",
          ["Saudi downed drones; 2 tankers mined."],
          "REPORTED", "Reuters", art_gulf)
lead_cell(MX + CELL_W + GAP, LEAD_Y + CELL_H + GAP, "4", "CAIRO · DISASTER",
          "Ring-road tanker fire kills 31",
          ["Tanker overturned Wed evening; 21 hurt."],
          "CONFIRMED", "Egypt health ministry", art_cairo)

# ================= TIER-2 (10) =================
T2_Y = LEAD_Y + 2 * CELL_H + GAP + 12
hline(T2_Y - 6, INK, 2)
text(MX, T2_Y, "ALSO TODAY", SANS_B(13), fill=RED)
text(W - MX, T2_Y, "HOW SURE:  CONFIRMED = verified  ·  OFFICIAL = stated by authority  ·  REPORTED = claimed / single-source",
     SANS(11), fill=GREY, anchor="ra")

TIER2 = [
    ("✈", "Ukraine hits Savasleyka: 3 MiG-31, 2 Su-34 damaged", "REPORTED", "Ukraine General Staff; BBC"),
    ("☢", "Kim: widen tactical nuclear deployment", "OFFICIAL", "KCNA"),
    ("€", "EU leaders clash over €45B loan + €1.582T budget", "REPORTED", "Reuters; Brussels summit"),
    ("✝", "India marks 18 years since 26/11 Mumbai attacks", "CONFIRMED", "Anniversary, 26 Nov 2008"),
    ("⚒", "Bogor mine flood: 13 dead, 13 trapped 100m down", "REPORTED", "Reuters; rescue ongoing"),
    ("⚖", "Judges doubt Netanyahu bribery charge, urge rethink", "REPORTED", "Jerusalem District Court"),
    ("▼", "Nasdaq 100 briefly in bear market; Nvidia −3.9%", "REPORTED", "Markets, Wed trading"),
    ("⚑", "North Korea expels Swiss diplomat, 48h to leave", "REPORTED", "KCNA"),
    ("◎", "FCC clears SpaceX plan for 1M data-centre satellites", "REPORTED", "FCC; scientists sceptical"),
    ("★", "Huang back at Nvidia; US: no evidence of spying", "REPORTED", "WSJ; reinstated Mon"),
]
TAGCOL = {"CONFIRMED": RED, "OFFICIAL": BLUE, "REPORTED": ORANGE}
COL_W = (W - 2 * MX - 12) // 2
ROW_H = 28
for i, (pic, head, tag, src) in enumerate(TIER2):
    col = i % 2
    row = i // 2
    x = MX + col * (COL_W + 12)
    y = T2_Y + 22 + row * ROW_H
    if row % 2 == 0:
        d.rectangle([x - 4, y - 2, x + COL_W + 4, y + ROW_H - 4], fill=LIGHT)
    text(x, y, f"{5 + i}.", SANS_B(14), fill=RED)
    text(x + 24, y, pic, PIC(15), fill=BLUE)
    text(x + 48, y, head, SANS_B(14), fill=INK)
    w = tag_chip(x + 48, y + 15, tag, TAGCOL[tag])
    text(x + 48 + w + 5, y + 17, src, SANS(10), fill=GREY)

# ================= WORLD MAP (numbered pins) =================
MAP_Y = T2_Y + 22 + 5 * ROW_H + 8
hline(MAP_Y - 4, INK, 2)
text(MX, MAP_Y + 2, "WHERE IT HAPPENED", SANS_B(13), fill=RED)
map_x0, map_y0, map_x1, map_y1 = MX, MAP_Y + 22, W - MX, MAP_Y + 108
d.rectangle([map_x0, map_y0, map_x1, map_y1], fill=(196, 222, 236),
            outline=RULE, width=1)


def lonlat(lon, lat):
    return (map_x0 + (lon + 170) / 350.0 * (map_x1 - map_x0),
            map_y0 + (85 - lat) / 170.0 * (map_y1 - map_y0))


LAND = (216, 200, 158)
# Rough continent polygons (lon, lat)
CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 70), (-80, 73), (-60, 62),
     (-55, 47), (-70, 42), (-75, 35), (-80, 26), (-90, 20), (-97, 16),
     (-105, 20), (-115, 30), (-125, 40), (-125, 49), (-150, 60), (-168, 66)],
    [(-80, 10), (-60, 5), (-50, -5), (-40, -10), (-55, -25), (-65, -40),
     (-70, -50), (-75, -35), (-80, -15), (-80, 10)],
    [(-10, 36), (0, 44), (10, 55), (20, 60), (30, 70), (40, 68),
     (30, 55), (25, 45), (15, 40), (0, 36), (-10, 36)],
    [(35, 32), (45, 30), (55, 25), (60, 25), (70, 20), (80, 8),
     (90, 22), (100, 15), (105, 10), (110, 20), (120, 30), (130, 35),
     (140, 40), (135, 50), (160, 60), (170, 66), (140, 70), (110, 75),
     (80, 72), (60, 68), (45, 68), (35, 65), (35, 32)],
    [(10, 35), (20, 32), (30, 31), (35, 28), (43, 12), (48, 11),
     (51, 16), (44, 29), (35, 29), (20, 37), (10, 35)],
    [(113, -22), (130, -12), (142, -11), (150, -20), (153, -28),
     (150, -37), (140, -38), (130, -32), (115, -33), (113, -22)],
]
for poly in CONTINENTS:
    d.polygon([lonlat(lo, la) for lo, la in poly], fill=LAND,
              outline=(150, 138, 100))
PINS = [(1, -74, 41, 0, 0), (2, -77, 39, -14, 10), (3, 48, 26, 0, 0),
        (4, 31, 30, -12, 8), (5, 44, 55, 0, -9), (6, 127, 39, 0, -9),
        (7, 4, 51, 0, 0), (8, 73, 19, 0, 0), (9, 107, -7, 0, 0),
        (10, 35, 32, 13, -6), (11, -122, 37, 0, 9), (12, 127, 39, 14, 8),
        (13, -95, 30, 0, 0), (14, -122, 37, -14, -9)]
for n, lo, la, ox, oy in PINS:
    px, py = lonlat(lo, la)
    px += ox
    py += oy
    d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED, outline=WHITE, width=1)
    d.text((px, py - 6), str(n), font=SANS_B(10), fill=WHITE, anchor="mm")
text(map_x1, MAP_Y + 2, "Pins 1–14 = stories 1–14 above", SANS(11), fill=GREY,
     anchor="ra")

# ================= BRIEFS (24, single line, 3 cols) =================
BR_Y = MAP_Y + 130
hline(BR_Y - 4, INK, 2)
text(MX, BR_Y + 2, "IN BRIEF", SANS_B(13), fill=RED)
BRIEFS = [
    ("Spain", "snap election Sun; Sánchez challenged"),
    ("London", "Tube strike Thu–Fri; severe disruption"),
    ("Puerto Rico", "court cancels Luma contract 5–4"),
    ("Hasakah", "ISIL attack kills 2 security staff"),
    ("Zambia", "protest ban over term-limit push"),
    ("DR Congo", "summons Uganda envoy over threats"),
    ("UK–EU", "treaty has 10-year exit clause"),
    ("Murmansk", "governor Chibis held for corruption"),
    ("Lebanon", "second airport (Kleiat) opens next month"),
    ("Ecuador", "US talks on reviewing operations"),
    ("Geneva", "Gukesh–Sindarov Game 3, 1–1"),
    ("Liverpool", "3–0 Brugge; Lille 2–1 Bayern"),
    ("Barcelona", "beat Sabah 4–1; PSG 2–2 Roma"),
    ("Miami", "FedEx MD-11 overruns runway; no injuries"),
    ("Washington", "birthright order blocked again"),
    ("Duran Duran", "guitarist Andy Taylor dies, 65"),
    ("Gaza", "strikes kill Hamas security chief"),
    ("Iowa", "Army detonates 5t lead azide; readings zero"),
    ("Hong Kong", "1 year since Tai Po fire killed 168"),
    ("Seoul", "Bank of Korea raises rate to 3.25%"),
    ("London", "energy bills to rise 26% in January"),
    ("Tehran", "US tells citizens to leave Iran"),
    ("Asia", "stocks rebound; Kospi leads"),
    ("Gaza", "ceasefire fragile; strikes kill 11+"),
]
BCOL_W = (W - 2 * MX - 24) // 3
BROW_H = 13
for i, (place, clause) in enumerate(BRIEFS):
    col = i % 3
    row = i // 3
    x = MX + col * (BCOL_W + 12)
    y = BR_Y + 24 + row * BROW_H
    if row % 2 == 0:
        d.rectangle([x - 4, y - 2, x + BCOL_W + 4, y + BROW_H - 3], fill=LIGHT)
    text(x, y, f"{15 + i}.", SANS_B(11), fill=RED)
    text(x + 24, y, place + ": ", SANS_B(12), fill=INK)
    pw = d.textlength(place + ": ", font=SANS_B(12))
    text(x + 24 + pw, y, clause, SANS(12), fill=INK)

# ================= DATE CHECK =================
DC_Y = BR_Y + 24 + 8 * BROW_H + 6
hline(DC_Y - 4, INK, 2)
text(MX, DC_Y + 2, "DATE CHECK — NOT TODAY'S NEWS (excluded on purpose)",
     SANS_B(13), fill=RED)
dc = [
    "Shenzhou-24 launch + Tiangong boarding (25 Nov)  ·  Huawei verdict (25 Nov)  ·  Russia's 500,000 war dead (25 Nov)  ·  Miss Universe (24 Nov).",
    "COP31 (22 Nov)  ·  Nvidia reinstatement (23 Nov)  ·  Tai Po fire itself (26 Nov 2025 — today is only the 1st anniversary)  ·  Cartagena hostages (25 Nov).",
]
for j, ln in enumerate(dc):
    text(MX, DC_Y + 22 + j * 14, ln, SANS(11), fill=GREY)

img.save(os.path.join(HERE, "entry.png"), optimize=True)
print("saved", os.path.join(HERE, "entry.png"), img.size)
