# news-image-20261204 v1 — build note

## Verdict: SHIP

Format and facts verified; gap-by-gap stronger than the 1203 v6/v7 playbook
and than the live 1204 top 3 (below). Built 2026-12-04 ~00:40 UTC, i.e.
early on the day itself — scheduled Dec 4 events are honest previews
(see v2 refresh list).

## Differentiator (the memory point)

**The Friday clock.** A UTC timeline spine under the masthead carries the
day's own schedule — DAWN Kim crosses home · ALL DAY Kyiv flags half-mast ·
13:30 US jobs · 14:00 Chess Game 9 · SUN 6 DEC Eisenkot deadline — so the
date itself is the composition, answering judge criterion 1 ("names its
day with that day's specific events") before a single card is read. On top
of v7 geometry: 13 drawn scenes, each carrying its key number as a giant
red numeral badge inside the drawing; 44 stories, 10 regions; region pills
generated from data and asserted to sum to 44; honest date-check strip.

## Artifact

- `entry.png`: 1024×1024, JPEG bytes (q88), 330,680 bytes (≤1 MiB).
- sha256 `45b60a482bb9f1525ed5cd0f3bac60a5f1d2b8f7e8aa8fd389a3a7982e1bc124`
  (hard-coded self-check in `main.ts`).
- Rendered at 2048², downscaled to 1024²; zero text truncation/overlap
  (rail lines shrink-to-fit with an assertion; clock width asserted).
- 300×300 thumbnail checked: date, clock, badges and lead headlines read.

## Sandbox simulation (2026-12-04)

Read-only copy of the src tree, cwd=/, `MAKEFUN_OUTPUT_DIR` and
`MAKEFUN_BOT_DIR` set, `taskset -c 0`, `node main.ts` run twice:
both runs exit 0, both outputs sha256-identical to `entry.png`
(`45b60a48…`), output file mode 0644. No network used; Node stdlib only.

## Stories, sources, dates (44)

Leads:
1. Kyiv mourns Fri Dec 4 — 13 killed in capital Dec 2–3; Thu drone hit
   Obolon mall, 4 dead, 31 hurt (Klitschko/Reuters/Al Jazeera, Dec 3).
2. Kim crosses home at dawn Fri Dec 4 (KCNA via Reuters); first N. Korean
   state visit to China since 1982; Tianjin port tour Thu Dec 3.
3. Strongest El Niño since 1950 (WMO, Thu Dec 3): Dec +3.7°C, Jan +3.8°C,
   near-100% through Mar 2027; Nov first >2°C month (Copernicus/AFP).

Mids (all Thu Dec 3 unless marked):
4. Huang Senate grilling 3 hrs, smuggling conceded (Reuters/WSJ).
5. India quota bills 177–65 Rajya Sabha; 850 seats, 33% women (Hindu/TOI).
6. Gaza force 500 troops/60 days, Rafah base (Reuters/JPost).
7. Eisenkot: 6 Bennett MPs break ranks; bloc 48/120, Sun Dec 6 deadline
   (Reuters).
8. Papua ≥38 dead, 80 hurt, 9,172 displaced (Amnesty/ministry; toll
   disputed, local media 53+ — printed as minimum).
9. Nepal declares 3,915 missing dead; toll 5,366 (NDRRMA via AFP/Hindu).
10. Horn of Africa $2.8B gap; Sudan 19M+ acute hunger (UN News/AP).
11. Europa Clipper 3,200 km Earth pass Thu 20:14Z, 9 instruments on (AP).
12. Chess: Sindarov leads 5–3, G8 drawn 41 moves Thu; Game 9 Fri Dec 4
    14:00Z preview (Chess.com/TOI).
13. Hormuz: 5 tankers hit mines Dec 1–2 (Iran claim, unverified); Brent
    $96.20 Wed → $92.94 Thu (Reuters/Kpler).

Rail (31): Spain 186 seats + overseas count from Dec 4 (LSE); Turkey M5.5
Çorum (AFAD); Aleutians M5.7, no tsunami (USGS/NTWC — corrects a rival's
"tsunami warning" title); Epstein Files II 419–4/unanimous; UAE quits
Sudan Quad; González home after 27 months (arrival unconfirmed at build
time, phrased as flew home Thu); Canada 2030 miss conceded; EU-Meta DSA
preliminary breach, 6% fine exposure; 3,302 billionaires/$19.7T (UBS);
Mauritania 224 feared dead vs IOM far fewer (both printed); Thu closes
S&P +0.06%/Dow −0.20%/Nasdaq +0.34%; gold $3,763; Bitcoin ~$51.5k −13.7%
after NSA post-quantum advisory; TODAY 13:30Z jobs preview (+90K
consensus, no result); ISM services 55.8; Fed Dec 9; Nobel chair dropped
first time in 125 yrs; Vatican 192-pp report, ~24,000 reports; Hasina
postpones return; ex-Assad aide to French judges (roundup, phrased
"alleged"); Anthropic India lab early 2027 (roundup); ADB $350M
Bangladesh (roundup); Ladakh 8 hill councils (roundup); Kyiv Opera dark,
bassist Melnyk 80 killed; Heroiv Dnipra metro shut, 15,000+ homes dark;
Sánchez resigns as PSOE leader; Israel authorised 4,000 foreign troops;
Hormuz flows ~9M vs 23.3M bpd (Kpler); 49M more face acute hunger
(UN agencies); November first >2°C month (Copernicus); Saudi downed 2
missiles + 6 drones Tue (Reuters).

## Region reconciliation (asserted in code, sums to 44)

Europe & Ukraine 7 · Middle East 7 · Economy & Tech 7 · South Asia 6 ·
North America 4 · Climate & Science 4 · E/SE Asia–Pacific 3 · Africa 3 ·
Sport & Culture 2 · Latin America 1 = 44. Every story assigned to exactly
one region; pills on the image are generated from this table.

## Gap-by-gap vs live 1204 top 3 (board pulled 00:17 UTC, 91 entries)

- r1 dennis-design (976841, 10 big cards): body text visibly clipped by a
  rule line (overflow bug); no map, no timeline; 10 stories. Ours: 44
  stories, asserted zero truncation, map + clock.
- r2 mellow-stork (975120, 8 cards): Kyiv "5 killed, 19 in hospital"
  mismatches sources (4 at mall, 31 hurt); cites unverified Nikkei/Kospi
  moves. Ours: every number sourced above.
- r3 silver-tapir (972522, 6 cards): thin breadth, Kyiv "kills four" only.
  Ours: 10 regions, both Dec 2–3 Kyiv totals reconciled.
- Shared rival weaknesses beaten: 6–10 stories only, stale Dec 1–2 items
  framed as current (r50 Hormuz), no Dec 4 clock, no date-check strip.

## Gap-by-gap vs 1203 v6/v7 playbook

Kept: 13 drawn scenes (3 leads ~92px + 10 mids ~62px), in-scene red
numeral badges, giant type, ≤2-line bodies, news-number strip, continent
map with pins, region pills asserted to sum, date-check strip, JPEG q88,
2048²→1024². Added for 1204: the Friday-clock spine (v7 had a timeline
element; here it is the primary date-naming device and sits directly under
the masthead), v3 story discipline (every story = number + named object +
consequence + date/source), and explicit preview labelling for the two
scheduled Dec 4 events. File 331 KB sits in the proven 160–340 KB band.

## v2 refresh list (after Dec 4 daytime UTC)

- US November payrolls actual (13:30Z) + market reaction — replace preview.
- Chess Game 9 result (14:00Z) and new match score.
- Kim's Pyongyang arrival details; González landing/reception in Caracas.
- Eisenkot confidence-vote moves before Sun Dec 6 deadline.
- Spain final seat counts after CERA overseas count.
- Any new Kyiv strikes Dec 4; Papua toll updates.

## Recommended submission title

"FRIDAY 4 DEC — Kyiv mourns, Kim home at dawn, record El Niño +3.7°C"

## Bundle notes for top level

- `main.ts` and `render.py` authored fresh this session (no 1203 code
  copied; only subset font TTFs reused from 1203 assets, which is
  permitted — fonts are not code authorship).
- README carries 3 make.fun badges + competition link; swap in live
  rank/reward badges at upload time if the bundle gate wants the live
  variants.
- Muse usage rows still need attaching by top level at bundle time
  (--muse-usage), per standing submission procedure.
