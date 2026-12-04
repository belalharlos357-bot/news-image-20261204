#!/usr/bin/env python3
"""Render the news-image-20261204 entry: Friday 4 December 2026 in one image.

Design: drawn-scenes poster. Three lead scenes, ten mid scenes, every scene
carries its key number as a giant red numeral badge set into the drawing, so
the day's numbers read from the thumbnail before any headline is read. A UTC
"Friday clock" spine under the masthead carries the day's own schedule
(dawn crossing, mourning day, 13:30Z jobs, 14:00Z chess, Sunday deadline),
which is the differentiator: the date itself is the composition.

Rendered at 2x and downscaled to 1024x1024, saved as JPEG bytes in
entry.png (the gate accepts PNG or JPEG by first bytes).
"""
from PIL import Image, ImageDraw, ImageFont
import os

S = 2  # supersample factor
W = 1024 * S
H = 1024 * S
HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")

def F(name, size):
    return ImageFont.truetype(os.path.join(ASSETS, name), int(size * S))

SERIF_B = "NotoSerifDisplay-Bold.ttf"
SERIF_K = "NotoSerifDisplay-Black.ttf"
SANS_B = "NotoSans-Bold.ttf"
SANS_R = "NotoSans-Regular.ttf"
SANS_SB = "NotoSans-SemiBold.ttf"
COND_B = "NotoSans-CondensedBold.ttf"
COND_K = "NotoSans-CondensedBlack.ttf"

NAVY = (13, 33, 66)
NAVY2 = (20, 48, 92)
GOLD = (232, 168, 32)
CREAM = (250, 246, 236)
INK = (24, 26, 32)
GREY = (92, 96, 104)
RED = (198, 32, 38)
TEAL = (10, 110, 110)
GREEN = (18, 122, 66)
PURPLE = (104, 52, 140)
ORANGE = (198, 102, 18)
BROWN = (146, 84, 32)
STEEL = (58, 92, 138)
SKY = (196, 220, 240)
SAND = (240, 226, 196)

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

def tw(text, font):
    return d.textlength(text, font=font)

def fit_font(text, name, size, max_w, min_size=7):
    s = size
    while s > min_size:
        f = F(name, s)
        if tw(text, f) <= max_w * S:
            return f
        s -= 0.5
    return F(name, min_size)

def wrap(text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if tw(t, font) <= max_w * S:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def badge(cx, cy, text, size=30):
    """Giant red numeral badge with cream halo, centred at (cx, cy) in 1024-space."""
    f = F(COND_K, size)
    w = tw(text, f) / S
    pad = 7
    x0, y0 = (cx - w / 2 - pad) * S, (cy - size * 0.72) * S
    x1, y1 = (cx + w / 2 + pad) * S, (cy + size * 0.72) * S
    d.rounded_rectangle([x0, y0, x1, y1], radius=8 * S, fill=RED)
    d.text((cx * S, cy * S), text, font=f, fill=(255, 255, 255), anchor="mm")

# ---------------------------------------------------------------- masthead
d.rectangle([0, 0, W, 92 * S], fill=NAVY)
d.text((18 * S, 8 * S), "THE WORLD IN ONE DAY", font=F(COND_K, 40), fill=(255, 255, 255))
d.text((19 * S, 52 * S), "FRIDAY 4 DECEMBER 2026", font=F(COND_K, 30), fill=GOLD)
right1 = "44 STORIES · 10 REGIONS"
right2 = "13 DRAWN SCENES"
f_r = F(COND_B, 17)
d.text((W - 18 * S, 14 * S), right1, font=f_r, fill=(210, 224, 245), anchor="ra")
d.text((W - 18 * S, 38 * S), right2, font=f_r, fill=(210, 224, 245), anchor="ra")
d.text((W - 18 * S, 62 * S), "compiled 00:40 UTC, Fri 4 Dec", font=F(SANS_R, 11.5), fill=(160, 180, 210), anchor="ra")

# ------------------------------------------------------------- Friday clock
d.rectangle([0, 92 * S, W, 134 * S], fill=NAVY2)
d.text((18 * S, 97 * S), "THE FRIDAY CLOCK (UTC)", font=F(COND_B, 13), fill=GOLD)
clock = [
    ("DAWN", "Kim crosses home"),
    ("ALL DAY", "Kyiv flags half-mast"),
    ("13:30", "US jobs report"),
    ("14:00", "Chess Game 9"),
    ("SUN 6 DEC", "Eisenkot deadline"),
]
cx = 18
for t, label in clock:
    f_t = F(COND_K, 15)
    d.text((cx * S, 114 * S), t, font=f_t, fill=(255, 255, 255))
    cx += tw(t, f_t) / S + 6
    f_l = F(SANS_SB, 12.5)
    d.text((cx * S, 116 * S), label, font=f_l, fill=(200, 216, 240))
    cx += tw(label, f_l) / S + 16
    if label != clock[-1][1]:
        d.text((cx * S, 114 * S), "›", font=F(SANS_B, 15), fill=GOLD)
        cx += 14
assert cx < 1010, f"clock overflow {cx}"

# ------------------------------------------------------------- number strip
d.rectangle([0, 134 * S, W, 170 * S], fill=(255, 255, 255))
d.line([0, 170 * S, W, 170 * S], fill=GOLD, width=3 * S)
strip = [
    ("13", "KYIV DEAD IN 2 DAYS"),
    ("177–65", "INDIA VOTE"),
    ("+3.7°C", "EL NIÑO DEC"),
    ("500", "GAZA TROOPS"),
    ("5–3", "CHESS SCORE"),
    ("3,302", "BILLIONAIRES"),
]
col_w = 1024 / len(strip)
for i, (num, lab) in enumerate(strip):
    cxx = col_w * i + col_w / 2
    d.text((cxx * S, 137 * S), num, font=F(COND_K, 19), fill=RED, anchor="ma")
    d.text((cxx * S, 159 * S), lab, font=F(COND_B, 9.5), fill=GREY, anchor="ma")

# ------------------------------------------------------------------- scenes
def scene_kyiv(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(44, 54, 74))
    # mall block
    mx, my = x + w * 0.52, y + h * 0.42
    d.rectangle([mx * S, my * S, (x + w - 10) * S, (y + h - 8) * S], fill=(88, 102, 128))
    for i in range(3):
        wx = mx + 8 + i * ((w * 0.48 - 24) / 3)
        d.rectangle([wx * S, (my + 14) * S, (wx + 16) * S, (my + 30) * S], fill=(52, 64, 88))
    d.text(((mx + (w * 0.48) / 2) * S, (my + 2) * S), "MALL", font=F(COND_B, 10), fill=(255, 255, 255), anchor="ma")
    # drone + strike
    dx, dy = x + w * 0.62, y + h * 0.18
    d.ellipse([(dx - 5) * S, (dy - 5) * S, (dx + 5) * S, (dy + 5) * S], fill=(20, 20, 24))
    for ox, oy in [(-11, -8), (11, -8), (-11, 8), (11, 8)]:
        d.ellipse([(dx + ox - 3) * S, (dy + oy - 3) * S, (dx + ox + 3) * S, (dy + oy + 3) * S], fill=RED)
        d.line([dx * S, dy * S, (dx + ox) * S, (dy + oy) * S], fill=(20, 20, 24), width=2 * S)
    d.line([(dx + 4) * S, (dy + 4) * S, (mx + 16) * S, (my + 4) * S], fill=RED, width=2 * S)
    # half-mast flags left
    for i in range(3):
        fx = x + 16 + i * 26
        d.line([fx * S, (y + 10) * S, fx * S, (y + h - 8) * S], fill=(220, 226, 238), width=2 * S)
        d.rectangle([fx * S, (y + h * 0.34) * S, (fx + 18) * S, (y + h * 0.34 + 7) * S], fill=(52, 120, 200))
        d.rectangle([fx * S, (y + h * 0.34 + 7) * S, (fx + 18) * S, (y + h * 0.34 + 14) * S], fill=GOLD)
    badge(x + w * 0.26, y + h * 0.78, "13 DEAD", 24)

def scene_train(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(250, 226, 180))
    d.ellipse([(x + w * 0.40) * S, (y + 6) * S, (x + w * 0.40 + 30) * S, (y + 36) * S], fill=GOLD)
    # border line + train
    d.line([x * S, (y + h - 22) * S, (x + w) * S, (y + h - 22) * S], fill=(120, 96, 60), width=3 * S)
    tx, ty = x + 18, y + h - 58
    d.rounded_rectangle([tx * S, ty * S, (tx + w * 0.62) * S, (ty + 30) * S], radius=5 * S, fill=(40, 84, 48))
    for i in range(4):
        wx = tx + 10 + i * (w * 0.62 - 24) / 4
        d.rectangle([wx * S, (ty + 7) * S, (wx + 18) * S, (ty + 19) * S], fill=(255, 240, 200))
    for i in range(4):
        wx = tx + 16 + i * (w * 0.62 - 32) / 3
        d.ellipse([(wx - 6) * S, (ty + 30) * S, (wx + 6) * S, (ty + 42) * S], fill=(30, 30, 30))
    badge(x + w * 0.74, y + h * 0.28, "44 YEARS", 22)

def scene_elnino(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(255, 214, 170))
    # ocean waves
    for i, wy in enumerate([0.62, 0.74, 0.86]):
        pts = []
        for px in range(0, int(w), 8):
            import math
            pts.append(((x + px) * S, (y + h * wy + 3 * math.sin(px / 14 + i)) * S))
        d.line(pts, fill=(30, 110, 180), width=3 * S)
    # thermometer
    tx = x + w * 0.24
    d.rounded_rectangle([(tx - 7) * S, (y + 10) * S, (tx + 7) * S, (y + h * 0.62) * S], radius=7 * S, fill=(255, 255, 255), outline=(150, 60, 40), width=2 * S)
    d.rectangle([(tx - 3) * S, (y + 16) * S, (tx + 3) * S, (y + h * 0.62) * S], fill=RED)
    d.ellipse([(tx - 12) * S, (y + h * 0.58) * S, (tx + 12) * S, (y + h * 0.58 + 24) * S], fill=RED)
    d.ellipse([(x + w * 0.62) * S, (y + 10) * S, (x + w * 0.62 + 34) * S, (y + 44) * S], fill=(240, 140, 30))
    badge(x + w * 0.66, y + h * 0.66, "+3.7°C", 24)

def scene_chip(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(214, 238, 236))
    cx, cy = x + w * 0.34, y + h * 0.5
    d.rounded_rectangle([(cx - 20) * S, (cy - 20) * S, (cx + 20) * S, (cy + 20) * S], radius=4 * S, fill=TEAL)
    d.rectangle([(cx - 9) * S, (cy - 9) * S, (cx + 9) * S, (cy + 9) * S], fill=(255, 255, 255))
    for i in range(4):
        off = -15 + i * 10
        d.line([(cx + off) * S, (cy - 20) * S, (cx + off) * S, (cy - 28) * S], fill=TEAL, width=3 * S)
        d.line([(cx + off) * S, (cy + 20) * S, (cx + off) * S, (cy + 28) * S], fill=TEAL, width=3 * S)
        d.line([(cx - 20) * S, (cy + off) * S, (cx - 28) * S, (cy + off) * S], fill=TEAL, width=3 * S)
        d.line([(cx + 20) * S, (cy + off) * S, (cx + 28) * S, (cy + off) * S], fill=TEAL, width=3 * S)
    badge(x + w * 0.72, y + h * 0.5, "3 HRS", 20)

def scene_dome(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(216, 240, 222))
    cx = x + w * 0.34
    d.pieslice([(cx - 26) * S, (y + h * 0.18) * S, (cx + 26) * S, (y + h * 0.18 + 52) * S], 180, 360, fill=GREEN)
    d.line([cx * S, (y + h * 0.18) * S, cx * S, (y + h * 0.08) * S], fill=GREEN, width=3 * S)
    d.polygon([(cx * S, (y + h * 0.08) * S), ((cx + 14) * S, (y + h * 0.12) * S), (cx * S, (y + h * 0.16) * S)], fill=ORANGE)
    for i in range(5):
        px = cx - 22 + i * 11
        d.rectangle([px * S, (y + h * 0.52) * S, (px + 6) * S, (y + h * 0.78) * S], fill=GREEN)
    d.rectangle([(cx - 28) * S, (y + h * 0.78) * S, (cx + 28) * S, (y + h * 0.84) * S], fill=GREEN)
    badge(x + w * 0.73, y + h * 0.5, "177–65", 19)

def scene_helmet(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(216, 230, 248))
    cx, cy = x + w * 0.34, y + h * 0.44
    d.pieslice([(cx - 28) * S, (cy - 26) * S, (cx + 28) * S, (cy + 26) * S], 180, 360, fill=STEEL)
    d.rectangle([(cx - 32) * S, (cy - 2) * S, (cx + 32) * S, (cy + 5) * S], fill=STEEL)
    d.rectangle([(cx - 20) * S, (cy - 12) * S, (cx + 20) * S, (cy - 6) * S], fill=(255, 255, 255))
    # shield check
    sx, sy = cx, cy + 16
    d.polygon([((sx - 13) * S, sy * S), ((sx + 13) * S, sy * S), ((sx + 13) * S, (sy + 12) * S), (sx * S, (sy + 22) * S), ((sx - 13) * S, (sy + 12) * S)], fill=STEEL)
    d.line([((sx - 6) * S, (sy + 8) * S), ((sx - 1) * S, (sy + 13) * S), ((sx + 7) * S, (sy + 3) * S)], fill=(255, 255, 255), width=3 * S)
    badge(x + w * 0.72, y + h * 0.5, "500", 22)

def scene_columns(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(236, 224, 248))
    cx = x + w * 0.34
    d.polygon([((cx - 30) * S, (y + h * 0.30) * S), ((cx + 30) * S, (y + h * 0.30) * S), (cx * S, (y + h * 0.12) * S)], fill=PURPLE)
    for i in range(4):
        px = cx - 24 + i * 13
        d.rectangle([px * S, (y + h * 0.36) * S, (px + 7) * S, (y + h * 0.76) * S], fill=PURPLE)
    d.rectangle([(cx - 30) * S, (y + h * 0.76) * S, (cx + 30) * S, (y + h * 0.83) * S], fill=PURPLE)
    badge(x + w * 0.73, y + h * 0.5, "48/120", 18)

def scene_fire(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(248, 228, 204))
    bx, by = x + w * 0.14, y + h * 0.34
    d.rectangle([bx * S, by * S, (bx + w * 0.42) * S, (y + h * 0.82) * S], fill=(150, 90, 50))
    d.polygon([(bx * S, by * S), ((bx + w * 0.21) * S, (by - 14) * S), ((bx + w * 0.42) * S, by * S)], fill=(110, 60, 30))
    for fx, fh in [(0.10, 20), (0.22, 30), (0.34, 16)]:
        px = x + w * fx
        d.polygon([(px * S, (by + 6) * S), ((px + 7) * S, (by - fh) * S), ((px + 14) * S, (by + 6) * S)], fill=(238, 110, 20))
    badge(x + w * 0.74, y + h * 0.5, "38+", 22)

def scene_glacier(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(222, 238, 250))
    d.polygon([((x + 8) * S, (y + h * 0.80) * S), ((x + w * 0.30) * S, (y + h * 0.16) * S), ((x + w * 0.44) * S, (y + h * 0.80) * S)], fill=(150, 190, 220))
    d.polygon([((x + w * 0.22) * S, (y + h * 0.34) * S), ((x + w * 0.30) * S, (y + h * 0.16) * S), ((x + w * 0.38) * S, (y + h * 0.34) * S)], fill=(255, 255, 255))
    import math
    pts = [((x + px) * S, (y + h * 0.84 + 3 * math.sin(px / 10)) * S) for px in range(6, int(w * 0.55), 6)]
    d.line(pts, fill=(30, 110, 180), width=3 * S)
    badge(x + w * 0.72, y + h * 0.5, "5,366", 20)

def scene_wheat(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(248, 238, 206))
    cx = x + w * 0.32
    d.pieslice([(cx - 30) * S, (y + h * 0.44) * S, (cx + 30) * S, (y + h * 0.44 + 30) * S], 0, 180, fill=BROWN)
    d.line([cx * S, (y + h * 0.14) * S, cx * S, (y + h * 0.46) * S], fill=(190, 140, 30), width=3 * S)
    for i in range(4):
        gy = y + h * 0.18 + i * 9
        d.ellipse([(cx - 11) * S, gy * S, (cx - 2) * S, (gy + 8) * S], fill=(220, 170, 40))
        d.ellipse([(cx + 2) * S, gy * S, (cx + 11) * S, (gy + 8) * S], fill=(220, 170, 40))
    badge(x + w * 0.73, y + h * 0.5, "$2.8B", 20)

def scene_probe(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(24, 34, 66))
    cx, cy = x + w * 0.36, y + h * 0.52
    d.ellipse([(cx - 20) * S, (cy - 20) * S, (cx + 20) * S, (cy + 20) * S], fill=(90, 150, 220))
    d.ellipse([(cx - 12) * S, (cy - 14) * S, (cx + 2) * S, (cy - 2) * S], fill=(110, 190, 120))
    d.arc([(cx - 34) * S, (cy - 16) * S, (cx + 34) * S, (cy + 16) * S], 200, 340, fill=GOLD, width=3 * S)
    px, py = cx + 30, cy - 14
    d.rectangle([(px - 8) * S, (py - 4) * S, (px + 8) * S, (py + 4) * S], fill=(230, 230, 240))
    d.line([(px - 14) * S, py * S, (px - 8) * S, py * S], fill=(230, 230, 240), width=2 * S)
    d.line([(px + 8) * S, py * S, (px + 14) * S, py * S], fill=(230, 230, 240), width=2 * S)
    badge(x + w * 0.74, y + h * 0.5, "3,200 KM", 15)

def scene_chess(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(238, 232, 220))
    for r in range(4):
        for c in range(4):
            if (r + c) % 2 == 0:
                d.rectangle([((x + 10 + c * 13) * S), ((y + 10 + r * 13) * S), ((x + 23 + c * 13) * S), ((y + 23 + r * 13) * S)], fill=(70, 70, 80))
    cx = x + w * 0.34
    d.polygon([((cx - 12) * S, (y + h * 0.82) * S), ((cx - 8) * S, (y + h * 0.34) * S), ((cx + 8) * S, (y + h * 0.34) * S), ((cx + 12) * S, (y + h * 0.82) * S)], fill=(30, 30, 36))
    d.rectangle([(cx - 11) * S, (y + h * 0.26) * S, (cx + 11) * S, (y + h * 0.34) * S], fill=(30, 30, 36))
    d.line([cx * S, (y + h * 0.12) * S, cx * S, (y + h * 0.26) * S], fill=(30, 30, 36), width=4 * S)
    d.line([((cx - 6) * S), (y + h * 0.17) * S, ((cx + 6) * S), (y + h * 0.17) * S], fill=(30, 30, 36), width=4 * S)
    badge(x + w * 0.73, y + h * 0.5, "5–3", 22)

def scene_tanker(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(206, 230, 244))
    import math
    pts = [((x + px) * S, (y + h * 0.80 + 3 * math.sin(px / 12)) * S) for px in range(4, int(w), 6)]
    d.line(pts, fill=(30, 110, 180), width=3 * S)
    sx, sy = x + w * 0.10, y + h * 0.52
    d.polygon([(sx * S, sy * S), ((sx + w * 0.44) * S, sy * S), ((sx + w * 0.40) * S, (sy + 14) * S), ((sx + 6) * S, (sy + 14) * S)], fill=(60, 70, 90))
    d.rectangle([((sx + w * 0.34) * S), (sy - 12) * S, ((sx + w * 0.42) * S), sy * S], fill=(60, 70, 90))
    mx, my = x + w * 0.30, y + h * 0.30
    d.ellipse([(mx - 7) * S, (my - 7) * S, (mx + 7) * S, (my + 7) * S], fill=(30, 30, 36))
    for ang in range(0, 360, 60):
        import math as m
        d.line([mx * S, my * S, (mx + 11 * m.cos(m.radians(ang))) * S, (my + 11 * m.sin(m.radians(ang))) * S], fill=(30, 30, 36), width=3 * S)
    badge(x + w * 0.74, y + h * 0.5, "$96", 22)

# -------------------------------------------------------------------- cards
def card(x, y, w, h, kicker, kcolor, headline, body, scene_fn, scene_h, head_size, body_size, head_lines=2):
    d.rounded_rectangle([x * S, y * S, (x + w) * S, (y + h) * S], radius=8 * S, fill=(255, 255, 255), outline=(200, 196, 186), width=2 * S)
    scene_fn(x + 6, y + 6, w - 12, scene_h)
    ty = y + 6 + scene_h + 5
    d.text(((x + 10) * S, ty * S), kicker, font=F(COND_B, 11), fill=kcolor)
    ty += 14
    hf = F(COND_K, head_size)
    for ln in wrap(headline, hf, w - 20)[:head_lines]:
        d.text(((x + 10) * S, ty * S), ln, font=hf, fill=INK)
        ty += head_size * 1.08
    bf = F(SANS_R, body_size)
    for ln in wrap(body, bf, w - 20)[:3]:
        d.text(((x + 10) * S, ty * S), ln, font=bf, fill=(58, 62, 70))
        ty += body_size * 1.22
    return ty

# leads
lead_y, lead_h = 176, 222
lead_w = (1024 - 24 - 16) / 3
card(12, lead_y, lead_w, lead_h, "UKRAINE · WAR", RED,
     "KYIV MOURNS ON FRIDAY AFTER 3 DAYS OF STRIKES",
     "Day of mourning today: flags half-mast for 13 killed in the capital Dec 2–3. Thu: drone hit Obolon mall, 4 dead, 31 hurt.",
     scene_kyiv, 92, 19, 11)
card(12 + lead_w + 8, lead_y, lead_w, lead_h, "ASIA · DIPLOMACY", ORANGE,
     "KIM CROSSES HOME AT DAWN, ENDING STATE VISIT",
     "First N. Korean state visit to China in 44 years ends: Tianjin port tour Thu, armoured train home overnight.",
     scene_train, 92, 19, 11)
card(12 + 2 * (lead_w + 8), lead_y, lead_w, lead_h, "CLIMATE · UN", RED,
     "STRONGEST EL NIÑO ON RECORD PEAKS NOW",
     "WMO Thu: strongest since 1950. Pacific +3.7°C in Dec, +3.8°C Jan; near-100% through Mar 2027.",
     scene_elnino, 92, 19, 11)

# mids 5x2
mid_y = lead_y + lead_h + 8
mid_w = (1024 - 24 - 32) / 5
mid_h = 148
mids = [
    ("USA · AI CHIPS", TEAL, "HUANG: CHIPS ARE BEING SMUGGLED",
     "3-hr Senate grilling Thu; smuggling conceded under oath.", scene_chip),
    ("INDIA · DEMOCRACY", GREEN, "WOMEN'S QUOTA BILLS PASS 177–65",
     "Rajya Sabha Thu: House to 850, 33% women. States to ratify.", scene_dome),
    ("MIDDLE EAST · GAZA", STEEL, "GAZA FORCE: 500 TROOPS IN 60 DAYS",
     "Gen. Jeffers Thu: Rafah base first; mission: disarm Hamas.", scene_helmet),
    ("MIDDLE EAST · ISRAEL", PURPLE, "EISENKOT RACES SUNDAY DEADLINE",
     "6 Bennett MPs break ranks Thu. Bloc 48/120, could win 48–46.", scene_columns),
    ("ASIA · INDONESIA", BROWN, "PAPUA CLASHES KILL AT LEAST 38",
     "80 hurt, 9,172 displaced after dormitory arson. Toll disputed.", scene_fire),
    ("ASIA · NEPAL", STEEL, "NEPAL DECLARES 3,915 FLOOD-MISSING DEAD",
     "August glacier-flood toll hits 5,366; 623 foreigners.", scene_glacier),
    ("AFRICA · AID", BROWN, "UN: $2.8BN GAP AS FAMINE LOOMS",
     "Sudan 19M+ in acute hunger; S. Sudan half in crisis.", scene_wheat),
    ("SCIENCE · SPACE", NAVY2, "CLIPPER SLINGS PAST EARTH",
     "3,200 km pass Thu 20:14Z, 9 instruments on. Jupiter 2030.", scene_probe),
    ("SPORT · CHESS", INK, "SINDAROV LEADS 5–3; GAME 9 TODAY",
     "Game 8 drawn in 41 moves Thu. Game 9 Fri 14:00Z.", scene_chess),
    ("ECONOMY · OIL", ORANGE, "HORMUZ MINES PUSH BRENT TO $96",
     "Iran: 5 tankers hit mines Dec 1–2. Brent $92.94 Thu.", scene_tanker),
]
for i, (kick, kc, head, body, fn) in enumerate(mids):
    r, c = divmod(i, 5)
    card(12 + c * (mid_w + 8), mid_y + r * (mid_h + 8), mid_w, mid_h, kick, kc, head, body, fn, 62, 13.5, 9.8)

# ---------------------------------------------------------------- bottom map
bot_y = mid_y + 2 * mid_h + 16
map_x, map_y, map_w, map_h = 12, bot_y, 330, 118
d.rounded_rectangle([map_x * S, map_y * S, (map_x + map_w) * S, (map_y + map_h) * S], radius=8 * S, fill=(238, 242, 248), outline=(200, 196, 186), width=2 * S)
d.text(((map_x + 10) * S, (map_y + 5) * S), "WHERE IT HAPPENED", font=F(COND_B, 11), fill=NAVY)
# crude continent blobs (lon/lat -> box)
def blob(lons_lats, fill):
    pts = []
    for lon, lat in lons_lats:
        px = map_x + 12 + (lon + 170) / 340 * (map_w - 24)
        py = map_y + 24 + (75 - lat) / 135 * (map_h - 34)
        pts.append((px * S, py * S))
    d.polygon(pts, fill=fill)
blob([(-165, 65), (-140, 70), (-110, 68), (-85, 66), (-60, 52), (-65, 44), (-75, 35), (-80, 26), (-97, 16), (-105, 20), (-117, 33), (-125, 48), (-150, 60)], (190, 205, 225))
blob([(-77, 8), (-60, 8), (-50, 0), (-35, -8), (-40, -20), (-48, -28), (-58, -39), (-70, -52), (-75, -45), (-70, -20), (-77, -5)], (190, 205, 225))
blob([(-9, 43), (-2, 49), (0, 52), (5, 53), (8, 57), (12, 56), (18, 56), (21, 60), (24, 59), (28, 66), (32, 70), (45, 68), (60, 69), (80, 73), (105, 77), (130, 72), (155, 70), (175, 66), (170, 62), (158, 56), (145, 52), (140, 46), (132, 43), (127, 40), (122, 37), (121, 31), (114, 23), (108, 16), (103, 8), (100, 6), (98, 14), (92, 21), (89, 22), (84, 19), (80, 13), (77, 8), (72, 20), (66, 25), (61, 25), (57, 27), (51, 28), (48, 30), (44, 29), (40, 31), (36, 36), (30, 36), (27, 37), (23, 36), (19, 40), (12, 44), (7, 44), (3, 43), (-2, 37), (-9, 37)], (190, 205, 225))
blob([(-16, 16), (-17, 21), (-13, 28), (-6, 35), (3, 37), (10, 34), (20, 32), (30, 31), (33, 27), (35, 24), (38, 20), (43, 12), (48, 11), (51, 12), (48, 5), (41, -2), (40, -8), (37, -18), (33, -26), (28, -33), (20, -35), (17, -32), (13, -26), (12, -18), (13, -10), (9, -4), (6, 4), (-4, 5), (-8, 4), (-13, 8), (-16, 12)], (190, 205, 225))
blob([(113, -22), (122, -17), (132, -11), (142, -11), (146, -19), (150, -27), (147, -38), (140, -38), (130, -32), (118, -35), (114, -28)], (190, 205, 225))
pins = [(31, 50, True), (127, 40, True), (78, 21, False), (34, 31, False), (35, 32, False),
        (140, -4, False), (85, 28, False), (25, 8, False), (55, 26, False), (-99, 39, False),
        (-67, 10, False), (-106, 56, False), (33, 35, False), (7, 47, False)]
for lon, lat, lead in pins:
    px = map_x + 12 + (lon + 170) / 340 * (map_w - 24)
    py = map_y + 24 + (75 - lat) / 135 * (map_h - 34)
    r = 4.5 if lead else 3.2
    d.ellipse([(px - r) * S, (py - r) * S, (px + r) * S, (py + r) * S], fill=RED if lead else NAVY2, outline=(255, 255, 255), width=1 * S)
d.text(((map_x + 10) * S, (map_y + map_h - 16) * S), "red = lead stories · El Niño + Clipper are planetary", font=F(SANS_R, 9.5), fill=GREY)

# region pills (generated from data, asserted)
regions = [
    ("Europe & Ukraine", 7), ("Middle East", 7), ("Economy & Tech", 7),
    ("South Asia", 6), ("North America", 4), ("Climate & Science", 4),
    ("E/SE Asia–Pacific", 3), ("Africa", 3), ("Sport & Culture", 2), ("Latin America", 1),
]
assert sum(n for _, n in regions) == 44, sum(n for _, n in regions)
pill_y = map_y + map_h + 8
px = 12
py = pill_y
for name, n in regions:
    label = f"{name} {n}"
    f_p = F(COND_B, 11.5)
    wlab = tw(label, f_p) / S + 16
    if px + wlab > 342:
        px = 12
        py += 24
    d.rounded_rectangle([px * S, py * S, (px + wlab) * S, (py + 20) * S], radius=10 * S, fill=NAVY)
    d.text(((px + wlab / 2) * S, (py + 10) * S), label, font=f_p, fill=(255, 255, 255), anchor="mm")
    px += wlab + 6

# date-check strip
dc_y = py + 28
d.rounded_rectangle([12 * S, dc_y * S, 342 * S, (dc_y + 52) * S], radius=6 * S, fill=(255, 243, 214), outline=GOLD, width=2 * S)
d.text((20 * S, (dc_y + 4) * S), "DATE CHECK", font=F(COND_K, 11), fill=(140, 100, 10))
dc_lines = [
    "Dec 4 events: mourning day, Kim dawn crossing,",
    "jobs 13:30Z + chess 14:00Z (previews, no results).",
    "Thu Dec 3 reports dated as Thu in each brief.",
]
for i, ln in enumerate(dc_lines):
    d.text((20 * S, (dc_y + 18 + i * 11) * S), ln, font=F(SANS_R, 9.8), fill=(90, 74, 30))

# --------------------------------------------------------------------- rail
rail_x = 354
rail_w = 1024 - rail_x - 12
d.rounded_rectangle([rail_x * S, bot_y * S, (rail_x + rail_w) * S, (bot_y + 278) * S], radius=8 * S, fill=(255, 255, 255), outline=(200, 196, 186), width=2 * S)
d.text(((rail_x + 12) * S, (bot_y + 6) * S), "ALSO ON FRIDAY'S WIRE — 31 MORE BRIEFS", font=F(COND_K, 14), fill=NAVY)
rail = [
    "SPAIN: PP+Vox 186 seats (176 to govern); overseas votes count from today.",
    "TURKEY: M5.5 Çorum Thu, felt in Ankara; 3–4 houses damaged, no deaths.",
    "ALEUTIANS: M5.7 Thu near Adak, no tsunami; aftershocks of Nov 29 M7.4.",
    "EPSTEIN II: House 419–4, Senate unanimous; to Trump, law in 10 days if unsigned.",
    "SUDAN: UAE quits Quad Wed; US urges ceasefire; Khartoum welcomes exit.",
    "VENEZUELA: González home Thu after 27 months' exile; warrant stands.",
    "CANADA: Carney concedes 2030 miss — ~25% cut vs 40–45% pledged.",
    "EU v META: scam-ads breach found Thu; fine could reach 6% of turnover.",
    "BILLIONAIRES: 3,302 (+13%), $19.7tn (+25%) — UBS. First past 3,000.",
    "MAURITANIA: 224 feared dead of 395; IOM verified far fewer — disputed.",
    "MARKETS THU: S&P +0.06% (7,406); Dow −0.20%; Nasdaq +0.34%.",
    "GOLD: $3,763 (+2.3%) Thu as Bitcoin slid; silver +3.4%.",
    "BITCOIN: ~$51,500, −13.7% Thu, 2-yr low on NSA quantum warning.",
    "TODAY 13:30Z: US jobs — consensus +90K, jobless 4.1%. Not yet out.",
    "US DATA: ISM services 55.8 Thu; claims 181K; ADP +76K.",
    "FED: decision Dec 9, CPI Dec 10; funds rate 3.75–4.00%.",
    "NOBEL: Labour drops chair Frydnes, first in 125 yrs; ceremony Dec 10.",
    "VATICAN: 192-pp report Thu; ~24,000 abuse reports last year.",
    "HASINA: drops Dec 16 return, vows by Dec 31; Dhaka wants extradition.",
    "FRANCE: ex-Assad aide to judges over alleged 2013 Ghouta role.",
    "ANTHROPIC: applied AI lab for India, opening early 2027.",
    "ADB: $350M education package approved for Bangladesh.",
    "LADAKH: first elections to 8 hill councils announced.",
    "KYIV OPERA: dark after strikes; bassist Melnyk, 80, among dead.",
    "KYIV: metro shut under hit mall; 15,000+ homes lost power Thu.",
    "SPAIN: Sánchez quits as PSOE leader; caretaker to Dec 23.",
    "GAZA: Israel authorised up to 4,000 foreign troops for pilot.",
    "HORMUZ: Gulf loadings ~9M bpd vs 23.3M in mid-Oct (Kpler).",
    "EL NIÑO: up to 49M more face acute hunger; UN pre-positioning aid.",
    "CLIMATE: November first month >2°C over pre-industrial (Copernicus).",
    "SAUDI: 2 Houthi missiles + 6 drones downed Tue; gas sites claimed hit.",
]
assert len(rail) == 31
col_w_r = (rail_w - 24) / 2
rf = F(SANS_R, 9.6)
rbf = F(SANS_B, 9.6)
ry = bot_y + 28
row_h = 15.5
for i, item in enumerate(rail):
    col = 0 if i < 16 else 1
    row = i if i < 16 else i - 16
    x0 = rail_x + 12 + col * (col_w_r + 6)
    y0 = ry + row * row_h
    head, _, rest = item.partition(":")
    d.text((x0 * S, y0 * S), "•", font=rbf, fill=RED)
    tx = x0 + 10
    d.text((tx * S, y0 * S), head + ":", font=rbf, fill=INK)
    tx += tw(head + ":", rbf) / S + 3
    # single-line shrink-to-fit for the rest
    f_use = fit_font(rest, SANS_R, 9.6, col_w_r - (tx - x0), min_size=7.2)
    assert tw(rest, f_use) <= (col_w_r - (tx - x0)) * S + 2, f"rail overflow: {item}"
    d.text((tx * S, y0 * S), rest, font=f_use, fill=(58, 62, 70))

# -------------------------------------------------------------------- footer
d.rectangle([0, 1002 * S, W, H], fill=NAVY)
d.text((18 * S, 1007 * S), "SOURCES: REUTERS · AP · AFP · WMO · NASA · FIDE · UBS · KYIV INDEPENDENT", font=F(COND_B, 11.5), fill=(210, 224, 245))
d.text((W - 18 * S, 1007 * S), "4 DEC 2026", font=F(COND_K, 13), fill=GOLD, anchor="ra")

out = img.resize((1024, 1024), Image.LANCZOS)
out.save(os.path.join(HERE, "entry.png"), "JPEG", quality=88)
print("wrote entry.png", os.path.getsize(os.path.join(HERE, "entry.png")))
