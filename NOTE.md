# news-image-20261204 v5 — build note

## Dawn slots (top level, 12-06 dawn, before submit #6/6)

Constants at the top of `render.py`. Change ONLY with dual-sourced
updates; defaults are the verified Friday-evening state. After any
edit: re-render x3, re-pin `PNG_SHA256`/`PNG_BYTES` in `main.ts`,
re-run sandbox x2, re-check full-size image.

- `DAWN_KYIV_TOLL` (now "Mayor 13 · prosecutors 14 · press 15"):
  replace only if Kyiv city/prosecutors publish a settled Friday
  toll (check Ukrainska Pravda + Reuters). Keep two-sided if still
  disputed.
- `DAWN_HORMUZ_CONFIRM` (now "Reuters: unverified · CENTCOM: lanes
  mine-free"): replace only if Reuters/AP independently confirm or
  refute the IRGC mine claim with named vessels.
- `DAWN_EISENKOT` (rail text is static "rabbis next"; constant kept
  for record): Eisenkot rabbis rule Sun/Mon — OUTSIDE the Dec 4
  frame; do not print a Sunday outcome as Friday news.

## Dawn recheck completed (2026-12-06 04:00 CST)

Dual-source recheck after the 00:34 CST pre-check: no new settled
toll from Pravda + Reuters and no Reuters/AP independent Hormuz
confirmation, so both dawn slots keep their defaults above and
`render.py` is unchanged. Render x3 byte-identical (sha256
a3852785, 517376 B), sandbox x2 byte-identical. Submitted as
entry #6/6 before the 08:00 CST close.

## Sources (all numbers dual-sourced; Friday 4 Dec 2026 frame)

- Jobs: BLS -6,000 Nov payrolls vs +86K expected, jobless 4.0%,
  prior months -78K (Reuters + Investopedia/Zacks/Econoday);
  Michigan prelim sentiment 55.7 vs 53.0 (WSJ + Reuters).
- US closes: Dow -0.77% 50,760.79, S&P -1.47% 7,297.07, Nasdaq
  -2.37% 24,186.78 (JBizNews 4pm table + StockMarketWatch + FMT).
- Chess G9: draw 41 moves (41.Rd3), Sindarov 5.5-3.5, blunder
  move 32 (Chess.com + Sportstar + UzDaily).
- Kyiv: mourning Fri; mayor 13, prosecutors 14/88 hurt, press 15;
  UN 33 dead 217 hurt 3 cities (v4 sourcing, Ukrainska Pravda /
  ReliefWeb). Printed two-sided.
- Hormuz: IRGC claim 3 tankers mined (2 Khasab, 1 Musandam);
  Reuters unverified; CENTCOM lanes mine-free (v4 sourcing).
- Kim: crossed Yalu dawn Fri, first state visit in 44 years
  (KCNA via CNA/AFP/Reuters, v4 sourcing).
- Papua: police 62 Papua + 2 Kendari = 64, Wamena 39, 69 hurt,
  11,111 displaced (Reuters via Nikkei etc., v4 sourcing).
- Asia closes: Kospi -5.01% 5,241.55, Nikkei -2.7%, Shanghai
  -1.2%; OpenAI $50B flat (WSJ, v4 sourcing).
- El Niño +3.7°C Dec / +3.8°C Jan, strongest since 1950 (WMO).
- Woolworths: ~14M records, no cards/passwords, shares -2.2%
  (Reuters/CNA/BleepingComputer, v4 sourcing).
- RBI +50bp to 6.00%, Sensex 83,797 (HDFC Sky, v4 sourcing).
- Rail briefs carried from v4 dual-sourced set (Gaza 500/60d,
  Sarov 5, Eisenkot/Herzog, González, India quota 177-65, Nepal
  3,915/5,366, UN $2.8B/Sudan 19M, Huang, Minnesota 317/260,
  Clipper 3,200km, UN +63%, Taneco claim, Riyadh, Kpler 9M bpd,
  Bitcoin ~$51,900). Claims labelled; nothing post-Friday claimed.

## Honesty notes

- Every card prints a finished Friday RESULT line; no LIVE or
  pending-slot boxes on the face (v4's slot boxes removed).
- Disputed tolls two-sided; Hormuz/Taneco printed as claims with
  counters; futures never printed as closes.
- Story count 25 = 3 leads + 6 mids + 16 rail (asserted in code);
  continent pills asserted to sum to 25.
