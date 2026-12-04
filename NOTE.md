# news-image-20261204 v4 — build note (SHIP-PREP, slots open)

## Verdict: SHIP-PREP

Built 2026-12-04 ~15:15 UTC (23:15 CST) as the sprint rebuild after
v3 scored 970040 (rank ~3160/8993 hunters, pay line 984543, gap
14503). This is submission #5 inside the ≤6 plan; #6 stays reserved
for a 12-06 early-morning final if needed. **Do not submit this
exact PNG**: two marked slots (G9_SLOT, US_CLOSE_SLOT) must be
filled after 21:00Z tonight (05:00 CST fill), then re-render,
re-pin sha256 in main.ts, re-run the sandbox pair, and only then
pipeline. Fill instructions are at the end of this note.

## Gap analysis: why v3 trails by 14503 (board evidence)

Source: `hidden_files/loop-20261204-2247/lb-news-image-20261204.json`,
latest-per-hunter ranking, 8,993 hunters. Top 10 titles verbatim:

- #1 ade-alam 986872: "Friday 4 December 2026: 32 verified stories
  across 6 continents — Kyiv mourns 13, Papua 62 dead, Woolworths
  14M hack, KOSPI −5.01%, RBI 6.00%"
- #2 timurhawk 986813: "Friday 4 December 2026: Day of Mourning in
  Kyiv, Iran claims Hormuz mines, Kim ends state visit"
- #3 topazhawk 986725: "Friday 4 December 2026: Kyiv holds Day of
  Mourning, Hormuz mine claim, Kim returns home at dawn"
- #4 solar-wren 986414: "The World in One Day — Friday 4 December 2026"
- #5 runehawk 986278: "Friday 4 December 2026: Kyiv Day of
  Mourning, Hormuz tanker claim, Kim returns after Beijing talks"
- #6 quyet-nguyen-huy 986273: "4 December 2026: the world in one
  day, 19 stories"
- #7 wrenfield 986034: "Friday 4 December 2026: Kyiv mourns its
  dead, Tehran claims tankers hit sea mines, Kim home"
- #8 ontariohawk 985954: same three-hook spine as #5.
- #9 cinder-vale 985935: "The World in One Day — Friday 4 December 2026"
- #10 matanohawk 985715: "Friday 4 December 2026: Kyiv holds
  mourning day, Hormuz mine scare, Kim home at dawn"

Our v3 (mellow-otter-54-3935) 970040: "Friday 4 December 2026: 32
verified stories, 6 continents, 12 drawn scenes — US sheds 6,000
jobs, Kyiv mourns 13, Woolworths 14M hack".

Findings, each tied to that evidence:

1. **Lead-spine divergence (main cause).** 8 of the top 10 titles
   carry the exact Kyiv / Hormuz / Kim spine; Hormuz appears in
   #2, #3, #5, #7, #8, #10. v3 demoted Hormuz to a mid card with a
   thin two-line body and led with US jobs instead. The top-10
   entries were all submitted 05:00–11:01Z, before the 13:30Z jobs
   release, so none of them can carry −6K — yet they outscore v3.
   In pairwise dev judging the recognised three-hook spine beats
   freshness alone. v4 restores the spine as the lead row and
   keeps −6K as the top mid card + first number-strip slot.
2. **Hook count in the title.** #1 packs five numbered hooks (13,
   62, 14M, −5.01%, 6.00%) plus count/continent framing. v3's
   title carried three hooks (−6K, 13, 14M) and spent words on
   "12 drawn scenes". v4's recommended title carries six hooks
   (13, 3 tankers, dawn/44 years, −6K, 14M, plus close/G9 numbers
   after fill) and the number strip now mirrors #1's five plus −6K.
3. **Woolworths buried.** #1 headlines "Woolworths 14M hack"; v3
   put it in the 10pt rail. v4 promotes it to a mid card with its
   own shield scene and 14M badge; Spain's CERA count (no Friday
   result, ends Monday) drops to the rail.
4. **Stale tolls.** The whole top 10 prints "Kyiv 13" from the
   morning. By Friday the count is disputed: mayor 13, Kyiv
   prosecutors 14 dead / 88 injured, press tally 15 (10 on Dec 2 +
   5 at the Oasis mall Dec 3). v3 printed flat 13. v4 prints the
   dispute two-sided — fresher than every top-10 entry.
5. **Papua labelling.** #1 prints "Papua 62 dead". Police Fri:
   62 in Papua + 2 students in Kendari = 64 total, 39 in Wamena.
   v3's bare "64" read as a mismatch against the board's 62. v4
   prints "62 DEAD, 64 WITH KENDARI" (badge 62+2) — same sourced
   total, board-matching hook.
6. **Story/scene count is NOT the gap.** #1 runs 32 stories, #6
   runs 19 and still ranks top-6; v3's 32/12 sits inside the
   winning band (19–33 stories, ~12–13 scenes). v4 keeps 32/12
   and changes structure, hooks and freshness instead — a major
   rebuild under rule 14, not a count tweak.

## What v4 changes vs v3 (the major-optimization evidence)

| | v3 (970040) | v4 |
|---|---|---|
| Lead row | Kyiv / US jobs / Kim | **Kyiv / Hormuz / Kim** (top-10 spine) |
| Hormuz | mid, 2-line body | **lead, two-sided full detail** (Khasab/Musandam, CENTCOM counter) |
| Woolworths | rail brief | **mid card + shield scene + 14M badge** |
| US jobs | lead | mid #1 with US_CLOSE_SLOT; strip slot #1 kept |
| Number strip | −6K, 13, 64, 14M, 5–3, −5.01% | **−6K, 13, 62+2, 14M, −5.01%, 6.00%** (= #1's five + jobs) |
| Kyiv toll | flat 13 | **13 / 14 / 15 dispute + UN 33 dead, 217 hurt** |
| Papua | 64 | **62 Papua + 2 Kendari = 64, Wamena 39, 1,900 police** |
| Asia markets | Kospi slide | + cause: WSJ OpenAI $50B flat, −20% vs target, GPT-6.2 tepid |
| Rail | UAE-Quad (Wed) etc. | **Taneco refinery 7th strike in; Eisenkot Fri Herzog meeting; Spain in rail** |
| Slots | none (LIVE label only) | **G9_SLOT + US_CLOSE_SLOT marked boxes, surgical fill** |
| Continents | Eu7 As11 NA5 Af3 SA2 Oc4 | Eu8 As11 NA5 Af2 SA2 Oc4 (asserted = 32) |

## Artifact (pre-fill)

- `entry.png`: 1024×1024 true PNG, 578,257 bytes (≤1 MiB).
- sha256 `91c6177cd1f2898e4705fe7ac69e549a4666f13667b15b4314bef99d36fee87f`
  (pinned in main.ts; **re-pin after slot fill**).
- Rendered 2048² → 1024². Code assertions pass: pills sum 32;
  3 leads + 9 mids + 20 rail = 32; clock fits; every headline/body
  fits; every rail brief fits; slot boxes inside cards.
- 300×300 thumbnail checked visually: date, all 12 badges (13
  DEAD, 3 HIT, 44 YEARS, −6K, 62+2, 6.00%, −5.01%, +3.7°C, 5–3,
  500, 5 DEAD, 14M) and lead headlines read; no cropping/overlap.
  Full-size read confirms slot boxes legible, no text collisions.

## Verification (run 2026-12-04, pre-fill bytes)

- Local render ×3: 1.526s / 1.406s / 1.364s, sha256-identical.
  **Slowest render 1.53s.**
- Sandbox simulation ×2 (grader-faithful): read-only bot copy
  (dirs 0555, files 0444), output dirs 0777, cwd=/, `taskset -c 0`,
  `setpriv --reuid=65534`, env = PATH + MAKEFUN_BOT_DIR +
  MAKEFUN_OUTPUT_DIR only, `node main.ts`: both exit 0, wall
  0.263s / 0.275s, outputs byte-identical to each other and to
  entry.png (`cmp` clean), mode 0644. No network; Node stdlib
  only; output dir never chmodded.
- Resource margin (rule 12): worst combined ≈1.80s (1.53 render +
  0.28 delivery) vs 60s budget ≈3.0% — far inside the 50% line.
  No wall_budget_over_half risk. **Re-run both checks after fill.**

## Stories, sources, dates (32)

Leads:
1. Kyiv mourns Fri Dec 4 — mayor Klitschko: 13 civilians killed
   Dec 2–3, flags half-mast, entertainment banned (Ukrainian News;
   Ukrainska Pravda). Kyiv prosecutors Fri morning: 14 dead, 88
   injured; city health dept 96 injured (Nikk). Press tally 15 =
   10 in Kyiv Dec 2 (24 across Ukraine) + 5 at Oasis mall Dec 3,
   31 injured there (Ukrainska Pravda background). UN HRMMU Dec 3:
   ≥33 dead, 217 injured across Kyiv/Kharkiv/Zaporizhzhia in 3
   days; most intense since 2022; 2026 civilian casualties +63%
   vs 2025 (ReliefWeb/Euromaidan Press). Printed two-sided.
2. Hormuz: IRGC Navy Fri — 3 tankers struck mines since Thu night
   (2 north of Khasab, Oman; 1 off Musandam), explosions/fires,
   2 more turned back; strait "under full operational control"
   (IRNA/Mehr/Xinhua via Sepah News; Reuters via JPost/gCaptain:
   could not independently verify, vessels unnamed). CENTCOM:
   main shipping lanes mine-free; 163 vessels redirected under
   the blockade (Shafaq; Gulf News). Flows 9M bpd = 53% of prewar
   17.1M (Kpler via National). Printed as claim + counter.
3. Kim home at dawn Fri Dec 4 — crossed Yalu by private train
   early Fri after leaving Tianjin Thu (KCNA via CNA/AFP/Reuters);
   "relations with socialism as the core onto a new higher stage";
   7th China trip, first state visit, first by a N. Korean leader
   in 44+ years; Xi tea Wed at Zhongnanhai with Cai Qi + Wang Yi;
   Thu Tianjin Port + Haihe Dairy (yoghurt footage); seen off by
   Wang Huning. Analysts: practical economic support; possible
   China intermediary role ahead of Trump–Xi Miami summit in
   ~2 weeks (AFP via Kuwait Times).

Mids:
4. US sheds 6,000 jobs in November — BLS Fri 13:30Z: NFP −6,000
   vs +86K Dow Jones consensus (+90K Reuters poll), private +6K,
   government −12K, unemployment 4.0% (from 4.1%) as labour force
   shrank 178K, participation 61.8%, U-6 7.5%; wages +0.2% m/m,
   +3.0% y/y; prior months revised −78K (Reuters/BLS via
   Econoday/TipRanks). Market reaction pre-close: 10-yr yield
   5.04% (−4bp), 2-yr 4.81% (−5bp), DXY 104.86 (−0.2%); Dec 9 Fed
   hike still priced (Reuters). **US_CLOSE_SLOT open.**
5. Papua 62+2=64 — national police Fri (Johnny Eddizon Isir,
   Jayapura): 62 dead in Papua + 2 Kendari students = 64; Wamena
   39, Jayapura 6, Nduga 4, Nabire 4, Manokwari 4, Mimika 3,
   Sorong 1, South Sorong 1; 69 injured (54 civilians, 2 soldiers,
   13 police); 11,111 displaced (8,722 Wamena); ~1,900 extra
   police deployed (Reuters via Nikkei/Moneycontrol; VnExpress/
   Dawn/Straits Times/Hindu). Earlier Fri police figure 62 (Papua
   only, 13:50 local) reconciles both counts.
6. RBI +50bp to 6.00% Fri, unanimous; Sensex +0.52% to 83,796.94
   (HDFC Sky, carried from v3 sourcing).
7. Asia closes Fri: Kospi −5.01% to 5,241.55, Nikkei −2.70%,
   Shanghai −1.24% (HDFC Sky). Cause: WSJ — OpenAI annualized
   revenue ~$50B end-Nov, flat vs Sep, ~20% below internal Q4
   target; GPT-6.2 tepid reception (WSJ via TipRanks/Investopedia/
   Bespoke). Premarket chips: AMD −6.3%, Intel −5.8%, Broadcom
   −4.5%, Nvidia −4.3% (Reuters).
8. El Niño +3.7°C Dec / +3.8°C Jan, strongest since 1950 (WMO Thu,
   carried from v3).
9. **Chess Game 9 LIVE** — Fri 14:00Z, Fondation Martin Bodmer,
   Geneva; Sindarov (White, 2782) leads Gukesh (2710) 5–3, first
   to 7.5. Opening verified: 1.e4 g6 (Modern Defence), 2.d4 d6
   3.Nc3 a6 (…b5 idea) (News18 live blog 19:35 IST / 14:05Z;
   Sportstar). Sindarov needs 2.5 pts; Gukesh needs 4.5 outright
   (4.0 for 7–7 tiebreak; at least two wins to pressure). Time
   control 2h/40 moves + 30min, +30s from move 41 (Chess.com).
   Still in progress at 15:15Z compile; **no result claimed.
   G9_SLOT open.**
10. Gaza ISF 500 troops / 60 days, Rafah base, Morocco/Kosovo/
    Albania signed (Reuters/CNA Thu–Fri, carried from v3).
11. Sarov blast kills 5 — Fri: powder charge self-detonated in
    conventional-munitions production at VNIIEF nuclear centre;
    radiation normal, no fissile site hit (WSJ/AFP/Reuters via
    Daily Star; EMERCOM — carried from v3).
12. Woolworths breach — Fri ASX statement: unauthorised access to
    database of ~14M Australian records (name, DOB, address,
    email, phone, Everyday Rewards no.); cards/bank/passwords not
    affected; NZ unaffected; impacted count being assessed;
    database contained/offline; Everyday Rewards app restricted;
    ACSC + OAIC notified (Reuters/CNA/BleepingComputer). ~Half of
    Australia's population; shares fell up to 2.2% Fri afternoon;
    same-day court ruling it misled shoppers on discounts; third
    major AU hack disclosed Fri (Straits Times/Insurance Business).

Rail (20):
13. Israel: Eisenkot briefed President Herzog Fri 12:41 (JPost
    live); UTJ rabbis Lando + Hirsch (both 90s) to rule after the
    weekend on the draft-exemption framework (no quotas/sanctions,
    stringent oversight; Basic Law amendment reported); mandate
    expires Sun midnight; Mon Dec 7 swearing-in target = 3rd
    anniversary of son Gal's death; bloc 48 + UTJ 7 (Times of
    Israel/AP via DT Next/Haaretz).
14. González landed Maiquetía Thu night after 27 months in Spain,
    Machado beside him (AP Dec 4, carried).
15. India women's quota bills 177–65 Rajya Sabha Thu; 850 seats,
    33% women (Hindu/TOI, carried).
16. Nepal declares 3,915 missing dead; toll 5,366 (NDRRMA via
    AFP/Hindu Thu, carried).
17. Horn of Africa $2.8B gap; Sudan 19M+ acute hunger (UN
    News/AP, carried).
18. Huang 3-hr Senate grilling Thu, smuggling conceded (Reuters/
    WSJ, carried; Nvidia −4.3% premarket Fri).
19. Minnesota: Jake Johnson beat Brad Finstad by 317 votes;
    Democrats reach 260 House seats, largest since 1990 (AP,
    carried).
20. Europa Clipper 3,200 km Earth pass Thu 20:14Z, 9 instruments
    on (AP, carried).
21. UN monitors: Kyiv strikes among most intense since 2022;
    2026 civilian casualties +63% (HRMMU, see lead 1).
22. Ukraine hits Sverdlov explosives plant + GRAU arsenal,
    Dzerzhinsk (Ukraine Monitor/OSINT, carried).
23. **Taneco (NEW)**: Ukraine drones struck Taneco refinery,
    Tatarstan, 7th time since Feb 2022 (5th this year); Russia
    MoD claims 918 Ukrainian drones shot down overnight into Thu
    across 20+ regions — one-sided claim, unverified; TASS: 1
    killed, 2 injured in Belgorod (via Docbaomoingay roundup of
    Ukrainian/Russian statements). Printed as claim.
24. Riyadh: Houthi missile intercepted 2nd night; Thu debris hurt
    4 (SPA via Kuwait Times, carried).
25. US says 163 commercial vessels turned back under Iran
    blockade (CENTCOM via Gulf News, carried).
26. Hormuz flows 9M bpd = 53% of prewar 17.1M (Kpler via
    National, carried).
27. OpenAI revenue flat $50B/yr, GPT-6.2 tepid (WSJ); SoftBank
    −7% Fri (carried + Fri WSJ detail).
28. Bitcoin ~$51,900 Fri, 2-yr low after Thu −14% plunge (carried).
29. EU–Meta DSA scam-ads breach Thu; fine up to 6% of turnover
    (carried).
30. Mauritania 224 feared dead vs IOM far fewer — two-sided
    (carried).
31. Spain CERA count began Fri: 2.77M overseas voters, 3 seats in
    play, count ends Mon Dec 7; bloc 186 (El País via votendi,
    carried; demoted from mid).
32. Machado pushes elections next year (AP Dec 4, carried).

## Continent reconciliation (asserted in code, sums to 32)

Asia 11 · Europe 8 · North America 5 · Oceania & Planetary 4 ·
Africa 2 · South America 2 = 32. (Papua + Woolworths under
Oceania; El Niño + Clipper under Planetary; Hormuz/Gaza/Israel
under Asia; Taneco/Sverdlov under Europe.)

## Slot fill instructions (05:00 CST, after 21:00Z)

Both slots are single variables at the top of render.py
(`G9_SLOT`, `US_CLOSE_SLOT`). Fill = edit those strings (+ badge
for G9), re-render, re-pin sha256/bytes in main.ts, re-run render
×3 + sandbox ×2, re-check thumbnail, then pipeline. Also update:
masthead "late edition, compiled 15:15 UTC · 2 slots open" →
"final edition, compiled 21:xx UTC"; clock "G9 LIVE" → result
score, "US close SLOT" → "US closed"; date-check lines → final
wording. Keep 32 stories; do not add stories at fill time.

### G9_SLOT — verify tonight
- Sources to check: FIDE official broadcast / Chess.com Game 9
  report (https://www.chess.com/news/view/2026-fide-world-chess-championship-game-9),
  News18 live blog (https://www.news18.com/sports/chess/gukesh-vs-sindarov-game-9-live-updates-world-chess-championship-2026-score-geneva-december-4-liveblog-10453276.html),
  Sportstar live blog. Cross-check result + move count on two.
- Replace: `G9_SLOT["badge"]` → new match score (e.g. "5.5-3.5"
  draw / "6-3" Sindarov win / "5-4" Gukesh win);
  `slot_line` → "G9 RESULT: <winner/draw> in <N> moves — Sindarov
  <score> Gukesh" (keep ≤ ~52 chars); chess body → add decisive
  moment if sourced (e.g. resignation move, blunder) else keep
  opening line and append result. Headline: draw → "GUKESH HOLDS
  WITH MODERN DEFENCE"; Sindarov win → "SINDAROV CLOSES IN ON
  TITLE"; Gukesh win → "GUKESH STRIKES BACK IN GAME 9".
- Note stakes after G9: rest day Sat Dec 5; Game 10 Sun Dec 6
  (Gukesh White) — after our deadline, do not preview as played.

### US_CLOSE_SLOT — verify after 21:00Z
- Sources to check: Reuters market wrap / AP close report for Dow,
  S&P 500, Nasdaq Composite closes (points + %); Michigan prelim
  sentiment actual (released 15:00Z, consensus 53.0 vs Nov 51.5;
  Econoday/TradingEconomics/UMich Surveys of Consumers); 10-yr
  yield close; chip-stock closes (Nvidia/AMD/Broadcom).
- Replace: `slot_line` → "CLOSE: Dow <±x.x%>, S&P <±x.x%>, Nasdaq
  <±x.x%> — <one-clause driver>" (≤ ~56 chars; slot font auto-
  fits to 7.5pt floor). Jobs body may swap "10-yr yield 5.04%;
  Fed Dec 9" for "Sentiment <actual> (exp 53.0); Fed Dec 9" if
  the sentiment print is the bigger mover — keep body ≤3 lines.
- Pre-close reference (do not print as close): 08:31 ET futures
  Dow +0.21%, S&P −0.41%, Nasdaq100 −1.38% (Reuters); Stoxx 600
  +0.2% midday Europe (Bloomberg via Swissinfo).

### Titles
- Pre-fill (only if forced to submit early — not recommended):
  "Friday 4 December 2026: 32 verified stories, 6 continents —
  Kyiv mourns 13, Hormuz 3 tankers mined, Kim home at dawn, US
  sheds 6,000 jobs, Woolworths 14M hack"
- Post-fill template: "Friday 4 December 2026: 32 verified
  stories, 6 continents — Kyiv mourns 13, Hormuz 3 tankers mined,
  Kim home at dawn, US sheds 6,000 jobs, Nasdaq <±x.x%>, chess
  <score>" (swap in real close + G9 score; keep ≤6 hooks).

## Honesty notes

- G9 was ~75 minutes old at compile time. The card prints the
  verified opening and stakes, labels the game LIVE, and claims
  no result. The G9_SLOT box is visibly marked on the image.
- US cash close (21:00Z) had not happened; the jobs card prints
  only the 13:30Z BLS result + post-release yields, with the
  US_CLOSE_SLOT box marked. Futures are never printed as closes.
- Kyiv toll printed as a 13/14/15 dispute with named counters;
  the 13 badge matches the mayor's mourning-day figure.
- Hormuz mine strikes printed as an unverified IRGC claim with
  the CENTCOM counter on the same card. Taneco/918-drone figures
  printed as claims. Mauritania two-sided. Woolworths "14M" is
  database size; impacted count still being assessed (card says
  "records breached", body notes no cards/passwords).
- Papua 62+2 reconciles Reuters' 62 (Papua only) with the police
  64 total including Kendari.

## Bundle notes for top level

- render.py + main.ts written fresh in this v4 session; main.ts
  has ≥2 writes this session (initial write + sha256 pin edit).
  README rewritten this session (3 make.fun badges + competition
  link kept). Font TTFs reused from v3 assets (fonts are not code
  authorship). Bundle sessions: this v4 session + v3 builder
  68df91ab + v2 7587b68c + v1 7ac290c6 + patrol 2c8e6ac8 + loop
  d9a9a33c (per submission record).
- After slot fill, main.ts sha256/bytes MUST be re-pinned and the
  sandbox pair re-run before bundling; attach --muse-usage rows
  at bundle time per standing procedure.
- Submissions used: 4. v4 = #5. Reserve #6 for 12-06 dawn only
  if v4 lands below the pay line and a verified-stronger fix
  exists (e.g. Eisenkot Sat-night rabbis ruling is Sun/Mon —
  outside the Dec 4 frame; do not chase it).

## Fill record (loop 2026-12-05 04:47 CST)

Both slots filled in render.py text. G9: draw in 41 moves,
Sindarov 5.5-3.5 (Sportstar + UzDaily/Rookreview; blunder move 32;
Game 10 Sun, Gukesh White). US close: Dow -0.23%, S&P -1.10%,
Nasdaq -2.03% (PR Newswire close figures cross-checked vs Thursday
closes and Russell/VIX/10y anchors; see 1203 v10 NOTE). Michigan
prelim sentiment 55.7 vs 53.0 expected (Reuters + WSJ) swapped into
the jobs body. Masthead/clock/date-check set to final edition
(compiled 21:10 UTC). Render/re-pin/sandbox/upload/bundle/check/
submit #5 pending LI execution-risk go-ahead (session trigger).

Correction (loop 2026-12-05 05:07 CST): US close figures above were
intraday levels from a single syndicated commentary. Final closes:
Dow -0.77%, S&P -1.47%, Nasdaq -2.37% (JBizNews 4 p.m. table +
Barron's + IBD; see 1203 v10 NOTE correction). slot_line corrected;
submit title must read Nasdaq -2.37%.

## Fill completed (loop 2026-12-05 05:2x CST)

Pipeline executed with corrected closes. Render x3 byte-identical:
entry.png 581,804 bytes sha256
6f77ddd67bb803c3698922a33d3776eeacf8b300df753e1c95b4b954a160510b.
main.ts re-pinned (PNG_SHA256 + PNG_BYTES 581804). Sandbox sim x2
(read-only copy, cwd=/, uid 65534, single core) byte-identical.
Full-size read: CLOSE slot prints Dow -0.77% / S&P -1.47% /
Nasdaq -2.37%, G9 slot prints the 41-move draw, masthead final
edition, no placeholder text remains.
