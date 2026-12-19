# Surf forecasting guide — Sunset Cliffs

How the 🌊 Surf section is built. Written 2026-12-18. This guide **supersedes** the
stored routine prompt's 🌊 SURF section and the surf rows in its CHANGE 4, and the
older Mission Beach / Pacific Beach surf notes in CLAUDE.md.

## Spots

The section covers four Sunset Cliffs reefs (Point Loma, San Diego). The rules below
are coded into `scripts/surfcast.py`, which scores each daylight hour against them.

| Spot | Best swell | Size it wants (faces) | Tide | Notes |
|---|---|---|---|---|
| New Break | W (SW–NW ok) | 4–12 ft | Low, falling (≤ 2 ft) | Right over a shallow ledge. Needs real size; holds big swells |
| Ab | W–WNW | 3–8 ft | Mid (1–3 ft), rising | Mostly lefts; low tide can section |
| Sub | W | 2–7 ft | Mid (1–3 ft), rising | Right plus the Bowl, a left, on the inside |
| The Boil | S–SW (summer) | 3–7 ft | Rising | Novelty wave at the south end of Garbage; mostly a summer call |

Area traits:
- The reefs are exposed to west swells.
- Northwest swells are partly blocked by the Channel Islands.
- Straight south swells wrap in weakly, except at the Boil.
- Kelp beds outside the lineup smooth light northwest wind, so the Cliffs often stay clean when beach breaks are blown out.
- East wind is offshore.

## Data: `data/surfcast.json`

The `fetch-conditions.yml` workflow runs `scripts/surfcast.py` on GitHub's runners, which have
open internet, and commits the result. Trigger it on demand like `conditions.json` (see CLAUDE.md).
Check `generated_utc`: if it is more than about 3 hours old, trigger a fresh run first.

| Field | Source | Use it for |
|---|---|---|
| `buoy` | NDBC 46232 Point Loma South (measured) | Current swell. Swell vs wind-wave split; `quality` = how clean |
| `spots[].now` | CDIP MOP nowcast at each reef (buoy-driven) | Current size at each spot, plus wind, tide and fit rating |
| `spots[].best_windows` | CDIP forecast + NWS wind + NOAA tide, scored | Best hours per spot, today and the next 2 days |
| `spots[].events` | Forecast time series | New long-period swell arriving; local storm swell |
| `outlook` | CDIP 10-day forecast, two models (GFS-WW3 and ECMWF) | Daily size, with `confidence` from model agreement and lead time |
| `nws_srf` | NWS San Diego Surf Zone Forecast | Official county surf range, rip risk, alerts, swell remarks |
| `tides` | NOAA 9410230 La Jolla | High/low times and heights (open-coast station) |
| `water` | Buoy 46232 + Scripps Pier + NWS | Water temperature; `agree` = readings within 4°F |
| `dawn_wind` | NWS hourly gridpoint at the Cliffs | Dawn patrol wind for the next 3 mornings |
| `status` | — | Which sources failed this run |

Trust order:
1. Measured now (buoy, nowcast).
2. Then the next 48 hours of model.
3. Then everything beyond that, as a trend.

Never invent a number. If a source failed, say "unavailable" in that row.

## Method (summarised from the Stormsurf tutorials, in our own words)

1. **Observations beat forecasts.** Lead with what the buoy measures now. Use models for what comes next, and treat days 4–10 as a trend, not a promise.
2. **Agreement is confidence.** When the GFS and ECMWF runs agree (spread ≤ 25%) and the lead time is short, say it plainly. When they disagree, or it's more than 5 days out, use words like "possible" or "models split".
3. **Period matters as much as height.** 13 s or more is groundswell: organised, with more power per foot. Under 10 s is wind swell: weak and choppy. The same buoy height makes much bigger surf at 17 s than at 9 s.
4. **Swell vs wind waves.** The buoy splits its energy into swell and wind waves. A high swell share means clean lines. A big wind-wave share means junky surf even when the wind is light. `buoy.quality` encodes this.
5. **Size at the beach.** CDIP models each reef at 10 m depth, including island shadowing and refraction. The script turns that into a breaking-wave estimate:
   - Shoal back to deep water with linear wave theory.
   - Apply the Komar & Gaudza breaker formula.
   - Scale by a calibration factor (0.85) and report a range of set-wave face heights.
   - Cross-check against the NWS county range. The Cliffs usually run at or above it on west swells.
   - If the two differ by more than about 50%, mention both.
6. **Timing.** Long-period forerunners (18–22 s) arrive first, at small size, a day or so before the peak. Swell travels at about 1.5 × period, in nautical miles per hour: a 17 s swell covers about 610 nm a day.
   - `events` flags a jump to long period ("new swell arriving").
   - It also flags a drop to short period at large size, which means a local storm: usually onshore wind and messy.
7. **Local wind.**
   - Dawn is usually glassy or light offshore.
   - The sea breeze (W–WNW) builds late morning.
   - Santa Ana wind (NE–E) is offshore all day.
   - Light NW (≤ 10 mph) is kelp-groomed at the Cliffs.
8. **Tide.** Each reef has its own tide preference (table above). The fit score already includes it. Name the tide in the BEST row ("mid tide, rising").

## Writing the section

Use the brief's label/value rows: an IBM Plex Mono label, then the value. Keep it short. Rows, in order:

    SWELL     6.2 ft @ 17s W at the Point Loma buoy · clean groundswell
    CLIFFS    6–9 ft faces, well overhead (NWS county: 4–8 ft)
    BEST      Ab & Sub · Sat 9–11a · good · 5–7 ft, mid tide, glassy
              New Break · Sat 7–9a · fair · low tide on the drop
    WIND      Glassy dawns Sat–Sun (NE 3 mph); W sea breeze by ~11a
    TIDE      High 4:48a (5.6) · Low 12:00p (0.7) · High 5:59p (3.4)
    WATER     71°F (buoy, pier and NWS agree)
    48 HR     Holding 5–7 ft through Sunday, long-period W
    OUTLOOK   Local storm Mon–Tue: bigger but short-period and likely onshore. New 18 s W swell possible Thu (low confidence)
    ALERTS    High Surf Advisory through Sun 9a · High rip current risk

Rules:
- **BEST:** the top 1–2 spot windows across today and tomorrow, from `best_windows`, using their `rating` word (good / fair / marginal / poor). If nothing rates fair or better, write "Nothing lines up; best is <spot> <window> (marginal)". Mention the Boil only when it rates fair or better.
- **Fit ratings are computed.** You may use those four words. No hype ("epic", "firing", "pumping") and no invented quality claims.
- **Water:** if `water.agree` is false, show the median and add "(sources disagree)". Do not call a reading suspect on your own; the earlier 10–27 °C guard stays in the workflow.
- **ALERTS:** omit the row when `nws_srf.alerts` is empty.
- **Source note** (small, muted, one line): "Data: Scripps CDIP nearshore model & buoys, NWS, NOAA tides. Size is an estimate." Link CDIP (cdip.ucsd.edu) and the NWS surf forecast (weather.gov/sgx).
- **Stormsurf and Surfline** text and charts are copyrighted. Never copy their wording or images. Links are fine.

## surf.json (for the SurfTV box)

After writing the section, also write `surf.json` in the repo root and commit it with the brief:

    {"date": "YYYY-MM-DD",
     "short_term": "<next 48 hours, plain text, under 100 characters>",
     "long_term": "<3 to 10 days, plain text, under 100 characters, with a confidence word>",
     "best": "<the BEST row's first line, under 80 characters>"}

Plain sentences, no markdown, no emoji. Same facts as the published section.

## When things fail

- **`surfcast.json` missing or stale, and the on-demand run fails:** fall back to `conditions.json`. Its buoys and Open-Meteo data have no spot ratings, so drop the BEST row.
- **One source down:** keep the rest and mark that row "unavailable". List failed sources in the final report, not in the HTML.

## Calibrating (reader feedback)

If the reader says sizes run big or small, change `DEFAULT_CAL` in `scripts/surfcast.py`: 0.85 now; lower it means smaller faces. Change it in steps of 0.05. Spot rules (tide, size, direction) live in `SPOTS` in the same file.
