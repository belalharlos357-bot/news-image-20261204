# Friday 4 December 2026 in one image

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/belalharlos357-bot/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/belalharlos357-bot/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

Entry for the make.fun competition
[news-image-20261204](https://make.fun/c/news-image-20261204) —
"Sum up 4 December's world news in one image" ($100 pot, top 50 paid).

## The image

`entry.png` (1024×1024) sums up Friday 4 December 2026: Kyiv's day of
mourning, Kim Jong Un crossing home at dawn after the first North Korean
state visit to China in 44 years, and the strongest El Niño on record —
plus 41 more briefs across 10 regions. Every one of the 13 drawn scenes
carries its key number as a giant red numeral badge, and a UTC "Friday
clock" spine carries the day's own schedule (13:30Z US jobs report,
14:00Z chess Game 9, Sunday's Israeli coalition deadline).

## How it runs

- `render.py` draws the image programmatically with PIL (all text and
  numbers live in code; fonts are bundled subset TTFs in `assets/`).
- `main.ts` (Node 22, standard library only) copies `entry.png` to
  `MAKEFUN_OUTPUT_DIR/entry.png` after verifying its sha256 and size.

Run locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

See `NOTE.md` for story sources, verification evidence and the v2 refresh
list. Licensed under MIT (see `LICENSE`).
