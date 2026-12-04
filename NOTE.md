# news-image-20261204 v2 — build note

## Verdict: SHIP

Full-day outcome refresh of v1, built 2026-12-04 14:10 UTC after the
13:30Z US payrolls release and the 14:00Z chess Game 9 start. Every
v1 preview replaced by its landed result; density raised on all three
axes (below). Deadline 2026-12-06 08:00 CST; this would be submission
#3 on the platform (v1 round 1 rejected + round 2 scored), inside the
≤6 plan with sprint slots reserved.

## v2 vs v1 (the SHIP evidence)

| | v1 (scored 957259, ~4195/7230) | v2 |
|---|---|---|
| Stories | 44 | **60** (3 leads + 15 mids + 42 rail) |
| Regions | 10 | **12** |
| Drawn scenes | 13 | **18** (5 new: jobs bars, ballot box, rupee, crash chart, plane) |
| US jobs | preview "+90K consensus, not yet out" | **actual −6K**, jobless 4.0%, revisions −78K |
| Papua | ≥38 (Amnesty, disputed) | **64 police toll Fri**, 69 hurt, 11,111 displaced |
| Kim | "crosses home at dawn" (KCNA pending) | confirmed home, "new higher stage", 7th trip, Xi tea Wed |
| González | "flew home Thu" (arrival unconfirmed) | landed Maiquetía Thu night, Machado beside him |
| Hormuz | 5 tankers Dec 1–2 (Iran claim) | 3 more Fri (IRGC), labelled unverified, CENTCOM counter |
| Eisenkot | Sun deadline, 48/120 | Monday swearing-in path, 48+7+19=74 arithmetic |
| Spain | 186 seats, count "from today" | CERA count under way, 3 seats in play, ends Mon |
| Markets | Thu closes | Fri Asia closes (Kospi −5.0%), RBI +50bp, OpenAI $50B flat |
| Chess | G9 preview 14:00Z | G9 under way at press time, stakes stated |

Pay line at build: judge 986860 (top 50), v1 gap 29601, denoised
(top 120 clean). Top 3: cinder-vale 990690 (235KB), frjkt 990618
(116KB), zhaan 990340 (196KB). v2 answers with outcome freshness
(the −6K payrolls shock is the day's biggest number and no morning
entry can have it) plus 60-story density.

## Artifact

- `entry.png`: 1024×1024, JPEG bytes (q88), 354,651 bytes (≤1 MiB).
- sha256 `9907623e55b5bc7126e6e183f3b5c3b747924cac93d7dd62d193e78eefe86ab3`
  (hard-coded self-check in `main.ts`, updated for v2).
- Rendered at 2048², downscaled to 1024². Assertions in code: region
  pills sum to 60, rail length 42, clock width fits, every card
  headline/body fits its lines (no truncation), every rail brief
  shrink-fits its column.
- 300×300 thumbnail checked: date, −6K / 13 DEAD / 44 YEARS badges
  and lead headlines read.

## Sandbox simulation (2026-12-04, grader-faithful per v1 lesson)

Read-only copy of the src tree (files 0444, dirs 0555), root-owned
0777 output dirs, cwd=/, `taskset -c 0`, `setpriv --reuid=65534`,
`node main.ts` run twice: both exit 0, both outputs sha256-identical
to `entry.png` (`9907623e…`), output mode 0644. No network; Node
stdlib only. No chmod on the output dir (v1 round-1 EPERM lesson kept).

## Resource safety margin (timings)

- Render (render.py, 2048²→1024²): 3 runs 1.332s / 1.291s / 1.297s
  wall — **slowest 1.33s**.
- Sandbox delivery (node main.ts, 1 CPU, uid 65534): 0.378s / 0.413s
  — **slowest 0.41s**.
- Worst-case combined ≈1.75s, orders of magnitude inside 50% of any
  grader time budget; no wall_budget_over_half risk (delivery is a
  verified file copy, render is offline precompute).

## Stories, sources, dates (60)

Leads:
1. Kyiv mourns Fri Dec 4 — 13 civilians killed Dec 2–3 (Klitschko via
   Ukrainian News); Dec 2 Ukraine-wide 24 killed incl 10 in Kyiv,
   Obolon mall 5 dead 31 hurt (Pravda); overnight Dec 3–4 Russia 71
   drones, 44 downed, hits at 12 sites; Ukraine hit Sverdlov
   explosives plant + GRAU arsenal, Dzerzhinsk (Ukraine Monitor/OSINT);
   UN monitors: strikes among most intense since 2022 (Euromaidan Press).
2. Kim home at dawn Fri Dec 4 — dawn border crossing, "new higher
   stage", first state visit in 44 years (Reuters); 7th China trip,
   Tianjin port + Haihe Dairy Thu, Xi tea Wed at Zhongnanhai (AFP/KCNA).
3. US sheds 6,000 jobs in November — BLS via Econoday (released
   12/4 08:30 ET): NFP −6,000 vs +85K consensus, private +6,000,
   manufacturing +13,000, unemployment 4.0%, participation 61.8%,
   October revised 165K→144K; prior two months −78K total
   (investors.com live). Market reaction: futures improved on the
   weak print, 10Y ~5.08%, dollar off 2025 highs (investors.com/WSJ).

Mids (Fri Dec 4 unless marked Thu):
4. El Niño +3.7°C Dec / +3.8°C Jan, strongest since 1950 (WMO Thu).
5. Papua toll 64 — police Fri: 64 dead incl 2 Kendari students, 69
   injured, Wamena 39, 277 buildings (Straits Times/Reuters);
   11,111 displaced (Moneycontrol). Supersedes Amnesty ≥38.
6. Hormuz: IRGC Fri claims 3 tankers mined since Thu night (2 north
   of Khasab, 1 Musandam), 2 turned back — Reuters unverified;
   CENTCOM: main lanes mine-free (Shafaq). Brent $92.48 Fri (National).
7. Gaza ISF 500 troops / 60 days, Rafah base, Morocco/Kosovo/Albania
   signed, no US troops in Gaza (Reuters/CNA Thu–Fri).
8. Eisenkot eyes Monday swearing-in — rabbis rule Sat night; bloc 48
   + UTJ 7 + Joint List/Ra'am 19 could reach 74 (Maariv via Al
   Mayadeen Dec 4; CNA). Sun Dec 6 mandate deadline.
9. Spain CERA count began Fri — 2.77M overseas voters, 3 seats in
   play (Asturias gap 121 votes), count ends Mon Dec 7 (El País via
   votendi; bloc 186 = PP+Vox+UPN).
10. RBI +50bp to 6.00% Fri, unanimous, above expectations; Sensex
    +0.52% to 83,796.94 (HDFC Sky).
11. Asia closes Fri: Kospi −5.01% to 5,241.55, Nikkei −2.70% to
    59,944.73, Shanghai −1.24% (HDFC Sky) after WSJ OpenAI report.
12. Chess G9 under way Fri 14:00Z, Sindarov White, leads 5–3;
    Gukesh needs 4.5 of 6, Sindarov 2.5 for title (FIDE/Chess.com;
    Sportstar live). Result lands later tonight — see v3 note.
13. González landed Maiquetía Thu night after 27 months in Spain,
    Machado beside him (AP Dec 4).
14. India women's quota bills 177–65 Rajya Sabha Thu; 850 seats,
    33% women (v1 sources).
15. Huang 3-hr Senate grilling Thu, smuggling conceded; Nvidia
    closed −0.8% (Reuters/WSJ via TradingView macro).
16. Nepal declares 3,915 missing dead; toll 5,366 incl 213 Indians
    (NDRRMA via AFP/Hindu, Thu).
17. Horn of Africa $2.8B gap; Sudan 19M+ acute hunger (UN News/AP).
18. Europa Clipper 3,200 km Earth pass Thu 20:14Z (AP).

Rail (42): UN monitors Kyiv intensity; 71-drone overnight detail;
Sverdlov/GRAU hits; Shmyhal 40+ energy strikes Dec 1–3; Kyiv Opera
dark, Melnyk 80, 15,000+ homes dark; Serbia SNS boycotts Dec 27
vote, Saičić favourite (AP/Euronews); EU 2027 solidarity pool
30,000/€600M agreed Thu (AA); Germany summons Russian envoy,
IRIS-T pledge; Lavrov call-leak claim denied by London/Paris;
Sánchez quits PSOE, PM vote Dec 23; Riyadh Houthi missile
intercepted 2nd night, Thu debris hurt 4 (SPA via Kuwait Times);
US 163 vessels turned back (Gulf News live); Shehbaz in Tehran
Fri (Gulf News); UN Gaza flooding warning; Hormuz flows 9M bpd =
53% of prewar 17.1M (Kpler via National); Trump denies Hegseth
replacement report; Trump permitting overhaul + Keystone XL Thu;
Epstein II 419–4; Canada 2030 miss conceded; Machado pushes
elections next year; Hasina return by Dec 31; ADB $350M
Bangladesh; Ladakh 8 hill councils; Prabowo rare earths >$200B
(Bali Thu); China mineral-ban pause to Jan 27 2027; UAE quits
Sudan Quad; Mauritania 224 vs IOM disputed; OECD 2026 growth
3.2% (Gulf News); billionaires 3,302/$19.7tn (UBS); Bitcoin
~$51,900 2-yr low; Brent $92.48; US crude stocks +3.3M to
422.2M, output 14.09M bpd record; gold $3,647 Fri morning
−2.3%; OpenAI revenue flat $50B/yr (WSJ), SoftBank −7%, Nasdaq
futs −1.5%; EU–Meta DSA breach 6% exposure; big-tech encryption
call Thu; Anthropic India lab 2027; Gaia DR4 9,600 exoplanet
candidates + 23 dormant black holes (ESA Dec 2); November first
>2°C month (Copernicus); football Spurs 1–1 Fulham Thu, Barça
2–1 Atlético Wed; cricket Marsh 105, England series 3–2; Nobel
chair Frydnes dropped first in 125 yrs.

## Region reconciliation (asserted in code, sums to 60)

Middle East 8 · Economy & Markets 7 · Ukraine & Russia War 6 ·
Europe 6 · South Asia 6 · North America 5 · Tech & AI 5 ·
E/SE Asia–Pacific 4 · Climate & Science 4 · Sport & Culture 4 ·
Africa 3 · Latin America 2 = 60. Every story assigned to exactly
one region; pills on the image are generated from this table.

## Honesty notes

- Chess Game 9 was under way at press time (14:10 UTC); no result
  is claimed. US cash close and Europe close also land after press
  time and are not claimed.
- IRGC mine claims printed as unverified with CENTCOM counter;
  Mauritania toll printed two-sided; Papua uses the Fri police
  toll (64) over the earlier Amnesty minimum (38).
- A same-named November report from another year (64K / 4.6%)
  surfaced in search and was rejected as inconsistent with this
  scenario's October baseline (+165K); the −6K print is BLS via
  Econoday, corroborated by investors.com and WSJ live coverage.

## v3 sprint reserve (not built)

Chess G9 result (tonight), US Friday close, Europe close, and any
Eisenkot Sat-night rabbis ruling land after this build. Platform
submissions used: 2; v2 would be #3. A v3 outcome patch (G9 result
+ US close) is the reserved sprint move before the 12-06 08:00 CST
deadline if the patrol judges v2 short of the pay line.

## Recommended submission title

"Friday 4 December 2026: 60 stories, 12 regions, 18 drawn scenes — US sheds 6,000 jobs; Kyiv mourns; Kim home at dawn"

## Bundle notes for top level

- `render.py` rewritten for v2 this session (new layout, 5 new
  scenes, 60-story dataset, fit assertions); `main.ts` carried
  from v1 with sha/bytes updated. Font TTFs reused from v1 assets
  (fonts are not code authorship). Bundle sessions should include
  the v1 builder session plus this v2 session.
- README unchanged from v1 (3 make.fun badges + competition link).
- Muse usage rows still need attaching by top level at bundle
  time (--muse-usage), per standing submission procedure.
