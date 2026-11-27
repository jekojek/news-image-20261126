#!/usr/bin/env python3
"""Draw the 26 November 2026 world-news front page (1024x1024 PNG).

Built 27 Nov 2026 for make.fun bounty news-image-20261126.
Newspaper front-page layout, all content the news of Thursday
26 November 2026, fact-checked 27 Nov 2026 against: kudos365 daily
headlines, Hansen Intel, webindia123 (ANI wire), BBC headlines via
Jabulani Radio, The True Story. Lead: US tariffs on 14 partners.
"""
import math

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 234)
INK = (17, 17, 17)
NAVY = (15, 42, 68)
GOLD = (201, 162, 39)
RED = (178, 34, 34)
TEAL = (14, 110, 110)
GREY = (90, 90, 90)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, fill, max_w, leading):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- masthead ----
d.rectangle([0, 0, W, 148], fill=NAVY)
d.text((32, 18), "THE WORLD IN ONE DAY", font=font(FB, 62), fill=(255, 255, 255))
d.text((32, 96), "THURSDAY  -  26 NOVEMBER 2026", font=font(FB, 40), fill=GOLD)
d.line([0, 148, W, 148], fill=GOLD, width=6)

# ---- lead story: US tariffs on 14 partners ----
d.rectangle([24, 168, 1000, 488], outline=INK, width=3)
d.rectangle([24, 168, 1000, 206], fill=RED)
d.text((40, 174), "LEAD STORY  -  TRADE WAR ESCALATES", font=font(FB, 26), fill=(255, 255, 255))
yy = 222
for line in ["Trump unveils new", "tariffs on 14 trade", "partners"]:
    d.text((40, yy), line, font=font(FB, 42), fill=INK)
    yy += 48
text_block(d, 40, 372, "Washington cites excess industrial capacity; China, the EU, "
           "Japan, South Korea and India among those hit. Partners hit back, "
           "raising fears of a renewed trade war.",
           font(FR, 23), INK, 600, 28)
# lead illustration: globe with rising tariff bars
cx, cy, r = 818, 337, 105
d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(16, 60, 90))
d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=TEAL, width=4)
d.ellipse([cx - 34, cy - r, cx + 34, cy + r], outline=(120, 200, 220), width=3)
d.line([cx - r, cy, cx + r, cy], fill=(120, 200, 220), width=3)
d.ellipse([cx - 88, cy - 70, cx - 18, cy - 6], fill=(60, 160, 90))
d.ellipse([cx + 8, cy + 22, cx + 82, cy + 82], fill=(60, 160, 90))
# rising bars in front of the globe
bx, by = cx - 78, cy + 78
for i, h in enumerate([26, 44, 62]):
    x0 = bx + i * 52
    d.rectangle([x0, by - h, x0 + 34, by], fill=GOLD, outline=INK, width=2)
d.text((bx - 6, by + 8), "14 PARTNERS", font=font(FB, 26), fill=RED)

# ---- six story cells, 2 cols x 3 rows ----
cells = [
    ("MIDDLE EAST", RED, "Houthis strike Saudi\noil sites",
     "Projectile hits Jizan port; drone downed near Jeddah.", "derrick"),
    ("DISASTER", TEAL, "Fuel-tanker fire kills\n31 in Egypt",
     "Blaze in Giza's Warraq district; driver detained after the crash.", "flame"),
    ("WEATHER", NAVY, "Thanksgiving storm\nfloods US",
     "Flooding and flight delays; Macy's parade postponed for the first time.", "storm"),
    ("ASIA", (60, 40, 110), "Kim orders a bigger\nnuclear arsenal",
     "Leader inspects nuclear sites, calls for more weapons material.", "atom"),
    ("EUROPE", (10, 60, 90), "EU weighs \u20ac45bn loan\nfor Ukraine",
     "EU split over Kyiv funding; Zelenskyy warns of attack.", "bolt"),
    ("HEALTH", (120, 40, 40), "Ebola cases top\n12,000 in Congo",
     "Bundibugyo outbreak spreads as fighting disrupts the response.", "virus"),
]

CELL_W, CELL_H = 478, 148
X0, Y0 = 24, 508
GAP = 14


def pictogram(cx, cy, kind):
    if kind == "derrick":
        d.polygon([(cx - 26, cy + 30), (cx - 14, cy - 30), (cx + 2, cy - 30),
                   (cx + 14, cy + 30)], outline=INK, width=3)
        d.line([cx - 26, cy + 30, cx + 14, cy + 30], fill=INK, width=4)
        d.line([cx - 20, cy + 12, cx + 8, cy + 12], fill=INK, width=3)
        d.line([cx - 16, cy - 6, cx + 4, cy - 6], fill=INK, width=3)
        d.polygon([(cx + 16, cy - 34), (cx + 30, cy - 12), (cx + 24, cy + 2),
                   (cx + 34, cy - 6), (cx + 30, cy + 14), (cx + 12, cy + 14),
                   (cx + 6, cy - 6), (cx + 12, cy - 12)], fill=(230, 90, 20))
    elif kind == "flame":
        d.polygon([(cx, cy - 36), (cx + 22, cy - 4), (cx + 14, cy + 12),
                   (cx + 26, cy + 2), (cx + 18, cy + 30), (cx - 18, cy + 30),
                   (cx - 26, cy + 2), (cx - 14, cy + 12), (cx - 22, cy - 4)],
                  fill=(230, 90, 20))
        d.ellipse([cx - 10, cy + 6, cx + 10, cy + 28], fill=(255, 200, 60))
    elif kind == "storm":
        d.ellipse([cx - 38, cy - 18, cx + 6, cy + 14], fill=(90, 100, 115))
        d.ellipse([cx - 12, cy - 30, cx + 38, cy + 8], fill=(120, 130, 145))
        d.ellipse([cx - 30, cy - 4, cx + 30, cy + 16], fill=(70, 80, 95))
        for i, x in enumerate([cx - 26, cx - 2, cx + 22]):
            d.line([x, cy + 22, x - 4, cy + 36], fill=TEAL, width=4)
    elif kind == "atom":
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED)
        for ang in (0, 60, 120):
            a = math.radians(ang)
            pts = []
            for t in range(0, 361, 12):
                th = math.radians(t)
                ex = 34 * math.cos(th)
                ey = 16 * math.sin(th)
                px = cx + ex * math.cos(a) - ey * math.sin(a)
                py = cy + ex * math.sin(a) + ey * math.cos(a)
                pts.append((px, py))
            d.line(pts, fill=INK, width=3)
    elif kind == "bolt":
        d.polygon([(cx + 8, cy - 36), (cx - 16, cy + 4), (cx - 2, cy + 4),
                   (cx - 10, cy + 36), (cx + 18, cy - 6), (cx + 2, cy - 6)],
                  fill=(255, 200, 60), outline=INK)
    elif kind == "virus":
        d.ellipse([cx - 24, cy - 24, cx + 24, cy + 24], fill=(120, 40, 120))
        for k in range(8):
            ang = k * math.pi / 4
            x1 = cx + 24 * math.cos(ang)
            y1 = cy + 24 * math.sin(ang)
            x2 = cx + 36 * math.cos(ang)
            y2 = cy + 36 * math.sin(ang)
            d.line([x1, y1, x2, y2], fill=(120, 40, 120), width=5)
            d.ellipse([x2 - 4, y2 - 4, x2 + 4, y2 + 4], fill=(120, 40, 120))
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(255, 255, 255))


for i, (kicker, col, head, body, kind) in enumerate(cells):
    x = X0 + (i % 2) * (CELL_W + GAP)
    y = Y0 + (i // 2) * (CELL_H + GAP)
    d.rectangle([x, y, x + CELL_W, y + CELL_H], outline=INK, width=2)
    d.rectangle([x, y, x + CELL_W, y + 30], fill=col)
    d.text((x + 12, y + 3), kicker, font=font(FB, 22), fill=(255, 255, 255))
    pictogram(x + 62, y + 90, kind)
    tx = x + 118
    yy = y + 36
    for line in head.split("\n"):
        d.text((tx, yy), line, font=font(FB, 25), fill=INK)
        yy += 28
    text_block(d, tx, yy + 2, body, font(FR, 18), (60, 60, 60), CELL_W - 130, 22)

# ---- footer ----
d.line([24, 990, 1000, 990], fill=GREY, width=2)
d.text((24, 996), "Also: 13 dead in flooded Indonesia gold mine  -  Myanmar rejects ICJ ruling  -  SpaceX cleared for 1m satellites",
       font=font(FR, 18), fill=GREY)

img.save("/home/hatch/workspace/makefun/news-image-20261126/entry.png", optimize=True)
print("saved")
