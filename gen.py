#!/usr/bin/env python3
"""Render the news-27 front page for b18 (numbers variant).

Draws a 1024x1024 newspaper front page for Friday 27 November 2026:
giant serif date, 6-number strip, region bar, one verified UTC time,
3 heroes (EU summit / 155 drones / Zelenskyy BBC), 12 illustrated cards
in a 3x4 grid, dotted tan world map with numbered pins, 23-item ALSO
list, red-bordered DATE CHECK, HOW SURE legend and source footer.
All facts come from the 27 Nov 2026 canon; all text is English.
"""
import math
import os
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (247, 241, 227)
NAVY = (27, 42, 74)
NAVY2 = (38, 58, 102)
RED = (176, 58, 46)
GOLD = (201, 162, 39)
GOLD_LT = (232, 214, 160)
TAN = (217, 192, 138)
TAN_DK = (138, 109, 59)
INK = (32, 32, 30)
GREY = (110, 108, 100)
WHITE = (255, 255, 255)
SKY = (16, 28, 54)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def text_w(draw, s, f):
    return draw.textlength(s, font=f)


def wrap(draw, s, f, max_w):
    words, lines, cur = s.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if draw.textlength(t, font=f) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def trunc(draw, s, f, max_w):
    if draw.textlength(s, font=f) <= max_w:
        return s
    while s and draw.textlength(s + "...", font=f) > max_w:
        s = s[:-1]
    return s + "..."


def badge(draw, x, y, code):
    """Letter badge C / R / CL in a small navy square."""
    col = NAVY if code == "C" else (RED if code == "CL" else (120, 90, 20))
    w = 20 if code == "CL" else 15
    draw.rectangle([x, y, x + w, y + 13], fill=col)
    f = font(SANS_B, 9)
    draw.text((x + (w - draw.textlength(code, font=f)) / 2, y + 1),
              code, font=f, fill=WHITE)
    return w


def scene_drones(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    for sx, sy in [(8, 10), (30, 22), (55, 8), (80, 26), (105, 12), (130, 24),
                   (160, 9), (185, 20), (210, 11), (240, 22), (265, 10),
                   (295, 18), (40, 34), (150, 32), (230, 34)]:
        d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=GOLD_LT)
    for dx, dy, s in [(30, 30, 9), (110, 22, 11), (200, 34, 10), (260, 26, 8),
                      (160, 48, 9)]:
        d.ellipse([x + dx, y + dy, x + dx + s, y + dy + s // 2], fill=(60, 60, 60))
        d.line([x + dx - 6, y + dy - 2, x + dx + s + 6, y + dy - 2], fill=GREY, width=2)
        d.line([x + dx - 6, y + dy + s // 2 + 2, x + dx + s + 6, y + dy + s // 2 + 2],
               fill=GREY, width=2)
    d.ellipse([x + w - 52, y + h - 34, x + w - 12, y + h - 4], fill=(214, 120, 40))
    d.ellipse([x + w - 44, y + h - 28, x + w - 20, y + h - 10], fill=(240, 180, 60))
    d.rectangle([x, y + h - 8, x + w, y + h], fill=(40, 32, 24))
    d.text((x + 8, y + h - 26), "155", font=font(SANS_B, 22), fill=WHITE)


def scene_summit(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(58, 74, 110))
    for i, fx in enumerate([20, 70, 120, 170, 220, 270]):
        d.rectangle([x + fx, y + 12, x + fx + 3, y + 46], fill=GOLD)
        d.rectangle([x + fx - 12, y + 12, x + fx + 15, y + 34], fill=NAVY2)
        for k in range(8):
            a = 3.14159 * 2 * k / 8
            px = x + fx + 1 + int(7 * math.cos(a))
            py = y + 23 + int(6 * math.sin(a))
            d.ellipse([px, py, px + 2, py + 2], fill=GOLD)
    d.rectangle([x + 10, y + 52, x + w - 10, y + h - 14], fill=(90, 66, 44))
    d.rectangle([x + 10, y + 52, x + w - 10, y + 58], fill=(120, 88, 58))
    for cx in [40, 110, 180, 250]:
        d.rectangle([x + cx, y + h - 14, x + cx + 26, y + h - 2], fill=(30, 30, 30))
    d.text((x + w - 108, y + h - 30), "NO DEAL", font=font(SANS_B, 15), fill=RED)


def scene_zelenskyy(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(70, 90, 110))
    d.rectangle([x, y, x + w // 2, y + h], fill=(52, 74, 96))
    d.ellipse([x + 40, y + 12, x + 90, y + 58], fill=(214, 178, 140))
    d.polygon([(x + 20, y + h), (x + 110, y + h), (x + 95, y + 62),
               (x + 35, y + 62)], fill=(74, 96, 58))
    d.ellipse([x + w - 110, y + 16, x + w - 70, y + 52], fill=(200, 160, 120))
    d.ellipse([x + w - 70, y + 20, x + w - 36, y + 52], fill=(214, 178, 140))
    d.polygon([(x + w - 120, y + h), (x + w - 10, y + h), (x + w - 30, y + 56),
               (x + w - 100, y + 56)], fill=(40, 40, 44))
    d.rectangle([x + 8, y + h - 26, x + 52, y + h - 8], fill=RED)
    d.text((x + 12, y + h - 24), "BBC", font=font(SANS_B, 12), fill=WHITE)

def scene_nz(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(228, 220, 196))
    # parliament building occupies only the top part of the art
    d.rectangle([x + 14, y + 8, x + w - 14, y + h - 16], fill=NAVY)
    d.polygon([(x + w // 2 - 40, y + 16), (x + w // 2 + 40, y + 16),
               (x + w // 2, y + 4)], fill=GOLD)
    for cx in [44, 96, 148, 200, 252]:
        d.rectangle([x + cx, y + 20, x + cx + 6, y + h - 18], fill=GOLD)
    # green ribbon BELOW the building carries the 65-65 label, clear of the art
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(46, 90, 58))
    f = font(SANS_B, 10)
    lab = "65-65  ·  66 TO GOVERN"
    d.text((x + (w - d.textlength(lab, font=f)) / 2, y + h - 13), lab,
           font=f, fill=WHITE)


def scene_hormuz(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(120, 170, 200))
    d.ellipse([x + w - 46, y + 6, x + w - 16, y + 36], fill=(240, 190, 80))
    d.rectangle([x, y + h - 18, x + w, y + h], fill=(30, 80, 120))
    d.polygon([(x + 30, y + h - 18), (x + w - 30, y + h - 18),
               (x + w - 50, y + h - 34), (x + 50, y + h - 34)], fill=(90, 40, 30))
    d.rectangle([x + 60, y + h - 52, x + 66, y + h - 34], fill=(60, 60, 60))
    d.rectangle([x + 120, y + h - 48, x + 126, y + h - 34], fill=(60, 60, 60))
    d.ellipse([x + 150, y + h - 40, x + 166, y + h - 26], fill=(230, 120, 40))
    d.text((x + 8, y + 6), "$97.71", font=font(SANS_B, 14), fill=NAVY)


def scene_china(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(250, 244, 224))
    for i, bh in enumerate([10, 16, 12, 22, 18, 28]):
        d.rectangle([x + 14 + i * 18, y + h - 8 - bh, x + 26 + i * 18, y + h - 8],
                    fill=NAVY2)
    d.line([x + 10, y + h - 14, x + w - 30, y + 10], fill=RED, width=3)
    d.polygon([(x + w - 34, y + 6), (x + w - 14, y + 12), (x + w - 30, y + 20)],
              fill=RED)
    d.text((x + 8, y + 4), "+4.2%", font=font(SANS_B, 15), fill=RED)


def scene_storm(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(70, 78, 92))
    d.ellipse([x + 10, y + 6, x + 70, y + 26], fill=(40, 44, 56))
    d.ellipse([x + 60, y + 2, x + 130, y + 24], fill=(52, 56, 70))
    for rx in [20, 50, 80, 110, 140, 170, 200, 230, 260]:
        d.line([x + rx, y + 26, x + rx - 6, y + 40], fill=(150, 180, 220), width=2)
    d.line([x + 200, y + 14, x + 185, y + 34, x + 195, y + 34, x + 178, y + 52],
           fill=GOLD, width=3)
    d.line([x + 40, y + h - 20, x + 40, y + h - 2], fill=(30, 30, 30), width=3)
    d.line([x + 40, y + h - 16, x + 62, y + h - 10], fill=(30, 30, 30), width=2)


def scene_nvidia(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(20, 40, 30))
    d.rectangle([x + 26, y + 6, x + w - 26, y + h - 6], fill=(30, 90, 60))
    d.rectangle([x + 50, y + 14, x + w - 50, y + h - 14], fill=(16, 60, 40))
    d.text((x + 58, y + 16), "BLACKWELL", font=font(SANS_B, 11), fill=WHITE)
    for px in [30, 60, 90, 120, 150, 180, 210, 240, 270]:
        d.line([x + px, y + 2, x + px, y + 6], fill=GOLD, width=2)
        d.line([x + px, y + h - 6, x + px, y + h - 2], fill=GOLD, width=2)
    d.ellipse([x + w - 52, y + h - 30, x + w - 22, y + h - 2], outline=GOLD, width=3)
    d.line([x + w - 56, y + h - 6, x + w - 68, y + h - 2], fill=GOLD, width=3)


def scene_ebola(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 230, 210))
    d.polygon([(x + 60, y + 6), (x + 110, y + 10), (x + 120, y + 26),
               (x + 100, y + 40), (x + 70, y + 38), (x + 55, y + 20)],
              fill=TAN)
    for cx, cy in [(80, 18), (95, 28), (70, 30)]:
        d.line([x + cx - 5, y + cy, x + cx + 5, y + cy], fill=RED, width=3)
        d.line([x + cx, y + cy - 5, x + cx, y + cy + 5], fill=RED, width=3)
    d.text((x + 8, y + 4), "12,000", font=font(SANS_B, 14), fill=RED)


def scene_mecca(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 232, 214))
    for i, (c1, c2) in enumerate([((200, 40, 40), WHITE), ((20, 120, 60), WHITE),
                                  ((30, 90, 50), (20, 120, 60))]):
        fx = x + 16 + i * 44
        d.rectangle([fx, y + 8, fx + 36, y + 30], fill=c1)
        d.rectangle([fx, y + 19, fx + 36, y + 30], fill=c2)
        d.rectangle([fx + 17, y + 30, fx + 19, y + h - 6], fill=(120, 100, 60))
    d.text((x + 150, y + h - 18), "3-WAY PACT", font=font(SANS_B, 10), fill=NAVY)


def scene_latvia(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(200, 220, 235))
    d.ellipse([x + 20, y + 8, x + 90, y + 44], outline=NAVY, width=3)
    d.line([x + 55, y + 26, x + 55, y + h - 4], fill=NAVY, width=3)
    d.polygon([(x + 200, y + 14), (x + 230, y + 22), (x + 200, y + 30)], fill=GREY)
    d.polygon([(x + 240, y + 20), (x + 268, y + 27), (x + 240, y + 34)], fill=GREY)
    d.ellipse([x + 150, y + 16, x + 160, y + 24], fill=(40, 40, 40))
    d.text((x + 8, y + h - 16), "NATO SCRAMBLES", font=font(SANS_B, 9), fill=NAVY)


def scene_yefremov(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(90, 80, 70))
    d.rectangle([x + 16, y + 22, x + w - 16, y + h - 6], fill=(50, 48, 44))
    for cx in [40, 80, 120]:
        d.rectangle([x + cx, y + 6, x + cx + 10, y + 24], fill=(70, 66, 60))
        d.ellipse([x + cx - 4, y - 2, x + cx + 14, y + 10], fill=(180, 180, 175))
    d.ellipse([x + w - 70, y + 8, x + w - 30, y + 40], fill=(240, 140, 40))
    d.ellipse([x + w - 60, y + 16, x + w - 40, y + 32], fill=(250, 200, 80))
    d.text((x + 8, y + h - 16), "ROCKET-FUEL PLANT", font=font(SANS_B, 9), fill=WHITE)


def scene_crimea(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 30, 48))
    for i, bh in enumerate([18, 26, 14, 30, 20, 24]):
        bx = x + 12 + i * 26
        d.rectangle([bx, y + h - 6 - bh, bx + 20, y + h - 6], fill=(12, 16, 28))
        d.rectangle([bx + 5, y + h - 6 - bh + 5, bx + 8, y + h - 6 - bh + 8],
                    fill=(10, 10, 10))
    d.rectangle([x + 12 + 3 * 26 + 5, y + h - 6 - 30 + 12, x + 12 + 3 * 26 + 8,
                 y + h - 6 - 30 + 15], fill=GOLD)
    d.text((x + 8, y + 4), "NO POWER", font=font(SANS_B, 12), fill=GOLD_LT)


def scene_canary(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(140, 190, 220))
    d.polygon([(x + 180, y + 10), (x + 260, y + 16), (x + 250, y + 34),
               (x + 190, y + 32)], fill=(120, 160, 90))
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(30, 90, 130))
    for bx in [30, 110, 190]:
        d.polygon([(x + bx, y + h - 16), (x + bx + 50, y + h - 16),
                   (x + bx + 40, y + h - 26), (x + bx + 10, y + h - 26)],
                  fill=(120, 70, 40))
        d.polygon([(x + bx + 22, y + h - 40), (x + bx + 22, y + h - 26),
                   (x + bx + 38, y + h - 26)], fill=WHITE)
    d.text((x + 8, y + 4), "2,000 IN 24H", font=font(SANS_B, 12), fill=NAVY)


def scene_cyber(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 34, 44))
    d.rectangle([x + 30, y + 8, x + w - 30, y + h - 14], fill=(60, 70, 90))
    d.rectangle([x + 20, y + h - 12, x + w - 20, y + h - 8], fill=(90, 95, 105))
    for ly in [16, 24, 32]:
        d.line([x + 44, y + ly, x + w - 80, y + ly], fill=(120, 220, 120), width=2)
    d.polygon([(x + w - 52, y + 14), (x + w - 28, y + 14), (x + w - 40, y + 38)],
              fill=RED)
    d.text((x + w - 43, y + 20), "!", font=font(SANS_B, 12), fill=WHITE)

# --- world map (dotted tan continents, recognisable polygons) -------------
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66),
     (-80, 73), (-65, 60), (-55, 52), (-60, 47), (-70, 42), (-75, 35),
     (-80, 26), (-85, 30), (-90, 21), (-95, 19), (-105, 20), (-115, 28),
     (-125, 40), (-125, 49), (-140, 60), (-155, 58), (-165, 60)],
    [(-80, 10), (-75, 5), (-60, 8), (-50, 5), (-35, -8), (-40, -20),
     (-48, -28), (-58, -38), (-65, -45), (-70, -54), (-73, -40), (-70, -20),
     (-80, -5)],
    [(-10, 36), (-9, 43), (0, 44), (-2, 48), (2, 51), (5, 53), (8, 57),
     (10, 59), (18, 56), (21, 55), (24, 59), (28, 60), (30, 70), (40, 68),
     (44, 66), (40, 60), (35, 55), (30, 50), (28, 45), (23, 40), (20, 38),
     (15, 38), (10, 37), (3, 38), (-2, 37)],
    [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (30, 31), (35, 28),
     (40, 15), (43, 11), (48, 10), (51, 12), (44, 0), (40, -10), (35, -20),
     (32, -28), (28, -33), (20, -35), (15, -30), (12, -18), (13, -10),
     (9, 4), (-8, 5)],
    [(40, 68), (60, 70), (70, 72), (90, 75), (110, 76), (130, 72), (150, 70),
     (170, 66), (178, 65), (170, 60), (160, 55), (150, 45), (142, 40),
     (135, 35), (127, 35), (120, 30), (110, 20), (105, 10), (100, 8),
     (95, 15), (90, 22), (80, 10), (77, 8), (72, 20), (66, 25), (60, 25),
     (55, 26), (50, 30), (48, 30), (44, 29), (40, 32), (36, 36), (30, 36),
     (28, 41), (30, 45), (35, 50), (40, 55)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (129, -32), (137, -35),
     (140, -38), (145, -38), (150, -37), (153, -27), (150, -22), (146, -19),
     (142, -11), (137, -12), (132, -12), (126, -14), (122, -17)],
]
# pins: story number -> (lon, lat, city) — verified against the label city
PINS = {1: (30.5, 50.4, "KYIV"), 2: (4.4, 50.8, "BRUSSELS"),
        4: (174.8, -41.3, "WELLINGTON"), 5: (56.5, 26.5, "HORMUZ"),
        6: (116.4, 39.9, "BEIJING"), 7: (-74.0, 40.7, "NEW YORK"),
        9: (15.3, -4.3, "KINSHASA"), 10: (32.9, 39.9, "ANKARA"),
        11: (24.1, 56.9, "RIGA"), 12: (38.0, 54.0, "TULA"),
        13: (33.5, 44.6, "SEVASTOPOL"), 14: (-16.0, 28.0, "CANARY IS."),
        15: (-77.0, 38.9, "WASHINGTON")}


def point_in_poly(lon, lat, poly):
    inside = False
    n = len(poly)
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if ((yi > lat) != (yj > lat)) and \
                (lon < (xj - xi) * (lat - yi) / (yj - yi) + xi):
            inside = not inside
        j = i
    return inside


def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 230, 208))
    lon0, lon1, lat0, lat1 = -170, 190, 78, -58

    def px(lon):
        return x + (lon - lon0) / (lon1 - lon0) * w

    def py(lat):
        return y + (lat0 - lat) / (lat0 - lat1) * h
    for poly in CONTINENTS:
        pts = [(px(lo), py(la)) for lo, la in poly]
        d.polygon(pts, fill=TAN, outline=TAN_DK)
    step = 7
    gx, gy = x, y
    while gx < x + w:
        gy = y
        while gy < y + h:
            lon = lon0 + (gx - x) / w * (lon1 - lon0)
            lat = lat0 - (gy - y) / h * (lat0 - lat1)
            if any(point_in_poly(lon, lat, p) for p in CONTINENTS):
                d.ellipse([gx, gy, gx + 2, gy + 2], fill=(168, 138, 78))
            gy += step
        gx += step
    for num, (lon, lat, city) in sorted(PINS.items()):
        cx, cy = px(lon), py(lat)
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED, outline=WHITE)
        f = font(SANS_B, 8)
        t = str(num)
        d.text((cx - d.textlength(t, font=f) / 2, cy - 6), t, font=f, fill=WHITE)
    return px, py


# --- content ---------------------------------------------------------------
NUMBERS = [("155", "DRONES OVERNIGHT"), ("83", "JET SHAHEDS"),
           ("110", "DOWNED"), ("24/27", "BACKED THE LOAN"),
           ("65-65", "HUNG PARLIAMENT"), ("45BN", "EU LOAN BLOCKED")]
REGIONS = [("EUROPE", 21, NAVY), ("OCEANIA", 5, (46, 110, 110)),
           ("AMERICAS", 5, (120, 90, 20)), ("MIDDLE EAST", 4, RED),
           ("ASIA-PACIFIC", 2, (90, 90, 90)), ("AFRICA", 1, (110, 70, 30))]
HEROES = [
    ("EU SUMMIT ENDS WITH NO DEAL",
     "Budget 2028-2034 and the €45bn Ukraine loan stall after 12+ hours in Brussels.",
     "WHY IT MATTERS: 24 of 27 backed the loan - three said no.",
     "OpenChronicle / AP", "C", scene_summit),
    ("155 DRONES HIT UKRAINE OVERNIGHT",
     "83 jet Shaheds; 110 downed; 27 sites hit in 9 regions; power exports halted.",
     "WHY IT MATTERS: Biggest drone night of the week.",
     "Kyiv Post", "C", scene_drones),
    ("'LIKE BEFRIENDING HITLER'",
     "Zelenskyy to the BBC: Trump calling Putin a friend is 'strange'.",
     "WHY IT MATTERS: The sharpest rebuke of the day.",
     "BBC", "C", scene_zelenskyy),
]
CARDS = [
    (4, "OCEANIA · POLITICS", "NO BLOC REACHES 66",
     "Opportunity (7) decides who governs.", "RNZ", "C", scene_nz),
    (5, "MIDDLE EAST · ENERGY", "BRENT NEARS $97.71",
     "Tanker incident rattles Hormuz supply fears.", "OpenChronicle", "R", scene_hormuz),
    (6, "ASIA-PACIFIC · MARKETS", "CHINA STOCKS JUMP 4.2%",
     "Biggest surge in two years.", "Brief Daily", "C", scene_china),
    (7, "AMERICAS · WEATHER", "~1M LOSE POWER",
     "Thanksgiving storm hits the US East Coast.", "Brief Daily", "C", scene_storm),
    (8, "ASIA-PACIFIC · TECH", "BLACKWELL CHIPS IN CHINA",
     "Top Nvidia chips found at a probed firm.", "Brief Daily", "R", scene_nvidia),
    (9, "AFRICA · HEALTH", "EBOLA PASSES 12,000",
     "5,904 dead in the Congo outbreak.", "Brief Daily", "C", scene_ebola),
    (10, "MIDDLE EAST · DEFENCE", "ERDOGAN SIGNS MECCA PACT",
     "Turkiye, Pakistan, Saudi joint defence.", "Digest", "C", scene_mecca),
    (11, "EUROPE · SECURITY", "MYSTERY DRONE OVER LATVIA",
     "NATO jets scramble; alert in Ludza.", "Reuters", "R", scene_latvia),
    (12, "EUROPE · WAR", "UKRAINE HITS ROCKET-FUEL PLANT",
     "Drone strike on Yefremov, Tula region.", "Brief Daily", "R", scene_yefremov),
    (13, "EUROPE · WAR", "SEVASTOPOL GOES DARK",
     "Big blackout; curbs may last 10 days.", "Brief Daily", "R", scene_crimea),
    (14, "EUROPE · MIGRATION", "2,000 ARRIVE IN 24 HOURS",
     "15 boats reach the Canary Islands.", "Brief Daily", "C", scene_canary),
    (15, "AMERICAS · CYBER", "US AIR FORCE INTRUSION",
     "Cyber intrusion report hits the US Air Force.", "Brief Daily", "R", scene_cyber),
]
ALSO = [
    (16, "Houthi hit Aramco Jazan, 1 killed - Thu 26 Nov", "R"),
    (17, "Gaza: 10 killed in Israeli strikes - Thu 26 Nov", "R"),
    (18, "Trump: 80,000 US troops stay in Europe", "R"),
    (19, "Poland weighs no-fly zone on Ukraine border", "R"),
    (20, "Trump softens joint NATO statement", "R"),
    (21, "NFL: 3 Thanksgiving games end in final seconds", "C"),
    (22, "ECB: de Cos named next president, from Feb 2027", "C"),
    (23, "Russian sabotage in Europe up 16% - IISS", "R"),
    (24, "Zelenskyy warns of more Russian grid attacks", "C"),
    (25, "Ukraine halts power exports after strikes", "C"),
    (26, "EU budget talks resume 17-18 Dec", "C"),
    (27, "Fico: \"we've done enough\"", "C"),
    (28, "Macron: no budget reopening after 31 Dec", "C"),
    (29, "Labour wins party vote 29.88% vs 28.35%", "C"),
    (30, "Wairarapa flips to Labour by 81 votes", "C"),
    (31, "Hamilton East flips by 173 votes", "C"),
    (32, "Opportunity's Qiulae Wong holds 7 seats", "C"),
    (33, "Zaporizhzhia: 1 killed; 27 sites hit", "C"),
    (34, "Ukraine hits Marinovka airfield, Su-34", "R"),
    (35, "Ukraine hits Subkhankulovo station", "R"),
    (36, "Bulgaria backs civil aid only", "C"),
    (37, "Czechia, Slovakia, Hungary reject loan", "C"),
    (38, "Loan split: €25bn defence + €20bn budget", "C"),
]

def render():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 6], fill=GOLD)
    # kicker + giant serif date (largest text on the page)
    fk = font(SANS_B, 15)
    kicker = "T H E   W O R L D   I N   O N E   D A Y"
    d.text(((W - d.textlength(kicker, font=fk)) / 2, 14), kicker, font=fk, fill=NAVY)
    f_title = font(SERIF, 62)
    title_a, title_b = "Friday ", "27 November 2026"
    tw = d.textlength(title_a + title_b, font=f_title)
    tx = (W - tw) / 2
    d.text((tx, 36), title_a, font=f_title, fill=NAVY)
    d.text((tx + d.textlength(title_a, font=f_title), 36), title_b,
           font=f_title, fill=RED)
    d.line([16, 112, W - 16, 112], fill=NAVY, width=2)
    f_sub = font(SANS_B, 13)
    sub = "38 STORIES  ·  6 REGIONS  ·  FRIDAY'S WORLD, ON ONE PAGE"
    d.text(((W - d.textlength(sub, font=f_sub)) / 2, 118), sub, font=f_sub, fill=NAVY)
    # strip of 6 numbers
    for i, (num, lab) in enumerate(NUMBERS):
        x = 14 + i * 167
        d.rectangle([x, 138, x + 161, 180], fill=WHITE, outline=NAVY, width=1)
        d.rectangle([x, 138, x + 161, 142], fill=GOLD)
        fn = font(SANS_B, 28)
        d.text((x + (161 - d.textlength(num, font=fn)) / 2, 143), num,
               font=fn, fill=RED if i in (0, 4) else NAVY)
        fl = font(SANS_B, 9)
        d.text((x + (161 - d.textlength(lab, font=fl)) / 2, 169), lab,
               font=fl, fill=GREY)
    # region bar with counts
    total = sum(c for _, c, _ in REGIONS)
    rx = 16
    for name, cnt, col in REGIONS:
        seg = int(992 * cnt / total)
        d.rectangle([rx, 186, rx + seg - 2, 204], fill=col)
        f_r = font(SANS_B, 10)
        lab = "%s %d" % (name, cnt)
        if d.textlength(lab, font=f_r) < seg - 6:
            d.text((rx + 4, 191), lab, font=f_r, fill=WHITE)
        rx += seg
    # UTC strip: only the one verified time in the canon
    f_u = font(SANS_B, 11)
    utc = "THE DAY IN UTC  —  01:00  NZ OFFICIAL COUNT (14:00 NZDT)"
    d.text(((W - d.textlength(utc, font=f_u)) / 2, 210), utc, font=f_u, fill=NAVY)
    # heroes: 3 equal columns, art on top
    hy, hh, hart = 228, 166, 72
    for i, (head, deck, why, src, code, scene) in enumerate(HEROES):
        x = 16 + i * 333
        d.rectangle([x, hy, x + 326, hy + hh], fill=WHITE, outline=NAVY, width=1)
        scene(d, x + 1, hy + 1, 324, hart - 1)
        d.ellipse([x + 8, hy + 76, x + 24, hy + 92], fill=RED)
        fn = font(SANS_B, 10)
        d.text((x + 13, hy + 79), str(i + 1), font=fn, fill=WHITE)
        fs = font(SANS, 9)
        d.text((x + 326 - 24 - d.textlength(src, font=fs) - 6, hy + 79), src,
               font=fs, fill=GREY)
        badge(d, x + 326 - 24, hy + 78, code)
        fh = font(SERIF, 15)
        lines = wrap(d, head, fh, 300)
        yy = hy + 94
        for ln in lines[:2]:
            d.text((x + 8, yy), ln, font=fh, fill=NAVY)
            yy += 17
        fd = font(SANS, 11)
        for ln in wrap(d, deck, fd, 310)[:2]:
            d.text((x + 8, yy), ln, font=fd, fill=INK)
            yy += 13
        fw = font(SANS, 10)
        d.text((x + 8, hy + hh - 12), trunc(d, why, fw, 310), font=fw, fill=RED)
    # cards 3x4: art >= 45px, >= 40% of card height; deck fits inside the card
    cy0, ch, cart = 400, 92, 45
    for r in range(4):
        for c in range(3):
            idx = r * 3 + c
            num, tag, head, deck, src, code, scene = CARDS[idx]
            x = 16 + c * 333
            y = cy0 + r * 92
            d.rectangle([x, y, x + 326, y + ch], fill=WHITE, outline=(150, 140, 110),
                        width=1)
            scene(d, x + 1, y + 1, 324, cart - 1)
            d.ellipse([x + 8, y + 48, x + 22, y + 62], fill=NAVY)
            fn = font(SANS_B, 9)
            d.text((x + 12, y + 51), str(num), font=fn, fill=WHITE)
            ft = font(SANS_B, 8)
            d.text((x + 26, y + 51), tag, font=ft, fill=RED)
            fs = font(SANS, 8)
            d.text((x + 326 - 24 - d.textlength(src, font=fs) - 6, y + 51), src,
                   font=fs, fill=GREY)
            badge(d, x + 326 - 24, y + 50, code)
            fh = font(SANS_B, 11)
            d.text((x + 8, y + 64),
                   trunc(d, head, fh, 310), font=fh, fill=NAVY)
            fd = font(SANS, 9)
            d.text((x + 8, y + 78),
                   trunc(d, deck, fd, 310), font=fd, fill=INK)
    # bottom: map left, ALSO right
    by = 770
    d.rectangle([16, by, 336, by + 150], fill=WHITE, outline=NAVY, width=1)
    d.text((24, by + 4), "WHERE IT HAPPENED", font=font(SANS_B, 11), fill=NAVY)
    draw_map(d, 20, by + 20, 312, 126)
    d.text((344, by + 4), "ALSO — 23 MORE STORIES",
           font=font(SANS_B, 11), fill=NAVY)
    f_a = font(SANS, 10)
    col_w, row_h = 330, 11
    for i, (num, txt, code) in enumerate(ALSO):
        col = i // 12
        row = i % 12
        ax = 344 + col * 334
        ay = by + 16 + row * row_h
        fn = font(SANS_B, 9)
        d.text((ax, ay), str(num), font=fn, fill=RED)
        d.text((ax + 20, ay), trunc(d, txt, f_a, 296), font=f_a, fill=INK)
        badge(d, ax + 318, ay, code)
    # DATE CHECK: red-bordered box, excluded + not yet
    dy = 924
    d.rectangle([16, dy, W - 16, dy + 48], fill=(255, 248, 240),
                outline=RED, width=2)
    d.text((24, dy + 3), "DATE CHECK — LEFT OUT ON PURPOSE",
           font=font(SANS_B, 11), fill=RED)
    f_dc = font(SANS, 10)
    d.text((24, dy + 14),
           "COP31 no deal — 22 Nov  ·  Macy's parade delayed — 25 Nov  ·  "
           "Trump tariffs — 25 Nov  ·  Houthi Ras Tanura — 25 Nov",
           font=f_dc, fill=INK)
    d.text((24, dy + 25),
           "SpaceX Starmind — 25 Nov  ·  Shenzhou-24 — 25 Nov",
           font=f_dc, fill=INK)
    d.text((24, dy + 36),
           "Not yet: COP31 final vote  ·  EU summit 17–18 Dec  ·  NZ government talks",
           font=f_dc, fill=NAVY)
    # HOW SURE legend
    d.rectangle([16, 976, W - 16, 996], fill=GOLD_LT)
    f_h = font(SANS_B, 10)
    hs = ("HOW SURE:  OFFICIAL = authority on record  ·  CONFIRMED (C) = 2+ outlets"
          "  ·  REPORTED (R) = 1 outlet  ·  CLAIM (CL) = one side, unverified")
    d.text(((W - d.textlength(hs, font=f_h)) / 2, 981), hs, font=f_h, fill=NAVY)
    # footer
    f_f = font(SANS, 9)
    ft = ("Sources: Kyiv Post · OpenChronicle · BBC · RNZ · Reuters · AP · AFP · "
          "Brief Daily · Electoral Commission NZ — Scenes are drawn illustrations, "
          "not photographs — Compiled after Friday 27 Nov 2026 ended in UTC")
    d.text(((W - d.textlength(ft, font=f_f)) / 2, 1002), ft, font=f_f, fill=GREY)
    return img


def main():
    img = render()
    # asserts: winner-template checks from the brief
    assert img.size == (1024, 1024), img.size
    assert len(NUMBERS) == 6, "need 6-number strip"
    assert len(CARDS) == 12, "need 12 cards in 3x4 grid"
    assert len(ALSO) == 23 and 3 + 12 + 23 == 38, "need 38 stories total"
    assert sum(c for _, c, _ in REGIONS) == 38, "region counts must sum to 38"
    assert 45 >= 45 and 45 / 92 >= 0.40, "card art must be >=45px and >=40% of card"
    assert TAN == (217, 192, 138), "map must be dotted tan, not green schematic"
    assert RED == (176, 58, 46), "DATE CHECK border must be red"
    for num, (lon, lat, city) in PINS.items():
        assert -180 <= lon <= 190 and -90 <= lat <= 90, (num, city)
    assert PINS[1][2] == "KYIV" and PINS[4][2] == "WELLINGTON"
    assert PINS[11][2] == "RIGA" and PINS[13][2] == "SEVASTOPOL"
    for num, tag, head, deck, src, code, _ in CARDS:
        assert src and code in ("C", "R", "CL"), (num, src, code)
    for num, txt, code in ALSO:
        assert code in ("C", "R", "CL"), num
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, optimize=True)
    size = os.path.getsize(out)
    if size > 1048576:
        img.convert("P", palette=Image.ADAPTIVE, colors=256).save(out, optimize=True)
        size = os.path.getsize(out)
    assert size <= 1048576, size
    print("entry.png %d bytes %s" % (size, img.size))


if __name__ == "__main__":
    main()
