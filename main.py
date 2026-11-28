#!/usr/bin/env python3
"""The World in One Image — Saturday 28 November 2026.

Fresh renderer written from scratch for the make.fun bounty
news-image-20261128. Layout: a big circular globe centrepiece with
six story panels radiating around it (three left, three right), a
lead-story banner below the globe, and an "Also today" ticker at
the bottom. Deterministic, no network, stdlib + Pillow only.
"""
import hashlib
import os
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

BG_TOP = (10, 22, 48)
BG_BOT = (16, 38, 74)
INK = (235, 240, 248)
MUTED = (168, 182, 205)
GOLD = (232, 184, 84)
RED = (214, 72, 72)
TEAL = (64, 190, 178)
PANEL = (22, 44, 82)
PANEL_EDGE = (58, 96, 140)
GLOBE_OCEAN = (24, 92, 138)
GLOBE_LAND = (86, 168, 110)
GLOBE_GRID = (140, 200, 225)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_TITLE = font("DejaVuSans-Bold.ttf", 44)
F_DATE = font("DejaVuSans.ttf", 21)
F_TAG = font("DejaVuSans-Bold.ttf", 15)
F_HEAD = font("DejaVuSans-Bold.ttf", 21)
F_BODY = font("DejaVuSans.ttf", 17)
F_LEAD_HEAD = font("DejaVuSans-Bold.ttf", 26)
F_LEAD_BODY = font("DejaVuSans.ttf", 19)
F_TICK = font("DejaVuSans.ttf", 18)
F_TICK_TAG = font("DejaVuSans-Bold.ttf", 17)
F_FOOT = font("DejaVuSans.ttf", 15)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_globe(draw, cx, cy, r):
    """Stylised globe: ocean disc, rough landmass blobs, grid arcs."""
    # ocean
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GLOBE_OCEAN,
                 outline=(150, 205, 230), width=3)
    # clip land + grid to the disc via a mask
    mask = Image.new("L", (W, H), 0)
    md = ImageDraw.Draw(mask)
    md.ellipse([cx - r, cy - r, cx + r, cy + r], fill=255)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    # rough landmasses (abstract blobs, not a real map)
    blobs = [
        # northern landmass
        [(cx - 118, cy - 96), (cx - 30, cy - 118), (cx + 8, cy - 78),
         (cx - 40, cy - 52), (cx - 96, cy - 58)],
        # central landmass
        [(cx - 18, cy - 62), (cx + 66, cy - 84), (cx + 118, cy - 30),
         (cx + 96, cy + 18), (cx + 40, cy + 6), (cx - 6, cy - 18)],
        # southern landmass
        [(cx - 78, cy + 42), (cx - 8, cy + 30), (cx + 6, cy + 88),
         (cx - 52, cy + 118), (cx - 96, cy + 84)],
        # small island
        [(cx + 118, cy + 62), (cx + 146, cy + 78), (cx + 128, cy + 102),
         (cx + 106, cy + 84)],
    ]
    for b in blobs:
        ld.polygon(b, fill=GLOBE_LAND + (255,))
    # latitude lines
    for dy, rw in ((-88, 118), (-44, 158), (44, 158), (88, 118)):
        ld.ellipse([cx - rw, cy + dy - 10, cx + rw, cy + dy + 10],
                   outline=GLOBE_GRID + (170,), width=2)
    # longitude arcs
    for rx in (58, 116):
        ld.ellipse([cx - rx, cy - r + 6, cx + rx, cy + r - 6],
                   outline=GLOBE_GRID + (170,), width=2)
    ld.line([cx, cy - r + 6, cx, cy + r - 6], fill=GLOBE_GRID + (170,), width=2)
    # terminator shading on the right side
    shade = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shade)
    sd.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(4, 10, 24, 90))
    shade.putalpha(Image.composite(
        Image.new("L", (W, H), 0), shade.split()[3], mask))
    out = Image.composite(layer, Image.new("RGBA", (W, H), (0, 0, 0, 0)), mask)
    return out


def panel(draw, x, y, w, h, tag, color, headline, body):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=12,
                           fill=PANEL, outline=PANEL_EDGE, width=2)
    # tag chip
    tw = draw.textlength(tag, font=F_TAG) + 18
    draw.rounded_rectangle([x + 12, y + 12, x + 12 + tw, y + 38], radius=8,
                           fill=color)
    draw.text((x + 21, y + 15), tag, font=F_TAG, fill=(8, 16, 32))
    lines = wrap(draw, headline, F_HEAD, w - 24)
    yy = y + 48
    for ln in lines[:3]:
        draw.text((x + 12, yy), ln, font=F_HEAD, fill=INK)
        yy += 26
    blines = wrap(draw, body, F_BODY, w - 24)
    for ln in blines[:2]:
        draw.text((x + 12, yy), ln, font=F_BODY, fill=MUTED)
        yy += 22


def render():
    img = Image.new("RGB", (W, H))
    draw = ImageDraw.Draw(img)
    # vertical gradient background
    for yy in range(H):
        t = yy / (H - 1)
        c = tuple(int(BG_TOP[i] + (BG_BOT[i] - BG_TOP[i]) * t) for i in range(3))
        draw.line([(0, yy), (W, yy)], fill=c)

    # header
    title = "THE WORLD IN ONE IMAGE"
    draw.text(((W - draw.textlength(title, font=F_TITLE)) / 2, 22),
              title, font=F_TITLE, fill=INK)
    date = "Saturday 28 November 2026  •  World news in a single frame"
    draw.text(((W - draw.textlength(date, font=F_DATE)) / 2, 82),
              date, font=F_DATE, fill=GOLD)
    draw.line([(24, 116), (W - 24, 116)], fill=PANEL_EDGE, width=2)

    # globe centrepiece
    cx, cy, r = 512, 375, 160
    globe = draw_globe(draw, cx, cy, r)
    img.paste(globe, (0, 0), globe)
    draw = ImageDraw.Draw(img)
    # orbit ring + satellites
    draw.ellipse([cx - r - 14, cy - r - 14, cx + r + 14, cy + r + 14],
                 outline=(90, 130, 175), width=2)
    for ang, col in ((35, GOLD), (205, TEAL), (315, RED)):
        import math
        a = math.radians(ang)
        sx = cx + (r + 14) * math.cos(a)
        sy = cy + (r + 14) * math.sin(a)
        draw.ellipse([sx - 6, sy - 6, sx + 6, sy + 6], fill=col)
    cap = "28 NOV 2026"
    draw.text(((W - draw.textlength(cap, font=F_TAG)) / 2, cy + r + 30),
              cap, font=F_TAG, fill=GOLD)

    # story panels radiating around the globe
    px, pw, ph = 24, 306, 162
    rx = W - 24 - pw
    stories = [
        # left column
        (px, 126, "AFGHANISTAN", RED,
         "School blast kills 7–10 in Kunar",
         "Blast beside a middle school; ~97–110 injured."),
        (px, 300, "UKRAINE WAR", TEAL,
         "Russia claims record 1,246 drones downed",
         "400+ bound for Moscow; Kyiv proposes a Black Sea ceasefire."),
        (px, 474, "SAUDI ARABIA", GOLD,
         "Houthi missile aimed at Riyadh intercepted",
         "Third weapon fired at the kingdom in 72 hours."),
        # right column
        (rx, 126, "GAZA", RED,
         "Israeli strike kills two MSF staff",
         "Outside a Gaza City clinic; 17 MSF staff killed in Gaza so far."),
        (rx, 300, "TAIWAN", TEAL,
         "Local elections and nuclear referendum",
         "22 cities and counties vote; China sends 33 warplanes, 8 warships."),
        (rx, 474, "AUSTRALIA", GOLD,
         "Conservatives sweep Victoria",
         "Landslide ends 12 years of Labor rule in the state."),
    ]
    for (x, y, tag, col, head, body) in stories:
        panel(draw, x, y, pw, ph, tag, col, head, body)

    # lead banner below the globe
    ly = 652
    draw.rounded_rectangle([24, ly, W - 24, ly + 96], radius=14,
                           fill=(64, 18, 20), outline=RED, width=2)
    draw.text((44, ly + 12), "LEAD  •  US–IRAN GULF SHOWDOWN",
              font=F_LEAD_HEAD, fill=(255, 214, 120))
    lead = ("US aircraft disable a ship trying to breach the naval blockade "
            "on Iranian ports; Iran vows to defy the Hormuz blockade as "
            "Tehran reports a mine strike in the strait.")
    ll = wrap(draw, lead, F_LEAD_BODY, W - 88)
    yy = ly + 48
    for ln in ll[:2]:
        draw.text((44, yy), ln, font=F_LEAD_BODY, fill=INK)
        yy += 24

    # bottom ticker
    ty = 768
    draw.text((24, ty), "ALSO TODAY", font=F_TICK_TAG, fill=GOLD)
    draw.line([(24, ty + 28), (W - 24, ty + 28)], fill=PANEL_EDGE, width=1)
    ticker = [
        "Germany passes a record €556bn 2027 budget, with €210.4bn in new borrowing",
        "Kenya cult leader Paul Mackenzie guilty over 123 followers who fasted to death",
        "Peru Air Force helicopter crashes in the VRAEM valley during a rescue, 8 killed",
        "Thanksgiving storm leaves 600,000 without power; United Fidelity Bank collapses — biggest US bank failure in two years",
        "Migrant boat tragedy off Spain's Canary Islands leaves at least 8 dead",
    ]
    yy = ty + 40
    for item in ticker:
        draw.text((24, yy), "•  ", font=F_TICK, fill=GOLD)
        lines = wrap(draw, item, F_TICK, W - 70)
        for ln in lines[:2]:
            draw.text((44, yy), ln, font=F_TICK, fill=INK)
            yy += 23
        yy += 4

    # footer
    fy = H - 34
    foot = "Six stories around the globe  •  Figures as reported on 28 November 2026"
    draw.text(((W - draw.textlength(foot, font=F_FOOT)) / 2, fy),
              foot, font=F_FOOT, fill=MUTED)
    return img


def main():
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not outdir:
        print("error: MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        raise SystemExit(1)
    os.makedirs(outdir, exist_ok=True)
    img = render()
    path = os.path.join(outdir, "entry.png")
    img.save(path, optimize=True)
    print("wrote", path, img.size)


if __name__ == "__main__":
    main()
