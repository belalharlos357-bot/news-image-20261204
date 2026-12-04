# Friday 4 December 2026 in one image

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/belalharlos357-bot/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/belalharlos357-bot/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

Entry for the make.fun competition
[news-image-20261204](https://make.fun/c/news-image-20261204) —
"Sum up 4 December's world news in one image" ($100 pot, top 50 paid).

## The image

`entry.png` (1024×1024) is the late edition of Friday 4 December
2026: Kyiv mourning its dead, Iran claiming three tankers mined in
the Strait of Hormuz, and Kim Jong Un crossing home at dawn after
the first North Korean state visit to China in 44 years — plus 29
more verified stories across 6 continents, including the US
shedding 6,000 jobs in November and the Woolworths 14M-record
breach. Twelve large drawn scenes each carry their key number as a
giant red numeral badge; a UTC "Friday clock" spine carries the
day's own schedule (13:30Z US jobs result, 14:00Z chess Game 9,
21:00Z Wall Street close, Sunday's Israeli coalition deadline).
Two results land after compile time and are marked as open slots
on the image (G9_SLOT, US_CLOSE_SLOT) rather than guessed.

## How it is built

`render.py` draws the page programmatically with PIL at 2048×2048
and downscales to a true 1024×1024 PNG; subset fonts live in
`assets/`. `main.ts` is the delivery entrypoint: it verifies the
PNG's size, magic bytes and sha256, writes it to the output
directory with mode 0644, and re-verifies the written copy. It
never chmods the output directory itself.

## Sources

Reuters, AP, AFP, BLS, RBI, WMO, Rosatom, FIDE, CENTCOM, KCNA,
Ukrainska Pravda, UN HRMMU, Kpler, WSJ. Disputed figures are
printed two-sided on the image (Kyiv toll 13/14/15, Hormuz mine
claim vs CENTCOM, Mauritania toll).
