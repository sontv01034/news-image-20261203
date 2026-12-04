#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news broadsheet, 1024x1024, deterministic."""
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (26, 26, 26)
RED = (178, 34, 34)
BLUE = (30, 70, 130)
GREY = (110, 110, 105)
LIGHT = (232, 226, 212)

def font(bold, size):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
              else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def wrap(d, text, f, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- masthead ----
d.rectangle([0, 0, W, 118], fill=(24, 24, 24))
d.text((512, 26), "THE WORLD IN ONE PAGE", font=font(True, 30),
       fill=(247, 242, 231), anchor="mm")
d.text((512, 66), "THURSDAY  3  DECEMBER  2026", font=font(False, 26),
       fill=(220, 190, 90), anchor="mm")
d.text((512, 100), "Six stories that defined the day", font=font(False, 17),
       fill=(200, 200, 190), anchor="mm")
d.line([24, 126, 1000, 126], fill=RED, width=4)

# ---- panels: 2 cols x 3 rows ----
PW, PH = 488, 258
GX, GY = 24, 138
DX, DY = 512, 278

stories = [
    ("KYIV MALL HIT — 4 KILLED",
     "Russian missile strikes a shopping centre in Obolon; 26 wounded.",
     "kyiv"),
    ("TANKER HITS MINE IN HORMUZ",
     "Oil tanker explodes leaving the strait; IRGC blames a covert route.",
     "hormuz"),
    ("MISSILE OVER RIYADH",
     "Houthi missile intercepted; debris injures 4. Syrian navy chief killed in Saudi strike.",
     "riyadh"),
    ("EISENKOT BID REVIVES",
     "Israeli PM-elect back on track; Denmark joins France's nuclear deterrence.",
     "israel"),
    ("BITCOIN AT TWO-YEAR LOW",
     "Nvidia chief tells senators AI chips are being smuggled abroad.",
     "bitcoin"),
    ("NEPAL: 3,915 DECLARED DEAD",
     "August flood missing officially declared deceased; families can claim aid.",
     "nepal"),
]

def scene(kind, x0, y0, w, h):
    # sky / ground base
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(214, 208, 192))
    if kind == "kyiv":
        d.rectangle([x0, y0, x0 + w, y0 + h], fill=(168, 172, 176))
        # buildings
        for bx, bw, bh in [(20, 70, 70), (110, 90, 95), (220, 80, 60), (320, 90, 85), (420, 50, 55)]:
            d.rectangle([x0 + bx, y0 + h - bh, x0 + bx + bw, y0 + h], fill=(70, 72, 78))
            for wy in range(y0 + h - bh + 8, y0 + h - 6, 14):
                for wx in range(x0 + bx + 8, x0 + bx + bw - 8, 16):
                    d.rectangle([wx, wy, wx + 6, wy + 8], fill=(240, 220, 120))
        # stricken building + smoke
        d.rectangle([x0 + 110, y0 + h - 95, x0 + 200, y0 + h], fill=(40, 40, 44))
        d.ellipse([x0 + 130, y0 + 6, x0 + 180, y0 + 56], fill=(90, 88, 84))
        d.ellipse([x0 + 150, y0 - 2, x0 + 210, y0 + 48], fill=(120, 118, 112))
        d.polygon([(x0 + 150, y0 + 55), (x0 + 138, y0 + 78), (x0 + 168, y0 + 72)], fill=(255, 140, 40))
    elif kind == "hormuz":
        d.rectangle([x0, y0, x0 + w, y0 + 55], fill=(140, 170, 200))
        d.rectangle([x0, y0 + 55, x0 + w, y0 + h], fill=(40, 90, 130))
        for wy in (70, 88, 106):
            d.line([x0 + 10, y0 + wy, x0 + w - 10, y0 + wy], fill=(90, 140, 180), width=3)
        # tanker
        d.rectangle([x0 + 60, y0 + 78, x0 + 420, y0 + 108], fill=(60, 40, 30))
        d.rectangle([x0 + 330, y0 + 48, x0 + 400, y0 + 78], fill=(90, 60, 45))
        d.rectangle([x0 + 90, y0 + 62, x0 + 130, y0 + 78], fill=(120, 80, 60))
        # explosion + mine
        d.polygon([(x0 + 200, y0 + 10), (x0 + 215, y0 + 40), (x0 + 245, y0 + 18),
                   (x0 + 240, y0 + 50), (x0 + 270, y0 + 38), (x0 + 240, y0 + 62),
                   (x0 + 250, y0 + 78), (x0 + 215, y0 + 66), (x0 + 195, y0 + 82),
                   (x0 + 190, y0 + 55), (x0 + 165, y0 + 62), (x0 + 185, y0 + 38)],
                  fill=(255, 120, 20))
        d.ellipse([x0 + 205, y0 + 28, x0 + 245, y0 + 68], fill=(255, 200, 60))
        d.ellipse([x0 + 430, y0 + 112, x0 + 452, y0 + 134], fill=(30, 30, 30))
        for a in range(8):
            import math
            ang = a * math.pi / 4
            d.line([x0 + 441 + 12 * math.cos(ang), y0 + 123 + 12 * math.sin(ang),
                    x0 + 441 + 20 * math.cos(ang), y0 + 123 + 20 * math.sin(ang)],
                   fill=(30, 30, 30), width=2)
    elif kind == "riyadh":
        d.rectangle([x0, y0, x0 + w, y0 + h], fill=(18, 22, 48))
        for sx, sy in [(40, 20), (120, 40), (220, 15), (330, 35), (420, 18), (280, 55)]:
            d.ellipse([x0 + sx, y0 + sy, x0 + sx + 3, y0 + sy + 3], fill=(255, 255, 255))
        # skyline
        for bx, bw, bh in [(10, 60, 60), (90, 50, 90), (160, 70, 70), (250, 55, 100), (330, 60, 65), (410, 60, 80)]:
            d.rectangle([x0 + bx, y0 + h - bh, x0 + bx + bw, y0 + h], fill=(35, 40, 70))
            for wy in range(y0 + h - bh + 8, y0 + h - 6, 14):
                for wx in range(x0 + bx + 8, x0 + bx + bw - 8, 16):
                    d.rectangle([wx, wy, wx + 5, wy + 7], fill=(255, 210, 110))
        # missile arc + intercept flash
        d.arc([x0 + 60, y0 - 40, x0 + 380, y0 + 110], start=200, end=340, fill=(255, 180, 60), width=4)
        d.ellipse([x0 + 300, y0 + 18, x0 + 340, y0 + 58], fill=(255, 220, 100))
        d.ellipse([x0 + 312, y0 + 30, x0 + 328, y0 + 46], fill=(255, 255, 255))
    elif kind == "israel":
        d.rectangle([x0, y0, x0 + w, y0 + h], fill=(200, 210, 225))
        # Knesset-like building
        d.rectangle([x0 + 90, y0 + 70, x0 + 400, y0 + h], fill=(235, 230, 215))
        d.polygon([(x0 + 90, y0 + 70), (x0 + 245, y0 + 20), (x0 + 400, y0 + 70)], fill=(210, 200, 175))
        for cx in range(120, 390, 45):
            d.rectangle([x0 + cx, y0 + 90, x0 + cx + 18, y0 + h - 8], fill=(180, 170, 145))
        # Denmark flag + France flag
        d.rectangle([x0 + 30, y0 + 18, x0 + 110, y0 + 52], fill=(200, 20, 40))
        d.rectangle([x0 + 30, y0 + 30, x0 + 110, y0 + 40], fill=(255, 255, 255))
        d.rectangle([x0 + 62, y0 + 18, x0 + 72, y0 + 52], fill=(255, 255, 255))
        d.rectangle([x0 + 380, y0 + 18, x0 + 410, y0 + 52], fill=(0, 40, 140))
        d.rectangle([x0 + 410, y0 + 18, x0 + 440, y0 + 52], fill=(255, 255, 255))
        d.rectangle([x0 + 440, y0 + 18, x0 + 470, y0 + 52], fill=(200, 20, 40))
    elif kind == "bitcoin":
        d.rectangle([x0, y0, x0 + w, y0 + h], fill=(245, 240, 225))
        # grid
        for gy in range(y0 + 20, y0 + h - 10, 24):
            d.line([x0 + 10, gy, x0 + w - 10, gy], fill=(220, 215, 200), width=1)
        # plunging chart
        pts = [(x0 + 30, y0 + 30), (x0 + 120, y0 + 38), (x0 + 200, y0 + 34),
               (x0 + 280, y0 + 55), (x0 + 350, y0 + 52), (x0 + 420, y0 + 95),
               (x0 + 460, y0 + 110)]
        d.line(pts, fill=RED, width=5, joint="curve")
        d.ellipse([x0 + 448, y0 + 98, x0 + 472, y0 + 122], fill=RED)
        d.text((x0 + 30, y0 + 68), "BTC", font=font(True, 52), fill=(200, 140, 20))
        d.text((x0 + 330, y0 + 118), "▼ 2-YEAR LOW", font=font(True, 20), fill=RED)
    elif kind == "nepal":
        d.rectangle([x0, y0, x0 + w, y0 + h], fill=(180, 200, 220))
        d.polygon([(x0, y0 + h), (x0 + 130, y0 + 15), (x0 + 260, y0 + h)], fill=(90, 100, 120))
        d.polygon([(x0 + 180, y0 + h), (x0 + 320, y0 + 5), (x0 + 470, y0 + h)], fill=(70, 80, 100))
        d.polygon([(x0 + 105, y0 + 15), (x0 + 130, y0 + 38), (x0 + 155, y0 + 15)], fill=(255, 255, 255))
        d.polygon([(x0 + 295, y0 + 5), (x0 + 320, y0 + 30), (x0 + 345, y0 + 5)], fill=(255, 255, 255))
        # flood water
        d.rectangle([x0, y0 + 100, x0 + w, y0 + h], fill=(50, 110, 160))
        for wy in (112, 126, 140):
            d.line([x0 + 10, y0 + wy, x0 + w - 10, y0 + wy], fill=(120, 180, 220), width=3)
        d.text((x0 + 244, y0 + 108), "3,915", font=font(True, 44), fill=(255, 255, 255), anchor="mm")

for i, (head, cap, kind) in enumerate(stories):
    col, row = i % 2, i // 2
    x0 = GX + col * DX
    y0 = GY + row * DY
    d.rectangle([x0, y0, x0 + PW, y0 + PH], outline=INK, width=2, fill=(255, 255, 255))
    scene(kind, x0 + 6, y0 + 6, PW - 12, 148)
    d.line([x0, y0 + 160, x0 + PW, y0 + 160], fill=INK, width=1)
    hl = wrap(d, head, font(True, 21), PW - 24)
    y = y0 + 168
    for ln in hl[:1]:
        d.text((x0 + 12, y), ln, font=font(True, 21), fill=RED)
        y += 26
    cl = wrap(d, cap, font(False, 16), PW - 24)
    for ln in cl[:2]:
        d.text((x0 + 12, y), ln, font=font(False, 16), fill=INK)
        y += 21

# ---- footer ----
d.line([24, 1000, 1000, 1000], fill=INK, width=2)
d.text((512, 1012), "Drawn from the day's reporting  •  Kyiv  •  Hormuz  •  Riyadh  •  Jerusalem  •  Markets  •  Kathmandu",
       font=font(False, 14), fill=GREY, anchor="mm")

img.save("entry.png", optimize=True)
print("saved entry.png", os.path.getsize("entry.png"), "bytes")
