# The World in One Page — Thursday, 3 December 2026 (v2)

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/xiaoli-fff/news-image-20261203-v2/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/xiaoli-fff/news-image-20261203-v2/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

**KYIV MALL HIT · HUANG GRILLED · BITCOIN −14% — 40 stories · 10 regions · world map + 10 numbered pins · UTC timeline · trust legend · illustrated**

## What is on the page

One 1024×1024 front page summing up 3 December 2026's world news in a
single image. v2 rebuilds v1 from scratch: every story was checked
against reporting first published on 3 December 2026, and the lead is
fixed — Warren Buffett died on Tuesday 1 December, not on the 3rd, so
v1's obituary lead was the wrong day's news. The v2 lead is the day's
own biggest story: a Russian missile strike on the Oasis shopping mall
in Kyiv's Obolon district, killing four on the third straight day of
daylight attacks, with a drawn dusk illustration (skyline, broken mall
roof, missile trail, rescue lights) and three fact chips: 4 killed, 3rd
day of daylight strikes, Obolon, Kyiv.

Below the lead, a schematic world map carries 10 numbered pins marking
key story locations — Kyiv, Gaza, Riyadh, Beijing, New Delhi,
Kathmandu, Caracas, Washington, Los Angeles and Port Moresby — with a
key naming each place. A UTC timeline strip runs the whole day from
00:00 to 24:00 with eight event ticks. Then 39 dated grid stories span
10 regions (Middle East, Europe, East Asia, South Asia, USA, Latin
America, Africa, Oceania, Tech, Sport). Every story carries a trust
mark: filled = confirmed by two or more wires, half = one source,
hollow = a claim carried by one aggregator only (two stories).

## How it is built

`draw_frontpage.py` draws the page with Pillow (deterministic: no clock,
no network, no randomness) and writes `entry.png`. `main.py` copies
`entry.png` to `$MAKEFUN_OUTPUT_DIR` and verifies the copy byte-for-byte
by sha256.

## Sources

Reuters · AP · AFP · BBC · FIBA · RNZ — all 40 stories first reported
3 December 2026.
