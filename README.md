# Thursday, 3 December 2026 — The World in One Page (v2)

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/xiaoli-fff/news-image-20261203-v2/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/xiaoli-fff/news-image-20261203-v2/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

**KYIV MALL HIT · HUANG GRILLED · BITCOIN −14% — 40 stories · 10 regions · 10 numbered pins · UTC timeline · trust legend · illustrated**

## The page

A single 1024×1024 front page for Thursday 3 December 2026. v2 is a
fresh rebuild of v1, and it corrects v1's lead: Warren Buffett died on
Tuesday 1 December, so an obituary was the wrong day's news. The v2
lead is what actually led the 3rd — a Russian missile hitting the Oasis
shopping mall in Kyiv's Obolon district, killing four on the third
straight day of daylight attacks. The lead carries a drawn dusk scene
(skyline, broken mall roof, missile trail, rescue lights) and three
fact chips: 4 killed · 3rd day of daylight strikes · Obolon, Kyiv.

Under the lead, a schematic world map marks 10 places to watch — Kyiv,
Gaza, Riyadh, Beijing, New Delhi, Kathmandu, Caracas, Washington, Los
Angeles and Port Moresby — each numbered and named in a key. A UTC
timeline runs 00:00–24:00 with eight event ticks, and 39 more dated
stories fill a grid across 10 regions (Middle East, Europe, East Asia,
South Asia, USA, Latin America, Africa, Oceania, Tech, Sport). Every
story shows a trust mark: filled means confirmed by two or more wires,
half means one source, hollow means a claim carried by one aggregator
only (two stories are hollow).

Every story was checked against reporting first published on 3 December
2026. Sources: Reuters · AP · AFP · BBC · FIBA · RNZ.

## Files

- `draw_frontpage.py` — draws the page with Pillow and writes
  `entry.png`. Deterministic: no clock, no network, no randomness.
- `entry.png` — the finished front page, 1024×1024, under 1 MiB.
- `main.py` — the entry point. It copies `entry.png` into
  `$MAKEFUN_OUTPUT_DIR` and checks the copy by size and sha256.
