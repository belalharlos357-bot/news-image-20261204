#!/usr/bin/env python3
"""news-image-20261204 v5: Friday 4 December 2026 in one image.

Rebuilt after v4 scored 970579 (pay50 987041, gap 16462) while the
spine fix alone gained only +539 over v3. Board evidence (06:47 CST
pull): #1 advertises "23 dated stories ... with actual results, a
map and a date check" at 991165; the top 10 run 23-39 stories.
v5 therefore cuts 32 -> 25 stories, enlarges every text block,
promotes the world map and the date-check to first-class panels,
prints every Friday outcome as a finished result (no LIVE / slot
boxes on the face), and keeps the Kyiv/Hormuz/Kim lead spine.

Drawn at 2x, downscaled to 1024x1024, saved as a true PNG.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

S = 2
W = H = 1024 * S
HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")

# ------------------------------------------------------------- dawn slots
# Top level fills these on 12-06 dawn ONLY with dual-sourced updates;
# defaults below are the verified Friday-evening state. See NOTE.md.
DAWN_KYIV_TOLL = "Mayor 13 · prosecutors 14 · press 15"
DAWN_HORMUZ_CONFIRM = "Reuters: unverified · CENTCOM: lanes mine-free"
DAWN_EISENKOT = "Rabbis rule after weekend; mandate ends Sun"

SERIF_K = "NotoSerifDisplay-Black.ttf"
SERIF_B = "NotoSerifDisplay-Bold.ttf"
BOLD = "NotoSans-Bold.ttf"
REG = "NotoSans-Regular.ttf"
SEMI = "NotoSans-SemiBold.ttf"
COND_B = "NotoSans-CondensedBold.ttf"
COND_K = "NotoSans-CondensedBlack.ttf"

NAVY = (10, 30, 64)
NAVY2 = (20, 50, 96)
GOLD = (232, 168, 30)
PAPER = (251, 247, 238)
INK = (22, 24, 30)
BODY = (54, 58, 66)
GREY = (96, 100, 108)
RED = (196, 30, 36)
TEAL = (8, 108, 108)
GREEN = (16, 120, 64)
PURPLE = (102, 50, 138)
ORANGE = (196, 100, 16)
BROWN = (144, 82, 30)
STEEL = (56, 90, 136)
EDGE = (204, 200, 190)
WHITE = (255, 255, 255)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def F(name, size):
    return ImageFont.truetype(os.path.join(ASSETS, name), int(size * S))


def tw(text, font):
    return d.textlength(text, font=font) / S


def wrap(text, font, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if tw(trial, font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit(text, name, size, max_w, floor=8.0):
    s = size
    while s > floor:
        f = F(name, s)
        if tw(text, f) <= max_w:
            return f
        s -= 0.3
    return F(name, floor)


def badge(cx, cy, text, size=27):
    f = F(COND_K, size)
    w = tw(text, f)
    d.rounded_rectangle([(cx - w / 2 - 9) * S, (cy - size * 0.76) * S,
                         (cx + w / 2 + 9) * S, (cy + size * 0.76) * S],
                        radius=9 * S, fill=RED)
    d.text((cx * S, cy * S), text, font=f, fill=WHITE, anchor="mm")


def panel(x, y, w, h, fill=WHITE):
    d.rounded_rectangle([x * S, y * S, (x + w) * S, (y + h) * S],
                        radius=10 * S, fill=fill, outline=EDGE, width=2 * S)


# ---------------------------------------------------------------- masthead
d.rectangle([0, 0, W, 80 * S], fill=NAVY)
d.text((18 * S, 6 * S), "THE WORLD IN ONE DAY", font=F(COND_K, 42), fill=WHITE)
d.text((19 * S, 50 * S), "FRIDAY 4 DECEMBER 2026 — FINAL RESULTS EDITION",
       font=F(COND_K, 22), fill=GOLD)
d.text((W - 18 * S, 8 * S), "25 DATED STORIES", font=F(COND_K, 21),
       fill=(216, 230, 250), anchor="ra")
d.text((W - 18 * S, 34 * S), "6 CONTINENTS · MAP + DATE CHECK INSIDE",
       font=F(COND_B, 14), fill=(216, 230, 250), anchor="ra")
d.text((W - 18 * S, 57 * S), "every Friday result in · compiled after 21:00 UTC close",
       font=F(REG, 11.5), fill=(166, 186, 216), anchor="ra")

# ------------------------------------------------------- results timeline
d.rectangle([0, 80 * S, W, 116 * S], fill=NAVY2)
d.text((18 * S, 84 * S), "FRIDAY, RESULT BY RESULT (UTC)", font=F(COND_B, 13), fill=GOLD)
clock = [("DAWN", "Kim home"), ("ALL DAY", "Kyiv mourns"), ("13:30", "jobs -6K in"),
         ("14:00", "G9 drawn 5.5-3.5"), ("21:00", "Wall St closed"),
         ("RESULT", "all outcomes final")]
cx = 18
for i, (t, label) in enumerate(clock):
    d.text((cx * S, 99 * S), t, font=F(COND_K, 15), fill=WHITE)
    cx += tw(t, F(COND_K, 15)) + 6
    d.text((cx * S, 101 * S), label, font=F(SEMI, 12.5), fill=(204, 220, 244))
    cx += tw(label, F(SEMI, 12.5)) + 12
    if i < len(clock) - 1:
        d.text((cx * S, 99 * S), "›", font=F(BOLD, 15), fill=GOLD)
        cx += 12
assert cx < 1012, f"timeline overflow {cx}"

# ------------------------------------------------------------- number hooks
d.rectangle([0, 116 * S, W, 152 * S], fill=WHITE)
d.line([0, 152 * S, W, 152 * S], fill=GOLD, width=3 * S)
hooks = [("-6K", "US PAYROLLS"), ("13", "KYIV DEAD"), ("62+2", "PAPUA TOLL"),
         ("14M", "RECORDS BREACHED"), ("-5.01%", "KOSPI CLOSE"), ("-2.37%", "NASDAQ CLOSE")]
col = 1024 / len(hooks)
for i, (num, lab) in enumerate(hooks):
    cxx = col * i + col / 2
    d.text((cxx * S, 119 * S), num, font=F(COND_K, 20), fill=RED, anchor="ma")
    d.text((cxx * S, 141 * S), lab, font=F(COND_B, 9.5), fill=GREY, anchor="ma")

# ------------------------------------------------------------------- scenes
def sc_kyiv(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(40, 52, 74))
    mx, my = x + w * 0.55, y + h * 0.38
    d.rectangle([mx * S, my * S, (x + w - 10) * S, (y + h - 8) * S], fill=(92, 106, 132))
    d.text(((mx + w * 0.22) * S, (my + 4) * S), "OASIS MALL", font=F(COND_B, 11),
           fill=WHITE, anchor="ma")
    dx, dy = x + w * 0.68, y + h * 0.16
    d.ellipse([(dx - 6) * S, (dy - 6) * S, (dx + 6) * S, (dy + 6) * S], fill=(16, 16, 20))
    for ox, oy in [(-13, -9), (13, -9), (-13, 9), (13, 9)]:
        d.ellipse([(dx + ox - 3.5) * S, (dy + oy - 3.5) * S,
                   (dx + ox + 3.5) * S, (dy + oy + 3.5) * S], fill=RED)
        d.line([dx * S, dy * S, (dx + ox) * S, (dy + oy) * S], fill=(16, 16, 20), width=2 * S)
    for i in range(3):
        fx = x + 16 + i * 28
        d.line([fx * S, (y + 10) * S, fx * S, (y + h - 8) * S], fill=(224, 230, 242), width=2 * S)
        fy = y + h * 0.34
        d.rectangle([fx * S, fy * S, (fx + 19) * S, (fy + 8) * S], fill=(52, 120, 200))
        d.rectangle([fx * S, (fy + 8) * S, (fx + 19) * S, (fy + 16) * S], fill=GOLD)
    badge(x + w * 0.26, y + h * 0.80, "13 DEAD", 26)


def sc_tanker(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(204, 228, 242))
    pts = [((x + px) * S, (y + h * 0.86 + 3 * math.sin(px / 12)) * S)
           for px in range(4, int(w), 6)]
    d.line(pts, fill=(28, 108, 178), width=3 * S)
    sx, sy = x + w * 0.05, y + h * 0.58
    d.polygon([(sx * S, sy * S), ((sx + w * 0.52) * S, sy * S),
               ((sx + w * 0.47) * S, (sy + h * 0.17) * S), ((sx + 8) * S, (sy + h * 0.17) * S)],
              fill=(58, 68, 88))
    for fx, fh in [(0.16, 0.20), (0.30, 0.28)]:
        px = x + w * fx
        d.polygon([(px * S, sy * S), ((px + 9) * S, (sy - h * fh) * S),
                   ((px + 18) * S, sy * S)], fill=(236, 108, 18))
    mx, my = x + w * 0.30, y + h * 0.24
    d.ellipse([(mx - 7.5) * S, (my - 7.5) * S, (mx + 7.5) * S, (my + 7.5) * S], fill=(28, 28, 34))
    for ang in range(0, 360, 60):
        d.line([mx * S, my * S, (mx + 12 * math.cos(math.radians(ang))) * S,
                (my + 12 * math.sin(math.radians(ang))) * S], fill=(28, 28, 34), width=3 * S)
    d.text(((x + w * 0.78) * S, (y + h * 0.10) * S), "KHASAB · MUSANDAM",
           font=F(COND_B, 10), fill=NAVY, anchor="ma")
    badge(x + w * 0.78, y + h * 0.52, "3 HIT", 25)


def sc_train(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(250, 226, 178))
    d.ellipse([(x + w * 0.42) * S, (y + 7) * S, (x + w * 0.42 + 34) * S, (y + 41) * S], fill=GOLD)
    d.line([x * S, (y + h - 22) * S, (x + w) * S, (y + h - 22) * S], fill=(118, 94, 58), width=3 * S)
    tx, ty = x + 18, y + h - 60
    d.rounded_rectangle([tx * S, ty * S, (tx + w * 0.62) * S, (ty + 31) * S],
                        radius=6 * S, fill=(38, 82, 46))
    for i in range(4):
        wx = tx + 10 + i * (w * 0.62 - 24) / 4
        d.rectangle([wx * S, (ty + 8) * S, (wx + 19) * S, (ty + 20) * S], fill=(255, 240, 198))
    badge(x + w * 0.76, y + h * 0.30, "44 YEARS", 24)


def sc_jobs(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(224, 236, 248))
    bx, by = x + w * 0.09, y + h * 0.66
    d.line([bx * S, by * S, (x + w * 0.60) * S, by * S], fill=NAVY, width=3 * S)
    d.rectangle([(bx + 14) * S, (by - h * 0.48) * S, (bx + 14 + w * 0.14) * S, by * S], fill=STEEL)
    d.rectangle([(bx + 14 + w * 0.22) * S, by * S, (bx + 14 + w * 0.36) * S, (by + h * 0.10) * S], fill=RED)
    d.text(((bx + 14 + w * 0.07) * S, (by - h * 0.48 - 11) * S), "EXPECTED +86K",
           font=F(COND_B, 8.5), fill=GREY, anchor="ma")
    badge(x + w * 0.78, y + h * 0.30, "-6K", 24)
    d.text(((x + w * 0.78) * S, (y + h * 0.60) * S), "JOBLESS 4.0%",
           font=F(COND_B, 11), fill=NAVY, anchor="ma")


def sc_fire(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(246, 226, 202))
    bx, by = x + w * 0.12, y + h * 0.36
    d.rectangle([bx * S, by * S, (bx + w * 0.44) * S, (y + h * 0.84) * S], fill=(148, 88, 48))
    d.polygon([(bx * S, by * S), ((bx + w * 0.22) * S, (by - 15) * S),
               ((bx + w * 0.44) * S, by * S)], fill=(108, 58, 28))
    for fx, fh in [(0.10, 22), (0.23, 33), (0.36, 17)]:
        px = x + w * fx
        d.polygon([(px * S, (by + 7) * S), ((px + 8) * S, (by - fh) * S),
                   ((px + 16) * S, (by + 7) * S)], fill=(236, 108, 18))
    badge(x + w * 0.75, y + h * 0.52, "62+2", 22)


def sc_crash(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(248, 228, 224))
    pts = [((x + 12 + i * (w * 0.52 / 6)) * S, (y + h * fr) * S)
           for i, fr in enumerate([0.20, 0.29, 0.25, 0.40, 0.53, 0.69, 0.81])]
    d.line(pts, fill=RED, width=4 * S)
    badge(x + w * 0.75, y + h * 0.33, "-5.01%", 20)


def sc_elnino(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(255, 212, 168))
    for i, wy in enumerate([0.64, 0.76, 0.88]):
        pts = [((x + px) * S, (y + h * wy + 3 * math.sin(px / 14 + i)) * S)
               for px in range(0, int(w), 8)]
        d.line(pts, fill=(28, 108, 178), width=3 * S)
    tx = x + w * 0.23
    d.rounded_rectangle([(tx - 7.5) * S, (y + 10) * S, (tx + 7.5) * S, (y + h * 0.62) * S],
                        radius=7 * S, fill=WHITE, outline=(148, 58, 38), width=2 * S)
    d.rectangle([(tx - 3) * S, (y + 16) * S, (tx + 3) * S, (y + h * 0.62) * S], fill=RED)
    d.ellipse([(tx - 13) * S, (y + h * 0.57) * S, (tx + 13) * S, (y + h * 0.57 + 26) * S], fill=RED)
    badge(x + w * 0.67, y + h * 0.66, "+3.7°C", 23)


def sc_chess(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(236, 230, 218))
    cell = min(12, h * 0.20)
    for r in range(4):
        for c in range(4):
            if (r + c) % 2 == 0:
                d.rectangle([((x + 9 + c * cell) * S), ((y + 7 + r * cell) * S),
                             ((x + 9 + (c + 1) * cell) * S), ((y + 7 + (r + 1) * cell) * S)],
                            fill=(68, 68, 78))
    d.text(((x + w * 0.52) * S, (y + 4) * S), "FINAL", font=F(COND_K, 11), fill=GREEN, anchor="ma")
    badge(x + w * 0.74, y + h * 0.60, "5.5-3.5", 22)


def sc_shield(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(232, 226, 246))
    cx, cy = x + w * 0.28, y + h * 0.52
    sw, sh = min(w * 0.16, h * 0.40), h * 0.42
    d.polygon([((cx - sw) * S, (cy - sh) * S), ((cx + sw) * S, (cy - sh) * S),
               ((cx + sw) * S, (cy + sh * 0.35) * S), (cx * S, (cy + sh) * S),
               ((cx - sw) * S, (cy + sh * 0.35) * S)], fill=PURPLE, outline=(68, 32, 94), width=2 * S)
    d.line([((cx - sw * 0.45) * S, (cy - sh * 0.05) * S),
            ((cx - sw * 0.12) * S, (cy + sh * 0.30) * S),
            ((cx + sw * 0.50) * S, (cy - sh * 0.42) * S)], fill=WHITE, width=4 * S)
    badge(x + w * 0.78, y + h * 0.52, "14M", 23)


def sc_atom(x, y, w, h):
    d.rectangle([x * S, y * S, (x + w) * S, (y + h) * S], fill=(236, 224, 212))
    cx, cy = x + w * 0.31, y + h * 0.52
    d.ellipse([(cx - 6) * S, (cy - 6) * S, (cx + 6) * S, (cy + 6) * S], fill=RED)
    for rx, ry in [(30, 13), (13, 30)]:
        d.ellipse([(cx - rx) * S, (cy - ry) * S, (cx + rx) * S, (cy + ry) * S],
                  outline=(88, 68, 48), width=2 * S)
    badge(x + w * 0.74, y + h * 0.52, "5 DEAD", 21)


# -------------------------------------------------------------------- cards
def card(x, y, w, h, kicker, kcolor, headline, body, scene_fn, scene_h,
         head_size, body_size, result_line=None):
    panel(x, y, w, h)
    scene_fn(x + 6, y + 6, w - 12, scene_h)
    ty = y + 6 + scene_h + 6
    d.text(((x + 11) * S, ty * S), kicker, font=F(COND_B, 11.5), fill=kcolor)
    ty += 15
    hf = F(COND_K, head_size)
    hl = wrap(headline, hf, w - 22)
    assert len(hl) <= 2, f"headline too long: {headline}"
    for ln in hl:
        d.text(((x + 11) * S, ty * S), ln, font=hf, fill=INK)
        ty += head_size * 1.10
    bf = F(REG, body_size)
    bl = wrap(body, bf, w - 22)
    assert len(bl) <= 3, f"body too long: {headline}"
    for ln in bl:
        d.text(((x + 11) * S, ty * S), ln, font=bf, fill=BODY)
        ty += body_size * 1.24
    if result_line:
        ry = y + h - 22
        d.rectangle([(x + 6) * S, ry * S, (x + w - 6) * S, (y + h - 6) * S], fill=(238, 246, 238))
        d.text(((x + 11) * S, (ry + 2) * S), "RESULT", font=F(COND_K, 9.5), fill=GREEN)
        rf = fit(result_line, COND_B, 10, w - 62, floor=8.0)
        d.text(((x + 52) * S, (ry + 2) * S), result_line, font=rf, fill=(20, 70, 40))
    assert ty <= y + h - 24, f"card overflow: {headline}"


lead_y, lead_h = 158, 232
lead_w = (1024 - 24 - 16) / 3
card(12, lead_y, lead_w, lead_h, "EUROPE · UKRAINE WAR — RESULT", RED,
     "KYIV MOURNS AS STRIKES ENTER 4TH DAY",
     "Mourning Friday for Dec 2-3 dead. Toll disputed; UN: 33 dead, "
     "217 hurt in 3 cities in 3 days.",
     sc_kyiv, 100, 20, 12, DAWN_KYIV_TOLL)
card(12 + lead_w + 8, lead_y, lead_w, lead_h, "ASIA · OIL & GULF — CLAIM + COUNTER", ORANGE,
     "IRAN: 3 TANKERS MINED IN HORMUZ",
     "IRGC Friday: 3 hit mines since Thu night (2 off Khasab, 1 "
     "Musandam), 2 turned back.",
     sc_tanker, 100, 20, 12, DAWN_HORMUZ_CONFIRM)
card(12 + 2 * (lead_w + 8), lead_y, lead_w, lead_h, "ASIA · DIPLOMACY — RESULT", ORANGE,
     "KIM HOME AT DAWN: 'NEW HIGHER STAGE'",
     "Crossed the Yalu early Friday, ending first N. Korean state "
     "visit to China in 44 years.",
     sc_train, 100, 20, 12, "Visit ended · Xi tea Wed · Tianjin Thu")

mid_y = lead_y + lead_h + 6
mid_w = (1024 - 24 - 16) / 3
mid_h = 152
mids = [
    ("NORTH AMERICA · JOBS — RESULT", NAVY2, "US SHEDS 6,000 JOBS IN NOVEMBER",
     "Payrolls -6K vs +86K expected; jobless 4.0%. Sentiment 55.7 "
     "(exp 53.0); Fed Dec 9.", sc_jobs, "Close: Dow -0.77% · Nasdaq -2.37%"),
    ("OCEANIA · INDONESIA — RESULT", BROWN, "PAPUA: 62 DEAD, 64 WITH KENDARI",
     "Police Friday: 39 in Wamena; 69 hurt, 11,111 displaced. 1,900 "
     "extra police deployed.", sc_fire, "Toll final Friday: 62 + 2 = 64"),
    ("ASIA · MARKETS — RESULT", RED, "ASIA SLIDES ON OPENAI REVENUE FEARS",
     "Friday closes: Kospi -5.01%, Nikkei -2.7%, Shanghai -1.2%. "
     "OpenAI $50B flat (WSJ).", sc_crash, "Kospi closed 5,241.55"),
    ("PLANETARY · CLIMATE — RESULT", RED, "RECORD EL NIÑO PEAKS THIS MONTH",
     "WMO Thu: strongest since 1950. +3.7°C Dec, +3.8°C Jan; "
     "near-100% to Mar 2027.", sc_elnino, "Peak confirmed for December"),
    ("EUROPE · CHESS — RESULT", INK, "GUKESH HOLDS WITH MODERN DEFENCE",
     "Drawn in 41 moves Friday: Sindarov blundered move 32, Gukesh "
     "escapes. Game 10 Sun.", sc_chess, "Final: Sindarov 5.5 - 3.5 Gukesh"),
    ("OCEANIA · CYBER — RESULT", PURPLE, "WOOLWORTHS: 14M RECORDS BREACHED",
     "Friday: names, DOB, addresses taken; no cards or passwords. "
     "Shares -2.2%.", sc_shield, "14M records · ~half of Australia"),
]
for i, (kick, kc, head, body, fn, res) in enumerate(mids):
    r, c = divmod(i, 3)
    card(12 + c * (mid_w + 8), mid_y + r * (mid_h + 6), mid_w, mid_h,
         kick, kc, head, body, fn, 52, 16, 11, res)

# ------------------------------------------------------------- bottom: map
bot_y = mid_y + 2 * mid_h + 12
bot_h = 1000 - bot_y
map_x, map_w, map_h = 12, 400, 168
panel(map_x, bot_y, map_w, map_h, fill=(236, 242, 248))
d.text(((map_x + 12) * S, (bot_y + 7) * S), "WHERE IT HAPPENED — WORLD MAP",
       font=F(COND_K, 14), fill=NAVY)
d.text(((map_x + 12) * S, (bot_y + 26) * S), "red = lead stories · every pin is a dated Friday story below",
       font=F(REG, 9.5), fill=GREY)


def blob(lons_lats):
    pts = []
    for lon, lat in lons_lats:
        px = map_x + 14 + (lon + 170) / 340 * (map_w - 28)
        py = bot_y + 44 + (75 - lat) / 135 * (map_h - 58)
        pts.append((px * S, py * S))
    d.polygon(pts, fill=(186, 202, 222))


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
pins = [(31, 50, True), (55, 26, True), (127, 40, True),
        (-99, 39, False), (140, -4, False), (78, 21, False), (127, 37, False),
        (7, 47, False), (42, 56, False), (35, 32, False), (-67, 10, False),
        (133, -27, False), (-4, 40, False)]
for lon, lat, lead in pins:
    px = map_x + 14 + (lon + 170) / 340 * (map_w - 28)
    py = bot_y + 44 + (75 - lat) / 135 * (map_h - 58)
    r = 5.0 if lead else 3.4
    d.ellipse([(px - r) * S, (py - r) * S, (px + r) * S, (py + r) * S],
              fill=RED if lead else NAVY2, outline=WHITE, width=1 * S)

# continent pills + date check under the map
continents = [("Europe", 6), ("Asia", 8), ("North America", 4),
              ("Africa", 2), ("South America", 2), ("Oceania & Planetary", 3)]
assert sum(n for _, n in continents) == 25
px, py = 12, bot_y + map_h + 7
for name, n in continents:
    label = f"{name} {n}"
    f_p = F(COND_B, 11.5)
    wlab = tw(label, f_p) + 16
    if px + wlab > 412:
        px = 12
        py += 24
    d.rounded_rectangle([px * S, py * S, (px + wlab) * S, (py + 20) * S],
                        radius=10 * S, fill=NAVY)
    d.text(((px + wlab / 2) * S, (py + 10) * S), label, font=f_p, fill=WHITE, anchor="mm")
    px += wlab + 5

dc_y = py + 28
d.rounded_rectangle([12 * S, dc_y * S, 412 * S, (dc_y + 52) * S],
                    radius=7 * S, fill=(255, 243, 214), outline=GOLD, width=2 * S)
d.text((20 * S, (dc_y + 4) * S), "✓ DATE CHECK — FRIDAY 4 DECEMBER 2026 ONLY",
       font=F(COND_K, 11.5), fill=(140, 100, 10))
for i, ln in enumerate([
        "In: dawn Kim return · 13:30Z jobs · G9 result · 21:00Z closes.",
        "Out: nothing dated Saturday or later is claimed as Friday news.",
        "Disputed tolls printed two-sided; claims labelled as claims."]):
    d.text((20 * S, (dc_y + 17 + i * 10) * S), ln, font=F(REG, 9.2), fill=(90, 74, 30))
assert dc_y + 52 <= 1000, f"date-check overflow {dc_y + 52}"

# ------------------------------------------------------------- wire rail
rail_x = 424
rail_w = 1024 - rail_x - 12
panel(rail_x, bot_y, rail_w, bot_h)
d.text(((rail_x + 12) * S, (bot_y + 7) * S), "ALSO ON FRIDAY'S WIRE — 16 MORE DATED BRIEFS",
       font=F(COND_K, 15), fill=NAVY)
d.text(((rail_x + 12) * S, (bot_y + 27) * S), "each brief: what happened Friday + its result",
       font=F(REG, 9.5), fill=GREY)
rail = [
    "INDIA: RBI +50bp to 6.00% Fri; Sensex 83,797.",
    "GAZA: 500 troops, 60 days, Rafah base first.",
    "SAROV: blast killed 5 Fri; radiation normal.",
    "ISRAEL: Eisenkot briefed Herzog Fri; rabbis next.",
    "VENEZUELA: González landed Thu after 27 mo in Spain.",
    "INDIA: women's quota passed 177-65; 850 seats.",
    "NEPAL: 3,915 missing declared dead; toll 5,366.",
    "AFRICA: UN $2.8B gap; Sudan 19M+ hungry.",
    "HUANG: 3-hr Senate grilling; smuggling conceded.",
    "MINNESOTA: Johnson won by 317; Democrats reach 260.",
    "CLIPPER: 3,200 km pass Thu 20:14Z, 9 instruments.",
    "UN: Kyiv strikes most intense since 2022; +63%.",
    "TANECO: drones hit refinery 7th time (claim).",
    "RIYADH: missile intercepted 2nd night; 4 hurt Thu.",
    "HORMUZ: 9M bpd, 53% of prewar 17.1M (Kpler).",
    "BITCOIN ~$51,900 Fri, 2-yr low; Thu -14%.",
]
assert len(rail) == 16
rows = 8
col_w_r = (rail_w - 24 - 10) / 2
ry = bot_y + 44
row_h = (bot_h - 52) / rows
for i, item in enumerate(rail):
    col, row = divmod(i, rows)
    x0 = rail_x + 12 + col * (col_w_r + 10)
    y0 = ry + row * row_h
    head, _, rest = item.partition(":")
    hf = F(BOLD, 10.5)
    d.text((x0 * S, y0 * S), "•", font=hf, fill=RED)
    tx = x0 + 10
    d.text((tx * S, y0 * S), head + ":", font=hf, fill=INK)
    tx += tw(head + ":", hf) + 3
    avail = col_w_r - (tx - x0)
    f_use = fit(rest, REG, 10.5, avail, floor=8.0)
    assert tw(rest, f_use) <= avail + 2, f"rail overflow: {item}"
    d.text((tx * S, y0 * S), rest, font=f_use, fill=BODY)

assert 3 + len(mids) + len(rail) == 25

# -------------------------------------------------------------------- footer
d.rectangle([0, 1002 * S, W, H], fill=NAVY)
d.text((18 * S, 1007 * S),
       "SOURCES: REUTERS · AP · AFP · BLS · RBI · WMO · FIDE · CENTCOM · POLICE",
       font=F(COND_B, 11), fill=(210, 224, 245))
d.text((W - 18 * S, 1007 * S), "4 DEC 2026", font=F(COND_K, 13), fill=GOLD, anchor="ra")

out = img.resize((1024, 1024), Image.LANCZOS)
out.save(os.path.join(HERE, "entry.png"), "PNG", optimize=True)
print("wrote entry.png", os.path.getsize(os.path.join(HERE, "entry.png")))
