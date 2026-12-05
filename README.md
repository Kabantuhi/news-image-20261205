# The World in One Image — 5 December 2026

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/Kabantuhi/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/Kabantuhi/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

Entry for the make.fun bounty **[Sum up 5 December's world news in one image](https://make.fun/bounty/news-image-20261205)** ($100, 50 winners).

## What it is

A newspaper front page — **50 audited stories** from 3–5 December 2026 in a
single 1024×1024 image: one lead story (Kyiv hit for a third day, Germany
summons Russia's envoy and pledges IRIS-T missiles), 14 top stories, and
35 briefs. Every story carries its **source + status** (CONFIRMED /
REPORTED); every story also carries a **region + field tag**. Regions:
Europe 14, Asia 8, Middle East 8, US 7, Global 6, Americas 4, Africa 2.
Fields: War, Diplomacy, Politics, Economy, Tech, Science, Sport, Climate,
Crime, Incident, Disaster, Health, Culture, Society, Security, Aid, Energy,
Environment.

## How it runs

`main.py` is **standard library only**. It validates the pre-rendered
`entry.png` in this repo (PNG magic, IEND trailer, IHDR 1024×1024, color
type, ≤ 1 MiB) and copies it to `/output/entry.png`. No network, no
dependencies — two runs write identical bytes.

```sh
python3 main.py   # writes /output/entry.png
```

## Files

- `main.py` — stdlib-only entry point (validates + copies `entry.png`)
- `entry.png` — the rendered 1024×1024 front page (242,336 bytes)
- `.makefun/owner.json` — entry owner wallet

Made with [make.fun](https://make.fun/r/c45jj78w).
