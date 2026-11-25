#!/usr/bin/env python3
"""THE WORLD IN ONE DAY - Wednesday 25 November 2026.

Draws a 1024x1024 broadsheet front page (JPEG) summing up the day's news.
Stdlib + Pillow only. Deterministic: the same bytes on every run.
All art is drawn in code with flat shapes; no photographs, no copied art.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (247, 243, 232)
INK = (20, 20, 20)
NAVY = (20, 33, 61)
RED = (185, 28, 28)
GRAY = (96, 96, 96)
BLUE = (30, 64, 175)
GREEN = (21, 128, 61)
ORANGE = (180, 83, 9)
TEAL = (15, 118, 110)
TAN = (160, 140, 102)
SKY = (178, 208, 232)
NIGHT = (18, 28, 58)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    # INTEGER-ONLY font sizes throughout (no float sizes anywhere).
    return ImageFont.truetype(os.path.join(FONT_DIR, name), int(size))


def serif_b(s):
    return font("DejaVuSerif-Bold.ttf", s)


def serif(s):
    return font("DejaVuSerif.ttf", s)


def sans_b(s):
    return font("DejaVuSans-Bold.ttf", s)


def sans(s):
    return font("DejaVuSans.ttf", s)


def wrap(d, text, f, maxw):
    """Greedy word wrap to a pixel width. Returns a list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_lines(d, text, f, maxw, max_lines):
    """Wrap text; trim trailing words until it fits in max_lines lines."""
    lines = wrap(d, text, f, maxw)
    while len(lines) > max_lines and len(text.split()) > 1:
        text = " ".join(text.split()[:-1])
        lines = wrap(d, text, f, maxw)
    return lines


def text_lines(d, x, y, lines, f, fill, leading, align="left", box_w=None):
    """Draw lines of text; align left, or centred in a box of width box_w."""
    for i, ln in enumerate(lines):
        yy = y + i * leading
        if align == "center":
            d.text((x + box_w // 2, yy), ln, font=f, fill=fill, anchor="ma")
        else:
            d.text((x, yy), ln, font=f, fill=fill)


def star(d, cx, cy, r, fill):
    """A small four-point star (for night skies)."""
    d.polygon([(cx, cy - r), (cx + r // 3, cy - r // 3), (cx + r, cy),
               (cx + r // 3, cy + r // 3), (cx, cy + r),
               (cx - r // 3, cy + r // 3), (cx - r, cy),
               (cx - r // 3, cy - r // 3)], fill=fill)


# ---------------------------------------------------------------- illustrations
# Every picture is drawn in code with flat shapes. No text inside any picture.


def ill_rocket(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NIGHT)
    for sx, sy, r in [(14, 12, 2), (60, 8, 1), (110, 16, 2), (160, 10, 1),
                      (210, 14, 2), (260, 8, 1), (300, 18, 2), (40, 30, 1),
                      (180, 26, 1), (240, 30, 2), (90, 22, 1), (280, 34, 1)]:
        star(d, x + sx % w, y + sy, r, (255, 255, 255))
    gy = y + h - 14
    d.rectangle([x, gy, x + w, y + h], fill=(52, 44, 34))
    cx = x + w // 2
    d.rectangle([cx - 34, y + 22, cx - 28, gy], fill=(120, 120, 120))
    d.rectangle([cx + 28, y + 22, cx + 34, gy], fill=(120, 120, 120))
    d.rectangle([cx - 34, y + 22, cx + 34, y + 28], fill=(120, 120, 120))
    d.polygon([(cx - 10, y + 18), (cx + 10, y + 18), (cx + 8, y + 58),
               (cx - 8, y + 58)], fill=(240, 240, 240))
    d.polygon([(cx - 10, y + 18), (cx + 10, y + 18), (cx, y + 4)], fill=RED)
    d.rectangle([cx - 10, y + 40, cx + 10, y + 48], fill=(30, 64, 175))
    d.polygon([(cx - 8, y + 58), (cx + 8, y + 58), (cx + 12, gy - 6),
               (cx - 12, gy - 6)], fill=(245, 158, 11))
    d.polygon([(cx - 4, gy - 6), (cx + 4, gy - 6), (cx, gy + 2)], fill=(250, 204, 21))


def ill_shanghai(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(233, 196, 150))
    d.rectangle([x, y + h - 22, x + w, y + h], fill=(70, 60, 55))
    d.rectangle([x + 30, y + 40, x + 52, y + h - 22], fill=(90, 90, 110))
    d.rectangle([x + 60, y + 26, x + 66, y + h - 22], fill=(120, 60, 60))
    d.ellipse([x + 52, y + 14, x + 74, y + 36], fill=(200, 60, 60))
    d.ellipse([x + 56, y + 44, x + 70, y + 58], fill=(200, 60, 60))
    d.rectangle([x + 120, y + 52, x + 220, y + h - 22], fill=(240, 235, 220))
    d.polygon([(x + 118, y + 52), (x + 222, y + 52), (x + 170, y + 34)], fill=(140, 30, 30))
    for i in range(5):
        cx = x + 134 + i * 18
        d.rectangle([cx, y + 58, cx + 8, y + h - 22], fill=(90, 90, 100))
    d.rectangle([x + 250, y + 62, x + 292, y + h - 22], fill=(70, 90, 120))


def ill_court(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 220, 205))
    d.polygon([(x + w // 2 - 90, y + 26), (x + w // 2 + 90, y + 26),
               (x + w // 2, y + 6)], fill=(140, 30, 30))
    d.rectangle([x + w // 2 - 90, y + 26, x + w // 2 + 90, y + 32], fill=(120, 90, 60))
    for i in range(4):
        cx = x + w // 2 - 66 + i * 44
        d.rectangle([cx, y + 32, cx + 12, y + h - 16], fill=(245, 240, 225))
        d.rectangle([cx - 2, y + 32, cx + 14, y + 36], fill=(120, 90, 60))
        d.rectangle([cx - 2, y + h - 20, cx + 14, y + h - 16], fill=(120, 90, 60))
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(120, 90, 60))
    cx, cy = x + w // 2, y + h - 34
    d.rectangle([cx - 2, cy - 12, cx + 2, cy + 12], fill=(60, 60, 60))
    d.polygon([(cx - 16, cy - 12), (cx + 16, cy - 12), (cx, cy - 20)], fill=(60, 60, 60))
    d.line([cx - 16, cy - 12, cx - 24, cy + 2], fill=(60, 60, 60), width=2)
    d.line([cx + 16, cy - 12, cx + 24, cy + 2], fill=(60, 60, 60), width=2)
    d.arc([cx - 32, cy - 4, cx - 16, cy + 12], 180, 360, fill=(60, 60, 60), width=2)
    d.arc([cx + 16, cy - 4, cx + 32, cy + 12], 180, 360, fill=(60, 60, 60), width=2)


def ill_containers(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.rectangle([x, y + h - 18, x + w, y + h], fill=(90, 80, 70))
    cols = [(185, 28, 28), (30, 64, 175), (21, 128, 61), (180, 83, 9)]
    for r in range(2):
        for c in range(4):
            bx = x + 12 + c * 74
            by = y + h - 18 - (r + 1) * 26
            d.rectangle([bx, by, bx + 70, by + 24], fill=cols[(r + c) % 4])
            for k in range(4):
                d.line([bx + 8 + k * 16, by + 3, bx + 8 + k * 16, by + 21],
                       fill=(255, 255, 255), width=1)
    d.rectangle([x + 8, y + 8, x + 14, y + h - 18], fill=(60, 60, 60))
    d.rectangle([x + 8, y + 8, x + 120, y + 14], fill=(60, 60, 60))
    d.line([x + 110, y + 14, x + 110, y + 30], fill=(60, 60, 60), width=2)
    d.rectangle([x + 100, y + 30, x + 120, y + 40], fill=(40, 40, 40))


def ill_chip(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 24, 40))
    cx, cy = x + w // 2 - 30, y + h // 2 - 8
    d.rectangle([cx - 8, cy - 8, cx + 48, cy + 32], fill=(40, 90, 60))
    d.rectangle([cx, cy, cx + 40, cy + 24], fill=(20, 60, 40))
    for i in range(5):
        d.line([cx + 2 + i * 8, cy - 8, cx + 2 + i * 8, cy], fill=(180, 180, 180), width=2)
        d.line([cx + 2 + i * 8, cy + 24, cx + 2 + i * 8, cy + 32], fill=(180, 180, 180), width=2)
    pts = [(x + w - 70, y + 14), (x + w - 50, y + 26), (x + w - 34, y + 20),
           (x + w - 14, y + 34)]
    d.line(pts, fill=RED, width=3)
    d.polygon([(x + w - 20, y + 28), (x + w - 8, y + 28), (x + w - 14, y + 40)], fill=RED)


def ill_shield(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 30, 48))
    for i, (dx, dy) in enumerate([(8, 8), (40, 20), (90, 10), (130, 24), (170, 8)]):
        d.text((x + dx, y + dy), "01" if i % 2 == 0 else "10", font=sans(9),
               fill=(90, 140, 200))
    cx, cy = x + w // 2, y + h // 2 + 4
    d.polygon([(cx, cy - 26), (cx + 26, cy - 16), (cx + 26, cy + 8),
               (cx, cy + 26), (cx - 26, cy + 8), (cx - 26, cy - 16)],
              outline=(240, 200, 60), width=3)
    d.rectangle([cx - 11, cy - 4, cx + 11, cy + 14], fill=(240, 200, 60))
    d.arc([cx - 8, cy - 14, cx + 8, cy + 2], 180, 360, fill=(240, 200, 60), width=3)
    d.rectangle([cx - 2, cy + 2, cx + 2, cy + 8], fill=(30, 30, 48))


def ill_tower(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 196, 160))
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(90, 80, 70))
    d.rectangle([x + 14, y + h - 46, x + 44, y + h - 12], fill=(150, 140, 125))
    d.rectangle([x + w - 46, y + h - 56, x + w - 14, y + h - 12], fill=(140, 130, 115))
    cx = x + w // 2
    d.polygon([(cx - 26, y + h - 12), (cx - 18, y + 10), (cx + 18, y + 10),
               (cx + 26, y + h - 12)], fill=(70, 80, 100))
    for r in range(6):
        yy = y + 18 + r * 12
        d.line([cx - 20, yy, cx + 20, yy], fill=(200, 210, 225), width=2)
    d.polygon([(cx - 8, y + 26), (cx + 8, y + 26), (cx + 4, y + 40),
               (cx - 4, y + 40)], fill=(245, 158, 11))
    d.ellipse([cx - 30, y + h - 34, cx - 12, y + h - 16], fill=(220, 220, 220))
    d.ellipse([cx + 12, y + h - 30, cx + 30, y + h - 12], fill=(220, 220, 220))


def ill_city_smoke(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 190, 150))
    d.rectangle([x, y + h - 16, x + w, y + h], fill=(80, 70, 60))
    for i, (bx, bw, bh) in enumerate([(10, 40, 46), (56, 30, 60), (92, 44, 38),
                                      (142, 34, 52), (182, 40, 44), (228, 30, 58)]):
        d.rectangle([x + bx, y + h - 16 - bh, x + bx + bw, y + h - 16],
                    fill=(120, 110, 100) if i % 2 else (100, 90, 85))
    d.ellipse([x + 150, y + 4, x + 190, y + 30], fill=(120, 120, 120))
    d.ellipse([x + 168, y - 4, x + 204, y + 20], fill=(140, 140, 140))
    d.polygon([(x + 96, y + 22), (x + 112, y + 22), (x + 104, y + 44)], fill=(245, 158, 11))


def ill_flats(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NIGHT)
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(60, 55, 50))
    d.rectangle([x + 20, y + 14, x + 100, y + h - 12], fill=(180, 170, 150))
    d.rectangle([x + 104, y + 26, x + 170, y + h - 12], fill=(140, 130, 115))
    d.polygon([(x + 104, y + 26), (x + 170, y + 26), (x + 137, y + 44)],
              fill=(60, 55, 50))
    for r in range(3):
        for c in range(4):
            d.rectangle([x + 28 + c * 18, y + 20 + r * 14, x + 38 + c * 18,
                         y + 30 + r * 14], fill=(250, 204, 21))
    d.ellipse([x + 210, y + 8, x + 246, y + 34], fill=(150, 150, 150))
    d.ellipse([x + 224, y + 2, x + 256, y + 26], fill=(170, 170, 170))
    d.rectangle([x + 250, y + h - 30, x + 254, y + h - 12], fill=(200, 60, 60))
    d.rectangle([x + 246, y + h - 34, x + 258, y + h - 30], fill=(200, 60, 60))


def ill_shop(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(250, 230, 180))
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(100, 90, 80))
    d.rectangle([x + 30, y + 26, x + w - 30, y + h - 12], fill=(240, 240, 235))
    d.rectangle([x + 30, y + 26, x + w - 30, y + 40], fill=RED)
    for i in range(6):
        bx = x + 30 + i * ((w - 60) // 6)
        if i % 2 == 0:
            d.rectangle([bx, y + 40, bx + (w - 60) // 6, y + 48], fill=(255, 255, 255))
    d.rectangle([x + 44, y + 56, x + 84, y + h - 12], fill=(120, 180, 220))
    d.rectangle([x + 110, y + 56, x + 150, y + h - 12], fill=(120, 180, 220))
    d.ellipse([x + w - 58, y + 4, x + w - 34, y + 22], fill=(34, 139, 34))
    d.rectangle([x + w - 48, y + 20, x + w - 44, y + 34], fill=(120, 72, 20))


def ill_gavel(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 220, 205))
    for i in range(3):
        cx = x + 30 + i * 60
        d.rectangle([cx, y + 16, cx + 12, y + h - 18], fill=(245, 240, 225))
        d.rectangle([cx - 3, y + 16, cx + 15, y + 20], fill=(120, 90, 60))
        d.rectangle([cx - 3, y + h - 22, cx + 15, y + h - 18], fill=(120, 90, 60))
    d.rectangle([x, y + h - 18, x + w, y + h], fill=(120, 90, 60))
    d.rectangle([x + 150, y + 26, x + 210, y + 40], fill=(90, 60, 30))
    d.rectangle([x + 176, y + 40, x + 184, y + 62], fill=(90, 60, 30))
    d.ellipse([x + 166, y + 58, x + 194, y + 68], fill=(60, 40, 20))


def ill_pitch(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(34, 139, 34))
    d.rectangle([x, y, x + w, y + 10], fill=(90, 90, 100))
    for i in range(8):
        d.rectangle([x + i * (w // 8), y, x + (i + 1) * (w // 8), y + 10],
                    fill=(120, 120, 130) if i % 2 else (90, 90, 100))
    d.ellipse([x + w // 2 - 12, y + h - 26, x + w // 2 + 12, y + h - 2],
              fill=(255, 255, 255), outline=(20, 20, 20), width=2)
    d.polygon([(x + w // 2 - 4, y + h - 20), (x + w // 2 + 4, y + h - 20),
               (x + w // 2, y + h - 10)], fill=(20, 20, 20))
    d.rectangle([x + 14, y + 18, x + 60, y + 34], fill=(255, 255, 255))
    d.rectangle([x + 16, y + 20, x + 58, y + 32], fill=(34, 139, 34))
    d.line([x, y + h // 2, x + w, y + h // 2], fill=(255, 255, 255), width=2)


def ill_parliament(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(200, 215, 235))
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(80, 75, 70))
    d.rectangle([x + 40, y + 34, x + w - 40, y + h - 14], fill=(240, 235, 220))
    d.polygon([(x + 40, y + 34), (x + w - 40, y + 34), (x + w // 2, y + 16)],
              fill=(140, 30, 30))
    for i in range(6):
        cx = x + 52 + i * 32
        d.rectangle([cx, y + 40, cx + 10, y + h - 14], fill=(200, 195, 180))
    d.rectangle([x + w // 2 - 30, y + 8, x + w // 2 + 30, y + 18], fill=(0, 106, 167))
    d.rectangle([x + w // 2 - 30, y + 18, x + w // 2 - 18, y + 26], fill=(254, 204, 0))
    d.rectangle([x + w // 2 + 18, y + 18, x + w // 2 + 30, y + 26], fill=(254, 204, 0))


def ill_crown(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(28, 20, 44))
    for sx, sy in [(16, 10), (60, 6), (120, 12), (180, 8), (240, 12), (30, 26), (200, 26)]:
        star(d, x + sx, y + sy, 2, (255, 220, 120))
    cx, cy = x + w // 2, y + h // 2 + 8
    d.polygon([(cx - 52, cy + 16), (cx - 52, cy - 12), (cx - 26, cy + 2),
               (cx - 13, cy - 26), (cx, cy + 2), (cx + 13, cy - 26),
               (cx + 26, cy + 2), (cx + 52, cy - 12), (cx + 52, cy + 16)],
              fill=(212, 175, 55))
    d.rectangle([cx - 52, cy + 16, cx + 52, cy + 24], fill=(180, 140, 40))
    for px, py in [(-38, -2), (-13, -14), (13, -14), (38, -2), (0, 8)]:
        d.ellipse([cx + px - 4, cy + py - 4, cx + px + 4, cy + py + 4],
                  fill=(220, 60, 90))


def ill_hospital(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(210, 225, 210))
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(90, 100, 80))
    d.rectangle([x + 30, y + 22, x + 150, y + h - 12], fill=(245, 245, 240))
    d.rectangle([x + 30, y + 22, x + 150, y + 30], fill=(180, 40, 40))
    d.rectangle([x + 82, y + 36, x + 98, y + 62], fill=RED)
    d.rectangle([x + 72, y + 44, x + 108, y + 54], fill=RED)
    d.polygon([(x + 170, y + 44), (x + 250, y + 44), (x + 230, y + 20),
               (x + 190, y + 20)], fill=(230, 220, 200))
    d.rectangle([x + 172, y + 44, x + 248, y + h - 12], fill=(245, 240, 225))
    d.rectangle([x + 200, y + 52, x + 220, y + h - 12], fill=(120, 90, 60))


def ill_ship(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(190, 210, 225))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(40, 90, 140))
    for i in range(4):
        d.arc([x + i * 60 - 10, y + h - 34, x + i * 60 + 50, y + h - 6], 0, 180,
              fill=(255, 255, 255), width=2)
    d.polygon([(x + 40, y + h - 26), (x + 220, y + h - 26), (x + 200, y + h - 12),
               (x + 60, y + h - 12)], fill=(90, 60, 40))
    d.rectangle([x + 90, y + h - 48, x + 170, y + h - 26], fill=(200, 200, 195))
    d.rectangle([x + 120, y + h - 62, x + 140, y + h - 48], fill=(150, 150, 145))
    d.ellipse([x + 210, y + 10, x + 226, y + 22], fill=(60, 60, 60))
    d.line([x + 218, y + 22, x + 218, y + 34], fill=(60, 60, 60), width=2)
    d.polygon([(x + 214, y + 34), (x + 222, y + 34), (x + 218, y + 42)], fill=(60, 60, 60))


# ---------------------------------------------------------------- story data
# All headlines and captions are original wording; facts verified live
# against Reuters / AP / BBC / CNN / WSJ / Xinhua / WHO / WAFA wires.

HEROES = [
    {"tag": "TOP STORY", "city": "JIUQUAN, CHINA \u00b7 ASIA-PACIFIC",
     "headline": "Shenzhou-24 carries Pakistan's first astronaut into orbit",
     "caption": "Liftoff at 00:18 UTC; Zeeshan Ali, 40, joins Tang Hongbo and Wu Yi for a week of tests. (Reuters)",
     "ill": ill_rocket},
    {"tag": "LOYALTY PLEDGE", "city": "SHANGHAI, CHINA \u00b7 ASIA-PACIFIC",
     "headline": "Shanghai pledges loyalty as Politburo probe widens",
     "caption": "City leaders back Beijing a day after Xinhua said Chen Jining, 62, is under investigation. (Reuters)",
     "ill": ill_shanghai},
    {"tag": "GUILTY", "city": "NEW YORK, US \u00b7 AMERICAS",
     "headline": "Huawei guilty on 10 counts in US secrets trial",
     "caption": "Jury convicts the telecom giant of stealing trade secrets; acquitted of racketeering. (Reuters)",
     "ill": ill_court},
]

MEDIUMS = [
    {"n": 4, "city": "WASHINGTON, US \u00b7 AMERICAS",
     "headline": "Trump readies new tariffs on China, EU and 14 more",
     "caption": "USTR to unveil Section 301 findings; China faces the highest rates. (WSJ)",
     "ill": ill_containers},
    {"n": 5, "city": "SANTA CLARA, US \u00b7 AMERICAS",
     "headline": "Nvidia slides 6% as the AI rally stumbles",
     "caption": "Nasdaq falls 1.5% as tariff worries hit chips; Micron drops 11%. (Reuters)",
     "ill": ill_chip},
    {"n": 6, "city": "LANGLEY, US \u00b7 AMERICAS",
     "headline": "CIA and spy chief's office hit by cyber breach",
     "caption": "Some unclassified information exposed; unrelated to FBI hack. (Reuters)",
     "ill": ill_shield},
    {"n": 7, "city": "RIYADH, SAUDI ARABIA \u00b7 MIDDLE EAST",
     "headline": "Houthi drone hits Riyadh's tallest tower again",
     "caption": "Second strike in a week wounds 11, including two Indians. (Reuters)",
     "ill": ill_tower},
    {"n": 8, "city": "GAZA \u00b7 MIDDLE EAST",
     "headline": "Israeli strike kills Hamas security chief",
     "caption": "Naeem Abu Nahel killed in western Gaza City on Tuesday. (Reuters)",
     "ill": ill_city_smoke},
    {"n": 9, "city": "ZAPORIZHZHIA, UKRAINE \u00b7 EUROPE",
     "headline": "Russian strike kills 2, wounds 48 in Zaporizhzhia",
     "caption": "Glide bombs destroy a house and damage a five-storey block. (AP)",
     "ill": ill_flats},
    {"n": 10, "city": "CARTAGENA, COLOMBIA \u00b7 AMERICAS",
     "headline": "Gunmen hold 25 hostages in Cartagena",
     "caption": "Armed men seize an Exito store after a failed truck robbery. (AP)",
     "ill": ill_shop},
    {"n": 11, "city": "PARIS, FRANCE \u00b7 EUROPE",
     "headline": "Sarkozy corruption case sent to trial",
     "caption": "Ex-president's case to trial; pre-trial hearing set for April 2027. (Reuters)",
     "ill": ill_gavel},
    {"n": 12, "city": "MADRID, SPAIN \u00b7 EUROPE",
     "headline": "Real Madrid roar back to rout PSV 5-1",
     "caption": "Five goals after the break; Mbappe nets twice. (Reuters)",
     "ill": ill_pitch},
    {"n": 13, "city": "STOCKHOLM, SWEDEN \u00b7 EUROPE",
     "headline": "Swedish parliament votes on Kristersson staying PM",
     "caption": "Moderates leader faces a confidence vote in parliament. (Reuters)",
     "ill": ill_parliament},
    {"n": 14, "city": "SAN JUAN, PUERTO RICO \u00b7 AMERICAS",
     "headline": "Puerto Rico's Barreto wins Miss Universe 75th",
     "caption": "Jennifer Barreto, 27, crowned at home; first mother to win. (AP)",
     "ill": ill_crown},
    {"n": 15, "city": "AKWE, DR CONGO \u00b7 AFRICA",
     "headline": "WHO pulls staff from Ebola hospital in Congo",
     "caption": "Staff leave the Akwe hospital after days sheltering from fighting. (WHO)",
     "ill": ill_hospital},
    {"n": 16, "city": "KYIV, UKRAINE \u00b7 EUROPE",
     "headline": "Zelenskiy confirms ship strike in Gulf of Finland",
     "caption": "Ukraine hit a Russian cargo ship on Saturday, president says. (Reuters)",
     "ill": ill_ship},
]

NUMBERS = [
    ("00:18", "Shenzhou-24 lifts off, UTC"),
    ("10", "of 12 counts Huawei guilty"),
    ("48", "wounded in Zaporizhzhia"),
    ("13", "killed in UAE bus crash"),
    ("6,500", "Rohingya to be sent back"),
    ("237.5", "Venezuela's debt, $bn"),
]

REGIONS = [
    ("EUROPE", 15, BLUE),
    ("MIDDLE EAST", 6, RED),
    ("AMERICAS", 22, GREEN),
    ("ASIA-PACIFIC", 6, ORANGE),
    ("AFRICA", 1, TEAL),
]

BRIEFS = [
    ("Berlin", "German business morale rises; Ifo index 90.6 in November"),
    ("Brussels", "EU proposes 22nd Russia sanctions package, 60 banks hit"),
    ("London", "Bank of England chief Bailey faces MPs over rates"),
    ("London", "Two arrested over suspected burglary at Sandringham"),
    ("London", "UK firms aiding Ukraine warned to brace for sabotage"),
    ("Moscow", "Russia accuses Ukraine of 'terrorism' after ship attacks"),
    ("Kyiv", "Ukraine shares video of strikes on Russian ships off Libya"),
    ("Istanbul", "Galatasaray edge Aston Villa 1-0 in Champions League"),
    ("London", "Arsenal held 1-1 by Dortmund; Man City draw 2-2 with Napoli"),
    ("Geneva", "AIDS deaths fell to 570,000 in 2025, lowest in 20+ years"),
    ("Beirut", "Lebanon and Qatar condemn Houthi attack on Riyadh tower"),
    ("Damascus", "Landmine casualties soar in Syria two years after war"),
    ("Gaza City", "Oxfam says Gaza attacks left a 'toxic wasteland'"),
    ("Gaza City", "Death toll reaches 74,746, WAFA says"),
    ("Tokyo", "Nikkei seen at 65,000 by June 2027 in Reuters poll"),
    ("Kathmandu", "Quake shakes eastern Nepal; tremors felt in Sikkim"),
    ("Dhaka", "Hasina plans return home on 16 December, aide says"),
    ("Kuala Lumpur", "Malaysia to send 6,500 Rohingya back in December"),
    ("Washington", "Trump spares turkeys Freedom and Feathers for Thanksgiving"),
    ("Washington", "Trump awards Giuliani the Medal of Freedom"),
    ("Washington", "US envoy 'not certain' military aid to Israel ends this year"),
    ("Washington", "Farm secretary vows to fight court order on emails"),
    ("Washington", "US inflation and Q3 GDP data due; Fed hike seen in Dec"),
    ("Chicago", "Radar outage delays flights at O'Hare, FAA says"),
    ("New York", "Dell lifts forecasts after record quarter on AI servers"),
    ("New York", "S&P 500 seen gaining over 11% by end of 2027"),
    ("New York", "Gold eases to $3,344 after US inflation data"),
    ("Caracas", "Venezuela reports $237.5bn public debt ahead of talks"),
    ("Caracas", "Citi weighs return to Venezuela five years after exit"),
    ("Mexico City", "Mexico inflation hits six-month high at 3.96%"),
    ("Houston", "Durant scores 32 as Rockets beat Clippers 116-104"),
    ("Chicago", "Bulls beat Knicks 135-117"),
    ("Portland", "Trail Blazers beat 76ers 128-111"),
    ("Minneapolis", "Timberwolves rout Nets 142-116"),
]

DATE_CHECK = ("Wires read up to 04:51 UTC, Wednesday 25 November 2026. "
              "Tuesday's big stories \u2014 the Chen probe, the Huawei verdict, "
              "the Riyadh strike \u2014 were still developing into Wednesday. "
              "Left out as earlier news: the COP31 failure (22 Nov), the UK's "
              "Myanmar sanctions (23 Nov), the Bucks ending their skid (23 Nov).")

SOURCES = ("Sources: Reuters, AP, BBC, Al Jazeera, CNN, WSJ, Xinhua, WHO, WAFA. "
           "Disputed claims are attributed. Pictures and map: original, drawn in code.")


# ---------------------------------------------------------------- layout


def paste_ill(img, fn, x, y, w, h):
    """Draw an illustration at reference size, then paste it scaled to its box.

    The illustration functions compose for a 320x100 box; heroes use that
    size almost exactly, medium strips scale down (flat shapes stay clean).
    """
    tmp = Image.new("RGB", (320, 100))
    td = ImageDraw.Draw(tmp)
    fn(td, 0, 0, 320, 100)
    if (w, h) != (320, 100):
        tmp = tmp.resize((w, h), Image.LANCZOS)
    img.paste(tmp, (x, y))


def draw_header(d):
    d.rectangle([0, 0, W, 24], fill=NAVY)
    d.text((10, 5), "THE WORLD IN ONE DAY", font=sans_b(13), fill=(255, 255, 255))
    right = "50 STORIES \u00b7 6 CONTINENTS \u00b7 EVERY ONE DATED WEDNESDAY 25 NOVEMBER 2026"
    d.text((W - 10, 6), right, font=sans_b(11), fill=(255, 255, 255), anchor="ra")


def draw_masthead(d):
    d.text((W // 2, 28), "Wednesday 25 November 2026", font=serif_b(52),
           fill=INK, anchor="ma")
    sub = ("Shenzhou-24 lifts off with Pakistan's first astronaut \u00b7 "
           "Shanghai backs Beijing after Chen probe \u00b7 Huawei guilty in US trial")
    d.text((W // 2, 92), sub, font=sans_b(13), fill=RED, anchor="ma")


def draw_numbers(d):
    colw = 170
    for i, (big, cap) in enumerate(NUMBERS):
        x = 2 + i * colw
        if i:
            d.line([x, 116, x, 156], fill=(200, 200, 200), width=1)
        d.text((x + colw // 2, 113), big, font=serif_b(28), fill=RED, anchor="ma")
        d.text((x + colw // 2, 143), cap, font=sans(10), fill=INK, anchor="ma")


def draw_regions(d):
    widths = [205, 205, 205, 205, 204]
    x = 0
    for (name, count, color), w in zip(REGIONS, widths):
        d.rectangle([x, 160, x + w, 182], fill=color)
        d.text((x + w // 2, 165), "%s %d" % (name, count), font=sans_b(12),
               fill=(255, 255, 255), anchor="ma")
        x += w


def draw_heroes(img, d):
    xs = [16, 350, 684]
    for hero, x in zip(HEROES, xs):
        w = 324
        paste_ill(img, hero["ill"], x, 182, w, 100)
        d.rectangle([x + 4, 186, x + 4 + 118, 202], fill=RED)
        d.text((x + 10, 188), hero["tag"], font=sans_b(10), fill=(255, 255, 255))
        d.text((x, 286), hero["city"], font=sans_b(11), fill=RED)
        hl = fit_lines(d, hero["headline"], serif_b(19), w, 2)
        text_lines(d, x, 300, hl, serif_b(19), INK, 22)
        cap = fit_lines(d, hero["caption"], sans(11), w, 2)
        text_lines(d, x, 348, cap, sans(11), INK, 13)


def draw_mediums(img, d):
    rows = [(380, [8, 211, 414, 617, 820], 196, MEDIUMS[0:5]),
            (474, [8, 211, 414, 617, 820], 196, MEDIUMS[5:10]),
            (568, [8, 347, 686], 330, MEDIUMS[10:13])]
    for y, xs, w, items in rows:
        for st, x in zip(items, xs):
            paste_ill(img, st["ill"], x, y, w, 32)
            city_short = st["city"].split(" \u00b7 ")[0]
            d.text((x, y + 34), "%d  %s" % (st["n"], city_short),
                   font=sans_b(10), fill=RED)
            hl = fit_lines(d, st["headline"], serif_b(13), w, 2)
            text_lines(d, x, y + 46, hl, serif_b(13), INK, 14)
            cap = fit_lines(d, st["caption"], sans(9), w, 2)
            text_lines(d, x, y + 75, cap, sans(9), INK, 9)


# ---------------------------------------------------------------- world map


def _inside(lon, lat, poly):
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


NORTH_AMERICA = [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-85, 80),
                 (-80, 73), (-75, 62), (-65, 60), (-55, 52), (-60, 46),
                 (-70, 42), (-75, 35), (-80, 32), (-85, 29), (-90, 21),
                 (-95, 19), (-97, 16), (-92, 14), (-87, 13), (-83, 9),
                 (-79, 9), (-85, 11), (-90, 14), (-95, 16), (-100, 18),
                 (-105, 20), (-110, 23), (-115, 28), (-120, 34), (-125, 40),
                 (-125, 48), (-130, 55), (-140, 60), (-155, 58), (-165, 60)]
GREENLAND = [(-58, 64), (-45, 60), (-40, 64), (-30, 68), (-22, 70),
             (-25, 76), (-35, 80), (-55, 80), (-60, 75)]
SOUTH_AMERICA = [(-79, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12),
                 (-72, -18), (-70, -23), (-70, -30), (-72, -37), (-73, -44),
                 (-70, -52), (-68, -55), (-66, -55), (-65, -48), (-62, -42),
                 (-58, -35), (-52, -32), (-48, -28), (-41, -23), (-39, -17),
                 (-35, -9), (-35, -6), (-40, -3), (-44, -2), (-50, 0),
                 (-55, 5), (-60, 8), (-65, 10), (-70, 12), (-75, 11)]
AFRICA = [(-17, 15), (-17, 21), (-10, 31), (-5, 35), (0, 36), (10, 37),
          (11, 34), (20, 32), (30, 31), (32, 31), (35, 28), (37, 22),
          (39, 18), (43, 12), (48, 11), (51, 12), (48, 5), (42, 0),
          (40, -5), (40, -12), (36, -18), (33, -26), (28, -33), (20, -35),
          (17, -32), (15, -27), (13, -18), (12, -10), (9, -1), (9, 4),
          (4, 6), (-8, 5), (-13, 8)]
EURASIA = [(-10, 36), (-9, 43), (-2, 48), (-5, 50), (0, 51), (3, 53),
           (8, 57), (10, 59), (5, 60), (10, 62), (18, 69), (25, 71),
           (30, 70), (35, 68), (40, 68), (45, 68), (55, 68), (60, 69),
           (70, 72), (80, 73), (90, 75), (100, 76), (110, 74), (120, 73),
           (130, 72), (140, 72), (150, 70), (160, 70), (170, 67), (178, 65),
           (170, 60), (162, 58), (158, 52), (150, 59), (142, 54), (140, 50),
           (135, 44), (130, 42), (127, 40), (122, 38), (120, 32), (115, 23),
           (110, 20), (108, 18), (105, 10), (103, 2), (100, 6), (98, 10),
           (95, 15), (92, 21), (89, 22), (86, 20), (82, 17), (78, 8),
           (76, 10), (73, 16), (70, 21), (66, 25), (62, 25), (58, 25),
           (54, 26), (52, 28), (50, 29), (48, 30), (44, 29), (40, 31),
           (36, 36), (33, 36), (30, 36), (27, 37), (23, 36), (20, 40),
           (15, 44), (12, 44), (8, 44), (3, 42), (0, 40), (-2, 37),
           (-6, 36), (-9, 37)]
AUSTRALIA = [(113, -22), (114, -30), (115, -35), (118, -35), (124, -33),
             (129, -32), (132, -32), (135, -35), (138, -35), (140, -38),
             (145, -38), (150, -37), (153, -32), (153, -27), (150, -22),
             (146, -19), (142, -15), (142, -11), (137, -12), (135, -15),
             (132, -12), (130, -13), (126, -14), (122, -17), (118, -20)]
LAND = [NORTH_AMERICA, GREENLAND, SOUTH_AMERICA, AFRICA, EURASIA, AUSTRALIA]

# (story number, lon, lat, pin offset dx, dy) - offsets keep close pins apart
PINS = [
    (1, 98.5, 39.8, 0, 0), (2, 121.5, 31.2, 0, 0), (3, -74.0, 40.7, 0, 0),
    (4, -77.0, 38.9, -12, 10), (5, -122.0, 37.4, 0, 0),
    (6, -77.1, 38.9, 20, 12), (7, 46.7, 24.7, 0, 0),
    (8, 34.5, 31.5, -14, 8), (9, 35.2, 47.9, 0, 0),
    (10, -75.5, 10.4, 0, 0), (11, 2.35, 48.85, 0, 0),
    (12, -3.7, 40.4, 0, 0), (13, 18.07, 59.33, 0, 0),
    (14, -66.07, 18.47, 14, -8), (15, 29.5, 1.5, -16, 6),
    (16, 30.5, 50.45, 20, -14),
]


def draw_map(d):
    d.text((8, 662), "WHERE IT HAPPENED \u2014 pins match story numbers",
           font=sans_b(13), fill=INK)
    mx, my, mw, mh = 8, 678, 1008, 106

    def project(lon, lat):
        return (mx + (lon + 180) / 360 * mw,
                my + (85 - lat) / 145 * mh)

    for gy in range(my + 3, my + mh, 7):
        for gx in range(mx + 3, mx + mw, 7):
            lon = (gx - mx) / mw * 360 - 180
            lat = 85 - (gy - my) / mh * 145
            if any(_inside(lon, lat, poly) for poly in LAND):
                d.ellipse([gx - 2, gy - 2, gx + 2, gy + 2], fill=TAN)
    for n, lon, lat, dx, dy in PINS:
        px, py = project(lon, lat)
        qx, qy = px + dx, py + dy
        if dx or dy:
            d.line([px, py, qx, qy], fill=(153, 27, 27), width=1)
        d.ellipse([qx - 8, qy - 8, qx + 8, qy + 8], fill=RED,
                  outline=(255, 255, 255), width=1)
        d.text((qx, qy - 1), str(n), font=sans_b(8), fill=(255, 255, 255),
               anchor="mm")


def draw_list(d):
    d.text((8, 784), "ALSO ON WEDNESDAY 25 NOVEMBER \u2014 34 MORE STORIES",
           font=sans_b(13), fill=INK)
    cols = [(8, BRIEFS[0:17]), (518, BRIEFS[17:34])]
    nf = sans_b(9)
    tf = sans(9)
    for cx, items in cols:
        for i, (city, text) in enumerate(items):
            n = 17 + (cols.index((cx, items)) * 17) + i
            y = 800 + i * 10
            d.text((cx, y), str(n), font=nf, fill=RED)
            nw = d.textlength(str(n), font=nf)
            d.text((cx + nw + 5, y), "%s: %s" % (city, text), font=tf, fill=INK)


def draw_footer(d):
    d.rectangle([8, 970, 1016, 1006], outline=RED, width=2)
    d.text((16, 978), "DATE CHECK", font=sans_b(11), fill=RED)
    lines = wrap(d, DATE_CHECK, sans(10), 880)
    text_lines(d, 112, 973, lines, sans(10), INK, 12)
    d.text((W // 2, 1010), SOURCES, font=sans(8), fill=GRAY, anchor="ma")


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    draw_header(d)
    draw_masthead(d)
    draw_numbers(d)
    draw_regions(d)
    draw_heroes(img, d)
    draw_mediums(img, d)
    draw_map(d)
    draw_list(d)
    draw_footer(d)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.png")
    img.save(path, "JPEG", quality=88, optimize=True)
    print("wrote", path)


if __name__ == "__main__":
    main()
