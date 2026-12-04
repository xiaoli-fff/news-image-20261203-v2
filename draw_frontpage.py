#!/usr/bin/env python3
"""Render the news-image-20261203 v2 front page: one 1024x1024 PNG.

One page summing up Thursday 3 December 2026, rebuilt from scratch for
v2: every story below was checked against reporting first published on
3 December 2026 (Reuters, AP, AFP, BBC, FIBA, RNZ and same-day briefs).
v2 fixes v1's lead: Warren Buffett died on Tuesday 1 December, not on
the 3rd, so the lead is now the day's own biggest story, the Russian
missile strike on a Kyiv shopping mall. The map carries 10 numbered
pins (v1 had 8), the title is a spec sheet naming the three biggest
stories, and two single-aggregator claims are marked hollow.

Layout: lead obituary replaced by a strike report, schematic world map
with 10 pins, a UTC timeline with eight ticks, and 39 dated grid
stories across 10 regions (40 stories total). Deterministic: no clock
reads, no network, no randomness; the date and every story are
hardcoded below.
"""

import hashlib
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
OUT = HERE / "entry.png"

W, H = 1024, 1024
MARGIN = 24

PAPER = (250, 248, 242)
INK = (24, 24, 24)
MUTED = (110, 108, 100)
RULE = (200, 196, 186)
RED = (178, 34, 34)
GOLD = (212, 160, 60)
NAVY = (31, 58, 95)
DUSK = (38, 48, 74)
SKY = (214, 228, 238)
LAND = (226, 222, 210)
SEA = (238, 242, 245)
CHIP_BG = (240, 234, 222)

REGION_COLORS = {
    "Middle East": (178, 34, 34),
    "Europe": (31, 58, 95),
    "East Asia": (34, 120, 90),
    "South Asia": (200, 110, 20),
    "USA": (90, 60, 140),
    "Latin America": (20, 130, 140),
    "Africa": (160, 90, 30),
    "Oceania": (20, 110, 170),
    "Tech": (70, 70, 70),
    "Sport": (140, 30, 90),
}

FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


F_TITLE = font(FONT_BOLD, 34)
F_HEAD = font(FONT_BOLD, 13)
F_SUB = font(FONT_REG, 12)
F_DATE = font(FONT_BOLD, 12)
F_LEAD = font(FONT_BOLD, 30)
F_DECK = font(FONT_REG, 13)
F_CHIP = font(FONT_BOLD, 11)
F_SEC = font(FONT_BOLD, 12)
F_KEY = font(FONT_REG, 11)
F_TICK = font(FONT_BOLD, 10)
F_TIME = font(FONT_BOLD, 11)
F_STORY = font(FONT_REG, 11)
F_FOOT = font(FONT_REG, 10)

# (region, hh:mm UTC, trust 2=confirmed by 2+ wires, 1=one source,
#  0=single-aggregator claim, headline) — all first reported 3 Dec 2026.
STORIES = [
    ("Middle East", "07:20", 2, "US general: 500 troops for Gaza force"),
    ("Middle East", "10:50", 1, "Houthi missile debris hits Riyadh"),
    ("Middle East", "13:15", 1, "UN accuses Israel of war crimes"),
    ("Middle East", "16:40", 1, "Bennett ultimatum stalls coalition talks"),
    ("Europe", "08:30", 2, "Germany summons Russian envoy"),
    ("Europe", "11:00", 2, "Rubio warns Ukraine war may spread"),
    ("Europe", "14:20", 1, "Denmark signs nuclear pact with France"),
    ("Europe", "17:50", 1, "Norway ousts Nobel Peace Prize chair"),
    ("East Asia", "01:30", 2, "Kim wraps up state visit to China"),
    ("East Asia", "03:45", 1, "China flies patrols amid Japan tensions"),
    ("East Asia", "08:15", 1, "China moves to regulate human-robot ties"),
    ("East Asia", "12:30", 0, "Pentagon: China tested space weapons"),
    ("South Asia", "04:00", 2, "India clears bills to expand parliament"),
    ("South Asia", "05:30", 1, "India GST collections surge 27%"),
    ("South Asia", "09:45", 1, "French woman killed by elephant in Assam"),
    ("South Asia", "11:30", 2, "Nepal declares 3,915 flood missing dead"),
    ("USA", "13:00", 2, "Epstein files bill lands on Trump's desk"),
    ("USA", "15:00", 2, "Huang admits Nvidia chips reached China"),
    ("USA", "19:00", 1, "Delta grounded again by router fault"),
    ("USA", "20:00", 1, "Largest wildlife crossing opens in LA"),
    ("Latin America", "14:10", 1, "Bolivia ex-army chief guilty of uprising"),
    ("Latin America", "17:05", 1, "Paraguay charges Ocampos in Ueno scandal"),
    ("Latin America", "18:35", 0, "Milei aide plans city for 30,000 in Uruguay"),
    ("Latin America", "20:50", 1, "Gonzalez ends exile, returns to Caracas"),
    ("Africa", "02:00", 1, "UN warns of famine in Sudan, Somalia"),
    ("Africa", "06:00", 1, "UAE quits US-led Sudan peace group"),
    ("Africa", "10:15", 1, "Botswana probes deaths of 40+ elephants"),
    ("Africa", "12:45", 1, "Record migrants reach Canary Islands"),
    ("Oceania", "00:20", 1, "PNG rejects Bougainville independence bid"),
    ("Oceania", "03:20", 1, "NZ pledges $20m for El Nino drought aid"),
    ("Oceania", "06:49", 2, "Samoa, Fiji reach Oceania U15 semis"),
    ("Oceania", "09:30", 1, "Solomon Islands unveils free schooling"),
    ("Tech", "10:30", 2, "Bitcoin dives 14% to two-year low"),
    ("Tech", "05:00", 2, "Big Tech urges encryption upgrade"),
    ("Tech", "13:30", 2, "AI accord signers meet US officials"),
    ("Tech", "16:20", 1, "Alibaba shaped Nvidia guardrails: panel"),
    ("Sport", "04:00", 2, "Kentucky stuns No. 2 Virginia 76-73"),
    ("Sport", "11:00", 1, "Backstroke world records fall twice"),
    ("Sport", "14:00", 1, "Australia recall Cummins, Smith"),
]

# (lon, lat, name, one-line key) — 10 pins for the 10 places to watch.
# PIN_DX/DY nudge a pin off its true spot so close neighbours do not
# overlap (Kathmandu sits almost on top of New Delhi on this projection).
PIN_OFFSETS = {6: (18, 14)}
PINS = [
    (30.5, 50.5, "Kyiv", "mall strike, 4 killed"),
    (34.5, 31.5, "Gaza", "500 troops in 60 days"),
    (46.7, 24.6, "Riyadh", "missile debris falls"),
    (116.4, 39.9, "Beijing", "Kim ends state visit"),
    (77.2, 28.6, "New Delhi", "parliament grows to 850"),
    (85.3, 27.7, "Kathmandu", "flood toll reaches 5,366"),
    (-66.9, 10.5, "Caracas", "Gonzalez comes home"),
    (-77.0, 38.9, "Washington", "Huang grilled on chips"),
    (-118.2, 34.1, "Los Angeles", "wildlife bridge opens"),
    (147.1, -9.5, "Port Moresby", "Bougainville bid fails"),
]

# (hh:mm UTC, label) — eight ticks across the day
TICKS = [
    ("00:20", "PNG vote"),
    ("03:20", "NZ aid"),
    ("07:20", "Gaza force"),
    ("10:30", "Bitcoin -14%"),
    ("13:00", "Epstein bill"),
    ("15:00", "Huang hearing"),
    ("17:50", "Nobel chair out"),
    ("20:50", "Gonzalez home"),
]

CHIPS = ["4 KILLED", "3RD DAY OF DAYLIGHT STRIKES", "OBOLON, KYIV"]


def fit(draw, text, fnt, width):
    """Shorten text with an ellipsis so it fits width in pixels."""
    if draw.textlength(text, font=fnt) <= width:
        return text
    while text and draw.textlength(text + "...", font=fnt) > width:
        text = text[:-1]
    return text + "..."


def trust_mark(draw, cx, cy, level, r=5):
    """Drawn trust mark: filled / half-filled / hollow circle."""
    if level == 2:
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=INK)
    elif level == 1:
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=INK, width=1)
        draw.pieslice([cx - r, cy - r, cx + r, cy + r], 90, 270, fill=INK)
    else:
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=INK, width=1)


def pictogram(draw, cx, cy, kind, color):
    """Small geometric pictogram, one shape per story index."""
    s = 5
    if kind == 0:  # four-point star
        draw.polygon([(cx, cy - s), (cx + 2, cy - 2), (cx + s, cy),
                      (cx + 2, cy + 2), (cx, cy + s), (cx - 2, cy + 2),
                      (cx - s, cy), (cx - 2, cy - 2)], fill=color)
    elif kind == 1:  # triangle
        draw.polygon([(cx, cy - s), (cx + s, cy + s), (cx - s, cy + s)], fill=color)
    elif kind == 2:  # diamond
        draw.polygon([(cx, cy - s), (cx + s, cy), (cx, cy + s), (cx - s, cy)], fill=color)
    elif kind == 3:  # square
        draw.rectangle([cx - s, cy - s, cx + s, cy + s], fill=color)
    else:  # ring
        draw.ellipse([cx - s, cy - s, cx + s, cy + s], outline=color, width=2)


def draw_pin(draw, px, py, number, r=11, text_dy=-7, rim=True):
    """Red numbered pin; map pins get a paper-white rim, key pins do not."""
    if rim:
        draw.ellipse([px - r, py - r, px + r, py + r], fill=RED,
                     outline=PAPER, width=2)
    else:
        draw.ellipse([px - r, py - r, px + r, py + r], fill=RED)
    label = str(number)
    lw = draw.textlength(label, font=F_TICK)
    draw.text((px - lw / 2, py + text_dy), label, font=F_TICK,
              fill=(255, 255, 255))

def story_cell(draw, x, y, index, story, col_w):
    """One grid row: pictogram, trust mark, time, headline, region tag."""
    region, t, trust, headline = story
    color = REGION_COLORS[region]
    pictogram(draw, x + 6, y + 8, index % 5, color)
    trust_mark(draw, x + 22, y + 8, trust)
    draw.text((x + 32, y), t, font=F_TIME, fill=INK)
    head_w = col_w - 126
    head = fit(draw, headline, F_STORY, head_w)
    draw.text((x + 72, y), head, font=F_STORY, fill=INK)
    draw.text((x + col_w - 48, y), region.split()[0][:4].upper(),
              font=F_TICK, fill=MUTED)


def section_title(draw, x, y, text):
    draw.text((x, y), text, font=F_SEC, fill=RED)
    draw.line([(x, y + 18), (W - MARGIN, y + 18)], fill=RULE, width=1)


def header(draw):
    draw.text((MARGIN, 14), "THE WORLD IN ONE PAGE", font=F_TITLE, fill=INK)
    date = "THURSDAY, 3 DECEMBER 2026"
    dw = draw.textlength(date, font=F_DATE)
    draw.text((W - MARGIN - dw, 26), date, font=F_DATE, fill=INK)
    draw.line([(MARGIN, 58), (W - MARGIN, 58)], fill=INK, width=2)
    spec = ("KYIV MALL HIT  ·  HUANG GRILLED  ·  BITCOIN -14%  —  "
            "40 STORIES  ·  10 REGIONS")
    draw.text((MARGIN, 64), spec, font=F_SUB, fill=MUTED)


def lead(draw):
    y0 = 92
    draw.text((MARGIN, y0), "LEAD STORY  ·  UKRAINE", font=F_HEAD, fill=RED)
    draw.text((MARGIN, y0 + 20), "Missile hits Kyiv", font=F_LEAD, fill=INK)
    draw.text((MARGIN, y0 + 52), "shopping mall", font=F_LEAD, fill=INK)
    deck = ("A Russian missile strikes the Oasis centre in Obolon,\n"
            "killing four on the third straight day of daylight\n"
            "attacks on the capital; Germany summons Moscow's\n"
            "envoy after its embassy is damaged.")
    draw.multiline_text((MARGIN, y0 + 96), deck, font=F_DECK, fill=INK, spacing=4)
    cx = MARGIN
    for chip in CHIPS:
        w = draw.textlength(chip, font=F_CHIP) + 18
        draw.rounded_rectangle([cx, y0 + 168, cx + w, y0 + 192],
                               radius=11, fill=CHIP_BG, outline=RULE)
        draw.text((cx + 9, y0 + 174), chip, font=F_CHIP, fill=INK)
        cx += w + 10
    # illustration: dusk over Obolon, missile trail, rescue lights
    lead_art(draw, 616, y0, 1000, y0 + 200)
    draw.text((616 + 4, y0 + 200 - 16), "OBOLON, KYIV", font=F_TICK,
              fill=(235, 235, 235))


def lead_art(draw, ix0, iy0, ix1, iy1):
    """Draw the lead illustration: dusk sky, mall block, missile trail."""
    draw.rectangle([ix0, iy0, ix1, iy1], fill=DUSK, outline=RULE)
    draw.ellipse([ix1 - 96, iy0 + 16, ix1 - 36, iy0 + 76], fill=GOLD)
    base = iy1 - 14
    # skyline blocks left of the mall
    for bx, bw, bh in [(ix0 + 12, 34, 84), (ix0 + 52, 28, 108),
                       (ix0 + 86, 40, 70)]:
        draw.rectangle([bx, base - bh, bx + bw, base], fill=NAVY)
        for wx in range(bx + 5, bx + bw - 5, 12):
            for wy in range(base - bh + 8, base - 8, 16):
                draw.rectangle([wx, wy, wx + 4, wy + 6], fill=GOLD)
    # the mall: wide block with a jagged, broken roofline
    mx0, mx1 = ix0 + 140, ix1 - 12
    roof = [(mx0, base - 64), (mx0 + 30, base - 64), (mx0 + 44, base - 78),
            (mx0 + 66, base - 58), (mx0 + 96, base - 72), (mx0 + 128, base - 60),
            (mx0 + 160, base - 70), (mx1, base - 62), (mx1, base), (mx0, base)]
    draw.polygon(roof, fill=(120, 118, 110))
    for wx in range(mx0 + 10, mx1 - 10, 18):
        draw.rectangle([wx, base - 44, wx + 8, base - 30], fill=GOLD)
    # missile trail: red line down to the broken roof (stays in the box)
    draw.line([(ix1 - 30, iy0 + 8), (ix1 - 52, iy0 + 100)], fill=RED, width=3)
    draw.ellipse([ix1 - 58, iy0 + 96, ix1 - 46, iy0 + 108], fill=RED)
    # rescue lights along the base
    for lx in range(mx0 + 8, mx1 - 8, 26):
        draw.rectangle([lx, base - 6, lx + 10, base - 2], fill=RED)
        draw.rectangle([lx + 12, base - 6, lx + 16, base - 2],
                       fill=(255, 255, 255))


def project(lon, lat, x0, y0, x1, y1):
    """Equirectangular projection into the map box."""
    x = x0 + (lon + 180.0) / 360.0 * (x1 - x0)
    y = y0 + (75.0 - lat) / 135.0 * (y1 - y0)
    return x, y


def world_map(draw):
    y0 = 300
    section_title(draw, MARGIN, y0, "THE WORLD AT A GLANCE  —  10 PLACES TO WATCH")
    mx0, my0, mx1, my1 = MARGIN, y0 + 26, 700, y0 + 196
    draw.rectangle([mx0, my0, mx1, my1], fill=SEA, outline=RULE)
    # abstract landmasses: a few soft blobs, no real coastline
    for cx, cy, rx, ry in [(150, 400, 90, 34), (300, 385, 110, 42),
                           (470, 400, 120, 40), (600, 430, 80, 30),
                           (210, 460, 70, 24), (520, 460, 90, 26)]:
        draw.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=LAND)
    for gy in (my0 + 42, my0 + 84, my0 + 126):
        draw.line([(mx0, gy), (mx1, gy)], fill=(224, 230, 234), width=1)
    for i, (lon, lat, name, _note) in enumerate(PINS, start=1):
        px, py = project(lon, lat, mx0 + 8, my0 + 8, mx1 - 8, my1 - 8)
        dx, dy = PIN_OFFSETS.get(i, (0, 0))
        draw_pin(draw, px + dx, py + dy, i)
    kx = 716
    draw.text((kx, y0 + 26), "WHERE THE PINS SIT", font=F_HEAD, fill=INK)
    for i, (_lon, _lat, name, note) in enumerate(PINS, start=1):
        yy = y0 + 44 + (i - 1) * 16
        draw_pin(draw, kx + 6, yy + 7, i, r=6, text_dy=-5, rim=False)
        draw.text((kx + 20, yy), "%s — %s" % (name, note), font=F_KEY, fill=INK)


def timeline(draw):
    y0 = 512
    section_title(draw, MARGIN, y0, "3 DECEMBER 2026  —  UTC TIMELINE")
    x0, x1, yline = MARGIN + 16, W - MARGIN - 16, y0 + 52
    draw.line([(x0, yline), (x1, yline)], fill=INK, width=2)
    for hour in range(0, 25, 3):
        x = x0 + hour / 24.0 * (x1 - x0)
        draw.line([(x, yline - 5), (x, yline + 5)], fill=INK, width=1)
        lab = "%02d:00" % hour
        lw = draw.textlength(lab, font=F_TICK)
        draw.text((x - lw / 2, yline + 10), lab, font=F_TICK, fill=MUTED)
    for t, lab in TICKS:
        hh, mm = t.split(":")
        frac = (int(hh) + int(mm) / 60.0) / 24.0
        x = x0 + frac * (x1 - x0)
        draw.ellipse([x - 5, yline - 5, x + 5, yline + 5], fill=RED)
        lw = draw.textlength(lab, font=F_TICK)
        draw.text((x - lw / 2, yline - 24), lab, font=F_TICK, fill=INK)


def grid(draw):
    y0 = 592
    section_title(draw, MARGIN, y0, "39 MORE STORIES  —  10 REGIONS, EVERY ONE DATED")
    cols = [MARGIN, 352, 680]
    col_w = 312
    row_h = 27
    for i, story in enumerate(STORIES):
        col = i % 3
        row = i // 3
        x = cols[col]
        y = y0 + 28 + row * row_h
        story_cell(draw, x, y, i, story, col_w)


def footer(draw):
    y0 = 962
    draw.line([(MARGIN, y0), (W - MARGIN, y0)], fill=INK, width=2)
    y = y0 + 10
    draw.text((MARGIN, y), "HOW TO READ THE MARKS:", font=F_HEAD, fill=INK)
    lx = MARGIN + 212
    for level, label in [(2, "confirmed by 2+ wires"),
                         (1, "one source"),
                         (0, "single-source claim")]:
        trust_mark(draw, lx + 6, y + 7, level)
        draw.text((lx + 16, y), label, font=F_FOOT, fill=INK)
        lx += 16 + draw.textlength(label, font=F_FOOT) + 14
    draw.text((MARGIN, y + 22),
              "Sources: Reuters · AP · AFP · BBC · FIBA · RNZ  —  The World in One Page · 3 Dec 2026",
              font=F_FOOT, fill=MUTED)
    draw.text((MARGIN, y + 40),
              "All 40 stories first reported 3 December 2026. Hollow marks are claims from one aggregator only.",
              font=F_FOOT, fill=MUTED)


def render():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    header(draw)
    lead(draw)
    world_map(draw)
    timeline(draw)
    grid(draw)
    footer(draw)
    return img


def main():
    img = render()
    img.save(OUT, format="PNG")
    digest = hashlib.sha256(OUT.read_bytes()).hexdigest()
    print("wrote %s (%d bytes, sha256 %s)" % (OUT, OUT.stat().st_size, digest))


if __name__ == "__main__":
    main()
