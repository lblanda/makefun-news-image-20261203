#!/usr/bin/env python3
"""Draw the news-image-20261203 poster: one 1024x1024 image summing up the
world news of Thursday 3 December 2026, researched from that day's reporting.

Stories (all reported 3 December 2026):
  Lead: Russian strikes kill 25 across Ukraine; German embassy in Kyiv damaged.
  Gulf: LNG carrier hit by a projectile in the Strait of Hormuz; Trump says
        the US no longer seeks an Iran deal.
  India: Lok Sabha passes the women's reservation and delimitation bills;
        UNDP: India enters the high human development category.
  Philippines: VP Sara Duterte asks the Supreme Court to stop the Senate
        impeachment court enforcing its voting rule.
  Papua New Guinea: parliament rejects Bougainville's independence bid.
  South Africa: 112 bodies found in a Cape Town warehouse; cremation fraud probe.
  Sport: Mitchell Marsh 105 as Australia beat England by 33 runs (T20).
  Also: Nvidia chief faces Congress over China chip sales; heavy rain floods
        Gaza tents; Ford recalls 704,000 vehicles in the US.

Deterministic: no network, no randomness, no clock. Run: python3 poster.py
writes entry.png next to this file.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SERIF = os.path.join(FONT_DIR, "DejaVuSerif.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")

PAPER = (246, 241, 231)
INK = (26, 26, 26)
NAVY = (22, 38, 63)
RED = (179, 39, 30)
GOLD = (217, 164, 65)
GREY = (68, 68, 68)
CARD = (255, 255, 255)
BORDER = (185, 178, 164)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap; returns a list of lines that fit max_width."""
    words = text.split()
    lines, current = [], ""
    for word in words:
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=fnt) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def centered(draw, y, text, fnt, fill, x0=0, x1=W):
    draw.text(((x0 + x1 - draw.textlength(text, font=fnt)) / 2, y),
              text, font=fnt, fill=fill)


def burst(draw, cx, cy, r, colours):
    """A flat explosion burst: layered star polygons, no randomness."""
    for i, colour in enumerate(colours):
        rr = r * (1.0 - 0.28 * i)
        points = []
        spikes = 12
        for k in range(spikes * 2):
            ang = 3.14159265 * k / spikes
            rad = rr if k % 2 == 0 else rr * 0.45
            # Alternate the spike lengths slightly for a flame shape.
            if k % 4 == 1:
                rad *= 1.15
            points.append((cx + rad * math.cos(ang),
                           cy + rad * math.sin(ang)))
        draw.polygon(points, fill=colour)


def draw_lead(draw):
    """Kyiv skyline at dusk under Russian missile strikes."""
    x0, y0, x1, y1 = 24, 138, 1000, 326
    # Dusk sky: horizontal bands from deep navy to ember orange.
    bands = [(28, 46, 74), (52, 58, 86), (96, 66, 74),
             (150, 74, 58), (198, 90, 46)]
    bh = (y1 - y0) // len(bands)
    for i, colour in enumerate(bands):
        draw.rectangle([x0, y0 + i * bh, x1, y0 + (i + 1) * bh], fill=colour)
    # Stars in the upper sky.
    for sx, sy in [(90, 150), (180, 142), (330, 158), (470, 146),
                   (620, 152), (760, 144), (900, 156), (950, 170),
                   (250, 172), (560, 168), (830, 176)]:
        draw.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(235, 230, 210))
    # Explosion bursts over the skyline.
    burst(draw, 300, 205, 52, [(245, 166, 35), (226, 88, 34), (255, 211, 77)])
    burst(draw, 700, 185, 44, [(245, 166, 35), (226, 88, 34), (255, 211, 77)])
    burst(draw, 880, 225, 26, [(245, 166, 35), (226, 88, 34)])
    # Smoke plumes.
    for sx, sy, sr in [(300, 165, 26), (330, 150, 20), (700, 148, 22),
                       (725, 132, 16), (880, 198, 14)]:
        draw.ellipse([sx - sr, sy - sr * 0.7, sx + sr, sy + sr * 0.7],
                     fill=(107, 107, 107))
    # Skyline silhouettes.
    buildings = [(24, 250, 90, 326), (90, 228, 150, 326), (150, 262, 210, 326),
                 (210, 238, 268, 326), (330, 256, 400, 326), (400, 222, 470, 326),
                 (470, 264, 540, 326), (540, 240, 610, 326), (610, 266, 668, 326),
                 (740, 252, 810, 326), (810, 230, 880, 326), (910, 258, 1000, 326)]
    for bx0, by0, bx1, by1 in buildings:
        draw.rectangle([bx0, by0, bx1, by1], fill=(16, 27, 44))
    # One tower with a dome, one broken-topped building.
    draw.rectangle([620, 200, 668, 326], fill=(16, 27, 44))
    draw.pieslice([620, 176, 668, 224], 180, 360, fill=(16, 27, 44))
    draw.polygon([(400, 222), (435, 196), (470, 222)], fill=(16, 27, 44))
    # Lit windows.
    for wx, wy in [(110, 250), (130, 272), (170, 280), (230, 258), (360, 276),
                   (420, 244), (500, 282), (580, 262), (640, 224), (770, 272),
                   (830, 252), (940, 278), (300, 290), (660, 290)]:
        draw.rectangle([wx, wy, wx + 7, wy + 9], fill=GOLD)
    draw.rectangle([x0, y0, x1, y1], outline=INK, width=2)


def draw_gulf(draw, x0, y0, x1, y1):
    """LNG carrier on the Strait of Hormuz, flame on deck."""
    draw.rectangle([x0, y0, x1, y1], fill=(191, 217, 232))
    draw.rectangle([x0, y0 + (y1 - y0) * 0.55, x1, y1], fill=(46, 94, 140))
    for wy in range(y0 + int((y1 - y0) * 0.62), y1 - 6, 12):
        draw.line([x0 + 8, wy, x1 - 8, wy], fill=(120, 160, 190), width=2)
    # Hull and containers.
    draw.polygon([(x0 + 18, y0 + 62), (x1 - 18, y0 + 62), (x1 - 34, y0 + 88),
                  (x0 + 34, y0 + 88)], fill=(34, 48, 60))
    for i, colour in enumerate([(179, 39, 30), (217, 164, 65), (46, 94, 140)]):
        cx = x0 + 34 + i * 62
        draw.rectangle([cx, y0 + 34, cx + 54, y0 + 62], fill=colour,
                       outline=(20, 20, 20), width=1)
    draw.rectangle([x0 + 210, y0 + 18, x0 + 222, y0 + 34], fill=(34, 48, 60))
    burst(draw, x0 + 216, y0 + 26, 20,
          [(245, 166, 35), (226, 88, 34)])


def draw_india(draw, x0, y0, x1, y1):
    """Parliament dome with colonnade and a small tricolour."""
    draw.rectangle([x0, y0, x1, y1], fill=(243, 226, 199))
    cx = (x0 + x1) // 2
    draw.rectangle([x0 + 30, y1 - 34, x1 - 30, y1 - 14], fill=(120, 90, 60))
    draw.rectangle([x0 + 44, y1 - 14, x1 - 44, y1], fill=(90, 66, 44))
    for i in range(6):
        colx = x0 + 52 + i * 34
        draw.rectangle([colx, y1 - 58, colx + 14, y1 - 34], fill=(245, 240, 228))
    draw.rectangle([x0 + 44, y1 - 68, x1 - 44, y1 - 58], fill=(168, 91, 50))
    draw.pieslice([cx - 34, y1 - 96, cx + 34, y1 - 40], 180, 360,
                  fill=(168, 91, 50))
    # Tricolour on a pole.
    draw.rectangle([x1 - 34, y0 + 8, x1 - 31, y0 + 44], fill=(60, 60, 60))
    for i, colour in enumerate([(255, 153, 51), (255, 255, 255), (19, 136, 8)]):
        draw.rectangle([x1 - 31, y0 + 8 + i * 7, x1 - 8, y0 + 15 + i * 7],
                       fill=colour)


def draw_philippines(draw, x0, y0, x1, y1):
    """A courthouse: pediment, columns, steps."""
    draw.rectangle([x0, y0, x1, y1], fill=(220, 232, 242))
    cx = (x0 + x1) // 2
    draw.polygon([(x0 + 40, y1 - 72), (cx, y1 - 96), (x1 - 40, y1 - 72)],
                 fill=(91, 107, 122))
    draw.ellipse([cx - 10, y1 - 92, cx + 10, y1 - 72], fill=(245, 240, 228))
    for i in range(5):
        colx = x0 + 56 + i * 40
        draw.rectangle([colx, y1 - 72, colx + 16, y1 - 30], fill=(245, 240, 228))
    draw.rectangle([x0 + 44, y1 - 30, x1 - 44, y1 - 18], fill=(91, 107, 122))
    draw.rectangle([x0 + 30, y1 - 18, x1 - 30, y1 - 8], fill=(70, 84, 98))
    draw.rectangle([x0 + 16, y1 - 8, x1 - 16, y1], fill=(52, 64, 76))
    # A gavel resting on the steps.
    draw.rectangle([x0 + 18, y1 - 52, x0 + 52, y1 - 42], fill=(120, 82, 44))
    draw.rectangle([x0 + 32, y1 - 42, x0 + 38, y1 - 20], fill=(90, 60, 32))


def draw_png(draw, x0, y0, x1, y1):
    """A ballot marked NO: Bougainville's bid voted down."""
    draw.rectangle([x0, y0, x1, y1], fill=(239, 231, 216))
    cx = (x0 + x1) // 2
    # Ballot paper.
    draw.rectangle([cx - 78, y0 + 12, cx + 78, y1 - 26], fill=(255, 255, 255),
                   outline=INK, width=2)
    fnt = font(SANS_B, 30)
    draw.text((cx - draw.textlength("NO", font=fnt) / 2, y0 + 20), "NO",
              font=fnt, fill=RED)
    draw.line([cx - 52, y0 + 66, cx + 52, y0 + 66], fill=(120, 120, 120), width=2)
    draw.line([cx - 52, y0 + 82, cx + 52, y0 + 82], fill=(120, 120, 120), width=2)
    # Big red X over the ballot.
    draw.line([cx - 62, y0 + 26, cx + 62, y1 - 40], fill=RED, width=10)
    draw.line([cx + 62, y0 + 26, cx - 62, y1 - 40], fill=RED, width=10)
    # Ballot box below.
    draw.rectangle([cx - 88, y1 - 26, cx + 88, y1], fill=(62, 107, 79))
    draw.rectangle([cx - 30, y1 - 34, cx + 30, y1 - 26], fill=(26, 26, 26))


def draw_sa(draw, x0, y0, x1, y1):
    """Warehouse behind police tape."""
    draw.rectangle([x0, y0, x1, y1], fill=(214, 205, 190))
    draw.polygon([(x0 + 30, y0 + 46), ((x0 + x1) // 2, y0 + 14),
                  (x1 - 30, y0 + 46)], fill=(90, 78, 64))
    draw.rectangle([x0 + 30, y0 + 46, x1 - 30, y1 - 22], fill=(122, 106, 88))
    draw.rectangle([(x0 + x1) // 2 - 26, y1 - 62, (x0 + x1) // 2 + 26, y1 - 22],
                   fill=(52, 46, 40))
    for i in range(3):
        wx = x0 + 56 + i * 62
        draw.rectangle([wx, y0 + 62, wx + 34, y0 + 82], fill=(60, 60, 60))
    # Police tape, diagonal, across the front.
    ty = y1 - 26
    draw.polygon([(x0, ty), (x1, ty - 14), (x1, ty + 2), (x0, ty + 16)],
                 fill=(240, 200, 40))
    for i in range(12):
        tx = x0 + i * 26
        draw.polygon([(tx, ty - 2), (tx + 10, ty - 4), (tx + 10, ty + 12),
                      (tx, ty + 14)], fill=(26, 26, 26))


def draw_sport(draw, x0, y0, x1, y1):
    """Cricket: stumps, bat and ball on a green outfield."""
    draw.rectangle([x0, y0, x1, y1], fill=(62, 122, 68))
    draw.rectangle([x0 + 60, y0 + 18, x1 - 60, y1 - 18], fill=(217, 192, 138))
    # Stumps.
    sx = x0 + 92
    for i in range(3):
        draw.rectangle([sx + i * 12, y0 + 30, sx + i * 12 + 7, y0 + 66],
                       fill=(245, 220, 120))
    draw.rectangle([sx, y0 + 26, sx + 34, y0 + 30], fill=(245, 220, 120))
    # Bat, leaning.
    draw.polygon([(x1 - 108, y1 - 26), (x1 - 92, y1 - 30), (x1 - 66, y0 + 44),
                  (x1 - 82, y0 + 48)], fill=(222, 184, 135),
                 outline=(120, 82, 44))
    draw.rectangle([x1 - 84, y0 + 30, x1 - 74, y0 + 52], fill=(90, 60, 32))
    # Ball, mid-air.
    draw.ellipse([x1 - 150, y0 + 26, x1 - 126, y0 + 50], fill=(179, 39, 30))
    draw.arc([x1 - 150, y0 + 26, x1 - 126, y0 + 50], 200, 340,
             fill=(255, 255, 255), width=2)


def card(draw, x0, y0, x1, y1, kicker, kicker_colour, title, caption, art):
    draw.rectangle([x0, y0, x1, y1], fill=CARD, outline=BORDER, width=1)
    draw.rectangle([x0, y0, x1, y0 + 26], fill=kicker_colour)
    kf = font(SANS_B, 16)
    draw.text((x0 + 10, y0 + 4), kicker, font=kf, fill=(255, 255, 255))
    art(draw, x0 + 8, y0 + 34, x1 - 8, y0 + 124)
    tf = font(SANS_B, 24)
    lines = wrap(draw, title, tf, (x1 - x0) - 24)
    ty = y0 + 130
    for line in lines[:2]:
        draw.text((x0 + 12, ty), line, font=tf, fill=INK)
        ty += 28
    cf = font(SANS, 17)
    clines = wrap(draw, caption, cf, (x1 - x0) - 24)
    cy = max(ty + 4, y0 + 190)
    for line in clines[:2]:
        draw.text((x0 + 12, cy), line, font=cf, fill=GREY)
        cy += 20


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # Masthead.
    draw.line([24, 10, 1000, 10], fill=RED, width=4)
    centered(draw, 20, "WORLD IN A DAY", font(SERIF_B, 64), NAVY)
    centered(draw, 92, "THURSDAY  ·  3 DECEMBER 2026", font(SANS_B, 25), RED)
    draw.line([24, 126, 1000, 126], fill=NAVY, width=4)
    draw.line([24, 132, 1000, 132], fill=RED, width=2)

    # Lead story: Ukraine.
    draw_lead(draw)
    centered(draw, 336, "RUSSIAN STRIKES KILL 25", font(SERIF_B, 46), INK)
    centered(draw, 384, "ACROSS UKRAINE", font(SERIF_B, 46), INK)
    sub = ("German embassy in Kyiv damaged as missiles hit cities; "
           "Zelensky calls the attacks \u201cdeliberate terror\u201d")
    sf = font(SANS, 20)
    for i, line in enumerate(wrap(draw, sub, sf, 940)):
        centered(draw, 434 + i * 24, line, sf, GREY)

    # Six stories in two rows of three.
    cells = [
        (24, 492, 336, 724, "THE GULF", (46, 94, 140),
         "TANKER HIT IN HORMUZ",
         "Trump: US no longer seeks an Iran deal", draw_gulf),
        (352, 492, 664, 724, "INDIA", (196, 110, 40),
         "INDIA PASSES WOMEN'S RESERVATION BILL",
         "UN: India enters high human development", draw_india),
        (680, 492, 992, 724, "PHILIPPINES", (43, 72, 120),
         "DUTERTE ASKS COURT TO HALT IMPEACHMENT",
         "VP petitions Supreme Court over trial vote rule",
         draw_philippines),
        (24, 732, 336, 964, "PAPUA NEW GUINEA", (46, 107, 79),
         "BOUGAINVILLE BID REJECTED",
         "Parliament votes down independence push", draw_png),
        (352, 732, 664, 964, "SOUTH AFRICA", (122, 44, 44),
         "112 BODIES FOUND IN CAPE TOWN WAREHOUSE",
         "Cremation fraud probe widens", draw_sa),
        (680, 732, 992, 964, "SPORT", (46, 107, 79),
         "MARSH 105 AS AUSTRALIA BEAT ENGLAND",
         "Hosts win T20 by 33 runs", draw_sport),
    ]
    for x0, y0, x1, y1, kicker, colour, title, caption, art in cells:
        card(draw, x0, y0, x1, y1, kicker, colour, title, caption, art)

    # Footer briefs.
    draw.line([24, 978, 1000, 978], fill=NAVY, width=2)
    footer = ("ALSO TODAY: Nvidia chief faces Congress  ·  Gaza tents flooded  ·  "
              "Ford recalls 704,000 vehicles")
    ff = font(SANS, 16)
    for i, line in enumerate(wrap(draw, footer, ff, 976)):
        centered(draw, 988 + i * 20, line, ff, GREY)

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, img.size)


if __name__ == "__main__":
    main()
