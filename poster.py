"""Draw the "World in a Day - 3 December 2026" news poster.

One 1024x1024 image: a headline naming the day, seven story cards in a
single clean column, and a footer strip with three short briefs. Drawn only
with the Python standard library and Pillow. Deterministic: no network, no
randomness, no wall clock, no external images.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

WIDTH = 1024
HEIGHT = 1024
MARGIN = 36

NAVY = (14, 28, 48)
NAVY_LIGHT = (27, 47, 74)
PAPER = (247, 245, 239)
INK = (24, 24, 24)
GREY = (90, 90, 90)
GOLD = (201, 162, 39)
WHITE = (255, 255, 255)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"

STORIES = [
    {
        "tag": "UKRAINE",
        "color": (192, 57, 43),
        "icon": "star",
        "headline": "Russian strikes kill 25 across Ukraine",
        "summary": "German embassy in Kyiv damaged, the BBC reports.",
    },
    {
        "tag": "HORMUZ",
        "color": (14, 124, 123),
        "icon": "drop",
        "headline": "Tanker hit by projectile in Strait of Hormuz",
        "summary": "Trump says the US no longer seeks an Iran deal.",
    },
    {
        "tag": "INDIA",
        "color": (183, 121, 31),
        "icon": "ballot",
        "headline": "India passes women's reservation bills",
        "summary": "Lok Sabha also passes delimitation bills; UNDP: India enters high human development.",
    },
    {
        "tag": "PHILIPPINES",
        "color": (108, 74, 176),
        "icon": "columns",
        "headline": "Duterte asks top court to stop Senate rule",
        "summary": "VP Sara Duterte asks the Supreme Court to halt the impeachment court's voting rule.",
    },
    {
        "tag": "PACIFIC",
        "color": (46, 125, 50),
        "icon": "globe",
        "headline": "PNG parliament rejects Bougainville independence bid",
        "summary": "Lawmakers vote down the independence bid from Bougainville.",
    },
    {
        "tag": "SOUTH AFRICA",
        "color": (211, 84, 0),
        "icon": "alert",
        "headline": "112 bodies found in Cape Town warehouse",
        "summary": "Cremation fraud probe opened after the discovery.",
    },
    {
        "tag": "SPORT",
        "color": (21, 101, 192),
        "icon": "bat",
        "headline": "Marsh 105 as Australia beat England by 33 runs",
        "summary": "Mitchell Marsh's century seals a T20 win over England.",
    },
]

FOOTER = (
    "Also: Nvidia chief faces Congress over China chip sales \u2022 "
    "Heavy rain floods Gaza tents \u2022 "
    "Ford recalls 704,000 vehicles in the US."
)


def load_font(bold, size):
    """Load a DejaVu font; fall back to Pillow's default bitmap font."""
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    try:
        return ImageFont.truetype(os.path.join(FONT_DIR, name), size)
    except OSError:
        return ImageFont.load_default()


def wrap_text(draw, text, font, max_width, max_lines=2):
    """Wrap text to fit max_width, at most max_lines lines (ellipsis if cut)."""
    words = text.split()
    lines = []
    current = ""
    for word in words:
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=font) <= max_width:
            current = trial
        elif not current:
            current = word
        else:
            lines.append(current)
            if len(lines) == max_lines:
                current = ""
                break
            current = word
    if current and len(lines) < max_lines:
        lines.append(current)
    if len(lines) == max_lines:
        joined = " ".join(lines)
        if len(joined) < len(text):
            last = lines[-1]
            while last and draw.textlength(last + "\u2026", font=font) > max_width:
                last = last.rsplit(" ", 1)[0] if " " in last else ""
            lines[-1] = last + "\u2026" if last else "\u2026"
    return lines


def draw_icon(draw, kind, cx, cy, r, color):
    """Draw one small flat icon centred at (cx, cy) with radius r."""
    if kind == "star":
        points = []
        for i in range(10):
            angle = -math.pi / 2 + i * math.pi / 5
            rad = r if i % 2 == 0 else r * 0.45
            points.append((cx + rad * math.cos(angle), cy + rad * math.sin(angle)))
        draw.polygon(points, fill=color)
    elif kind == "drop":
        draw.pieslice([cx - r, cy - r, cx + r, cy + r], 0, 180, fill=color)
        draw.polygon(
            [(cx - r, cy), (cx + r, cy), (cx, cy - r * 1.4)], fill=color
        )
    elif kind == "ballot":
        draw.rectangle([cx - r, cy - r, cx + r, cy + r], outline=color, width=3)
        draw.line(
            [(cx - r * 0.55, cy), (cx - r * 0.1, cy + r * 0.5), (cx + r * 0.6, cy - r * 0.5)],
            fill=color,
            width=3,
        )
    elif kind == "columns":
        bar = r * 0.45
        for i, x in enumerate((cx - r, cx - bar / 2, cx + r - bar)):
            draw.rectangle([x, cy - r, x + bar, cy + r], fill=color)
        draw.rectangle([cx - r, cy - r - 4, cx + r, cy - r], fill=color)
    elif kind == "globe":
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=color, width=3)
        draw.line([(cx - r, cy), (cx + r, cy)], fill=color, width=2)
        draw.arc([cx - r * 0.5, cy - r, cx + r * 0.5, cy + r], 270, 90, fill=color, width=2)
        draw.arc([cx - r * 0.5, cy - r, cx + r * 0.5, cy + r], 90, 270, fill=color, width=2)
    elif kind == "alert":
        draw.polygon(
            [(cx, cy - r), (cx + r, cy + r * 0.8), (cx - r, cy + r * 0.8)],
            fill=color,
        )
        draw.rectangle([cx - 2, cy - r * 0.4, cx + 2, cy + r * 0.3], fill=WHITE)
        draw.ellipse([cx - 2, cy + r * 0.45, cx + 2, cy + r * 0.65], fill=WHITE)
    elif kind == "bat":
        draw.ellipse([cx - r * 0.6, cy - r * 0.6, cx + r * 0.6, cy + r * 0.6], fill=color)
        draw.line(
            [(cx + r * 0.2, cy - r * 0.2), (cx + r * 1.1, cy - r * 1.1)],
            fill=color,
            width=5,
        )


def draw_poster():
    """Build the poster image and return it."""
    image = Image.new("RGB", (WIDTH, HEIGHT), NAVY)
    draw = ImageDraw.Draw(image)

    title_font = load_font(True, 60)
    date_font = load_font(False, 32)
    tag_font = load_font(True, 15)
    head_font = load_font(True, 26)
    body_font = load_font(False, 19)
    foot_font = load_font(False, 16)

    title = "WORLD IN A DAY"
    date_text = "3 December 2026"
    draw.text(
        ((WIDTH - draw.textlength(title, font=title_font)) / 2, 30),
        title,
        font=title_font,
        fill=WHITE,
    )
    draw.text(
        ((WIDTH - draw.textlength(date_text, font=date_font)) / 2, 100),
        date_text,
        font=date_font,
        fill=GOLD,
    )
    draw.rectangle([MARGIN, 142, WIDTH - MARGIN, 145], fill=GOLD)

    card_x = MARGIN
    card_w = WIDTH - 2 * MARGIN
    card_h = 102
    card_gap = 8
    card_y = 156
    text_x = card_x + 10 + 18
    text_w = WIDTH - MARGIN - 24 - text_x

    for story in STORIES:
        color = story["color"]
        draw.rounded_rectangle(
            [card_x, card_y, card_x + card_w, card_y + card_h],
            radius=8,
            fill=PAPER,
        )
        draw.rectangle(
            [card_x, card_y + 8, card_x + 10, card_y + card_h - 8], fill=color
        )
        draw.text((text_x, card_y + 10), story["tag"], font=tag_font, fill=color)
        draw_icon(draw, story["icon"], WIDTH - MARGIN - 26, card_y + 22, 11, color)
        draw.text(
            (text_x, card_y + 30), story["headline"], font=head_font, fill=INK
        )
        lines = wrap_text(draw, story["summary"], body_font, text_w, max_lines=2)
        line_y = card_y + 60
        for line in lines:
            draw.text((text_x, line_y), line, font=body_font, fill=GREY)
            line_y += 22
        card_y += card_h + card_gap

    draw.rounded_rectangle(
        [MARGIN, 928, WIDTH - MARGIN, 988], radius=8, fill=NAVY_LIGHT
    )
    foot_lines = wrap_text(draw, FOOTER, foot_font, WIDTH - 2 * MARGIN - 48, max_lines=2)
    foot_y = 940 if len(foot_lines) == 2 else 952
    for line in foot_lines:
        draw.text(
            ((WIDTH - draw.textlength(line, font=foot_font)) / 2, foot_y),
            line,
            font=foot_font,
            fill=WHITE,
        )
        foot_y += 23

    return image


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_path = os.path.join(here, "entry.png")
    image = draw_poster()
    image.save(out_path, format="PNG")
    print("wrote %s (%dx%d)" % (out_path, image.width, image.height))


if __name__ == "__main__":
    main()
