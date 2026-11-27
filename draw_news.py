#!/usr/bin/env python3
"""Render the front page for Thursday 26 November 2026 (1024 x 1024).

Newspaper layout: masthead, one red lead story, a 2 x 3 grid of stories,
and a footer strip. All text is drawn from the STORIES table below, so the
page is rebuilt by editing data, not drawing code.
"""
from PIL import Image, ImageDraw, ImageFont

PAGE = 1024
MARGIN = 36
INK = (24, 24, 24)
PAPER = (253, 251, 247)
RED = (185, 28, 28)
GREY = (90, 90, 90)
RULE = (180, 180, 180)
FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def load(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(FONT_DIR + name, size)


def wrap(draw, text, font, width):
    """Greedy word wrap returning a list of lines that fit `width` px."""
    lines, current = [], ""
    for word in text.split():
        trial = f"{current} {word}".strip()
        if draw.textlength(trial, font=font) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def para(draw, x, y, text, font, width, leading, color=INK, limit=None):
    """Draw wrapped text; return the y just below the last line."""
    rows = wrap(draw, text, font, width)
    if limit:
        rows = rows[:limit]
    for row in rows:
        draw.text((x, y), row, font=font, fill=color)
        y += leading
    return y


def hline(draw, y, x0, x1, width=2, color=INK):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


LEAD = {
    "kicker": "TRADE WAR",
    "headline": "Trump unveils new tariffs on 14 trading partners",
    "body": (
        "Washington cites \u201cexcess industrial capacity\u201d as it hits China, the EU, "
        "Japan, South Korea and India. Partners hit back within hours."
    ),
}

STORIES = [
    {
        "kicker": "MIDDLE EAST",
        "headline": "Houthis strike Saudi oil sites",
        "body": (
            "Missiles and drones hit energy facilities in the kingdom, "
            "raising fears of a wider regional escalation."
        ),
    },
    {
        "kicker": "DISASTER",
        "headline": "Egypt tanker fire kills 31",
        "body": (
            "A fuel tanker explodes in Giza\u2019s Warraq district; dozens "
            "are hurt as crews battle the blaze through the night."
        ),
    },
    {
        "kicker": "WEATHER",
        "headline": "Thanksgiving storm floods the US",
        "body": (
            "Heavy rain and floods disrupt holiday travel, and the Macy\u2019s "
            "parade is postponed for the first time ever."
        ),
    },
    {
        "kicker": "ASIA",
        "headline": "Kim inspects nuclear sites",
        "body": (
            "North Korea\u2019s leader tours nuclear facilities as Pyongyang "
            "signals its arsenal will only keep growing."
        ),
    },
    {
        "kicker": "EUROPE",
        "headline": "EU weighs \u20ac45bn loan for Ukraine",
        "body": (
            "Brussels debates a loan worth about $49bn to keep Kyiv funded "
            "as the war grinds into another winter."
        ),
    },
    {
        "kicker": "HEALTH",
        "headline": "Ebola in DR Congo tops 12,000 cases",
        "body": (
            "The Bundibugyo outbreak passes 12,000 cases while fighting "
            "keeps aid workers from the worst-hit areas."
        ),
    },
]

FOOTER = (
    "ALSO TODAY:  13 dead in a flooded Indonesian gold mine  \u00b7  "
    "Myanmar rejects parts of the ICJ genocide ruling  \u00b7  "
    "SpaceX cleared for 1m satellites."
)


def main():
    img = Image.new("RGB", (PAGE, PAGE), PAPER)
    draw = ImageDraw.Draw(img)
    left, right = MARGIN, PAGE - MARGIN
    content = right - left
    y = MARGIN

    # Masthead.
    title_font = load(58, bold=True)
    title = "THE WORLD IN ONE DAY"
    tw = draw.textlength(title, font=title_font)
    draw.text(((PAGE - tw) / 2, y), title, font=title_font, fill=INK)
    y += 78
    hline(draw, y, left, right, width=3)
    y += 10
    date_font = load(24, bold=True)
    date = "THURSDAY \u2014 26 NOVEMBER 2026"
    dw = draw.textlength(date, font=date_font)
    draw.text(((PAGE - dw) / 2, y), date, font=date_font, fill=RED)
    y += 40
    hline(draw, y, left, right, width=1, color=RULE)
    y += 16

    # Lead story, red box.
    box_h = 212
    draw.rectangle([left, y, right, y + box_h], fill=RED)
    pad = 24
    inner = content - 2 * pad
    draw.text((left + pad, y + 16), LEAD["kicker"], font=load(20, bold=True),
              fill=(255, 220, 220))
    y2 = para(draw, left + pad, y + 46, LEAD["headline"], load(38, bold=True),
              inner, 44, color=(255, 255, 255))
    para(draw, left + pad, y2 + 6, LEAD["body"], load(22), inner, 28,
         color=(255, 235, 235))
    y += box_h + 16

    # Story grid: 2 columns x 3 rows.
    gap_x, gap_y = 20, 12
    cell_w = (content - gap_x) // 2
    cell_h = 160
    for idx, story in enumerate(STORIES):
        col, row = idx % 2, idx // 2
        cx = left + col * (cell_w + gap_x)
        cy = y + row * (cell_h + gap_y)
        top = cy
        draw.text((cx, cy), story["kicker"], font=load(17, bold=True), fill=RED)
        cy = para(draw, cx, cy + 26, story["headline"], load(25, bold=True),
                  cell_w, 28, limit=2)
        para(draw, cx, cy + 4, story["body"], load(19), cell_w, 23, limit=3)
        hline(draw, top + cell_h - 4, cx, cx + cell_w, width=1, color=RULE)
    y += 3 * cell_h + 2 * gap_y + 12

    # Footer strip.
    hline(draw, y, left, right, width=2)
    para(draw, left, y + 12, FOOTER, load(18), content, 26, color=GREY)

    img.save("entry.png")
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
