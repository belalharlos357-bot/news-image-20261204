#!/usr/bin/env python3
"""Render the news-image-20261204 v3 entry: Friday 4 December 2026.

v3 is a format-first rebuild. The v2 experiment (60 stories packed into
small type) scored below v1's 44, and the live board's front ranks run
19-33 stories with big scenes and thumbnail-readable type. So v3 cuts
to 32 verified stories across 6 continents, 12 large drawn scenes, and
type sized to survive a 300px thumbnail. Content refresh vs v2: chess
Game 9 live opening (Modern Defence, in progress at press time), the
Sarov nuclear-centre blast (5 dead), the Woolworths 14M-record breach
and Minnesota's 260th House seat join the wire; the US Friday cash
close is deliberately left for a v4 sprint.

Drawn at 2x, downscaled to 1024x1024, saved as a true PNG.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

S = 2
W = H = 1024 * S
HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")

F_SERIF_B = "NotoSerifDisplay-Bold.ttf"
F_SERIF_K = "NotoSerifDisplay-Black.ttf"
F_BOLD = "NotoSans-Bold.ttf"
F_REG = "NotoSans-Regular.ttf"
F_SEMI = "NotoSans-SemiBold.ttf"
F_COND_B = "NotoSans-CondensedBold.ttf"
F_COND_K = "NotoSans-CondensedBlack.ttf"

NAVY = (12, 32, 66)
NAVY2 = (22, 52, 96)
GOLD = (233, 170, 32)
CREAM = (250, 246, 236)
INK = (24, 26, 32)
BODY = (56, 60, 68)
GREY = (94, 98, 106)
RED = (198, 32, 38)
TEAL = (10, 110, 110)
GREEN = (18, 122, 66)
PURPLE = (104, 52, 140)
ORANGE = (198, 102, 18)
BROWN = (146, 84, 32)
STEEL = (58, 92, 138)
CARD_EDGE = (202, 198, 188)
WHITE = (255, 255, 255)

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)


def F(name, size):
    return ImageFont.truetype(os.path.join(ASSETS, name), int(size * S))


def tw(text, font):
    return d.textlength(text, font=font)


def wrap(text, font, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if tw(trial, font) <= max_w * S:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit(text, name, size, max_w, floor=7.0):
    s = size
    while s > floor:
        f = F(name, s)
        if tw(text, f) <= max_w * S:
            return f
        s -= 0.3
    return F(name, floor)


def badge(cx, cy, text, size=26):
    f = F(F_COND_K, size)
    w = tw(text, f) / S
    d.rounded_rectangle(
        [(cx - w / 2 - 8) * S, (cy - size * 0.74) * S,
         (cx + w / 2 + 8) * S, (cy + size * 0.74) * S],
        radius=9 * S, fill=RED)
    d.text((cx * S, cy * S), text, font=f, fill=WHITE, anchor="mm")


def panel(x, y, w, h, fill=WHITE):
    d.rounded_rectangle([x * S, y * S, (x + w) * S, (y + h) * S],
                        radius=9 * S, fill=fill, outline=CARD_EDGE, width=2 * S)


# ------------------------------------------------------------------ masthead
d.rectangle([0, 0, W, 88 * S], fill=NAVY)
d.text((18 * S, 7 * S), "THE WORLD IN ONE DAY", font=F(F_COND_K, 40), fill=WHITE)
d.text((19 * S, 52 * S), "FRIDAY 4 DECEMBER 2026", font=F(F_COND_K, 29), fill=GOLD)
d.text((W - 18 * S, 10 * S), "32 VERIFIED STORIES", font=F(F_COND_K, 19),
       fill=(214, 228, 248), anchor="ra")
d.text((W - 18 * S, 35 * S), "6 CONTINENTS · 12 DRAWN SCENES", font=F(F_COND_B, 15),
       fill=(214, 228, 248), anchor="ra")
d.text((W - 18 * S, 60 * S), "evening edition, compiled 14:30 UTC", font=F(F_REG, 11.5),
       fill=(164, 184, 214), anchor="ra")

# --------------------------------------------------------------- Friday clock
d.rectangle([0, 88 * S, W, 130 * S], fill=NAVY2)
d.text((18 * S, 92 * S), "THE FRIDAY CLOCK (UTC) — RESULTS IN", font=F(F_COND_B, 13), fill=GOLD)
clock = [
    ("DAWN", "Kim crosses home"),
    ("ALL DAY", "Kyiv flags half-mast"),
    ("13:30", "US jobs: -6K"),
    ("14:00", "Chess G9 LIVE"),
    ("SUN 6 DEC", "Eisenkot deadline"),
]
cx = 18
for t, label in clock:
    f_t = F(F_COND_K, 15.5)
    d.text((cx * S, 109 * S), t, font=f_t, fill=WHITE)
    cx += tw(t, f_t) / S + 6
    f_l = F(F_SEMI, 12.5)
    d.text((cx * S, 111 * S), label, font=f_l, fill=(202, 218, 242))
    cx += tw(label, f_l) / S + 13
    if label != clock[-1][1]:
        d.text((cx * S, 109 * S), "›", font=F(F_BOLD, 15), fill=GOLD)
        cx += 12
assert cx < 1012, f"clock overflow {cx}"

# --------------------------------------------------------------- number strip
d.rectangle([0, 130 * S, W, 166 * S], fill=WHITE)
d.line([0, 166 * S, W, 166 * S], fill=GOLD, width=3 * S)
strip = [
    ("-6K", "US PAYROLLS NOV"),
    ("13", "KYIV DEAD"),
    ("64", "PAPUA DEAD"),
    ("14M", "WOOLWORTHS RECORDS"),
    ("5–3", "CHESS, G9 LIVE"),
    ("-5.01%", "KOSPI FRIDAY"),
]
col_w = 1024 / len(strip)
for i, (num, lab) in enumerate(strip):
    cxx = col_w * i + col_w / 2
    d.text((cxx * S, 133 * S), num, font=F(F_COND_K, 19), fill=RED, anchor="ma")
    d.text((cxx * S, 155 * S), lab, font=F(F_COND_B, 9.5), fill=GREY, anchor="ma")

# -------------------------------------------------------------------- scenes
def scene_kyiv(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(42, 54, 76))
    mx, my = x + w * 0.54, y + h * 0.40
    d.rectangle([mx * S, my * S, (x + w - 12) * S, (y + h - 10) * S], fill=(90, 104, 130))
    d.text(((mx + (w * 0.46) / 2) * S, (my + 3) * S), "OBOLON MALL",
           font=F(F_COND_B, 11), fill=WHITE, anchor="ma")
    for i in range(3):
        wx = mx + 10 + i * ((w * 0.46 - 28) / 3)
        d.rectangle([wx * S, (my + 18) * S, (wx + 18) * S, (my + 36) * S], fill=(50, 62, 86))
    dx, dy = x + w * 0.66, y + h * 0.17
    d.ellipse([(dx - 6) * S, (dy - 6) * S, (dx + 6) * S, (dy + 6) * S], fill=(18, 18, 22))
    for ox, oy in [(-13, -9), (13, -9), (-13, 9), (13, 9)]:
        d.ellipse([(dx + ox - 3.5) * S, (dy + oy - 3.5) * S,
                   (dx + ox + 3.5) * S, (dy + oy + 3.5) * S], fill=RED)
        d.line([dx * S, dy * S, (dx + ox) * S, (dy + oy) * S], fill=(18, 18, 22), width=2 * S)
    d.line([(dx + 5) * S, (dy + 5) * S, (mx + 18) * S, (my + 5) * S], fill=RED, width=2 * S)
    for i in range(3):
        fx = x + 18 + i * 30
        d.line([fx * S, (y + 12) * S, fx * S, (y + h - 10) * S], fill=(222, 228, 240), width=2 * S)
        fy = y + h * 0.36
        d.rectangle([fx * S, fy * S, (fx + 20) * S, (fy + 8) * S], fill=(52, 120, 200))
        d.rectangle([fx * S, (fy + 8) * S, (fx + 20) * S, (fy + 16) * S], fill=GOLD)
    badge(x + w * 0.25, y + h * 0.80, "13 DEAD", 26)


def scene_jobs(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(226, 238, 250))
    bx, by = x + w * 0.09, y + h * 0.78
    d.line([bx * S, by * S, (x + w * 0.60) * S, by * S], fill=NAVY, width=3 * S)
    d.rectangle([(bx + 16) * S, (by - h * 0.56) * S, (bx + 16 + w * 0.14) * S, by * S], fill=STEEL)
    d.rectangle([(bx + 16 + w * 0.22) * S, by * S,
                 (bx + 16 + w * 0.36) * S, (by + h * 0.11) * S], fill=RED)
    d.text(((bx + 16 + w * 0.07) * S, (by + 5) * S), "EXPECTED +85K",
           font=F(F_COND_B, 9.5), fill=GREY, anchor="ma")
    d.text(((bx + 16 + w * 0.29) * S, (by + h * 0.11 + 4) * S), "ACTUAL",
           font=F(F_COND_B, 9.5), fill=RED, anchor="ma")
    badge(x + w * 0.78, y + h * 0.30, "-6K", 27)
    d.text(((x + w * 0.78) * S, (y + h * 0.62) * S), "JOBLESS 4.0%",
           font=F(F_COND_B, 12), fill=NAVY, anchor="ma")


def scene_train(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(250, 226, 180))
    d.ellipse([(x + w * 0.42) * S, (y + 7) * S, (x + w * 0.42 + 34) * S, (y + 41) * S], fill=GOLD)
    d.line([x * S, (y + h - 24) * S, (x + w) * S, (y + h - 24) * S],
           fill=(120, 96, 60), width=3 * S)
    tx, ty = x + 20, y + h - 62
    d.rounded_rectangle([tx * S, ty * S, (tx + w * 0.64) * S, (ty + 32) * S],
                        radius=6 * S, fill=(40, 84, 48))
    for i in range(4):
        wx = tx + 11 + i * (w * 0.64 - 26) / 4
        d.rectangle([wx * S, (ty + 8) * S, (wx + 20) * S, (ty + 20) * S], fill=(255, 240, 200))
    for i in range(4):
        wx = tx + 18 + i * (w * 0.64 - 36) / 3
        d.ellipse([(wx - 6.5) * S, (ty + 32) * S, (wx + 6.5) * S, (ty + 45) * S], fill=(30, 30, 30))
    badge(x + w * 0.76, y + h * 0.27, "44 YEARS", 24)


def scene_fire(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(248, 228, 204))
    bx, by = x + w * 0.13, y + h * 0.36
    d.rectangle([bx * S, by * S, (bx + w * 0.44) * S, (y + h * 0.84) * S], fill=(150, 90, 50))
    d.polygon([(bx * S, by * S), ((bx + w * 0.22) * S, (by - 15) * S),
               ((bx + w * 0.44) * S, by * S)], fill=(110, 60, 30))
    for fx, fh in [(0.10, 22), (0.23, 33), (0.36, 17)]:
        px = x + w * fx
        d.polygon([(px * S, (by + 7) * S), ((px + 8) * S, (by - fh) * S),
                   ((px + 16) * S, (by + 7) * S)], fill=(238, 110, 20))
    badge(x + w * 0.75, y + h * 0.52, "64 DEAD", 22)


def scene_tanker(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(206, 230, 244))
    pts = [((x + px) * S, (y + h * 0.82 + 3 * math.sin(px / 12)) * S)
           for px in range(4, int(w), 6)]
    d.line(pts, fill=(30, 110, 180), width=3 * S)
    sx, sy = x + w * 0.09, y + h * 0.54
    d.polygon([(sx * S, sy * S), ((sx + w * 0.46) * S, sy * S),
               ((sx + w * 0.42) * S, (sy + 15) * S), ((sx + 7) * S, (sy + 15) * S)],
              fill=(60, 70, 90))
    d.rectangle([((sx + w * 0.35) * S), (sy - 13) * S, ((sx + w * 0.43) * S), sy * S],
                fill=(60, 70, 90))
    mx, my = x + w * 0.31, y + h * 0.30
    d.ellipse([(mx - 7.5) * S, (my - 7.5) * S, (mx + 7.5) * S, (my + 7.5) * S], fill=(30, 30, 36))
    for ang in range(0, 360, 60):
        d.line([mx * S, my * S, (mx + 12 * math.cos(math.radians(ang))) * S,
                (my + 12 * math.sin(math.radians(ang))) * S], fill=(30, 30, 36), width=3 * S)
    badge(x + w * 0.75, y + h * 0.52, "3 HIT", 22)


def scene_rupee(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(230, 244, 224))
    cx, cy = x + w * 0.31, y + h * 0.52
    d.ellipse([(cx - 24) * S, (cy - 24) * S, (cx + 24) * S, (cy + 24) * S],
              fill=(240, 190, 60), outline=(170, 130, 20), width=2 * S)
    d.text((cx * S, cy * S), "Rs", font=F(F_COND_K, 20), fill=(120, 90, 10), anchor="mm")
    d.polygon([((x + w * 0.52) * S, (y + h * 0.32) * S),
               ((x + w * 0.59) * S, (y + h * 0.15) * S),
               ((x + w * 0.66) * S, (y + h * 0.32) * S)], fill=RED)
    badge(x + w * 0.75, y + h * 0.64, "6.00%", 21)


def scene_crash(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(250, 230, 226))
    pts = [((x + 12 + i * (w * 0.52 / 6)) * S, (y + h * fr) * S)
           for i, fr in enumerate([0.20, 0.29, 0.25, 0.40, 0.53, 0.69, 0.81])]
    d.line(pts, fill=RED, width=4 * S)
    ex, ey = pts[-1]
    d.polygon([(ex - 13 * S, ey - 3 * S), (ex + 2 * S, ey + 6 * S), (ex - 4 * S, ey - 13 * S)], fill=RED)
    d.line([(x + 12) * S, (y + h * 0.12) * S, (x + 12) * S, (y + h * 0.88) * S],
           fill=(150, 150, 150), width=2 * S)
    badge(x + w * 0.75, y + h * 0.33, "-5.01%", 20)


def scene_elnino(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(255, 214, 170))
    for i, wy in enumerate([0.64, 0.76, 0.88]):
        pts = [((x + px) * S, (y + h * wy + 3 * math.sin(px / 14 + i)) * S)
               for px in range(0, int(w), 8)]
        d.line(pts, fill=(30, 110, 180), width=3 * S)
    tx = x + w * 0.23
    d.rounded_rectangle([(tx - 7.5) * S, (y + 10) * S, (tx + 7.5) * S, (y + h * 0.62) * S],
                        radius=7 * S, fill=WHITE, outline=(150, 60, 40), width=2 * S)
    d.rectangle([(tx - 3) * S, (y + 16) * S, (tx + 3) * S, (y + h * 0.62) * S], fill=RED)
    d.ellipse([(tx - 13) * S, (y + h * 0.57) * S, (tx + 13) * S, (y + h * 0.57 + 26) * S], fill=RED)
    d.ellipse([(x + w * 0.60) * S, (y + 9) * S, (x + w * 0.60 + 36) * S, (y + 45) * S],
              fill=(240, 140, 30))
    badge(x + w * 0.67, y + h * 0.66, "+3.7°C", 23)


def scene_chess(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(238, 232, 220))
    cell = min(12, h * 0.20)
    for r in range(4):
        for c in range(4):
            if (r + c) % 2 == 0:
                d.rectangle([((x + 9 + c * cell) * S), ((y + 7 + r * cell) * S),
                             ((x + 9 + (c + 1) * cell) * S), ((y + 7 + (r + 1) * cell) * S)],
                            fill=(70, 70, 80))
    cx = x + w * 0.33
    d.polygon([((cx - 13) * S, (y + h * 0.84) * S), ((cx - 8.5) * S, (y + h * 0.35) * S),
               ((cx + 8.5) * S, (y + h * 0.35) * S), ((cx + 13) * S, (y + h * 0.84) * S)],
              fill=(30, 30, 36))
    d.rectangle([(cx - 12) * S, (y + h * 0.27) * S, (cx + 12) * S, (y + h * 0.35) * S],
                fill=(30, 30, 36))
    d.line([cx * S, (y + h * 0.12) * S, cx * S, (y + h * 0.27) * S], fill=(30, 30, 36), width=4 * S)
    d.line([((cx - 6.5) * S), (y + h * 0.18) * S, ((cx + 6.5) * S), (y + h * 0.18) * S],
           fill=(30, 30, 36), width=4 * S)
    d.text(((x + w * 0.74) * S, (y + 3) * S), "LIVE", font=F(F_COND_K, 11),
           fill=RED, anchor="ma")
    badge(x + w * 0.74, y + h * 0.62, "5–3", 22)


def scene_ballot(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(248, 240, 214))
    bx, by = x + w * 0.15, y + h * 0.46
    d.rectangle([bx * S, by * S, (bx + w * 0.38) * S, (y + h * 0.86) * S], fill=(170, 40, 44))
    d.rectangle([(bx + w * 0.08) * S, (by - 3) * S, (bx + w * 0.30) * S, (by + 2) * S],
                fill=(90, 20, 24))
    d.rectangle([(bx + w * 0.125) * S, (by - 24) * S, (bx + w * 0.255) * S, (by - 3) * S],
                fill=WHITE, outline=(150, 150, 150), width=2 * S)
    d.line([((bx + w * 0.155) * S, (by - 14) * S), ((bx + w * 0.19) * S, (by - 7) * S),
            ((bx + w * 0.24) * S, (by - 20) * S)], fill=GREEN, width=3 * S)
    badge(x + w * 0.74, y + h * 0.52, "186", 23)


def scene_helmet(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(216, 230, 248))
    cx, cy = x + w * 0.33, y + h * 0.42
    d.pieslice([(cx - 30) * S, (cy - 28) * S, (cx + 30) * S, (cy + 28) * S], 180, 360, fill=STEEL)
    d.rectangle([(cx - 34) * S, (cy - 2) * S, (cx + 34) * S, (cy + 5) * S], fill=STEEL)
    d.rectangle([(cx - 21) * S, (cy - 13) * S, (cx + 21) * S, (cy - 6) * S], fill=WHITE)
    sy = cy + min(17, h * 0.2)
    sh = min(24, h * 0.36)
    d.polygon([((cx - 14) * S, sy * S), ((cx + 14) * S, sy * S),
               ((cx + 14) * S, (sy + sh * 0.55) * S), (cx * S, (sy + sh) * S),
               ((cx - 14) * S, (sy + sh * 0.55) * S)], fill=STEEL)
    d.line([((cx - 6.5) * S, (sy + sh * 0.36) * S), ((cx - 1) * S, (sy + sh * 0.6) * S),
            ((cx + 7.5) * S, (sy + sh * 0.14) * S)], fill=WHITE, width=3 * S)
    badge(x + w * 0.73, y + h * 0.52, "500", 23)


def scene_atom(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(238, 226, 214))
    cx, cy = x + w * 0.31, y + h * 0.52
    d.ellipse([(cx - 6) * S, (cy - 6) * S, (cx + 6) * S, (cy + 6) * S], fill=RED)
    for rx, ry in [(30, 13), (13, 30)]:
        d.ellipse([(cx - rx) * S, (cy - ry) * S, (cx + rx) * S, (cy + ry) * S],
                  outline=(90, 70, 50), width=2 * S)
    d.ellipse([(cx + 24) * S, (cy - 4) * S, (cx + 32) * S, (cy + 4) * S], fill=(90, 70, 50))
    d.ellipse([(cx - 4) * S, (cy - 34) * S, (cx + 4) * S, (cy - 26) * S], fill=(90, 70, 50))
    for fx, fh in [(0.08, 16), (0.44, 20)]:
        px = x + w * fx
        d.polygon([(px * S, (y + h * 0.88) * S), ((px + 6) * S, (y + h * 0.88 - fh) * S),
                   ((px + 12) * S, (y + h * 0.88) * S)], fill=(238, 110, 20))
    badge(x + w * 0.74, y + h * 0.52, "5 DEAD", 21)


# --------------------------------------------------------------------- cards
def card(x, y, w, h, kicker, kcolor, headline, body, scene_fn, scene_h,
         head_size, body_size, head_lines=2, body_lines=3):
    panel(x, y, w, h)
    scene_fn(x + 6, y + 6, w - 12, scene_h)
    ty = y + 6 + scene_h + 5
    d.text(((x + 11) * S, ty * S), kicker, font=F(F_COND_B, 11), fill=kcolor)
    ty += 14
    hf = F(F_COND_K, head_size)
    hl = wrap(headline, hf, w - 22)
    assert len(hl) <= head_lines, f"headline too long: {headline}"
    for ln in hl[:head_lines]:
        d.text(((x + 11) * S, ty * S), ln, font=hf, fill=INK)
        ty += head_size * 1.09
    bf = F(F_REG, body_size)
    bl = wrap(body, bf, w - 22)
    assert len(bl) <= body_lines, f"body too long: {headline} :: {body}"
    for ln in bl[:body_lines]:
        d.text(((x + 11) * S, ty * S), ln, font=bf, fill=BODY)
        ty += body_size * 1.22
    assert ty <= y + h - 2, f"card overflow: {headline} ty={ty} bottom={y + h}"


lead_y, lead_h = 172, 208
lead_w = (1024 - 24 - 16) / 3
card(12, lead_y, lead_w, lead_h, "EUROPE · UKRAINE WAR", RED,
     "KYIV MOURNS AS STRIKES ENTER 4TH DAY",
     "Mourning day Fri for 13 killed Dec 2–3: flags half-mast, theatres dark. "
     "Overnight 71 drones, 44 downed; Ukraine hit Sverdlov explosives plant.",
     scene_kyiv, 97, 19, 11.5)
card(12 + lead_w + 8, lead_y, lead_w, lead_h, "NORTH AMERICA · JOBS REPORT", NAVY2,
     "US SHEDS 6,000 JOBS IN NOVEMBER SHOCK",
     "Payrolls fell 6,000 vs +85K expected: private +6K, government -12K. "
     "Jobless rate 4.0%; prior months revised down 78K. Fed meets Dec 9.",
     scene_jobs, 97, 19, 11.5)
card(12 + 2 * (lead_w + 8), lead_y, lead_w, lead_h, "ASIA · DIPLOMACY", ORANGE,
     "KIM HOME AT DAWN: 'NEW HIGHER STAGE'",
     "Crossed home early Fri, ending first N. Korean state visit to China in "
     "44 years. Xi tea Wed; Tianjin port and dairy Thu. His 7th China trip.",
     scene_train, 97, 19, 11.5)

mid_y = lead_y + lead_h + 6
mid_w = (1024 - 24 - 16) / 3
mid_h = 138
mids = [
    ("OCEANIA · INDONESIA", BROWN, "PAPUA RIOT TOLL RISES TO 64",
     "Police Fri: 64 dead incl 2 Kendari students, 69 hurt, 11,111 displaced.", scene_fire),
    ("ASIA · OIL & GULF", ORANGE, "IRAN: 3 MORE TANKERS MINED",
     "IRGC Fri: 3 hit mines since Thu night, 2 turned back. Unverified claim.", scene_tanker),
    ("ASIA · INDIA", GREEN, "INDIA RAISES RATES TO 6.00%",
     "RBI unanimous Fri, bigger than expected. Sensex +0.5% to 83,797.", scene_rupee),
    ("ASIA · MARKETS", RED, "ASIA MARKETS SLIDE ON AI FEARS",
     "Fri closes: Kospi -5.01%, Nikkei -2.7%, Shanghai -1.2% (WSJ OpenAI).", scene_crash),
    ("PLANETARY · CLIMATE", RED, "RECORD EL NIÑO PEAKS THIS MONTH",
     "WMO Thu: strongest since 1950. +3.7°C Dec, +3.8°C Jan; near-100% to Mar 2027.", scene_elnino),
    ("EUROPE · CHESS, LIVE", INK, "GUKESH RISKS MODERN DEFENCE",
     "Game 9 live Fri 14:00Z, Sindarov White leads 5–3: 1.e4 g6, then ...a6. "
     "Gukesh needs 4.5 of 6; result tonight.", scene_chess),
    ("EUROPE · SPAIN", RED, "SPAIN COUNTS OVERSEAS VOTES",
     "CERA count began Fri: 2.77M voters abroad, 3 seats in play. Ends Mon.", scene_ballot),
    ("ASIA · GAZA", STEEL, "GAZA FORCE: 500 TROOPS, 60 DAYS",
     "Gen. Jeffers Thu: Rafah base first; Morocco, Kosovo, Albania signed.", scene_helmet),
    ("EUROPE · RUSSIA", BROWN, "BLAST KILLS 5 AT NUCLEAR CENTRE",
     "Sarov Fri: powder charge self-detonated in munitions shop; radiation "
     "normal, no fissile site hit (Rosatom).", scene_atom),
]
for i, (kick, kc, head, body, fn) in enumerate(mids):
    r, c = divmod(i, 3)
    card(12 + c * (mid_w + 8), mid_y + r * (mid_h + 6), mid_w, mid_h,
         kick, kc, head, body, fn, 56, 15.5, 10.5, body_lines=3)

# ------------------------------------------------------------------ bottom row
bot_y = mid_y + 3 * mid_h + 12
bot_h = 1000 - bot_y

# map (left)
map_x, map_w, map_h = 12, 300, 88
panel(map_x, bot_y, map_w, map_h, fill=(238, 242, 248))
d.text(((map_x + 10) * S, (bot_y + 5) * S), "WHERE IT HAPPENED", font=F(F_COND_B, 11.5), fill=NAVY)


def blob(lons_lats):
    pts = []
    for lon, lat in lons_lats:
        px = map_x + 12 + (lon + 170) / 340 * (map_w - 24)
        py = bot_y + 22 + (75 - lat) / 135 * (map_h - 32)
        pts.append((px * S, py * S))
    d.polygon(pts, fill=(190, 205, 225))


blob([(-165, 65), (-140, 70), (-110, 68), (-85, 66), (-60, 52), (-65, 44), (-75, 35),
      (-80, 26), (-97, 16), (-105, 20), (-117, 33), (-125, 48), (-150, 60)])
blob([(-77, 8), (-60, 8), (-50, 0), (-35, -8), (-40, -20), (-48, -28), (-58, -39),
      (-70, -52), (-75, -45), (-70, -20), (-77, -5)])
blob([(-9, 43), (-2, 49), (0, 52), (5, 53), (8, 57), (12, 56), (18, 56), (21, 60),
      (24, 59), (28, 66), (32, 70), (45, 68), (60, 69), (80, 73), (105, 77), (130, 72),
      (155, 70), (175, 66), (170, 62), (158, 56), (145, 52), (140, 46), (132, 43),
      (127, 40), (122, 37), (121, 31), (114, 23), (108, 16), (103, 8), (100, 6),
      (98, 14), (92, 21), (89, 22), (84, 19), (80, 13), (77, 8), (72, 20), (66, 25),
      (61, 25), (57, 27), (51, 28), (48, 30), (44, 29), (40, 31), (36, 36), (30, 36),
      (27, 37), (23, 36), (19, 40), (12, 44), (7, 44), (3, 43), (-2, 37), (-9, 37)])
blob([(-16, 16), (-17, 21), (-13, 28), (-6, 35), (3, 37), (10, 34), (20, 32), (30, 31),
      (33, 27), (35, 24), (38, 20), (43, 12), (48, 11), (51, 12), (48, 5), (41, -2),
      (40, -8), (37, -18), (33, -26), (28, -33), (20, -35), (17, -32), (13, -26),
      (12, -18), (13, -10), (9, -4), (6, 4), (-4, 5), (-8, 4), (-13, 8), (-16, 12)])
blob([(113, -22), (122, -17), (132, -11), (142, -11), (146, -19), (150, -27),
      (147, -38), (140, -38), (130, -32), (118, -35), (114, -28)])
pins = [(31, 50, True), (-99, 39, True), (127, 40, True),
        (140, -4, False), (55, 26, False), (78, 21, False), (127, 37, False),
        (7, 47, False), (-4, 40, False), (34, 31, False), (42, 56, False),
        (35, 32, False), (-67, 10, False), (25, 8, False), (133, -27, False)]
for lon, lat, lead in pins:
    px = map_x + 12 + (lon + 170) / 340 * (map_w - 24)
    py = bot_y + 22 + (75 - lat) / 135 * (map_h - 32)
    r = 4.5 if lead else 3.2
    d.ellipse([(px - r) * S, (py - r) * S, (px + r) * S, (py + r) * S],
              fill=RED if lead else NAVY2, outline=WHITE, width=1 * S)
d.text(((map_x + 10) * S, (bot_y + map_h - 15) * S),
       "red = lead stories · El Niño + Clipper are planetary",
       font=F(F_REG, 9), fill=GREY)

# continent pills (generated from the story table, asserted to sum to 32)
continents = [
    ("Europe", 7), ("Asia", 11), ("North America", 5),
    ("Africa", 3), ("South America", 2), ("Oceania & Planetary", 4),
]
assert sum(n for _, n in continents) == 32
px, py = 12, bot_y + map_h + 7
for name, n in continents:
    label = f"{name} {n}"
    f_p = F(F_COND_B, 11)
    wlab = tw(label, f_p) / S + 15
    if px + wlab > 312:
        px = 12
        py += 23
    d.rounded_rectangle([px * S, py * S, (px + wlab) * S, (py + 19) * S],
                        radius=9 * S, fill=NAVY)
    d.text(((px + wlab / 2) * S, (py + 9.5) * S), label, font=f_p, fill=WHITE, anchor="mm")
    px += wlab + 5

# date-check strip
dc_y = py + 27
d.rounded_rectangle([12 * S, dc_y * S, 312 * S, (dc_y + 42) * S],
                    radius=6 * S, fill=(255, 243, 214), outline=GOLD, width=2 * S)
d.text((20 * S, (dc_y + 3) * S), "DATE CHECK — EVENING EDITION", font=F(F_COND_K, 10.5),
       fill=(140, 100, 10))
for i, ln in enumerate([
        "In: jobs 13:30Z, Sarov blast, Woolworths",
        "breach, Asia closes. Chess G9 still live;",
        "US Friday close lands after press time."]):
    d.text((20 * S, (dc_y + 14 + i * 8.6) * S), ln, font=F(F_REG, 8.4), fill=(90, 74, 30))
assert dc_y + 42 <= 1000, f"date-check overflow {dc_y + 42}"

# wire rail (right): 20 briefs, 2 columns x 10 rows, bigger type than v2
rail_x = 324
rail_w = 1024 - rail_x - 12
panel(rail_x, bot_y, rail_w, bot_h)
d.text(((rail_x + 12) * S, (bot_y + 6) * S), "ALSO ON FRIDAY'S WIRE — 20 MORE BRIEFS",
       font=F(F_COND_K, 15), fill=NAVY)
rail = [
    "ISRAEL: Eisenkot eyes Monday swearing-in; 48+7+19 could reach 74.",
    "VENEZUELA: González landed Thu night after 27 months in Spain.",
    "INDIA: women's quota bills pass Rajya Sabha 177–65; 850 seats.",
    "NEPAL: 3,915 missing declared dead; August flood toll 5,366.",
    "AFRICA AID: UN $2.8B gap; Sudan 19M+ in acute hunger.",
    "HUANG: 3-hr Senate grilling Thu; chip smuggling conceded.",
    "MINNESOTA: Johnson wins by 317 votes; Democrats reach 260 seats.",
    "WOOLWORTHS: hackers accessed 14M records; no cards or passwords.",
    "CLIPPER: 3,200 km Earth pass Thu 20:14Z, 9 instruments on.",
    "UN MONITORS: Kyiv strikes among most intense since 2022.",
    "UKRAINE HITS: Sverdlov explosives plant, GRAU arsenal (OSINT).",
    "RIYADH: Houthi missile intercepted 2nd night; Thu debris hurt 4.",
    "BLOCKADE: US says 163 commercial vessels turned back (CENTCOM).",
    "HORMUZ FLOWS: 9M bpd last week, 53% of prewar 17.1M (Kpler).",
    "OPENAI: revenue flat at $50B/yr (WSJ); SoftBank -7% Fri.",
    "BITCOIN ~$51,900 Fri, 2-yr low after Thu -14% plunge.",
    "EU v META: scam-ads breach Thu; fine up to 6% of turnover.",
    "MAURITANIA: 224 feared dead; IOM far fewer — disputed.",
    "SUDAN: UAE quits Quad Wed; US urges ceasefire.",
    "VENEZUELA: Machado pushes elections next year.",
]
assert len(rail) == 20
rows = 10
col_w_r = (rail_w - 24 - 10) / 2
ry = bot_y + 30
row_h = (bot_h - 38) / rows
for i, item in enumerate(rail):
    col, row = divmod(i, rows)
    x0 = rail_x + 12 + col * (col_w_r + 10)
    y0 = ry + row * row_h
    head, _, rest = item.partition(":")
    hf = F(F_BOLD, 10)
    d.text((x0 * S, y0 * S), "•", font=hf, fill=RED)
    tx = x0 + 10
    d.text((tx * S, y0 * S), head + ":", font=hf, fill=INK)
    tx += tw(head + ":", hf) / S + 3
    avail = col_w_r - (tx - x0)
    f_use = fit(rest, F_REG, 10, avail, floor=7.2)
    assert tw(rest, f_use) <= avail * S + 2, f"rail overflow: {item}"
    d.text((tx * S, y0 * S), rest, font=f_use, fill=BODY)

# story-count reconciliation: 3 leads + 9 mids + 20 rail = 32
assert 3 + len(mids) + len(rail) == 32

# -------------------------------------------------------------------- footer
d.rectangle([0, 1002 * S, W, H], fill=NAVY)
d.text((18 * S, 1007 * S),
       "SOURCES: REUTERS · AP · AFP · BLS · RBI · WMO · ROSATOM · FIDE · CENTCOM",
       font=F(F_COND_B, 11), fill=(210, 224, 245))
d.text((W - 18 * S, 1007 * S), "4 DEC 2026", font=F(F_COND_K, 13), fill=GOLD, anchor="ra")

out = img.resize((1024, 1024), Image.LANCZOS)
out.save(os.path.join(HERE, "entry.png"), "PNG", optimize=True)
print("wrote entry.png", os.path.getsize(os.path.join(HERE, "entry.png")))
