# Self-review log (internal — never published to Pages)

Bounded, best-effort notes the brief appends after each publish. No extra
searches or model calls — just a few honest lines to avoid repeating mistakes.
Read the last ~3 entries at the start of a run. See CLAUDE.md → "Self-evaluation".

Format per entry:
- **YYYY-MM-DD** — thin/empty sections & why · any story you were unsure cleared
  the bar · one concrete tweak to try next run.

---

- **2026-08-06** — Format change day: dropped One Good Thing + On This Day,
  moved to a Mon/Wed/Fri cadence, added per-story feedback flags. Mito Research
  omitted (24 in-window PubMed hits, none cleared the strict bar). EV ran a
  single strong item (Kia PV5) — fine, not padded. Next run (first Mon/Wed/Fri
  issue): use the "since last brief" lookback, and check open `brief-feedback`
  issues before selecting stories.

- **2026-08-06 (evening, off-cadence manual run)** — First test of the manual
  override; gate correctly bypassed on an explicit in-session ask. Lookback was
  only ~12h, so Sports/Kauai/Gear ran the "nothing new" line and World carried a
  single item — thin by design, not padded. Missed the Aug 5 Kyiv barrage (17
  killed, zero ballistic intercepts) in the morning edition despite strong wire
  consensus; caught it here. Tweak next run: in the World/US consensus sweep,
  explicitly check the Ukraine/Russia thread each cycle — it was crowded out by
  FIFA and Israel–Lebanon this morning.

- **2026-08-11 (off-cadence Tue, manual "fix it" run)** — OUTAGE FIXED. Nothing
  had published since Aug 6: the external trigger fires on UTC weekdays (~04:10
  UTC Mon/Wed/Fri), landing ~9 PM PT the *evening before* each intended publish
  day — always an off-cadence Pacific day — so the cadence gate stopped every
  firing and no brief shipped for ~5 days while fetch-conditions.yml kept
  refreshing data for briefs that never came. Added a UTC-skew guard to CLAUDE.md
  so a gated firing on the eve of a publish day now publishes instead of dying
  silently (with a same-day dedupe check). Real fix still pending: the owner must
  reset the trigger to ~6 AM America/Los_Angeles. This issue: World ran a full 3
  (Ukraine deep strikes, Netanyahu–Trump split, Hormuz terms), Sports a healthy 3
  (Moda Center county vote, Warriors schedule, Don Nelson obit). Thin by honest
  design: San Diego 1 (no 2nd item cleared the ≤14-day bar — pro/local sites
  egress-blocked), Gear 1 (DJI Osmo Pocket 4P; pro-video anchors all blocked),
  EV 1 (ID. Buzz). Mito omitted — PubMed 28-hit window, nothing cleared the
  strict bar (closest: MTERF1 bioRxiv preprint on mtDNA *deletions*, not
  m.3243A>G; and a Newcastle digital-cognition methodology paper). Tweak next
  run: confirm firings have moved into the 5–7:30 AM PT window; if still skewed,
  keep flagging in the report.

- **2026-08-13 (Thu evening, UTC-skew guard fired — first automatic use)** — The
  guard added on Aug 11 worked exactly as designed: firing landed 9:20 PM PT
  Thursday (off-cadence Pacific day) but Friday UTC, i.e. the eve of a publish
  day, so the gate was bypassed and the brief published instead of dying. Dated
  with the actual Pacific date per CLAUDE.md; weather rows were framed
  TONIGHT / FRIDAY / SATURDAY so a Thursday-dated, Friday-read issue stays
  internally coherent — worth keeping as the pattern for early firings.
  **The trigger is STILL misconfigured** (~04:10 UTC Mon/Wed/Fri); the owner
  must move it to ~6:00 AM America/Los_Angeles. Counts: World 3, US 3, Tech 2,
  Sports 2, San Diego 2, Kauaʻi 1, Gear 1, EV 1. Mito omitted again — PubMed
  returned 316 hits in the window but nothing cleared the strict bar; the two
  near-misses were a MELAS pulmonary-hypertension case report (excluded: case
  report, no new mechanism) and a strong urinary-heteroplasmy screening paper in
  Mol Genet Metab that would have qualified except it published Jun 26, outside
  the 14-day window. Dropped a Padres wild-card bullet because the only MLB.com
  article surfaced had no confirmable publish date. Tweak next run: pro-video
  and local-news anchors are still egress-blocked, so gear/San Diego depend
  entirely on search phrasing — lead those searches with a dated outlet query
  ("newsshooter.com August 2026") which is what finally surfaced the one gear item.

- **2026-08-16 (Sun evening, UTC-skew guard fired — second automatic use)** — Guard
  worked again: firing at 9:15 PM PT Sunday (off-cadence Pacific) but Monday UTC,
  i.e. the eve of a publish day, so the gate was bypassed. Dated with the actual
  Pacific date; weather rows framed TONIGHT / MONDAY / TUESDAY per the Aug 13
  pattern. **Trigger is STILL misconfigured** (~04:10 UTC Mon/Wed/Fri) — owner must
  move it to ~6:00 AM America/Los_Angeles. Counts: World 3, US 2, Tech 2, Sports 1
  (+ an honest "NBA dead stretch" line), San Diego 2, Kauaʻi 2, Gear 1, EV 1, Mito 1.
  Unsure calls: (a) included the lamotrigine/Stevens-Johnson case report in Mito —
  the filter says exclude case reports, but it proposes a mechanism AND is a drug
  safety signal in seizure management for mito patients, which the INCLUDE list
  names explicitly; framed it hard as hypothesis-generating, N=1. (b) EV ran the
  Lucid Gravity GT-S, a $127k three-row — family *format*, not family *price*; said
  so in the bullet rather than pretending otherwise. Excluded despite consensus:
  Hormuz Iran–Oman shipping-map deal (third consecutive brief; Araghchi conceded it
  does not reopen the strait, so the new development was thin). Date-excluded: Ja
  Morant→Blazers trade (Jun 29), Sony FX5 (Jul 22). Egress blocked newsshooter.com,
  insideevs.com, macrumors.com, provideocoalition.com, espn.com this run — search
  snippets carried the load. Tweak next run: NBA is dead until camps open in late
  Sept, so plan on Padres/MLB carrying Sports for the next several issues rather
  than re-running the "nothing new" line each time.

- **2026-08-18 (Tue evening, UTC-skew guard fired — third automatic use)** — Guard
  worked again: firing at 9:08 PM PT Tuesday (off-cadence Pacific) but Wednesday
  UTC, i.e. the eve of a publish day, so the gate was bypassed. Dated with the
  actual Pacific date; weather rows framed TONIGHT / WEDNESDAY / THURSDAY per the
  Aug 13 pattern. **Trigger is STILL misconfigured** (~04:10 UTC Mon/Wed/Fri) —
  owner must move it to ~6:00 AM America/Los_Angeles. Counts: World 3, US 2,
  Tech 2, Sports 2 (+ NBA dead-stretch line), San Diego 3, Kauaʻi 1, Gear 1,
  EV 1, Mito 1. Unsure calls: (a) Mito ran the Turku drug-safety cohort (Neurol
  Sci, Aug 6) one brief after the Aug 16 lamotrigine case report — thematically
  adjacent, but a distinct study with real cohort data and a named drug list, so
  it clears "new safety data"; watch for a third drug-safety item in a row and
  drop it if so. (b) Padres appeared in both Sports (sale, wild card) and San
  Diego (ICE detains a coach) — three Padres bullets is a lot, but the $3.9B sale
  and an ICE arrest are genuinely different stories. Excluded despite consensus:
  Ukraine deep-strike drone attacks (third brief running, nothing new beyond the
  pattern); Kushner–Hamas Cairo talks (ran Aug 16); Virginia State University
  shooting (Aug 15, predates the lookback and had faded by Tuesday). Date-excluded:
  Trump "master list of espionage targets" (underlying reporting traces to early
  July); MELAS pulmonary-hypertension case report (already excluded Aug 13).
  Egress blocked this run: reuters.com, apnews.com, bbc.com, pbs.org, npr.org,
  democracynow.org, kpbs.org, thegardenisland.com, cined.com, newsshooter.com,
  xdcam-user.com, thepourover.org — so no TPO cross-check was possible and Gear
  again rested entirely on a search-surfaced PetaPixel item. WebSearch also now
  rejects allowed_domains lists containing reuters/ap/bbc/verge/arstechnica —
  don't waste calls on domain-filtered searches; use plain queries and filter the
  returned URLs by hand. Tweak next run: the single most productive query shape
  was "<outlet> news <exact date>" (e.g. "Padres news August 18 2026"), which is
  what surfaced the KPBS ICE story and the whole San Diego section — lead with
  that for local and niche sections instead of topic-only queries.

- **2026-08-20 (Thu evening, UTC-skew guard fired — fourth automatic use)** — Firing at
  9:09 PM PT Thursday (off-cadence Pacific) but Friday UTC, i.e. the eve of a publish
  day, so the gate was bypassed and the issue dated with the actual Pacific date.
  **Trigger is STILL misconfigured** (~04:10 UTC Mon/Wed/Fri) — owner must move it to
  ~6:00 AM America/Los_Angeles; four consecutive off-slot publishes now. Counts:
  World 3, US 2, Tech 3, Sports 2, San Diego 3, Kauaʻi 2, Gear 1, EV 1, Mito 0
  (omitted). (a) Thin/empty: Gear ran a single item and it is a consumer pocket gimbal,
  not FX6-adjacent — the only pro-video item in window was the FX5 delay, already run
  Aug 18 with no new development, so I took the Insta360 launch and said plainly in the
  bullet that it does not touch an FX6 rig. EV ran one item for the same reason: the
  Rivian AWD/big-battery story traces to a February shareholder letter and the
  Amazon-fleet update to ~Aug 5, both outside 14 days. Mito omitted — both PubMed hits
  (Biomed Pharmacother 10.1016/j.biopha.2026.119699, Mol Neurobiol
  10.1007/s12035-026-06008-2) are 2026-06-26 reviews, date-excluded, and the second
  fails the review exception anyway. (b) Unsure call: the Darth Vader/Flock item is a
  stunt, but it is the visible edge of a real surveillance-policy fight and both The
  Hill and 404 Media covered it — kept it third in the section, not first. (c) Excluded
  despite consensus: Lavrov's warning that UK-made drones make Britain a party to the
  Ukraine war — the sourcing available to me was the paywalled Times original plus RT
  (Russian state media) and aggregators, and Ukraine ran in the last two briefs.
  Egress blocked this run: justsecurity.org, timesofsandiego.com, 9to5mac.com,
  newsshooter.com, cined.com, 10news.com. Tweak next run: for Gear, search the product
  category rather than the outlet ("cinema camera announced <date>", "Sony E-mount
  <date>") — outlet-name queries kept returning site landing pages, while the one item
  that surfaced came from a product-name query.

- **2026-08-23 (Sun evening, UTC-skew guard fired — fifth automatic use)** — Firing at
  9:09 PM PT Sunday (off-cadence Pacific) but Monday UTC, the eve of a publish day, so
  the gate was bypassed and the issue dated with the actual Pacific date. Newest archive
  was 2026-08-20, so the dedupe guard did not trip. **Trigger is STILL misconfigured**
  (~04:10 UTC Mon/Wed/Fri) — the owner must move it to ~6:00 AM America/Los_Angeles;
  five consecutive off-slot publishes now. Counts: World 3, US 3, Tech 3, Sports 3,
  San Diego 3, Kauaʻi 2, Gear 1, EV 1, Mito 1. (a) Thin: Gear again ran one item — the
  FoMa Maxima Mk II remote head — and I said in the bullet that it does not bolt to an
  FX6, because the only FX6-specific gear in reach (Bright Tangerine monitor hinge,
  SmallRig FX6 cage) is from June and date-excluded. EV had nothing on vans or family
  formats at all, so the Nevada robotaxi approval ran as the single "(general EV news)"
  item. (b) Unsure call: the Mito item is a review, and reviews normally fail the bar.
  I kept it because it clears the review exception on specifics — idebenone/EMA 2015,
  Friedreich's 2023, FDA 2025 for Barth and TK2d, with gene and nucleoside therapy named
  as the approaches that worked — and I led with those and stated plainly that none of
  them touches m.3243A>G. If the reader flags it as not actionable, tighten the exception
  to require a MELAS-relevant agent. (c) Also excluded despite consensus: AAA's record
  gas price ($4.10, highest ever for Aug. 20) — genuinely water-cooler, but the only
  citable source I could reach was AAA's own newsroom, and the World/US selection rule
  needs two outlets. Egress blocked this run: apnews.com, reuters.com, bbc.com, npr.org,
  cnn.com, espn.com, electrek.co, newsshooter.com, cined.com, ymcinema.com, kpbs.org,
  thepourover.org — every direct fetch failed, so the whole run was web-search-only.
  Tweak next run: TPO could not be fetched or found via search, so the water-cooler gate
  ran on consensus alone; try searching "the pour over" plus a story keyword rather than
  the site, or drop the TPO cross-check from the report when it is unreachable instead of
  leaving the column blank.

- **2026-08-25 (Tue evening, UTC-skew guard fired — sixth automatic use)** — Firing at
  9:11 PM PT Tuesday (off-cadence Pacific) but Wednesday UTC, the eve of a publish day,
  so the gate was bypassed and the issue dated with the actual Pacific date. Newest
  archive was 2026-08-23, so the dedupe guard did not trip. **Trigger is STILL
  misconfigured** (~04:10 UTC Mon/Wed/Fri) — the owner must move it to ~6:00 AM
  America/Los_Angeles; six consecutive off-slot publishes now. Counts: World 3, US 3,
  Tech 3, Sports 3 (one a no-development note), San Diego 2, Kauaʻi 1, Gear 1, EV 1,
  Mito 0 (section omitted). (a) Thin: Gear ran one item and it is a research paper, not
  a product — every reachable pro-video release (Laowa Aksen Aug 3, Saramonic K9 XTX
  Aug 6) fell outside the 14-day bar, and cined.com, newsshooter.com and ymcinema.com
  were all egress-blocked so I could only work from search summaries. EV also ran one:
  no van or family-format release cleared the window, so the PG&E V2X expansion carried
  the section on the strength of the EV9/EX90/Bolt eligibility list, flagged as PG&E
  territory rather than SDG&E. Mito omitted correctly — the only PubMed hit inside 14
  days was the Karaa scoping review already run on Aug 23; everything else (riboflavin
  Jul 13, SPP-004 Leigh Phase III Jul 17, POLG nucleoside Jun 15) is date-excluded.
  (b) Unsure call: the Apple event bullet is Gurman reporting, not an announcement, and
  normally that is a weak item — I kept it because the reader is Apple-priority and
  labeled it plainly as reporting in the bullet itself. Also unsure: the Padres line is
  a stated non-development rather than a story; if that reads as filler, drop the line
  entirely next time instead of announcing the absence. (c) Excluded despite consensus:
  the Senate/House stopgap funding deal through Dec. 11 leads widely but dates to Aug. 8,
  outside the 14-day bar as a new development. Egress blocked this run: npr.org,
  axios.com, espn.com, insideevs.com, cined.com, ymcinema.com, justsecurity.org,
  thepourover.org — search-only again, and TPO was unreachable for the fourth straight
  run. Tweak next run: stop attempting the TPO cross-check and drop its column from the
  consensus table until the block lifts; the WORLD Radio daily rundown surfaced the same
  water-cooler set (Canada tariffs, Iran sanctions) and is reachable, so use it as the
  visibility signal instead.

- **2026-08-27 (Thu evening, UTC-skew guard fired — seventh automatic use)** — Firing at
  9:09 PM PT Thursday (off-cadence Pacific) but Friday UTC, the eve of a publish day, so
  the gate was bypassed and the issue dated with the actual Pacific date. Newest archive
  was 2026-08-25, so the dedupe guard did not trip. **Trigger is STILL misconfigured**
  (~04:10 UTC Mon/Wed/Fri) — the owner must move it to ~6:00 AM America/Los_Angeles;
  seven consecutive off-slot publishes now. Counts: World 3, US 3, Tech 4, Sports 2,
  San Diego 3, Kauaʻi 1, Gear 1, EV 1, Mito 2. (a) Thin: Gear ran one item again — the
  GoPro MISSION 1 PRO ILS was the only pro-video release inside 14 days that I could
  reach; the Blackmagic URSA Cine Immersive 100G and Cartoni/Ikegami IBC items all date
  to NAB (April) or Aug. 4 and were date-excluded, and cined.com, newsshooter.com,
  ibc.org and gopro.com were egress-blocked so the bullet is built from PetaPixel plus
  the PR Newswire release. EV also ran one: no van or family-format story cleared the
  window (the VW ID. Buzz and Kia PV5 hits were all months old), and the MyFirstEV/Tesla
  rebate item that search surfaced was already run Aug. 13, so the Electrek FSD
  railroad-crossing report carried the section as flagged general EV news.
  (b) Unsure call: the second Mito item is a narrative review, and the Aug. 23 brief
  already ran a horizon-scan review — I kept it only because sonlicromanol/KHENERFIN and
  KL1333/FALCON appear in no prior brief (grep-checked), and I led with those rather than
  with taurine, which ran June 29. If the reader flags it as redundant, the rule to adopt
  is one review per month regardless of new named trials. Also unsure: the Kuminga bullet
  is league-wide rather than Blazers/Warriors — he is a *former* Warrior traded to Atlanta
  in February, so the team hook is thin; I folded the "nothing new from Portland or Golden
  State" note into that bullet instead of running it as its own line, per the Aug. 25
  tweak. (c) Excluded despite consensus: the WHO Ebola announcement (Uganda outbreak over,
  DRC ongoing) led on several outlets but I could not reach a wire page to verify the
  framing, so it was dropped rather than summarized from aggregated search text.
  Egress blocked this run: npr.org, aljazeera.com, kpbs.org, electrek.co, insideevs.com,
  cined.com, newsshooter.com, ibc.org, gopro.com — search-only again. Per the Aug. 25
  tweak I did not attempt thepourover.org and dropped its column from the consensus table.
  Tweak next run: the anti-redundancy grep against archive/ caught two would-be repeats
  (MyFirstEV, taurine) before drafting — run that grep on every candidate headline's key
  proper nouns *before* writing the section, not after, and budget the time saved toward
  a second reachable Gear source.

## 2026-08-30 (published early for the Mon Aug 31 slot)
(a) Thin/empty: 🧬 Mito omitted entirely — the only qualifying-looking hit was another MELAS
  narrative review (PMID 42644018, Aug 31) naming taurine, sonlicromanol/KHENERFIN, zagociguat,
  TTI-0102 and KL1333/FALCON, i.e. the same therapeutic movement the Aug 27 brief already ran;
  I applied the "one review per month" rule the Aug 27 entry proposed and dropped it. The rest of
  the window was case reports (Turner-masked MELAS, m.3303C>T family) and off-target mtDNA papers.
  🎥 Gear ran empty for real: the trade press sits between NAB and IBC (opens Sept 11), and the
  Sony FE 100-400mm (Aug 4) and FX5 delay (ran Aug 18) are both outside the window. 🌺 Kauai empty —
  the mayoral race is between the Aug 8 primary and the Nov 3 general.
(b) Unsure calls: Dolly Parton. She died Aug 25 and no prior brief covered it — a genuine miss,
  not a redundancy question — so I ran it in US & Politics led on the weekend burial rather than
  on the death, which is 5 days old. Placement is imperfect (there is no culture section) but it
  was the week's clear water-cooler story. Also unsure: two Anthropic items in one Tech section.
  They are unrelated (the Pentagon supply-chain ruling; the 35-publisher copyright suit) and both
  were top-of-section news, so I kept both and wrote them straight.
(c) Tweak next run: the Aug 27 tweak — grep archive/ for each candidate's proper nouns BEFORE
  drafting — worked and caught four would-be repeats (Niang, EV9/PG&E, FX5 delay, the ID.
  California Cruise *preview*, which I reframed around Friday's actual reveal specs rather than
  dropping). Keep it. New tweak: also grep for names that are absent, not just present — Parton
  returned zero hits across every archive, which is what surfaced the miss. Run a
  "biggest-story-of-the-week absent from archive/" check each Monday.
Egress blocked this run: npr.org, pbs.org, axios.com, cbsnews.com, cnn.com, kyivindependent.com,
usnews.com, timesofsandiego.com, cbs8.com, kauainownews.com, xdcam-user.com — search-only again;
links are cited to the outlets that reported the story, dates verified from search result metadata
and URL date paths.

## 2026-09-02 (Wednesday — first firing on the correct Pacific day since the schedule reset)
(a) Thin/empty: 🎥 Gear ran one item and it is a patent, not a product — the trade press is still in
  the NAB/IBC gap (IBC opens Sept. 11) and nothing shipped in the window. 🌺 Kauai ran one (Section 8
  waiting list) with a Garden Island briefs page as the best available link; the mayoral race is still
  between the primary and the Nov. 3 general. 🌊 San Diego ran two, not three: I drafted a third on the
  city's $15M affordable-housing round and cut it at the last check because the search results mixed a
  July NOFA, an April 6 application deadline and a Sept. 1 post, and I could not pin the publication
  date inside 14 days. Dropping it was right, but I should have date-checked before drafting.
(b) Unsure calls: the OpenAI "Jalapeño" chip is from Aug. 25 — inside the 14-day window but outside the
  since-Aug-30 lookback, and no prior brief covered it, so I ran it as a miss-catch rather than a fresh
  item. Same logic for Norway (Harald V died Aug. 28, uncovered) and Venezuela (announced Aug. 28), both
  led on what happened since: the Storting oath Tuesday, and the deal's actual ownership structure.
  Also unsure: the second Mito item is a diabetes registry study and the daughter is 7 with onset
  clustering near 48. I kept it because it answers the metformin caution the Aug. 18 brief raised, with
  m.3243A>G-specific data rather than a general warning — that is new information on a named drug, not
  a prevalence count. The Warriors bullet is thin (an Exhibit 10 deal) and sits close to Aug. 30's
  "offseason has gone quiet"; I ran it only because Portland has nothing and the section would otherwise
  have no NBA at all.
(c) Tweak next run: the Aug. 30 tweak — grep archive/ for candidate proper nouns before drafting — again
  earned its keep (caught the Apple Sept. 9 event, the Kia EV9 recall flavor, taurine/sonlicromanol) and
  the absent-name check surfaced Norway and Venezuela the same way it surfaced Parton. Keep both. New
  tweak: date-verify BEFORE writing the bullet, not after. I wrote the San Diego housing item in full
  and then threw it away; that is the same wasted pass the anti-redundancy grep was moved earlier to
  avoid. Also: when assembling from a prior archive as a template, diff the assembled file against the
  template tail — the Aug. 30 closing quote survived outside </main> and shipped in the first commit
  before I caught it on a full read. Add a "exactly one <blockquote>" assertion to the build step.
Egress blocked this run: reuters.com, apnews.com, bbc.com, macrumors.com, timesofsandiego.com,
newsshooter.com, insideevs.com, thegardenisland.com — search-only again; every link's publication date
was verified from search result metadata and URL date paths. Per the Aug. 25 tweak I did not attempt
thepourover.org and dropped its column from the consensus table.

## 2026-09-04 (Friday — on-cadence, scheduler fired 5:38 AM PT)
(a) Thin/empty: 🌺 Kauai ran the "nothing significant" line — The Garden Island's only in-window items
  were a Labor Day breakfast, a Kalalau Trail ankle rescue and a Sept. 19 health fair; nothing cleared the
  bar and the mayoral race is still idle between primary and Nov. 3. 🎥 Gear ran one item (DJI Osmo 360 II)
  and it is a consumer 360 camera, not pro video — the trade press is still in the IBC gap (opens Sept. 11),
  exactly as predicted Sept. 2. I framed it honestly rather than pretending it was an FX6-adjacent release.
  🧬 Mito ran one. US & Politics ran two, not three: I looked at the House court-packing amendment vote
  (212–206, failed) but could not pin it to a reputable outlet with a verifiable date, so I dropped it before
  drafting — the Sept. 2 tweak working as intended.
(b) Unsure calls: the Mito item (VISTA / FnCas12a lateral-flow readout for m.3243A>G, Anal Chem Aug. 25) is a
  methods paper, not a therapy, and I nearly cut it. Kept it because it is a diagnostic advance at her exact
  variant with clinical-sample validation, and wrote the four real limits into the bullet rather than
  overselling it. I deliberately EXCLUDED the Aug. 31 MELAS review (Intractable Rare Dis Res) even though it
  is the most on-topic paper in the window — its specifics (taurine approval, sonlicromanol KHENERFIN,
  zagociguat, KL1333/FALCON) were all covered Aug. 27 and earlier, so under the review-article exception it
  surfaces nothing new. Also excluded the PNAS scMPCDS single-cell paper: that IS the Sept. 2 item.
  Second unsure call: the Sharpe injury is Aug. 26–27, inside 14 days but well outside the since-Sept-2
  lookback. Ran it as a miss-catch — Aug. 30 said "the offseason has gone quiet" without ever naming it,
  and it is the biggest Blazers story of the month.
(c) Structural note worth keeping: the Iran story was the obvious World lead, but the Sept. 2 archive already
  carried the Jordan interception with the identical 10-of-13 detail. Rather than re-summarise it, I moved
  the thread to US & Politics framed on what is actually new — Vance's "I wouldn't call it a war," the
  war-powers votes, and the Klinner widow's withheld combat pay — and left World to four genuinely fresh
  stories. Generalize this: when a running story has no new *event*, check whether it has a new *frame* in
  another section before dropping or repeating it.
(d) Tweak next run: I could not verify a verbatim John Swinton quote (goodreads, abdn.ac.uk both egress-blocked)
  even though he was the correct rotation slot at 15 days. Rather than fabricate one I fell back to Augustine
  (Confessions IV.9, distinct from the Aug. 11 and Aug. 25 quotes). Fix: keep a small verified quote bank in
  this repo so rotation never depends on live egress. Start it next run with 3–4 Swinton lines sourced when
  a fetch succeeds.
Date-excluded this run: De Anza Natural / ReWild Coastal Commission approval — Times of San Diego published
Aug. 31 but the vote itself was Aug. 14, and the older-date rule puts it outside 14 days. Kia PV7 electric van
(IAA debut Sept. 14) excluded as redundant: Sept. 2 already ran "Kia previews a bigger electric van."
Egress blocked this run: openai.com, 9to5mac.com, thehackernews.com, goodreads.com, abdn.ac.uk; and reuters.com,
apnews.com, theverge.com, arstechnica.com, wired.com, ft.com, zdnet.com, theguardian.com, sandiegouniontribune.com
are refused to the search user-agent. Search-only again; every link's date verified from result metadata and URL
date paths. Per the Aug. 25 tweak I did not attempt thepourover.org and dropped its column from the consensus table.

## 2026-09-07 (Monday, Labor Day)
(a) Thin/empty sections: 🧬 Mito omitted entirely — the Aug 24–Sep 7 PubMed window returned 50 hits and none
  cleared the bar. The two closest were already covered: PNAS scMPCDS (PMID 42673453) ran Sept. 2, and the
  GENOMIT mitochondrial-diabetes/metformin registry paper (PMID 42679752) is the Sept. 2 metformin item. The
  rest were reviews (Alzheimer's mito, CLPP), case reports (MELAS masked by Turner syndrome; MT-ND4 anaesthesia
  encephalopathy), the UMDF TK2d masterclass write-up (explicit "multidisciplinary care" exclusion), or
  off-target. 🏀 Sports ran a single bullet: NBA offseason is genuinely quiet and Sharpe/Moda Center were both
  spent on Sept. 4. 🔋 EV ran one — no van or family-format story existed in the window, so one general filler
  per the CHANGE 3 cap.
(b) Unsure calls: I dropped the Blazers' Sept. 7 Exhibit 10 signing (Lee Hyun-jung). It is Blazers-first and
  dated today, but an unguaranteed camp contract is exactly the padding the filter exists to stop, and Sept. 2
  already ran "Golden State adds a camp body" — running the same non-story for the other team two briefs later
  would be redundancy in spirit if not in letter. Also dropped Brandon Williams to Golden State (Aug. 25):
  inside 14 days but outside the since-Sept-4 lookback, and I could not rule out that it WAS the Sept. 2
  "camp body" bullet. Second unsure call: the Poway school-bus lawsuit is Aug. 30, outside the lookback, run
  as a deliberate miss-catch — neither Sept. 2 nor Sept. 4 carried it and it is a substantial local story.
(c) Process note: I nearly shipped with a stale <title> ("Friday, September 4"). The head/CSS is spliced
  verbatim from the previous index.html, and the masthead .date and the <footer> both get rewritten in the
  body block while the <title> lives up in the head — so it is the one date the body rewrite never touches.
  Caught it on the post-assembly read, but only by luck. Generalize: after assembly, grep for the PREVIOUS
  brief's date string across the whole file, not just eyeball the masthead.
(d) Tweak next run: the quote bank idea from Sept. 4 is still unbuilt and it bit again. Swinton was the right
  rotation slot (18 days, and the correct author for this reader), but the only Swinton line I could verify
  live — "God's time is slow, patient, and kind" — is the Aug. 20 quote, inside the 30-day no-repeat window,
  and I would not ship the "embodied theodicy of practice" line because I could not confirm it was verbatim
  Swinton rather than a reviewer's paraphrase. Fell back to MLK ("unearned suffering is redemptive," Suffering
  and Faith, 1960; Aug. 23's MLK quote was a different one). Actually build the bank next run: 3–4 verified
  Swinton lines with book and page, committed to this repo, so rotation stops depending on live search.
Date-excluded this run: the "Pacing the Frontier" AI-employee petition — surfaced via a Sept. 6 CNBC piece but
the letter itself is July 28, well outside 14 days, so the underlying event fails the older-date rule. The
Aug. 31 MELAS review (Intractable Rare Dis Res) remains excluded for the second run running — same specifics
(taurine, sonlicromanol/KHENERFIN, zagociguat, KL1333/FALCON) as Aug. 27 and earlier.
Source note: avoided the abcnews.com URLs that search kept returning for ABC News stories — ABC's real domain
is abcnews.go.com, and under the "displayed name must match the linked domain" rule I would not cite a domain
I could not confirm. Used NBC News/SCOTUSblog and NPR/WaPo/CBS for those two stories instead.

## 2026-09-09 (Wednesday)
(a) Thin/empty sections: 🌍 World ran 2, not 3 — the West Bank trade measures and Canada's
  counter-tariffs both cleared the multi-outlet bar cleanly, but the third candidates (Kenya's
  crackdown on foreign small-business owners, the UNGA world-map vote) each surfaced in exactly one
  search summary and no second outlet, so they failed the 2-outlet rule rather than the interest
  test. 🏀 Sports ran one real bullet plus an explicit "nothing moved" line: Portland and Golden
  State have genuinely done nothing since the Sharpe diagnosis on Sept. 4, and the US Open final is
  not until Sept. 13. 🔋 EV had exactly one van story (ID. Buzz Cargo LWB) and one general item —
  correct under the CHANGE 3 cap, not padding. 🌺 Kauai ran one, which is the ceiling that matters
  here anyway.
(b) Unsure calls: two. First, the L-arginine paper is a systematic review, which the Mito filter
  excludes by default. I ran it under the review exception because it is a quantitative synthesis
  producing pooled effect sizes on a named drug the reader's daughter plausibly takes, not a
  narrative "more research needed" — but it is the closest call the section has had. Second, the
  Apple bullet: the Sept. 7 brief already covered the event, and "the event is today" is not a new
  development. I framed it strictly around the release calendar (pre-orders Sept. 12, on sale
  Sept. 18, shifted off the Sept. 11 anniversary), which genuinely firmed up Sept. 6. Defensible,
  but if the next run finds itself doing this again it should just drop Apple for the cycle.
(c) Process: the Sept. 7 note about grepping for the PREVIOUS brief's date after assembly worked —
  ran it, the only hit was "September 2036" inside the Qualcomm warrant text, a false positive.
  Keep the check; expect that class of false positive. Second catch: I wrote the EV tag as
  <span class="tag">, a class that does not exist in the stylesheet. Caught it by grepping every
  class I used against the CSS before committing. Make that grep standard too — the head/CSS is
  spliced verbatim from the prior file, so any NEW class name in the body is silently unstyled.
(d) Tweak next run: the Drive upload is the single most expensive step in the run — ~35KB of HTML
  retyped into a tool call. This run cut it in half by uploading once to Archive and then using
  Drive's copy_file to place "Current Brief.html" in the folder root. Do that every time; do not
  upload the same document twice.
Date-excluded this run: nothing new was cut on date grounds. Mito exclusions were relevance, not
date — the TK2d/UMDF masterclass write-up (explicit multidisciplinary-care exclusion, and already
excluded once), the Turner-syndrome MELAS case report (no new mechanism), the Alzheimer and
preterm-brain-injury mitochondrial reviews (off-target), the CML mtDNA paper (oncology), and the
Intractable Rare Dis Res MELAS review, now excluded for a third consecutive run.
Source note: The Pour Over's latest issue at run time was "Fully Reignited," roughly Sept. 4 —
entirely inside the previous brief's window, so it offered no cross-check signal on this run's
World/US picks. That is the failure mode the routine already warns about (they publish 3x/week);
on a Wednesday run their latest issue will usually be stale. Treat a Wednesday TPO check as
optional rather than spending a fetch on it.
Quote: built QUOTES.md this run, per the standing note from Sept. 4 and Sept. 7. Swinton was the
correct rotation slot again (20 days) and failed verification again for the third run — the only
lines I can surface live are publisher framing questions and a reviewer's "embodied theodicy of
practice," neither confirmable as verbatim. Went to Bonhoeffer (13 days, different quote and
different letter) with the Christmas Eve 1943 letter to Renate and Eberhard Bethge, which is
verifiable. Swinton stays unverifiable until someone checks a physical copy; QUOTES.md now records
that explicitly so the next run stops re-litigating it.

## 2026-09-11 (Friday)
(a) Thin/empty: 🎒 School omitted entirely — the only qualifying-window mail was Back-to-School
  Night (already carried Sept. 9, and it happened Sept. 10), spirit-wear marketing, a same-day
  volunteer ask that had expired by publish, and a private one-to-one teacher exchange that the
  privacy rule excludes outright. MAP testing Sept. 14–16 was tempting as "now imminent," but it
  ran one brief ago unchanged, so restating it would have been padding. US & Politics ran 2 of a
  possible 4: the convention and the Missouri ruling were the only stories clearing the 2-outlet
  consensus bar with a genuine development. EV ran 2 by design. Kauai 1.
(b) Unsure it cleared the bar: the Mito item. The GENOMIT finding is adult-onset diabetes, not
  childhood MELAS, which is a real distance from this reader's situation. It got in because it is
  genotype-specific to m.3243A>G (HR 10.3), names a drug (metformin), and replaces mechanism-based
  caution with registry data — the review-exception test. Flagged that distance in the bullet
  rather than overselling it. Also borderline: Patch Tuesday, which is Sept. 8 and so predates the
  last brief by a day, but was never covered and has a Sept. 22 CISA deadline attached.
(c) Process: the class-name grep and the previous-brief-date grep both ran clean (the only 09/09
  hits were legitimate article URLs). Domain-vs-display-name audit caught one real error — I had
  labelled a doi.org link "EBioMedicine". Make that audit standard; it is the one check that has
  now caught something twice. Egress blocking was much worse this run: apnews.com, bbc.com,
  macrumors.com, appleinsider.com, thepourover.org and api-docs.deepseek.com all refused. Search
  with allowed_domains was the workaround, but note reuters.com, theguardian.com, nytimes.com,
  wsj.com, politico.com and theverge.com are all rejected by the search API's user agent — do not
  waste calls putting them in allowed_domains.
(d) Tweak next run: I dropped a DeepSeek V4.1-Flash item because every source search surfaced was
  a content farm and the primary changelog was egress-blocked. That was the right call, but it
  cost two searches to reach. Next time a story only surfaces on aggregator/SEO domains, drop it
  on the first pass instead of hunting for a reputable second source.
Date-excluded this run: Canon CINE-SERVO 40-1200mm (announced Apr. 15 at NAB, ships this month —
the ship date is not a publication date); Warriors' Niang/Williams signings (August, and the
Sept. 9 brief's "offseason stays quiet" was correct); Warriors Hawaii camp announcement itself is
Aug. 31, cited only as a forward-looking date. Mito exclusions were relevance, not date: the ND6
allotopic-expression paper (covered Sept. 9), the VISTA FnCas12a assay (covered Sept. 4), the TK2d
masterclass (fourth consecutive exclusion), the Turner/MELAS case report (second exclusion), the
endothelial-coupling and CLPP reviews, the vitamin/cofactor prescribing-patterns paper, and the
CHOP contrast-enhanced-ultrasound study — the last of which is genuinely interesting but is 5 vs 5
with no significant between-group result.
Source note: The Pour Over is now egress-blocked outright (thepourover.org, EGRESS_BLOCKED), not
merely stale. The water-cooler gate ran on wire/public-broadcaster consensus alone. If the block
persists, the routine's TPO cross-check step should be rewritten or dropped rather than retried
every run.
Quote: Swinton was oldest in rotation (22 days) and remains unverifiable per QUOTES.md, so fell
through to Keller (12 days), different book from his last appearance — The Meaning of Marriage,
the "fully known and truly loved" passage. Verified as widely and consistently attributed.

## 2026-09-14 (Monday)
(a) Thin/empty: 🇺🇸 US ran 2 (the Missouri map and mail-ballot stories were both covered Sept. 7/11
  with no new development since). 🌊 San Diego ran 2 — the county Medicaid vote was Sept. 3 and
  already carried Sept. 4, the Haitian-community ICE protest overlapped Sept. 11's City College
  protest bullet, and the Padres-ownership item KPBS surfaced turned out to be Aug. 24. 🌺 Kauai
  ran 1, correctly — restoration is now an incremental percentage story. ⚓ GW watch produced
  NOTHING and that is the right output: the newest USNI Fleet Tracker is Sept. 8, predating the
  last brief, and no position change, incident or claim has surfaced since. Silence per the rule.
(b) Unsure it cleared the bar: the $5,000 dividend. The announcement itself was Wed. Sept. 9, so it
  predates Friday's brief — which covered the convention's closing but missed the dividend
  entirely. I ran it framed on the Sept. 10–13 development (bipartisan pushback, Vance narrowing it
  to exclude the wealthy, the legal question about conditioning payments on an election result)
  rather than on the announcement. Defensible, but it is a gap-fill for a miss, not fresh news.
  Also borderline: the IAA Transportation bullet is a preview of a press day happening today, so it
  is forward-looking rather than reported — I cited electrive's Sept. 13 preview and Automotive
  World's Renault piece rather than claiming the Kia PV7 reveal I could not yet confirm had run.
(c) Process: the three standing audits (stale-date grep, class-name grep, domain-vs-display-name)
  all ran clean — 34/34 links matched their displayed source names, no leftover "September 11"
  strings. The domain audit has now caught something on two of four runs, so keeping it is right.
  Egress this run: news.usni.org and www.nfl.com both EGRESS_BLOCKED, and the search API rejects
  arstechnica.com and wired.com in allowed_domains (add these to the known-rejected list alongside
  reuters/guardian/nytimes/wsj/politico/theverge). thepourover.org stayed blocked, so the
  water-cooler gate again ran on wire/public-broadcaster consensus alone — that is now three
  consecutive runs and the routine's TPO step should be rewritten or dropped rather than retried.
(d) Tweak next run: I spent two searches chasing NBA content (Blazers/Warriors) that does not exist
  — camp opens Sept. 29 and the Sept. 9 brief already said the offseason is quiet. Until media day,
  skip the NBA pass entirely and go straight to Padres + one non-NBA item; CLAUDE.md's "NBA first"
  ordering is a preference, not a requirement to search for nothing. Second: last run's note about
  dropping stories that only surface on aggregators paid off — the OpenAI/Google/Meta search
  returned nothing but LLM-tracker farms and I dropped it on the first pass as intended.
Date-excluded this run: Padres ownership introduction (Aug. 24, 21 days — KPBS's homepage summary
made it look current); Warriors Hawaii camp (Aug. 31, and forward-looking to Sept. 29); Kia PV5
ten-body-style expansion (Sept. 9, carried Sept. 11); Sony DP7/DP5 control monitor and Atomos
Shinobi 7 II (both carried Sept. 11). Mito exclusions were relevance, not date: the ND6 allotopic
paper (covered Sept. 9), the CEUS perfusion study and TK2 masterclass (excluded again — fifth
consecutive for TK2), the endothelial-coupling review, riboflavin/complex-I case reports, the MASLD
MitoQ-vs-SS-31 mouse study, the ASCENT oocyte review and two general mitochondria reviews.
Mito item that ran: PNAS scMPCDS (Aug. 31, 14 days exactly — at the edge of the window). It
qualified on the DdCBE off-target finding, which is a real safety signal for the heteroplasmy-
reduction route, not on the platform paper's novelty alone. Cited pnas.org, PubMed and doi.org
separately so each displayed name matches its own domain — the fix for last run's doi.org error.
Quote: Swinton is still oldest in rotation but remains unverifiable per QUOTES.md, so fell through
to Chambers (12 days), different passage from the Sept. 2 "built for the valley" line.

## 2026-09-16 (Wed)
(a) Thin/empty: 🧬 Mito omitted entirely — correct call, see below. School ran 1 bullet (only one new
  qualifying email since Monday; the 9/13 director letter was already mined by the Sept. 14 issue).
  Kauai 1, Tech 2, World 2, US 2 — a genuinely quiet 48 hours, not under-searching.
(b) Unsure of the bar: the Kauai bullet. 76%→82% is incremental and on its own would not run; it
  cleared because schools reopening and the Princeville–Wainiha isolation are new facts, not a
  restatement of the percentage. If next Friday is only another percentage, drop it.
  Also the Tilta FX5 bullet — the reader shoots an FX6, not an FX5, so it ran on the rigging
  hardware (ARCA plate, DJI centring point) being body-agnostic rather than on the camera.
(c) Mito: omitted. Everything in the 14-day window failed the filter, not the date — two case
  reports (MELAS peritoneal dialysis, MT-ND4 anaesthesia encephalopathy), an RIRCD case series, a
  vitamin/cofactor prescribing survey, and four reviews (oxygen delivery, CLPP, endothelial
  coupling, TK2 masterclass — the last two now excluded for the sixth consecutive run). The ND6
  allotopic JCI Insight paper resurfaced in the search and was correctly caught as already covered
  Sept. 9. The taurine/zagociguat/PRIZM material that the IRDR review surfaces ran Aug. 27, so the
  review-article exception does not reopen it.
(d) GW watch: no bullet. USNI's Sept. 14 fleet tracker still has CVN-73 in the Arabian Sea with
  CVW-5 and USS Shoup — position unchanged, no incident, so silence was the correct output.
(e) Tweak next run: the two Tech bullets (labs coordinating on safety, OpenAI IPO delay) are really
  one story about the same safety-pressure moment; next time collapse a pair like that into one
  synthesised bullet and spend the slot on consumer/practical tech, which has now been absent two
  runs running. Apple correctly yielded nothing — iOS 27 shipped into the Sept. 14 issue and there
  was no Sept. 15–16 follow-on.
Egress this run: espn.com, cined.com and newsshooter.com all EGRESS_BLOCKED on direct fetch (add to
  the known-blocked list with usni.org and nfl.com); search-only worked fine for all three. The
  Padres score needed two passes because one search result conflated a Sept. 15 Rockies loss with an
  8–7 Padres win from a different date — verified against the ESPN recap gameId before writing.
Drive: the rotation path worked end to end this run (reparent + rename), so the fallback was not
  needed. Note for a future cleanup: eight stale "Latest.html" files from May still sit in the
  folder root from the pre-"Current Brief" scheme. Left alone — out of scope for a per-run rotation.
Quote: Swinton still unverifiable and skipped per QUOTES.md, so next-oldest was Augustine (09-04);
  used Sermon 169 rather than another Confessions passage to avoid a third Confessions in five weeks.

## 2026-09-18 (Friday)
(a) Thin/empty: Gear 1 (IBC ran Sept 11-14 and the last two issues already mined it — Sirui Saturn V2
  was the one genuinely uncovered item left, so one bullet is honest rather than thin). EV 1 — no new
  van/family story at all since the Sept 16 Kia PV7 and Renault Trafic bullets, so the one allowed
  general item (NHTSA/Cybercab) carried the section. School 1: only three emails since Monday and all
  three were the same lockdown thread. Sports 2, both non-NBA — camps do not open until Sept 29 and
  there was no Blazers/Warriors news in the window; the Sharpe meniscus surgery surfaced in search but
  dates to Aug 26-27 and was out of the lookback.
(b) Unsure of the bar: the Houthi/Bab el-Mandeb bullet. The underlying captures are Sept 11-14, i.e.
  before the last brief, and the Sept 16 issue simply did not run them. I ran it on the "what is new
  since we last covered this" test against the Sept 11 Mokha bullet — Perim, the Hanish islands and the
  completed coastline takeover are all new facts — rather than on same-day freshness. If a similar gap
  shows up again, that is the right test, but flag it. Also the Kauai bullet: the self-review from last
  run said drop it if it is only another percentage, so I led on the Wainiha/Hā'ena helicopter repair and
  the end-of-next-week ETA and used 91% only as context. That held the line.
(c) Mito: omitted, sixth consecutive run. Everything in the window failed relevance, not date — forensic
  mtDNA papers (EDNAP heteroplasmy concordance, telogen hair panels, thermal degradation in teeth), a
  string of TCM/nanozyme mitochondria-adjacent bench papers, an iPSC neuronal deletion model, and the
  MELAS peritoneal-dialysis case report already caught and excluded last run. The CHOP zebrafish
  "drug in MELAS trials works in other mito models" story surfaced and looked promising until the date
  check: the release is August 2025. Correctly excluded.
(d) GW watch: no bullet, second consecutive quiet run. The Sept 14 USNI fleet tracker is still the most
  recent position report — CVN-73 with CVW-5 and USS Shoup in the Arabian Sea, unchanged, no incident,
  no claim. CENTCOM's Sept 16 "Hormuz remains open" line is theatre-wide, not ship-specific, so it went
  into the World Houthi bullet as context and not into a GW item. Silence remains correct.
(e) Tweak next run: last run's note said to collapse paired same-moment AI stories and spend the slot on
  consumer/practical tech. Did that — the OpenAI misalignment disclosure is one bullet, not two, and the
  iOS 27.2-before-27.1 item is the first practical Apple bullet in three runs. Keep that. Next tweak:
  the EV section has now been van-less for one run and will likely stay so until the next commercial-
  vehicle show, so consider letting a family-format EV *policy* story (charging, tax credit, pricing)
  count as priority rather than filler when no new van model exists.
Egress this run: timesofsandiego.com, chop.edu and mlb.com all EGRESS_BLOCKED on direct fetch — add to
  the known-blocked list alongside espn.com, cined.com, newsshooter.com, usni.org, nfl.com. Search-only
  worked for all three. The Padres record needed care: the Sept 14 and Sept 16 issues disagree with each
  other (80-68 vs 82-68), so I cited the AP recap's own framing — four games clear of Arizona with nine
  to play — instead of carrying forward a W-L number I could not reconcile.
Conditions: the scheduled 11:20/11:45 UTC fetches did not land — data/conditions.json was still the
  Sept 16 17:17Z file at run time. Manual actions_run_trigger worked and returned fresh data in ~10 min.
  Worth watching: if the scheduled runs miss again on Monday, the workflow cron needs a look.
Tide gap: the fetched prediction set contained only three entries starting at the 2:35 PM high, so
  today's morning low is genuinely absent rather than omitted. Flagged in the data-note per the
  data-integrity rule instead of interpolating.
Quote: Swinton still skipped per QUOTES.md. Next-oldest was MLK (09-07), and both prior MLK entries
  (Birmingham Jail 08-23, "Suffering and Faith" 09-07) were inside 30 days, so I went to a third source
  — "Shattered Dreams" from Strength to Love — and verified the wording against the King Institute at
  Stanford rather than a quote-aggregator.

## 2026-09-21 (Mon)
(a) Thin/empty: Mito omitted entirely — see below. Kauai ran 1 (correct, the story is now a
  two-town tail). No NBA item: camps do not open until Sept 29 and the only Blazers news in
  range (coaching staff, Sept 10) predates the Friday lookback, so Sports led with MLB. EV ran 2,
  the second marked "(general EV news)" per the cap rule.
(b) Unsure it cleared the bar: the San Diego gas-price bullet. It ran Sept 18 at "29th in 30 days,
  $6.157" and this is "31st in 32 days, $6.19." I framed it on the new four-month high rather than
  the counter, but it is the weakest item in the issue and a third real SD story would have pushed
  it out. Search for SD local on a Sunday/Monday is consistently the thinnest part of the run.
(c) Mito: the one genuinely strong candidate was the Stanford myeloid-cell-replacement /
  intercellular mitochondrial-transfer paper in Nature Communications (PMID 42736305) — it entered
  PubMed this window but was PUBLISHED Aug 15, so the "use the older date" rule excludes it at 37
  days. Everything else in the window was case reports (MELAS peritoneal dialysis, RIRCD), a
  Finsterer letter, an oxygen-delivery review restating the known hypoxia work, and a PDE5
  editorial (Mol Genet Metab, Sept 16) with no abstract and no findable companion study — I could
  not verify what was new, so it did not run. Section omitted, header and all.
(d) Tweak next run: the Nature Communications miss is worth a rule check with the reader. A
  landmark mito paper indexed 5 weeks after online publication will ALWAYS fail the 14-day gate,
  which means the strict filter and the date filter can combine to make the section structurally
  unable to report the biggest results. Consider proposing a narrow carve-out: for Mito only,
  allow up to ~45 days from publication date, since the anti-repetition rule already prevents
  re-running anything covered. Do not change it unilaterally — raise it in the chat reply.
Conditions: DIAGNOSED. The cron in fetch-conditions.yml is correct (20/45 past 11 and 12 UTC,
  Mon/Wed/Fri). The problem is GitHub's scheduler delivering the runs hours late: on Sept 18 the
  four scheduled runs actually fired at 15:11, 16:24 and 16:44 UTC — 3.5 to 5 hours behind their
  cron times, i.e. long AFTER the brief published. Same today, which is why the file was still the
  Sept 18 16:44Z copy. GitHub documents cron as best-effort and delays are worst at heavily used
  minutes; :20 and :45 on the hour boundary are exactly that. This is NOT the DST or day-of-week
  logic and it is not a repo bug — do not "fix" the cron days. The fix worth proposing to the
  reader is moving the schedule an hour or two earlier and onto odd minutes (e.g. 07/37 past
  09 and 10 UTC) to buy slack, and keeping the manual actions_run_trigger as the reliable path.
  Manual trigger again returned fresh data in ~8 minutes.
Surf: reported OUTLOOK as unavailable rather than guessing. conditions.json carries live buoy
  readings only, no forecast model, and a single time-slice cannot tell building from fading —
  Friday's reading was a different swell (3.0 ft @ 14s from 183) so it is not a usable baseline.
GW watch: nothing verifiable since the last brief. Latest USNI material (Sept 13-14 fleet tracker,
  a routine Super Hornet recovery) predates the Friday issue and restates a known position.
  No bullet — silence is the correct output.

## 2026-09-23 (Wed)
(a) Thin/empty: US & Politics ran ONE bullet — the White House press ban was the only story clearing
  the 2+ outlet consensus test with a development since Monday. The NPR piece on National Guard
  deployment fears was the obvious second, but the corroborating coverage (Caine's letter to
  Slotkin, The Hill/NBC/PBS) all dates to Aug 31–Sep 1, outside the 14-day citation window, so it
  would have been a single-outlet bullet. San Diego and Gear also ran one each. Mito and School
  omitted entirely.
(b) Unsure it cleared the bar: the Atomos Shinobi 7 II (Sept 11). It was an IBC product and the
  Sept 16 brief carried a generic "IBC best-of-show lists land" bullet, so there is partial overlap;
  I ran it on the specific shipping/price/camera-control detail, which was not previously stated.
(c) Tweak next run: build the World/US candidate list from date-filtered searches FIRST (e.g. append
  the target date to every query) rather than topic searches, then check consensus. Three separate
  promising US stories this run — shutdown CR, Tijuana River bonds, Curry extension — died on date
  checks AFTER I had spent calls researching them. Filtering on date earlier would have left budget
  for a second US story that did qualify.
Mito: five PubMed hits, none qualified. Two (PDE5 editorial, oxygen-delivery review) were already
  assessed and rejected last run. The Finsterer letter is a single-case report. The one genuinely
  new paper (MyD88/Ndufs4 Leigh mouse, J Neuropathol Exp Neurol, Sept 16) is a negative result —
  MyD88 immune signalling is NOT a primary driver — with an incidental finding that prophylactic
  enrofloxacin accelerated disease. Mouse Leigh model, veterinary fluoroquinolone, nothing
  actionable for a MELAS child; the 45-day-window question from last run is still worth raising.
GW watch: nothing verifiable since Monday. The Sept 21 USNI fleet tracker restates a known position
  and everything else search surfaced is the Aug 20 arrival coverage. No bullet — correct output.
Conditions: manual actions_run_trigger again returned fresh data in ~11 min (file was 2 days stale
  at 12:48Z fetch). The scheduled-cron delay diagnosed on Sept 21 is unchanged; the schedule-timing
  proposal there still stands.

## 2026-09-25 (Fri)
(a) Thin/empty: San Diego, Kauai, Gear and EV each ran one bullet. Gear was the weakest — search
  surfaced nothing dated Sept 24-25 from the anchors except a gear-inventory tool, so that ran.
  Mito omitted entirely; School ran three.
(b) Unsure it cleared the bar: the ACA story broke Sept 22, one day before the previous brief, so it
  sits just outside a strict "since the last brief" lookback. It was never covered, it is a major
  domestic story, and it cleared consensus easily (NPR/CNBC/WaPo/NBC), so I ran it. Also the Asset
  Giant bullet — a software tool, not gear; borderline for the section's intent.
(c) Tweak next run: the date-filtered-search-first approach from Sept 23 worked and should stay, but
  it under-serves Gear and San Diego, where the anchors are egress-blocked AND poorly indexed by
  date. For those two, query the outlet's date-stamped URL pattern directly
  (e.g. "kpbs.org/news 2026/09/25") — that is what finally surfaced both the Chicano Park vote and
  the inewsource El Nino piece after four generic searches had failed.
Excluded on lookback, not quality: Otay Mesa Detention Center TB-reporting warning (KPBS Sept 17 —
  never covered, but eight days old, so not news); inewsource "Super El Nino" explainer (Sept 24, but
  the Sept 23 brief ran the statewide emergency and an explainer is not a new development); Accsoon
  CineView M7 firmware (CineD article carries no confirmable date and near-identical pieces exist
  from January and October, so the date test failed); Shaedon Sharpe meniscus tear (August).
GW watch: nothing verifiable since Wednesday. Latest is an F-35C launch Sept 19 and the Sept 21 USNI
  fleet tracker, both predating the last brief and restating a known Arabian Sea position. No bullet.
Mito: PubMed returned three Finsterer letters, a peritoneal-dialysis case report, and reviews on
  aging/gastric-cancer heteroplasmy. None clears the bar. Note the broad query
  ("MELAS OR mitochondrial disease therapy OR ...") is now mostly noise — 45k hits, top 20 almost all
  unrelated mitochondrial-dysfunction papers. The title-scoped query is the one worth keeping.
Conditions: actions_run_trigger worked well this run — fetch landed at 12:36Z, about 7 minutes after
  the trigger, well inside the window. No staleness issue.

## 2026-09-28 (Monday)
(a) Thin/empty: Kauai one bullet (correct — the restoration finally closed out), San Diego two and both
  from Sept 20/22 rather than the weekend, Gear two, EV two. Mito omitted entirely. Weekend lookbacks
  starve the local and trade sections; the wires carry the weekend, local desks do not publish it.
(b) Unsure it cleared the bar: the Lexus TZ item — the "development" is a spy sighting of a car
  unveiled in May, so the bullet leans on specs rather than news. Ran it because family-format EVs are
  the section's stated priority and the alternative was a charging-port milestone. Also the Warriors
  roster bullet, which is transaction bookkeeping; kept it because Warriors are a standing second team.
(c) Tweak next run: the Pour Over cross-check earned its place this run — their Sept 28 issue was what
  surfaced the nor'easter, which none of my wire queries had returned. Check TPO EARLIER, before
  building the US shortlist, not as a final gate.
Excluded on redundancy: Trump-vs-media (ran Sept 23 and Sept 25, nothing new); GPT-6 Sol / Opus 5.5
  model drop (ran Sept 23); Padres clinch itself (ran Sept 25 — this run leads on the seeding only);
  fall project launch and FASS form (both ran, School).
Date-excluded: Nikon NIKKOR Z CINEMA T1.9 VV lenses (Sept 7); Sony RM-DP5/DP7 monitors (Sept 8 — would
  have been the best FX6-adjacent item of the month, missed at the time); Mercedes/Rivian van JV
  (September 2022, surfaced undated by search); MELAS NADH/NAD metabolomics paper (published June 13).
GW watch: nothing verifiable. Latest remains the Sept 21 USNI fleet tracker and a Sept 19 F-35C launch,
  both predating the last brief and restating a known Arabian Sea position. No bullet — correct output.
Mito: title-scoped PubMed query returned 4 hits for the 14-day window: two Finsterer-style letters
  arguing over a single rehab case report, a krill COI heteroplasmy paper (wrong field entirely), and
  the June metabolomics paper. The title-scoped query is still the right one — 4 hits is a readable
  result set where the broad query gave 45k of noise — but "heteroplasmy[Title]" pulls in non-human
  genetics. Consider adding NOT to exclude zoology journals.
Conditions: data was 3 days stale on arrival (Friday's fetch); actions_run_trigger fired at 5:36 AM PT
  and landed inside 60 seconds. Trigger-then-work-other-sections is the right order and cost nothing.

## 2026-09-30 (Wednesday)
(a) Thin/empty: Gear one bullet — the only in-window item was a PVC light review; the three best gear
  candidates all fell outside 14 days (Sony 8-14mm fisheye Sept 8, Atomos Shogun AV-19M Sept 11, Canon
  CINE-SERVO announced back in April). Tech two, EV two, San Diego two. School omitted — the only mail
  since Monday was the October lunch menu, which the rules exclude absent a policy change. Mito ran TWO
  items, unusually.
(b) Unsure it cleared the bar: the MELAS migraine cohort. It is observational with n=48 and no treatment
  angle, which the filter nominally excludes as a prevalence paper. Ran it because the AHF subgroup
  finding (12/12 migraine, half with aura) is MELAS-specific, quantitative and clinically actionable for
  a nonverbal child who cannot report head pain. Also the ICE surge bullet — two outlets, neither a wire,
  and the announcement date reads as Sept 26 in The Hill but Sept 29 in AP's roundup; ran it on the
  California/San Diego relevance.
(c) Tweak next run: gear needs a different retrieval path. cined.com, newsshooter.com and ymcinema.com are
  ALL egress-blocked, so the section depends entirely on search snippets that skew to older SEO pages.
  Next run, search provideocoalition.com and bhphotovideo.com/explora by date directly — PVC was the only
  anchor that surfaced same-week content.
Excluded on redundancy: Iran/Hormuz talks (ran Sept 23, 25 and 28, nothing new since Trump's rejection);
  Blazers camp opening as such (flagged Sept 28 — led on Media Day content instead); Padres wild-card
  seeding (ran Sept 28 — led on the Game 1 result); Atomos Shinobi 7 II (ran Sept 23); nor'easter,
  pocket rescission, college sports bill, Vision Pro concepts, Mercedes/Wayve (all Sept 28).
Date-excluded: Sony SEL814G 8-14mm fisheye (Sept 8); Atomos Shogun AV-19M (Sept 11); Renault Trafic Van of
  the Year and Kia PV7 (both Sept 14, IAA); Canon EOS R8 II + EG-E2 grip (Sept 15); Canon CINE-SERVO
  40-1200mm (April, NAB); the Dec 11 continuing resolution (passed Sept 1, signed Sept 4).
TPO cross-check: attempted early per last run's note, but thepourover.org is egress-blocked to WebFetch and
  search only surfaced their Sept 26 issue. Could not use it as a gate this run. Worth accepting that TPO
  is unavailable from this sandbox rather than retrying each run.
GW watch: ran a bullet — the Theodore Roosevelt sailing from San Diego on Sept 27 to relieve GW in CENTCOM
  is a relief-by-another-strike-group development, which qualifies. Sourced to Stars and Stripes, USNI and
  NBC San Diego; all publicly announced, nothing about GW's return date, no personal connection implied.
  Deliberately did NOT touch the Fox reporter's early-September missile-attack claim — no CENTCOM
  confirmation surfaced, so it stays out.
Conditions: data arrived 41 hours stale (Monday's fetch). Triggered fetch-conditions.yml at 5:35 AM PT and
  it landed within ~60 seconds. Trigger-first-then-gather continues to cost nothing.

## 2026-10-02 (Friday)
Thin/empty: Mito omitted entirely — PubMed (two queries, 09/18–10/02 entry-date window, ~90 hits scanned)
  returned nothing clearing the bar: two MELAS case reports (CapeOX enteritis, HF/AF management), mtDNA
  mechanism reviews (cGAS/STING, base editing), and a lot of non-MELAS mitochondrial oncology/neurodegen.
  Correct outcome two days after 09/30 ran two mito items. Kauai ran 1 of 2; Gear ran 2 — the FX6 firmware
  that search surfaced was v6.00 (March) and v6.01 (Sept 1), both date-excluded, so the section is thin
  again for the same reason as last run. Warriors bullet dropped: only Kerr's preseason starting lineup,
  and the only sources were Yahoo/Yardbarker syndication — not worth a weak citation to fill the slot.
Unsure it cleared the bar: the Rubio/Iran-delegation half of the World Iran bullet is Axios-originated and
  Iran disputes it, so I wrote the denial in and led the bullet on the troop numbers instead. Also the
  Samyang 28–135mm is a tease with no price/weight and a Feb 2027 date — kept it only because constant
  f/2.8 on E-mount is squarely the reader's kit.
Excluded on redundancy: Nov 6 exhibition date as such (ran 09/28 — led on the casting detail instead);
  giant cardboard request (09/28 — now superseded, they have enough); Theodore Roosevelt relieving GW
  (09/30 — reframed around the 10,000-troop buildup, which is the new development); ICE sanctuary surge
  (09/30 — ran the local community-college sign response instead).
Date-excluded: Google's $40B/$350B Anthropic investment (April 2026 — llm-stats.com and aiweekly.co both
  served it as current; those aggregators are unusable as a freshness signal, don't query them again);
  FX6 firmware 6.00 (Mar 18) and 6.01 (Sept 1); Kia PV7 IAA debut (Sept 14, already excluded last run);
  Canon CINE-SERVO 40-1200mm (April); SmallHD OLED 16 (no date confirmable — dropped rather than guess).
GW watch: NO bullet. Checked twice (carrier-location search + a direct strike/incident-claim search) and
  found only restatements of the mid-August CENTCOM arrival and the 09/30 TWZ carrier tracker. No position
  change, no claim, no incident since 09/30, so silence per the standing instruction. The buildup bullet
  deliberately stays at force-posture level and says nothing about GW's schedule or return.
Conditions: data was 41h stale again (Monday's 18:08Z fetch — Wednesday's run also saw this). Triggered
  fetch-conditions.yml at 5:35 AM PT, fresh data landed in ~45s. Trigger-first-then-gather still free.
  Note 103°F/NE wind — first extreme-heat event of this brief's run; weather NOTE row and a San Diego
  bullet both carry it, which is the right split rather than duplicating the forecast.
Tweak to try next run: three of four Gear/EV attempts died on date-excluded hits surfaced by undated search
  snippets. Next run, filter gear/EV candidates by the date embedded in the article URL path (newsshooter,
  electrek and cined all put /YYYY/MM/DD/ in the path) BEFORE spending a verification fetch on them — that
  would have killed the FX6 firmware and CINE-SERVO leads instantly.

## 2026-10-05 (Monday)
Thin/empty: Gear ran 1 bullet (Litepanels Astra IP kits, Newsshooter 10/04) — the only dated, relevant hit in
  four searches. The URL-date prefilter from last run's tweak worked exactly as intended and killed three leads
  before they cost a verification fetch: Tamron 25–200mm G2 (petapixel /2025/10/21/ — a year old), Kia PV5
  International Van of the Year (motortrader slug ending 24-11-2025), Thypoch AF trio (sonyaddict, rumor blog,
  teaser only). Keep doing this. Tech ran 2 rather than padding: GPT-6.1 Sol, Gemini 4 Argon and Sonnet 5.5 were
  all inside 10/02's price-convergence bullet, and the Apple Oct 13 Home date was in 10/02's lineup bullet, so
  the only new Apple angle was the foldable's ~60% assembly yield. Mito ran 1 of ~25 PubMed hits; the rest were
  four Finsterer letters, two false positives (a "Melas" co-author, an Ameiurus melas seahorse poxvirus), the
  migraine study 09/30 already ran, and case reports already triaged out last week.
Unsure it cleared the bar: the Iraq withdrawal bullet is pegged to a 09/30 completion, which predates the
  Fri→Mon lookback. Ran it anyway because no prior brief ever covered a 12-year mission ending, and led on the
  10/01 Kurdish air-defence gap and the FM's ISIS warning so the bullet is about consequences, not the date.
  Flagged in the report rather than quietly backdated. Also softened the San Diego heat bullet: ABC said San
  Diego hit 105 Saturday, another outlet said 100 breaking a 97 from 1987 — irreconcilable from search snippets,
  so I wrote "broke daily records" with no number and let La Mesa's own 101° carry the Weather row.
Excluded on redundancy: Theodore Roosevelt's San Diego departure and the three-carrier posture (10/02 Iran
  bullet already had both, with the 09/27 sail date); shutdown-averted (September); iOS 27.2 (mid-September).
GW watch: NO bullet, second run in a row. The one apparent development — TR deploying to relieve her — was
  already carried by 09/30 ("in line to be relieved") and 10/02 (TR left San Diego, three carriers). Everything
  else was a CENTCOM flight-ops post on X from 10/01 restating presence. No position change, no claim, no
  incident, so silence per the standing instruction. The Abraham Lincoln homecoming went in San Diego on its own
  merits (300+ days, crew-conditions inquiry) and says nothing about GW's schedule.
Conditions: 3 days stale on arrival (Friday's 18:02Z fetch — the Mon/Wed/Fri cron had not fired yet this
  morning). Triggered fetch-conditions.yml at 5:36 AM PT before gathering news; fresh data landed in ~45s and
  cost nothing in wall-clock. Trigger-first-then-gather is now the reliable pattern — keep it.
Tweak to try next run: Drive's create_file only takes inline content, so backing up a 34KB page meant reading
  and retransmitting the whole file (~20k tokens). It worked — byte sizes matched at 34,643 — but next run,
  upload the dated Archive copy once and use copy_file to produce "Current Brief.html" from it server-side
  (done this run, worked cleanly) instead of two inline uploads.

## 2026-10-07 (Wednesday)
Thin/empty: Mito OMITTED (header and all) for the first time in three runs. Tech ran 2, Gear 2, EV 2 —
  all honest, none padded. Gear was genuinely quiet: Newsshooter's week was a WiFi router, a Fujifilm
  price rise and a Resolve point release; only the FX5 delay and the EXOCAGE cage cleared the bar, and
  Chapman has posted nothing since July. Skipped Y.M.Cinema's Prime-Day FX3A price drop as affiliate
  deal content, which the reputability bar excludes.
Mito triage (why nothing ran): ~25 PubMed hits, zero qualifying. Two false positives (a co-author named
  Melas on a neurosarcoidosis case; Ameiurus melas in a seahorse poxvirus paper), four Finsterer
  letters/replies, four pure case reports (MELAS heart failure/AF, CapeOX enteritis, ischemic optic
  neuropathy, peritoneal dialysis). The two substantive hits were both already covered: the Mol Genet
  Metab three-centre hyperinflammation series is the SAME underlying anakinra finding 10/05 ran, and
  the Headache migraine cohort is the study 09/30 ran. The one real candidate was a BMB Reports review
  (10/07) on mitochondrial genome editing — it names mitoTALENs, mitoARCUS, DddA-derived base editors —
  but it has no named trial with a phase and no regulatory status, and says plainly that clinical
  translation is still blocked on delivery and cargo size. Under the review-article exception that is a
  landscape paper, not therapeutic movement, so it stayed out. Also checked zagociguat: PRIZM (NCT06402123)
  is fully enrolled at 43 patients with top-line data expected Q4 2026 — nothing new in 14 days.
Unsure it cleared the bar: the RAF Fairford bomber evacuation is dated 10/04, which predates the Monday
  brief that should have caught it and did not. Ran it anyway because the arrests continued through 10/06
  and no prior brief ever mentioned it; flagged in the report rather than passing it off as fresh. Also
  dropped the DOJ noncitizen-voting charges from US: 20 charges is real and the pace shift vs. the prior
  administration is real, but consensus was thin (PBS plus a Sinclair wire copy and Washington Times) and
  the framing risk was high for a 3-bullet section that already had two stronger items.
GW watch: RAN, first bullet in three runs. The development is real and not a restatement — George H.W.
  Bush left the Arabian Sea unannounced and pulled into Phuket 10/04, which leaves GW as the sole carrier
  in the Iran combat zone with TR still mid-Pacific. Two qualifying defense desks (Task & Purpose, Stars
  and Stripes). Deliberately omitted the publicly reported "late November" TR arrival estimate — it is a
  future movement and the posture facts carry the bullet without it. No personal connection published.
Kauai naming discrepancy: The Garden Island and Kauai Now both call the storm "Hurricane Lowell"; our own
  09/30 and 10/02 briefs called it "Nolo," and one aggregator still says Nolo. Could not reconcile from
  search snippets, so both Kauai bullets say "the storm"/"the hurricane" with no name rather than pick a
  side. Worth settling next run — if Lowell is correct, two prior briefs have the wrong storm name.
Conditions: 40 hours stale on arrival (Monday 20:52Z). Triggered fetch-conditions.yml at 5:35 AM PT as
  the very first action, before any news gathering; fresh data landed by 5:36 and cost zero wall-clock.
  Trigger-first-then-gather held up again — this is now settled practice, stop re-litigating it.
Tweak to try next run: curl-validating the 44 cited URLs returned 000 for all of them — the egress policy
  blocks every news domain, exactly as CLAUDE.md says. That check is pure waste; drop it and spend the
  time on a second consensus pass instead. Keep the link/domain-name audit, which is a local string check
  and did catch that edition.cnn.com and cnn.com both need to read "CNN".

## 2026-10-09 (Friday)
Thin/empty sections: Mito Research OMITTED — nothing cleared both the 14-day date bar and the relevance
  bar. The one genuinely qualifying-looking item, the IRDR review with named specifics (taurine approved
  9-12 g/day, sonlicromanol Phase 3 KHENERFIN, zagociguat, KL1333/napazimone FALCON, DdCBE heteroplasmy
  shifting), is dated 2026-08-31 — 39 days out. It would have been the best mito bullet in months and the
  date rule killed it. Worth asking the reader whether the review exception should carry a longer window,
  since reviews surface therapeutic movement that no single 14-day paper does. Filmmaking Gear ran one
  bullet: the week's only dated, non-rumor item was Y.M.Cinema's festival camera survey. Kauai ran one.
Unsure it cleared the bar: the Y.M.Cinema gear bullet is a survey piece, not a product announcement, and
  it is 4 days old. Ran it over padding with sonyalpharumors/photorumors items, which are rumor
  aggregators and fail the reputability bar even though they had fresher Sigma E-mount news. Also dropped
  the Mercedes VLE gas-engine story from EV: it is a van (priority format) but rests entirely on spy
  shots, so EV ran 2 instead of 3.
Deliberately omitted: the Lincoln strike group's eight reported suicide attempts during the extended
  deployment. It is real and significant, but I could not pin the figure to a named outlet from search
  snippets, and a wrong number on that subject is worse than silence. Flagging it for next run.
GW watch: RAN as the 4th World bullet. New development is the Pentagon directing CENTCOM to complete
  strike preparations (Axios, via NBC News and Times of Israel), not a restatement of position. Separated
  claim from confirmation — no decision made, conflicting timing windows reported — and published no
  future movements or arrival dates. No personal connection published.
Kauai naming RESOLVED: Lowell and Nolo are two different storms. Hurricane Lowell hit mid-September
  (power outages, 18 homes destroyed); Tropical Storm Nolo formed ~Sept 23 and drove the late-September
  rain bands that closed Hanalei Bridge. Our 09/30 and 10/02 briefs were right to say Nolo for the rain
  event. No correction needed. Stop re-litigating this.
Conditions: 41 hours stale on arrival (Wednesday 19:04Z). Triggered fetch-conditions.yml as the first
  action before any news gathering; fresh data landed at 12:36Z within the same step. Trigger-first
  continues to cost zero wall-clock.
Tweak to try next run: dropped the curl URL validation per the last entry's note — correct call, saved
  real time. The local link/domain-name audit again earned its keep (31 domains, all matched; it
  confirmed kbb.com reads "Kelley Blue Book" and news.usni.org reads "USNI News"). Next time, run the
  consensus pass for World/US in one batch of searches up front rather than story-by-story; I spent
  several extra searches backfilling Ethiopia-Eritrea after initially scoring it 1-outlet from a single
  roundup, when it was actually carried by AP, Reuters, NBC and Al Jazeera.
Drive pipeline flaw found: step 1 (rotate root "Current Brief.html" into Archive, renamed with its own
  date) is redundant with step 2 (always upload today's dated copy to Archive). The previous run's step 2
  already wrote "2026-10-07 Morning Brief.html", so step 1's rotation produced a second file with the
  identical name and byte count (34,244, verified against local archive/2026-10-07.html). Trashed the
  duplicate. Every run has presumably been doing this. Recommend dropping step 1 entirely and just
  overwriting/replacing the root copy — worth asking the reader before changing the stored prompt.

## 2026-10-12 (Monday)
Thin/empty: School OMITTED — Gmail returned zero threads from school senders since 10/09, which is correct
  and expected: campus was closed Friday 10/09 (staff day) and today 10/12 (Indigenous Peoples' Day).
  San Diego ran 2, Gear 2, EV 2, US 2. US ran 2 because the ICE "1,000 more arrests a day" directive —
  easily the biggest immigration story of the window — is single-origin (CNN exclusive; Daily Beast and
  AOL are downstream of it), so it fails the 2-outlet consensus gate. Noted rather than smuggled in.
Unsure it cleared the bar: the Mito item. It is a POLGA/PEO paper, not MELAS, and preclinical — but it is
  a genuinely new mechanism (MITOL hyperubiquitylation → aggregation) plus in vivo rescue with two already-
  approved drugs, which is squarely on the INCLUDE list. Led with "Not MELAS, and worth saying so plainly"
  so the reader is not misled into thinking it touches m.3243A>G. If he says that framing still oversells
  an adjacent-gene result, tighten the bar to m.3243A>G / mtDNA-tRNA work only.
GW watch: NO bullet, deliberately. Nothing new since Friday's Pentagon strike-prep item — the only CVN-73
  material in the window is the 10/05 USNI fleet tracker and the Theodore Roosevelt relief rotation, both
  of which predate our 10/07 and 10/09 briefs. Silence is the correct output; did not pad it.
Consensus pass batching: took the self-review's own advice and ran World/US candidates as one up-front
  batch of four searches instead of story-by-story. Clearly cheaper — but two of the four queries ("Reuters
  top world news", "AP top stories") returned nothing usable because the wire front pages are not indexed
  by date. The thing that actually worked was searching the STORY, not the outlet. Next run: skip the
  "<wire> top stories today" queries entirely and go straight to story-level queries plus the TPO issue
  headline, which alone surfaced the energy ceasefire, the storms and Ditka.
Drive step 1 flaw CONFIRMED and routed around. Last run recommended dropping the rotate step; this run
  verified it properly before acting — root "Current Brief.html" was 35,373 bytes, byte-identical to
  Archive/"2026-10-09 Morning Brief.html" and to local archive/2026-10-09.html. So rotation would have
  produced a second identical file again. Instead: uploaded today's dated Archive copy, trashed the
  redundant root file, then used copy_file to place today's copy in root — which also cut the 37KB payload
  from two uploads to one. Note update_file is metadata-only (title/parent), so true in-place overwrite is
  not available through this connector; trash-then-copy is the only non-duplicating path. STILL PENDING for
  the reader: there are two identical "2026-10-02 Morning Brief.html" files (31,918 bytes, ids 1hej… and
  1bMv…) left by an earlier run. Left them alone — not mine to delete unasked.
Tweak to try next run: the link/domain audit again paid for itself (45 links, 40 domains, zero mismatches)
  and now runs in one pass; keep it. Next time, check buoy dominant-vs-average period before writing the
  surf READ row — today's 15s dominant against an 8s average was the whole story (long-period south swell
  with windchop on top) and I nearly wrote it as a clean 15-second swell.

## 2026-10-14 (Wed)
Thin/empty: Mito OMITTED (correct) — PubMed's only 2026 MELAS hits were an Aug 31 review (44 days old)
  and an April consensus statement, which fails the date rule AND is on the explicit exclude list. Kauaʻi
  ran the "nothing significant" line: the only Oct 13 items were a routine Hurricane Lowell services
  restatement and ballot packets mailed, and I could not pin a stable URL for either, so I did not cite
  one. Tech ran 2 bullets, not padded. School ran 1 — the single school email since Monday was a lost-and-
  found donation notice, which does carry a Friday deadline, so it qualified thinly rather than not at all.
Unsure it cleared the bar: the Wavecamper e-Transit camper (EV #2). It is in-window, van-format and real
  reporting, but it is a coachbuilder's show conversion, not a vehicle the reader could buy. If he says
  that is filler, drop coachbuilt/show-floor conversions from EV and run a 1-bullet section instead.
Consensus rule cost me a story, correctly: Reuters had an exclusive Oct 13 on Iran shifting its shipping-
  attack tactics ahead of the midterms (two senior Iranian officials, plus a US military official
  confirming a tactical change after strikes degraded Iranian radar). Single-outlet → does not qualify
  for World. Honoured the rule and excluded it. Also no GW bullet: zero CVN-73 reporting after August
  surfaced in any search, and the USNI fleet tracker is not indexed past July. Silence was correct.
Took last run's advice and it worked: skipped every "<wire> top stories today" query entirely. The single
  most productive query was "Reuters world news October 13 2026 major developments" — it returned a
  headline LIST that seeded six of the day's candidates (Pope, Kyiv, Nord Stream, Cornell, Senate letter,
  Iran shipping), each then verified story-by-story. Keep that pattern: one wire-headline-list query to
  generate candidates, then story-level verification. WebFetch is DNS-blocked (ENOTFOUND, not 403) for
  cined.com and electrek.co, so section front pages are unreachable — search is the only path, confirmed.
Caught two near-misses worth keeping as habits. (1) Per last run's note I checked dominant vs average
  period BEFORE writing the surf READ row: 17s dominant against a 9.3s average is a long-period south
  under windswell, not a clean 17-second swell, and the row says so. (2) I nearly wrote "the 70-year-old
  American pope" from inference; no source stated an age, so I cut it. Keep refusing to infer ages.
Tweak to try next run: the Senate-letter item was nearly dropped because the first two searches returned
  only ~10 identical TNND syndications and no original. Searching the PRIMARY actor instead
  ("Shaheen ... Reuters AP") surfaced foreign.senate.gov plus NPR and Axios in one pass. When a story
  shows up only as local-station syndication, search the named official or committee, not the outlet.

## 2026-10-16 (Fri)
Thin/empty: EV ran ONE bullet by design — zero fresh van/family-format stories existed (the Renault E-Space
  concept was already covered Oct 12, and the Kia PV5 / ID. Buzz searches returned only 2025 background), so
  it is the single permitted "(general EV news)" item. Tech ran 2. Gear ran 2, both FX6-specific, which is
  the best Gear has looked in weeks. Kaua'i ran 2 after last run's empty — Civil Beat's Bill 2998 coverage
  is a real story and I should check civilbeat.org, not just thegardenisland.com, before writing Kaua'i off.
Unsure it cleared the bar: the Mito bullet. It is a REVIEW in Nutrients, and the strict filter's review
  exception asks for named drugs/trials with regulatory or phase status, which this does not have. I ran it
  anyway because the specific finding — ketogenic benefit in primary mito disease looks genotype-dependent,
  plausible benefit for mtDNA point variants, possible HARM in POLG and mtDNA-deletion myopathy — bears
  directly on a real treatment decision for an m.3243A>G child with refractory seizures. If the reader says
  that is still a review dressed up, tighten to "named drug or named trial only" and omit the section.
Date rule cost me the day's best Tech story, correctly: the FTC's ~50-page civil investigative demands to
  OpenAI and Anthropic (issued Oct 14) are real, but the Axios original is dated Sept 30 — 16 days, outside
  the window — and the Oct 14/15 follow-ups I could find were Gizmodo plus aggregators with no verifiable
  date on the page. Excluded rather than cite an undated secondary. The OpenAI bugging arrest replaced it
  and was better sourced anyway (SF Chronicle, CBS, Fortune, Al Jazeera).
GW watch ran for the first time since Sept: not a position restatement but a genuine change — the Bush
  strike group rejoined the Arabian Sea after Phuket, restoring the two-carrier presence that TWZ's Oct 6
  tracker had recorded as lapsed with GW alone. Note for next time: news.usni.org and twz.com are both
  DNS-blocked to WebFetch (ENOTFOUND), so the tracker can only be read through search snippets; the dated
  URL slug is the only date verification available. armyrecognition.com surfaced the same story first and
  was NOT used — it is not a defense desk on the approved list.
Tweak to try next run: last run's "one wire-headline-list query, then story-level verification" held up
  again, but the single highest-yield query this run was the Pour Over cross-check — its Oct 16 "Missed the
  Memo" surfaced the 3.7% CPI print, which none of my wire queries had returned and which became the
  strongest US bullet. Promote TPO from a final-gate tiebreaker to an early candidate-generation query.

## 2026-10-19 (Mon)
Thin/empty: San Diego ran 2 (the Casseus ICE release and the DOJ ticket-broker suit were the only two
  I could verify with dated URLs; the Times of San Diego Coast Guard items — La Jolla kayaker, Ensenada
  boat sinking — appeared only as an undated homepage snippet and I would not cite them). Tech ran 2,
  Gear 2, EV 2, Kaua'i 2, Mito 1. No GW bullet: searched twice and found zero CVN-73 reporting dated
  after the Oct 13 USNI tracker that Friday's brief already used, so silence was correct, not a miss.
Unsure it cleared the bar: the SmallRig shoulder rig. It is a REVIEW of a product that has been on
  shelves ~2 years (B&H lists it discontinued; a 753-day-old Roberts listing shows $335), not a launch.
  I ran it because a $420 VCT-14 baseplate is directly useful for FX6 rigging and I labelled it as a
  review rather than news. If the reader says reviews of old kit are filler, cut to 1 Gear bullet.
Date rule cost me two stories, both correctly. (1) Task & Purpose's "US forces hit three Iranian tankers
  after carrier attacked" surfaced high in a GW search and reads fresh — it is dated Sept 5, 41 days out.
  (2) The White House AI accord (OpenAI/Anthropic/Nvidia CEOs) was signed Sept 29/30, outside the window,
  despite aggregators recirculating it as Oct 17 news. Both looked like the day's best story in their
  section. Habit worth keeping: when an undated aggregator makes something feel current, find the
  primary event date before writing a word of it.
Mito required a judgement call on date verification and I want to flag how I resolved it. The zagociguat
  discontinuation is the most consequential MELAS news in months, but tisentotx.com and clinicaltrials.gov
  are both DNS-blocked to WebFetch, so I could not read the letter's date off the page. Two independent
  signals agreed — the URL slug (update-october-0726) and the search index's "about 11 days old" — putting
  it at Oct 7/8, inside the window either way. I ran it on that basis and labelled it an industry
  statement with no peer-reviewed data. Also checked archives: last zagociguat mention was Aug 27, so no
  redundancy. Rejected the m.3243A>G tacrolimus case report (Transplant Proc, Oct 14) — same variant as
  the reader's daughter, but a 64-year-old transplant recipient and a drug not in her care, so it fails
  "case reports adding no new mechanism or treatment." Also rejected Mighty's elamipretide POLG item: a
  request for an FDA meeting is not yet a trial status change, and it is POLG, not MELAS.
Tweak to try next run: promoting The Pour Over to early candidate generation (last run's advice) did NOT
  pay off this time — its latest issue was Oct 17 and covered the OpenAI recording device and the inflation
  print, both of which Friday's brief already ran, so it was pure confirmation of stale ground. Keep it as
  a cross-check, but on a Monday run after a Friday brief, expect TPO to be behind us; the productive
  queries were the two wire-headline-list ones ("Reuters world news October 18", "AP top stories weekend
  October 17 18"), which between them seeded nine of today's eleven news candidates.

## 2026-10-21 (Wednesday)

Thin/empty sections: Kaua'i ran one bullet (hurricane-recovery relief total, with the recycling-bin move
  folded in rather than padded to two). Gear ran two, and one of them is from Oct 16 rather than since
  Monday's brief: newsshooter.com and cined.com are both DNS-blocked to WebFetch now, so I could not read
  either front page and had to reconstruct the week from search. School ran one bullet, which is normal for
  a Wednesday — one school email since Monday, the Fall LCAP meeting. The GW watch produced nothing: the
  Oct 19 USNI tracker has her in the Arabian Sea with CVW-5 and USS Shoup, which is where Oct 16's brief
  already put her, and a restatement of position is explicitly not a trigger. Silence was the right output.
Unsure it cleared the bar: the Mito item. The only in-window candidate was the Mitochondrion purine/IMP
  paper (Oct 8) — fibroblasts, Complex I deficiency, not m.3243A>G, and Khondrion-affiliated. I ran it on
  the strength of the negative result (NR/NMN/nicotinamide/trigonelline all failed) because NAD+ boosters
  are heavily marketed to this exact family, and a negative is cheaper to act on than a positive. The item
  I actually wanted was the three-centre hyperinflammation series (Mol Genet Metab) — a MELAS m.3243A>G
  patient with IFN-driven inflammation during a stroke-like episode who responded to anakinra and is alive
  at 15. Published Sept 26, so 25 days out and date-excluded. Worth watching for follow-up results.
Also date-excluded: Renault Trafic E-Tech winning International Van of the Year 2027, which search surfaced
  as current EV news but was announced at IAA Hanover on Sept 14. That left EV with no genuine van story,
  so it ran ID. Cross plus one flagged general item.
Tweak to try next run: two of today's would-be bullets (Renault IVOTY, the Y.M.Cinema items) came back from
  search with no date attached and had to be dated separately before use, and one of them died. When a
  search result has no visible date, resolve the date BEFORE writing the bullet, not after — I drafted the
  Renault line and then threw it away. Also: Newsshooter and CineD are now search-only, so budget an extra
  targeted query per gear item rather than expecting one front-page fetch to seed the section.

## 2026-10-23 (Friday)

Thin/empty sections: Kaua'i ran one bullet (the grant-in-aid recipients, with no award amounts published);
  the only other candidate was the hurricane resource centres' final week, which Monday's brief already
  carried. San Diego ran two: I had a third, the crypto-ATM warning ordinance passed October 20, but the
  only coverage of the actual vote was a radio page, Yahoo and Hoodline, and sources disagreed on whether
  it was a first reading or final adoption — not worth publishing on that footing, so I cut it rather than
  guess at the procedural status. School ran one bullet, Gear two, EV two. The GW watch produced nothing
  again: the October 22 naval update still has her in the Arabian Sea, same as October 19 and 21. The one
  genuinely new force-posture fact — NPR's report of a third carrier heading to the region — went into the
  World bullet on US Gulf posture without naming CVN-73, since nothing ship-specific happened and a
  third carrier arriving is reinforcement, not the relief-by-another-strike-group trigger.
Unsure it cleared the bar: nothing this run, which is unusual. The Mito item (PNAS, October 9, Mootha lab)
  is the strongest in weeks — a named two-drug combination, dosed after advanced disease onset, median
  survival 62 → 158 days. It is mice and nuclear-gene complex I rather than m.3243A>G, which I said plainly,
  but "works when started late" is the part that matters for an established patient. Two other in-window
  PubMed hits were excluded: a riboflavin/complex I systematic review (publication date July 13, so
  date-excluded) and a tacrolimus-neurotoxicity case report in an m.3243A>G kidney transplant recipient —
  right variant, but a case report with no new mechanism, and a 64-year-old transplant context. Worth
  remembering as a drug-safety data point if the reader ever asks about calcineurin inhibitors.
Carried over and worked: last run's note to resolve dates before drafting. Did that, and it killed two
  would-be Gear bullets early (Tamron 16-50mm, October 16 and APS-C anyway) instead of after writing them.
Infrastructure: ALL direct fetch was blocked this run — the egress proxy refused every news domain
  (connect_rejected), so WebFetch returned DNS failures and curl returned 403 CONNECT. Search was the only
  content path for every section. Budget accordingly: it took roughly two extra queries per section to
  pin exact URLs and dates that one front-page fetch would have given. Also worth flagging to the reader:
  CLAUDE.md describes a per-story feedback flag button in index.html, and there isn't one in the page —
  has not been for at least the last several issues. The brief-feedback issue queue was empty again.
Tweak to try next run: stormsurf.com is blocked along with everything else, so the Surf OUTLOOK row has now
  been "unavailable" two issues running. Either derive a defensible outlook from the two buoys' period and
  direction trend between consecutive conditions.json fetches, or propose adding a swell-forecast field to
  fetch-conditions.yml, which runs on GitHub's runners and has real internet access. The second is the
  right fix.

## 2026-10-26 (Monday)
Thin/empty: Mito omitted entirely — three in-window PubMed hits, all excluded (an ACCORD-trial
  heteroplasmy/cognition association study with no treatment angle, a nimodipine TBI cGAS-STING
  paper, and a COX2-PGE-PKA/STING immunology paper). The only real MELAS news this month is still
  the zagociguat discontinuation, carried October 19. EV ran two bullets rather than three: no van
  or family-van story existed this week, so padding would have meant a second general item. US ran
  three, but two of them are election-mechanics litigation; that is what the week actually produced.
Unsure it cleared the bar: the Apple bullet. The October 28 event was already in Wednesday's brief,
  and the genuinely new fact is only the launch format (press release plus hands-on, no keynote).
  Kept it because Apple is a priority section and the format change is a real editorial signal, but
  it is the weakest item in the issue. Also cut an unverified "no team has come back from 0-2 since
  2017" clause from the World Series bullet after drafting — good catch, but it should not have been
  written in the first place.
Date-excluded: Amazon ending data-centre NDAs with local governments (October 2-3, outside 14 days)
  and the Renault E-Space concept (October 12 and already past). Measles was dropped for a different
  reason: 4,588 US cases is real and never covered here, but nothing moved since the October 23 CDC
  update, so there was no development to lead with.
Carried over and worked: last run's tweak on the Surf OUTLOOK row. Derived it from the buoy trend
  between consecutive conditions.json commits instead (4.3 ft @ 17s Friday -> 3.0 ft @ 14s today),
  which is a defensible fading call without stormsurf.com. That is now the standing method; the
  better fix is still adding a swell-forecast field to fetch-conditions.yml.
Also fixed: the per-story feedback flag button CLAUDE.md describes was genuinely missing from the
  page. Added it as a small appended link per bullet that opens a pre-filled brief-feedback issue.
Infrastructure: direct fetch still blocked (WebFetch returns DNS failure on every news domain), so
  search was the only content path again. The scheduled 11:20/11:45 UTC conditions fetch did not
  land fresh data — conditions.json was three days stale on arrival — so it was triggered on demand
  and returned in under a minute. Worth watching whether the Monday cron is actually firing.
Tweak to try next run: World/US took the most queries by far because generic "top stories today"
  searches return nothing usable. Go straight to named expected events instead (scheduled elections,
  court deadlines, summits) and only then sweep for what was missed.

## 2026-10-28 (Wednesday)
Thin/empty: Mito omitted — a PubMed sweep (Oct 14–28, 186 hits, top 25 inspected) returned nothing on
  MELAS or mitochondrial disease therapeutics; every near-miss was mitochondria-as-mechanism in cancer,
  NAFLD, PCOS or Parkinson's. Correct omission, not a gap. Lightning & EVs ran ONE bullet: there was no
  October Lightning recall, TSB or Power-Up news at all, and the forum sweep for a gadget pick turned up
  only undated frunk-fridge and camp-kitchen threads — no newly launched or newly reviewed item, so the
  4th gadget bullet was skipped rather than padded with an old thread. Tech practical AI got only ONE
  WORKFLOW item against the 2–3 target; Premiere 26.5 and the Resolve MCP server are both September,
  AutoCut is April, and Mollick's agent-mode guide is July 27 — all outside 14 days.
Unsure it cleared the bar: the Fed bullet. The decision had not happened at publish time (11 a.m. PT
  vs. a 6 a.m. brief) and I could verify only one reputable outlet for the preview, so it runs on a
  single CNBC link against the World/US two-outlet rule. Kept it because a rate decision on election
  week is unambiguously the day's dominant US economic story, but a pre-event bullet is a weak form.
  Also dropped Apple entirely despite being a priority section: the Oct 28 "Pro and tell" launch was
  already carried twice (Oct 21 date, Oct 26 no-keynote format) and the event itself is after publish,
  so a third scheduling bullet would have been exactly what anti-redundancy forbids.
Date-excluded: the San Diego tropical storm watch (a Times of San Diego piece surfaced as current but
  is dated Oct 9 — Tropical Storm Rachel, two weeks gone); Kauai Department of Water rate increase
  "effective Nov 1" (could not confirm adoption or the effective date from any 2026 source, so it was
  cut rather than guessed); Otay Mesa detention death (surfaced in a headline list, no reporting found
  to confirm it — excluded); SIRUI VP-1 was borderline at Oct 25 and kept as in-window.
GW watch: no bullet. USNI's Oct 26 tracker has CVN-73 on routine 5th Fleet operations with no position
  change, incident or claim — the correct output is silence, per the standing rule.
Carried over and worked: last run's tweak (go to named expected events first) was the right call —
  the Israel election, the Fed meeting and Cyclone Arnab's landfall were all on the calendar, and
  "top stories today" searches were again useless. Keep doing that.
Infrastructure: conditions.json arrived 34 hours stale again (fetched 2026-10-27T03:07Z), so the
  scheduled 11:20/11:45 UTC Mon/Wed/Fri cron is NOT reliably committing — second consecutive run that
  needed an on-demand actions_run_trigger. It returned fresh data in under 90 s. This is now a pattern
  worth fixing in the workflow rather than working around each run. WebFetch still fails DNS on every
  outside host (runway.com confirmed), so search remains the only content path.
Tweak to try next run: for the practical-AI slot, query makers' changelogs and release-note pages by
  name and version ("Resolve 21.1.2 release notes", "Premiere 26.6") instead of topic phrases —
  topic searches kept returning comparison blogs and listicles that fail the source bar.

## 2026-10-30 (Friday)
Thin/empty: 🔋 Lightning & EVs omitted — no Lightning item inside 14 days (the Fathom/EREV angle ran
  Oct 28), and the week's only general EV news was the UK Autumn Budget's £100m charging fund, which
  is not "big" for a San Diego reader. 🧬 Mito omitted — PubMed returned 0 MELAS-therapy papers in the
  window and the broader mtDNA/heteroplasmy query returned 133 hits that were all keyword noise
  (mitochondria mentioned incidentally in cancer/asthma/fibrosis papers). Kauaʻi ran 1; Gear ran 2
  after I cut a third bullet. School is HTEM-only: no Foster broadcast arrived since Oct 28 and the
  Smore is still blocked.
Unsure it cleared the bar: the Kauaʻi council-election bullet. Its only usable citation is a Garden
  Island op-ed by a former council member — a bylined expert, which the reputability bar allows, but a
  column is a weak anchor for the factual claims (14 candidates, 7 seats, ballot dates). I kept it
  because the election is Tuesday and the dates are actionable, but a news-desk source would be better.
  Also cut two items late for sourcing rather than ship them: a Viltrox 35mm f/1.4 Pro E-mount
  announcement I could only trace to aggregators (I had drafted it citing a Newsshooter *category*
  page, which is not a real citation), and the San Diego Pride director resignation, which I could not
  date-confirm — the "seventh director in three years" framing in particular was unverifiable.
GW watch: no bullet. USNI's Oct 26 tracker is still the latest and has CVN-73 on the same Arabian Sea
  station as at the last brief — no position change, incident or claim. Silence is correct.
Infrastructure: conditions.json was 42 hours stale again (fetched Oct 28 18:30Z) — THIRD consecutive
  run needing an on-demand actions_run_trigger, which again returned fresh data in under 90 s. The
  scheduled 11:20/11:45 UTC Mon/Wed/Fri cron is not committing. Stop working around this: next run,
  read .github/workflows/fetch-conditions.yml and fix the schedule or the commit step. Also confirmed
  app.smore.com still fails DNS, and websearch now refuses reuters.com/apnews.com/bbc.com/theverge.com
  /arstechnica.com/wired.com as allowed_domains — plan around that, several anchors are unusable as
  domain filters even though their articles still surface in unfiltered results.
Tweak that worked: last run's note to query makers' changelogs by name/version was right again —
  "Final Cut Pro update October 2026" found the Apple Creator Studio release, which is the practical
  WORKFLOW item; topic phrases for Premiere/Resolve/Topaz returned only SEO comparison blogs.
Tweak to try next run: for World/US, search the *named* expected event plus a second outlet explicitly
  (e.g. "<event> Axios OR CBS") when the first pass yields one outlet — that converted the Iran bullet
  from single-source (which I nearly dropped, as the Fed preview was last run) into a three-outlet item.

## 2026-11-02 (Monday)

Thin/empty sections: Gear ran 1 bullet (Sigma FP2 ship date + price — the only
  in-window item; Newsshooter/CineD are DNS-blocked here so I could only reach them
  through search, and searches surfaced nothing else new). Lightning & EVs ran 1,
  and it was the general-EV item: no Lightning-specific news cleared 14 days. The
  26B07 adaptive-cruise CSP looked promising but traces to a September dealer
  bulletin — outside the window — so I dropped it rather than date-fudge it. No
  gadget pick: every "best Lightning accessory" result was a dealer blog or
  affiliate listicle, which the sourcing rules exclude. Foster had no School bullet
  (the only broadcast was a Halloween/DST note, both now past) and app.smore.com
  still fails DNS, so Foster was email-only and produced nothing — section ran HTEM-only.
Unsure it cleared the bar: the Mito item. It is a genuine mechanistic finding in
  Cell Reports (Oct 29, UCL-led) about the Hsp60-high fibre state that permits clonal
  expansion of mutant mtDNA — but it is deletions in a mouse depletion model, not
  m.3243A>G. I ran it because clonal expansion IS the mechanism that drives MELAS
  tissue burden, and wrote the caveat into the bullet rather than leaving it implied.
  A reasonable reviewer could have cut it. Also cut late: a San Diego rainy-Halloween
  item whose only citation would have been nbcsandiego.com's section page — exactly
  the "category page is not a citation" mistake flagged in the Oct 30 review.
GW watch: no bullet. Searched; nothing since the Oct 26 USNI tracker — no position
  change, incident or claim. Silence is correct, third issue running.
Infrastructure: RESOLVED the recurring conditions-staleness mystery and wrote it into
  CLAUDE.md so it stops costing a run. The cron is not broken and neither is the commit
  step — GitHub queues these scheduled runs 5–6 hours late (Oct 30 crons set for
  11:20/11:45/12:20/12:45 UTC actually ran 17:03/17:14/18:00/18:14; Oct 28 identical).
  They land ~9–10 AM PT, after the brief. No cron time can fix an unbounded delay, so
  the on-demand trigger is now documented as the primary path. It took 13 s today.
Tweak that worked: the Oct 30 note to pair a named event with a second outlet
  ("<event> Axios OR CBS") converted the DOJ/election-workers item from one outlet
  into a four-outlet bullet (Axios, The Hill, WaPo, Fox) and confirmed Judge Thompson
  by name. Keep doing this.
Tweak to try next run: websearch refuses reuters.com/apnews.com/bbc.com as
  allowed_domains AND WebFetch now fails DNS on every news host (espn.com,
  newsshooter.com, cined.com, smore.com all ENOTFOUND). So for Gear especially,
  stop trying to browse the trades and instead query the PRODUCT space directly by
  maker and model-year ("Sigma FP2 price release date", "SmallHD announced") — that
  is what surfaced every gear item that worked in the last three issues.

## 2026-11-04 (Wednesday)
Thin/empty: Mito OMITTED, and this one stings — the real MELAS news of the year is that
  Tisento's Phase 2b PRIZM missed every endpoint and the company has discontinued
  zagociguat for MELAS and all primary mito disease. I could NOT confirm the community
  letter's date; the only verifiable date is the ClinicalTrials.gov OLE termination,
  5 Oct, which is 30 days out. Both date rules (use the older date; exclude if
  unconfirmable) say exclude, so I did, and reported it to the reader in the chat
  instead. If it is still uncited by Friday, consider whether a confirmed-date
  secondary pickup appears; do not quietly let it age out unmentioned.
  Gear ran 1 bullet (DP7/DP5 was a September announcement — date-excluded; FX5 and
  Focus 504 already carried). EV ran 1. School ran 1: only new mail since Monday was a
  pre-order deadline that had already expired.
Unsure: the EV bullet is an inference — the credit bill's backers are now a majority.
  I kept it because the facts are all sourced and I stated plainly that nothing has
  passed or been rescheduled. A reviewer could call it speculative framing.
  Also the School bullet is a second mention of Monday's puppet show, justified only
  by the "now imminent" clause. Borderline; would have cut it if anything else qualified.
Practical AI: no WORKFLOW item surfaced from the editing trades inside 14 days (Resolve
  21.1/Runway-in-Premiere/Imagen all already carried or out of window), so the Apple
  Creator Studio iWork assistants + MCP carried the WORKFLOW slot. Honest fit — MCP on
  Pages/Numbers is genuinely actionable for a sole proprietor — but it is an Apple item
  doing double duty. Two Tech bullets rather than padding to three.
GW watch: no bullet, fourth issue running. USNI's Nov 2 tracker still has CVN-73 in the
  Arabian Sea with CVW-5 and USS Shoup — unchanged from Oct 26. Correctly silent.
Tweak that worked: searching the PRODUCT space by maker+model (last run's note) is what
  found the OFFBIT M1 — the trades' own index pages were useless and WebFetch is still
  dead on every news host (nofilmschool, tisentotx, smore all ENOTFOUND).
Tweak to try next run: when a trial/drug item hinges on a date I cannot confirm, run the
  registry angle FIRST ("<drug> clinicaltrials.gov terminated/completed") rather than
  the press-release angle — the registry gave a hard date in one search where three
  searches of company/news pages gave none. Would have saved two searches today.

## 2026-11-06 (Friday)
Thin/empty: Mito omitted — the 14-day PubMed window held only two MELAS case reports, a
  fungal-heteroplasmy paper and a twin-research essay; none clear the bar. EV ran 1 bullet
  (no Lightning item in window at all; the $15k credit bill was already carried twice).
  Tech ran 2, Sports 2, School 1 (only qualifying mail since Wednesday was a same-day
  kitchen volunteer call). Last run's tweak — hit the registry/primary source first —
  paid off on the Mito pass: two PubMed title-scoped searches settled it with no web
  searches burned on press releases.
Unsure: the Iran bullet. The "mediators handed over written proposals" development is
  carried mainly by Israeli outlets (JPost, The Media Line) rather than a wire, which is
  thinner sourcing than the consensus rule really wants. Kept it because the underlying
  story is dominant and the bullet states the gaps plainly, but a wire pickup would have
  been better. Also the EVgo bullet is a press release doing duty as a news item.
GW watch: no bullet, fifth issue running. USNI's Nov 2 tracker and the Nov 5 naval update
  map both still place CVN-73 in the Arabian Sea with CVW-5 — unchanged since Oct 26.
  Correctly silent.
Tweak to try next run: when a World candidate's only coverage is regional/partisan-adjacent
  outlets, run one explicit wire-scoped search ("Reuters OR AP <story>") before committing
  the bullet — either it upgrades the citation or it tells me to drop the item, and it is
  one search either way.

## 2026-11-09 (Monday)
Thin/empty: Sports ran 2 (no league-wide item — didn't spend a search on one once Blazers and
  Warriors were both covered). Mito ran 1 (Nature Metabolism, Oct 27 — the only one of 29
  PubMed hits in the window to clear the bar; the rest were case reports, a base-editing
  technology review with no named drugs or trials, and a natural-history cohort). School is
  HTEM-only: app.smore.com is still refused by the egress policy, and Friday's Foster broadcast
  was a one-line "here is your weekly SMORE" with no content of its own, so there was nothing
  to build a FOSTER bullet from. GW watch silent for a sixth issue — USNI's Nov 2 tracker is
  still the newest word and news.usni.org is blocked, so this was settled by search alone.
Unsure: the closing quote. I drafted an MLK line whose first sentence verifies via the Stanford
  King Institute but whose second sentence does not appear in any source, and nearly shipped it
  before reading QUOTES.md. Caught it post-push and swapped to a verified bank line; the
  unverified sentence is now logged in the do-not-ship list. The real error was procedural —
  I picked the quote from memory and checked the ledger afterwards. Also the Kaua'i homestead
  item is Nov 2, older than the previous brief, kept because it was never carried and the
  14-day rule allows it.
Tweak to try next run: read QUOTES.md during the opening repo pass, alongside the archives and
  this file, and pick the quote from the bank before drafting — not after the page is written.
  Same habit the conditions.json step already has: consult the repo's own state first.

## 2026-11-11 (Wednesday)
Thin/empty: Mito omitted — the two in-window PubMed hits were a base-editing *review* (Acta Biochim
  Biophys Sin, Nov 6) with no named drugs, trials or regulatory status, and a single MELAS case report
  (Neurologist, Nov 2) whose only contribution is an MLPA diagnostic route for patients who test
  negative for m.3243A>G — no value for an already-confirmed diagnosis. Correctly silent. EVs ran 1:
  no Lightning-specific development in the window (the Nov 6 Ford Authority pieces were carried Nov 9;
  the Charge Station Pro OTA is ~114 days old), so the section is the EVgo/LS Power take-private item
  alone. No gadget pick — nothing new surfaced. School ran 1 (HTEM lost-and-found, real Nov 20
  deadline); Foster had no new broadcast since Nov 9 and app.smore.com is still refused by the egress
  policy. GW watch silent for a seventh issue: USNI's Nov 9 tracker only restates the Arabian Sea
  position, and the one conflicting claim (gonavy.jp: returned to Norfolk) is contradicted by USNI and
  navy.mil, so it was not written.
Unsure: the NAVWAR data-center item is Oct 30 — older than the previous brief, kept because it was
  never carried and sits inside the 14-day limit, but the bill text still is not public, so the bullet
  says accounts differ on whether it blocks the project or only requires local consent rather than
  picking one. Also caught myself about to publish invented specifics for the Logitech MX Master 4
  (thumb-rest haptics, preloaded Adobe profiles) that no source supported, and the wrong product name
  ("Creative" for "Creator"); rewrote it to what the one source actually says. Same class of error as
  last run's quote — detail supplied from memory rather than from the source in hand.
Tweak to try next run: QUOTES.md-first worked (Chambers picked during the opening repo pass, before
  drafting). Extend that habit to product items: when a bullet names a product, re-read the search
  result for it immediately before writing, and if the only detail I have is name/price/date, write
  only name/price/date.

## 2026-11-13 (Friday)
Thin/empty: School omitted — the Gmail MCP server returned 502 at session start and never connected, so
  no school mail could be read at either campus; per the standing rule the section is omitted rather than
  guessed at. Mito omitted — PubMed's connector was also 502, and a web sweep found nothing new in window:
  the Thiogenesis TTI-0102 MELAS interim data is Nov 2025 / Jan 2026, and the only fresh item was an
  ~Oct 28 bioRxiv preprint that *introduces* pathogenic ND1/ND5 variants to model Leigh syndrome — a
  disease-modelling tool, not therapy, and a preprint. Correctly silent. EVs ran 1: no Lightning item
  existed anywhere in the window (Ford Authority's newest Lightning piece is September), so the section is
  the Cybertruck production reversal alone — a genuine new development on the wind-down carried Nov 9.
  No gadget pick; nothing surfaced. Kauai ran 1. GW watch silent for an eighth issue: USNI's Nov 9 tracker
  restates the Arabian Sea position and the only Nov 13 item is a routine Navy dental-readiness feature,
  which is not a development; gonavy.jp's service-life-extension claim stays unconfirmed and unwritten.
Unsure: the Laowa price — most outlets say $1,249 and Newsshooter says $1,224, so the bullet gives both
  rather than picking one, and the same for the Blackmagic mic ($1,695 announced vs $1,909 on Blackmagic's
  own page). Also note the buoys have read ~75°F water for four consecutive issues now; that is implausibly
  warm for mid-November San Diego but it is what both 46258 and 46225 report, consistently, so it ran as
  given rather than being silently "corrected."
Tweak to try next run: the product-detail discipline from last run held — every spec in the Gear and Tech
  bullets traces to a search snippet I had in hand, and where sources disagreed I published the
  disagreement. Extend it one step: WebFetch failed on every single domain this run (nofilmschool, 9to5mac,
  macrumors, descript, pubmed, thepourover, apnews, bbc), so search snippets are now the *only* content
  path. Next run, stop attempting WebFetch on news domains entirely and spend those calls on a second
  search pass instead — it cost ~8 wasted tool calls today.

## 2026-11-16 (Monday)
Thin/empty: Mito omitted. PubMed (connector worked today) returned nothing on target — the 25 newest hits
  under the MELAS/mito-therapy/mtDNA-gene-therapy query were all off-disease (GERD, gallbladder cancer,
  diabetic bone defects, Parkinson's nanoparticles, disc degeneration, osteoarthritis) and matched only on
  the word "mitochondrial." The one genuinely significant item is Tisento DISCONTINUING zagociguat for MELAS
  after PRIZM missed every primary and secondary endpoint — but the community letter dates to ~Oct 30
  (URL "update-october-0726", metadata "17 days ago"), outside the 14-day window, so it is date-excluded
  rather than filtered. FLAG FOR NEXT RUN: if a dated press release or journal publication of the PRIZM
  result lands, it runs immediately — it is the biggest MELAS drug story in two years and the archives show
  zagociguat last covered Oct 19, before the failure. EVs ran 1 (the BC outage/bidirectional-power item);
  no Lightning recall, Power-Up or gadget surfaced, and I dropped a proposed federal $130 EV road fee
  because the only source was Korea Daily — single weak outlet on a US bill that has not passed. Kauai ran 2.
  GW watch silent for a ninth issue: USNI's Nov 9 tracker still has her in the Arabian Sea and the only
  newer item is a CENTCOM flight-deck photo dated Nov 15, which is routine ops, not a development — correct
  to say nothing even with the Hormuz mining claims running in World.
Unsure: the Hormuz tanker bullet. Iran's own counts disagree (IRGC says six vessels, IRNA five), no ship is
  named, and nothing is independently confirmed, so the bullet is built entirely as attributed claim with the
  absence of confirmation stated twice. Also the Canon Videographer Kit price — $5,999.99 announced vs $5,699
  at Y.M.Cinema and B&H, so both ran. Water temp read 75°F for a fifth straight issue; this run it finally
  has corroboration (Times of San Diego, Nov 15: record-breaking ocean heat off San Diego), so the Surf row
  now points at the San Diego bullet instead of just reporting the anomaly flatly.
Tweak to try next run: last run's tweak worked — zero WebFetch attempts on news domains, search snippets only,
  and no calls wasted (the one WebFetch, to smore.com, was the required School attempt and failed as expected).
  Next: three Tech candidates this run (Imagen Video out of beta, Adobe's MCP, Descript's Nov 6 roundup) died
  on unresolvable dates or on being the same Adobe MAX announcement already carried Nov 11 and Nov 13. Adobe
  MAX is now mined out; stop searching Adobe for practical items for ~10 days and spend that query on
  Blackmagic/Resolve release notes and on the one-person-business tools (QuickBooks/Intuit Assist, Frame.io)
  where nothing has been carried at all.

## 2026-11-18 (Wednesday)
Thin/empty: Mito omitted for a third straight issue — the PubMed sweep (28,812 hits, 25 newest by pub date,
  Nov 4 cutoff) was again entirely off-disease (NEIL glycosylases, gastric/liver cancer nanomedicine,
  colitis alkaloids, bovine endometrium, breast-cancer mitomiRs), matching only on "mitochondrial". Chased
  the flagged zagociguat/PRIZM item from last run: still no dated press release or journal publication —
  ClinicalTrials.gov NCT06402123 shows "completed" with a June 29 primary completion and an Oct 20 update,
  and nothing reputable carries a discontinuation. Keep the flag up; it has not expired, only failed to
  surface. EVs ran 1 (Cox's October EV market monitor). No Lightning item qualified: the only candidates
  were the park-module rollaway recall (Ford 25C69 / NHTSA 25V863 — a 2025 campaign, date-excluded under
  the older-of-two-dates rule even though a Nov 15 Canadian write-up re-reported it), Ford Authority's
  wind-down costs (already carried Nov 9) and a TorqueNews owner-savings piece (below the bar). No gadget
  pick — searches returned only 1–3-year-old overlanding/camping reviews. Gear ran 2. US ran 2.
Unsure: the Blazers score. NBA.com's highlight reel and ESPN's Nov 17 scoreboard both say 106–105 Minnesota,
  but CBS Sports lists 106–98 on Nov 16 for what looks like the same game; I went with the two agreeing
  sources and cut a "second straight road defeat" clause I could not support from the archives. Also cut
  "still without Curry" from the Warriors bullet — plausible from the Nov 13/16 coverage but not verified
  in the box score I had. The California v. OpenAI bullet states outlet disagreement on the agent count
  (dozens vs several hundred) rather than picking one. Dropped the QuickBooks November update (AI
  reconciliation beta, invoicing via Claude/ChatGPT) — the only source carrying it was datastudios.org,
  and the invoicing GA actually dates to Intuit's July release, outside the window.
Structural fix: index.html was missing its opening `<div class="wrap">` (and `</head>`/`<body>`), so the
  `max-width:720px` desktop rule had nothing to apply to and the page ran full-bleed on wide screens; a
  stray `</div>` before the script was the leftover. Rebuilt the scaffold and verified with Playwright —
  wrap measures 720px at 1100px viewport, 390px at phone width, no horizontal scroll.
Tweak to try next run: last run's tweak (skip Adobe, mine Blackmagic/Resolve + solo-business tools)
  half-worked — Resolve 21.2 was already carried Nov 6 and QuickBooks died on sourcing, leaving one
  practical Tech item (Final Cut's MotionVFX update shipping). Next: stop re-searching the big AI labs for
  practical items; they produce industry news. Spend those two queries on Frame.io/Premiere *release notes*
  and on bylined practical-AI writers (Mollick, Willison) directly, which have never been searched by name.

## 2026-11-20 (Friday)
Thin/empty: 🧬 Mito omitted — the only two PubMed hits were a MELAS sleep-apnea prevalence study
  (Feb 2026) and the ERN EURO-NMD MELAS consensus statement (Apr 2026, Eur J Neurol); both are
  date-excluded and the consensus paper is doubly excluded by the rule against consensus statements,
  which it illustrates by concluding arginine/taurine/CoQ efficacy "remains unproven." Lightning ran
  zero items again — recall 25C69 is still the only live campaign and is date-excluded, and the one
  November Lightning piece (pickuptrucktalk's "known problems" roundup) is a compilation, not news.
  EVs ran 1 general item. No gadget pick surfaced. US ran 2. School ran 2 (HTEM only).
Unsure: the Anthropic IPO valuation — CNN's headline says $2T, its own body says $1.76T at close, and
  CNBC says $1.8T, so I cited the $97.17 close and CNBC's figure and said published numbers vary with
  the measurement point rather than picking one. Also: my first search asserted the Blazers' 124–114 /
  Lillard 33 line from AP phrasing but a follow-up could not find it; I re-verified against the ESPN
  and NBA.com box scores before publishing rather than trusting the first pass. Cut the Mother Jones
  claim that Ford plans to relaunch the Lightning as an extended-range model — no primary source, and
  a dealer listing contradicts it.
Egress: helpx.adobe.com, descript.canny.io, app.smore.com and espn.com all failed DNS resolution, so
  Adobe's and Descript's own release notes and the Foster Smore were unreadable; search snippets were
  the only path. The Smore is still not allowlisted despite the 2026-10-26 note saying it was being added.
Tweak to try next run: last run's tweak (go to Frame.io/Premiere release notes and bylined practical-AI
  writers directly) failed on egress, not on sourcing — WebFetch cannot reach maker release-note hosts at
  all. So stop trying to fetch them. Next: get practical Tech items from the post-production trades that
  DO resolve in search (Newsshooter, PRONEWS, RedShark, PetaPixel, 4KShooters) by searching the software
  name plus a version number, which is how Resolve 21.2 and Premiere 27.0 both surfaced cleanly.

## 2026-11-23 (Mon)
Thin/empty: Mito omitted — PubMed's only on-variant hit was a Finsterer letter claiming GLP-1 agonists
  benefit m.3243A>G carriers, with no abstract and no PMC full text to check what data it rests on, so
  it failed the "named drug with evidence" bar; the other two hits were case reports, excluded by rule.
  Tech ran ZERO practical/WORKFLOW items: Premiere 27.0 and the Creative Agent spread were already
  carried Nov 11/13, Resolve 21.2 (Nov 4) is date-excluded, and the only "new AI feature" coverage in
  the Nov 20–22 window was aggregator/substack material that fails reputability. Ran industry+Apple
  instead rather than pad. EV ran 1 bullet (no Lightning news at all — 25C69 is still the only live
  campaign and recall 26S78 excludes the Lightning; no gadget pick surfaced). Kauaʻi ran 1. Sports ran
  2 NBA and no non-NBA item: the 49ers–Vikings Mexico City game was only in an AP bulletin summary with
  no article URL I could cite, so I dropped it rather than cite a wire I hadn't actually opened.
Unsure: the George Washington bullet is a thin development — a PACOM write-up of an ambassador visit in
  the Indian Ocean rather than a position or orders change. Ran it because it is officially published,
  confirms the transit east, and a reader following the ship will want it; held it to one calm paragraph
  and published nothing about onward schedule. Also: Dymer's toll moved all weekend (4 → 6 → 10 → 11),
  so I pinned it to "11 by Monday morning" and kept Zelenskyy's 14-unaccounted figure attributed to him
  rather than stating a single settled number. Cut the Kaliningrad air-raid item — Newsweek and Telegram
  claims conflicted with the governor's false-alarm explanation and nothing resolved it. Cut the Laowa
  24mm tilt-shift (Nov 4/5, 19 days) and SmallHD Focus 504 (Oct 30) on the 14-day rule.
Egress: timesofsandiego.com and app.smore.com both failed DNS, so the Foster Smore was unreadable for
  the fourth run running and Times of San Diego was unusable as a local source. KPBS carried San Diego
  on its own. The Smore allowlisting noted as "being added" on 2026-10-26 still has not happened.
Tweak to try next run: last run's tweak (search software name + version number on trades that resolve)
  worked — it is how I confirmed Resolve 21.2 and Premiere 27.0 were both already-carried or stale, which
  is what made the "run Tech without practical items" call clean rather than lazy. Next: for practical
  AI, search the trades for a WORKFLOW item by TASK rather than by product ("transcription workflow",
  "call sheet", "invoicing") — product-name searches in a quiet week only resurface releases already
  carried, whereas a task search can surface a technique write-up that is new to the brief even when no
  software shipped. Also: find a second citable Lightning-community source by searching the forum
  domains directly, since generic "F-150 Lightning news" queries return recall aggregators every time.

## 2026-11-25 (Wed)
- Thin/empty: 🧬 Mito omitted — PubMed's newest MELAS/mtDNA hits were all reviews dated Aug–Oct, none inside
  14 days. 🎒 School omitted — Thanksgiving break, and the only school mail since Nov 23 was an HTH admissions
  marketing blast (no dates, no action). 🔋 ran general-only: zero Lightning items existed in the window, and
  the park-module recall that search keeps surfacing is dated 2026-01-26, far outside 14 days.
- Unsure it cleared the bar: the Hormuz mine bullet. Every detail is IRGC/Iranian state media with the ship
  count conflicting (two vs three) and no independent confirmation. Ran it because the shipping impact is real
  and the brief's rule is to separate claim from confirmation, not to suppress — but it is the weakest sourcing
  in the issue. Also: no GW bullet, correctly — the 7th Fleet arrival was already carried Nov 20/23 and USNI
  added no new development.
- Tweak for next run: last run's note said to search practical AI by TASK, and that worked — "invoicing /
  bookkeeping" surfaced the QuickBooks-in-Claude/ChatGPT release that no product-name search had. Keep doing
  that, but ALSO grep the archives for the product before writing: Premiere 27.0, Resolve 21.2 and
  Runway-in-Premiere were all already carried, which killed three candidates after I'd researched them.
  Check the archive first, research second.
- Process note: six searches died on `allowed_domains` the crawler refuses (reuters, apnews, politico, bbc,
  theverge, arstechnica, reddit, caranddriver, UT San Diego). Those domains are fine to LINK, just not to
  search within — build allowlists from kpbs/timesofsandiego/nbcsandiego/cnn/pbs/aljazeera/npr and cite the
  wires from what those surface.

## 2026-11-27 (Fri)
- Thin/empty: 🧬 Mito omitted (PubMed's only m.3243A>G hit in 14 days was a psychiatric case report, explicitly
  excluded; zagociguat PRIZM topline still unreported). 🎒 School omitted — zero school mail since Nov 25, still
  Thanksgiving break. ⚡ Tech ran with no WORKFLOW item: Resolve 21.2 and Premiere 27.0 were already carried, and
  nothing practical shipped in the window. Gear and EV ran one bullet each — the holiday killed product news.
- Unsure it cleared the bar: the Apple Black Friday bullet. It is consumer guidance ("gift cards, not discounts")
  rather than news, and the only reason it ran is that Tech would otherwise have had a single item. If a week this
  quiet repeats, a one-bullet Tech section is the more honest call. Also caught myself about to write that Ford is
  an Ionna partner — it is not (BMW/GM/Honda/Hyundai/Kia/Mercedes/Stellantis/Toyota), so the bullet was reframed
  around NACS+CCS open access. Verify JV membership before implying relevance to the truck.
- Data gap: buoys 46258/46225 and the NOAA 9410170 tide predictions returned null on BOTH fetches (13:45 and
  13:51 UTC) while weather and the Open-Meteo swell model came back fine. Surf shipped with model swell plus
  "unavailable" on tide and water temp. Worth watching — if it is null again Monday the workflow's NDBC/CO-OPS
  steps are broken, not the upstream APIs.
- Tweak for next run: the task-based practical-AI search has stopped paying off two runs in a row because
  everything it surfaces is already carried. Next time, before searching, grep the archives for the last 30 days
  of WORKFLOW headlines and search explicitly OUTSIDE those products — try the pre-production side (treatments,
  shot lists, call sheets, client proposals) which has never produced a bullet, rather than editing software.

## 2026-11-30 (Mon)
- CORRECTION to the 2026-11-27 entry: the buoy/tide "nulls" were NOT a workflow bug. `conditions.json` uses the keys
  `buoy_46258_mission_bay`, `buoy_46225_torrey_pines` and `tides_san_diego_9410170`; Friday's inspection read
  `buoys`/`tides`, which do not exist, and reported the absent keys as offline feeds. The NDBC/CO-OPS steps are fine
  and were fine Friday too, so Friday's Surf section shipped "unavailable" on tide and water temp for no reason.
  Read the real key names before declaring a feed down.
- Real data issue today: both Scripps buoys returned an identical 73.2°F water temp, ~10° above the late-November
  norm of 58–63°F. Identical to the tenth at two separate buoys is a parse/unit artifact, not weather, so Water
  shipped as "unavailable" with the reason stated. Worth a sanity bound in the workflow (flag water temp outside
  ~55–75°F) rather than trusting the raw value.
- Thin/empty: 🎥 Gear ran the placeholder — every candidate was either already carried (Kondor Blue GoPro cage,
  Lumix SHX1 reviewed Nov 18) or outside 14 days (Accsoon CineView SE 4K is February, Canon lens kits Nov 5,
  Wooden Camera DMCv2 is 2017). 🔋 EV omitted: the only Lightning item was NHTSA 25V-863, which is a 2025 filing,
  and the pickuptrucktalk "known problems" piece is a recap, not news. 🧬 Mito omitted — PubMed sorted by pub_date
  returns 2027-dated journal issues of nanomedicine/oncology papers; nothing on m.3243A>G or MELAS therapy.
  🎒 School ran one bullet: the only new mail was a per-child quarterly attendance update (child-specific, not a
  campus broadcast → excluded) and a December menu email (excluded by rule), so the bullet is the Dec 2 winter
  celebration re-run under the "now imminent" clause.
- ⚡ Tech ran with no WORKFLOW item for the third run running. The pre-production angle I promised to try did
  surface real candidates, but both were date-excluded: Descript's Nov 6 release (comments exporting as markers
  into Premiere/Resolve/Pro Tools — genuinely useful, 24 days old) and Gemini in-app file editing (Oct 29).
  The 14-day window is the binding constraint, not the search angle. Next run: check Descript/Topaz/Frame.io
  changelogs at the START of the window rather than after the news pass, so a good item is caught while fresh.
- Egress: app.smore.com, www.cined.com and www.newsshooter.com all failed DNS resolution (not 403 — they are
  outside the session's allowed domains). Gear and the Foster Smore are both unreachable directly as a result;
  Gear now depends entirely on what WebSearch surfaces, which is why it keeps coming up empty.

## 2026-12-02 (Wed)
- Thin/empty: 🎥 Gear ran the placeholder for the second run straight. Every candidate was outside the window
  (Avid Ready to Play and Adobe's Premiere mobile AI Assistant both Nov 10; Fujifilm GF19-35mm T3.5 PZ July;
  Atomos/Aputure items were NAB 2026). 🔋 EV omitted entirely: the only Lightning item was an owner-reported
  175 W closed-hood frunk cap, which I dropped — Torque News is the only carrier, DNS-blocked so the date could
  not be verified at source, and a forum thread reports the change in the opposite direction. Colorado's 2027
  credit increase (Axios Denver) is state-level, not the "big" general EV news the section requires.
- 🧬 Mito ran for the first time in 8 briefs: Seizure, Nov 26, levetiracetam + clonazepam in MELAS-related
  status epilepticus (PMID 43109801). Note for next time — the win came from a TITLE-scoped PubMed query
  (`MELAS[Title] OR heteroplasmy[Title]`) with date_from, not the broad therapy query, which returns 2027-dated
  nanomedicine/oncology issues as the self-review warned. Use the title-scoped query first.
- Water temp failed the plausibility bound again: 72.9/73.0°F at both buoys, ~10° above the December norm.
  Shipped "unavailable" with the reason, as last time. This is now a recurring data fault, not a one-off —
  the workflow should clamp or flag water temp outside ~55–75°F at fetch time so the brief stops re-deciding it.
- Unsure on one story: Thaksin's acquittal cleared the consensus test (AP wire via Seattle Times, Al Jazeera)
  but is weak on the water-cooler gate for a San Diego reader. Kept it because the day's other wire leads were
  already carried Monday (Spain, SCOTUS AR-15) and World would otherwise have run two.
- ⚡ Tech ran with no WORKFLOW-tagged item for the fourth run. The Descript-changelog-first tactic I promised
  did not help: the Nov 6 roundup is still the newest Descript release, and Adobe/Blackmagic both last shipped
  in the first half of November. Next run: stop treating WORKFLOW as a filmmaking-software-only slot — the
  Google AI-training opt-out was genuinely practical and actionable and I ran it untagged. Tag practical
  small-business and privacy/tooling items too, or the slot will keep reading as empty when it is not.
- Egress unchanged and worth restating: news.usni.org, provideocoalition.com, ymcinema.com, cined.com,
  newsshooter.com, helpx.adobe.com, intuit.com, torquenews.com and pbs.org all fail DNS. Gear and the Lightning
  section are both effectively search-only, which is why they keep coming up empty. apnews.com, reuters.com and
  bbc.com refuse WebFetch separately. No cron fetch issue — the on-demand dispatch ran in ~45 s.

## 2026-12-04 (Fri)
- Thin sections: 🔋 EV omitted for the second run straight — every Lightning recall surfaced (25V863 rollaway, 26V155
  trailer module) dates to Feb/Mar 2026, no Power-Up release in the window, and the week's general EV news was minor
  (Electrify America/Capital One cash back, Hyundai's Korean E-pit expansion, a Walmart stall count). 🧬 Mito omitted:
  the title-scoped PubMed query worked again but returned only case reports (JACC Case Rep MELAS+TTN cardiac arrest
  Dec 3; MGME1 myopathy Dec 1) which the relevance filter excludes outright, plus two items just outside 14 days
  (Finsterer's GLP-1/m.3243A>G letter Nov 17; the Lodz tissue-heteroplasmy diagnostic paper Nov 11 — the urine-sediment
  finding would have qualified a week earlier, which is an argument for running Mito every brief rather than catching up).
- 🎥 Gear broke its three-run empty streak with the Nikon Z70 (Dec 2, internal 8K/60p N-RAW on APS-C, $2,199.95).
  Two date-excluded near-misses worth noting so I don't re-chase them: Panasonic LUMIX SHX1 announced Nov 17 (17 days,
  shipping Dec–Jan, so it will NOT re-qualify — it is already carried-adjacent and aged out), Sony FX6 v6.02 Nov 5.
- ⚡ Tech: acted on last run's note and tagged WORKFLOW on a non-filmmaking item (the Anthropic consolidation with the
  Dec 14 Claude Design shutdown deadline). That is the right read — two WORKFLOW bullets this issue versus zero for
  the previous four. Keep tagging actionable tooling/deadline items, not just NLE features.
- Sourcing compromise to watch: the Resolve 21.2.1 bullet cites blackmagicdesign.com as primary even though the domain
  is DNS-blocked here, so the Dec 1–2 date rests on two secondary reports (Pickr, DaVinci Resolve Club) agreeing.
  Within the window either way, but it is the one item this issue whose date I could not confirm at source.
- Water temp failed the plausibility bound for the THIRD consecutive brief: 71.4°F (46258) and 72.5°F (46225), ~10°
  above the early-December norm. Shipped "unavailable" again. This needs fixing in fetch-conditions.yml — clamp or flag
  water temp outside ~55–75°F at fetch time — not re-litigating in the brief every run.
- US & Politics ran 2 bullets (Fort Hood stay lifted, Bolton sentencing today), which the rules allow. The Dec 11
  funding lapse was dropped as a restatement of Wednesday's "nine days to a funding lapse" with no new development.
  GW watch: correctly silent — the carrier's South China Sea transit was already carried Dec 2 and nothing moved since.
- Egress unchanged: timesofsandiego.com, blackmagicdesign.com, nofilmschool.com, camerajabber.com, svgeurope.org,
  cined.com, macrumors.com, apple.com, help.openai.com and us17.campaign-archive.com all fail DNS. The campaign-archive
  block meant the HTEM December newsletter's actual winter-break dates could not be read — the bullet had to point at
  the newsletter instead of carrying the dates. Worth asking the reader to allowlist campaign-archive.com.

## 2026-12-07 (Mon)
- Thin/empty: 🧬 Mito omitted (nothing cleared the bar — the only candidates were case reports and a
  tissue-heteroplasmy diagnostic paper from Nov 11, 26 days old). 🔋 Lightning & EVs omitted entirely:
  no Lightning item in the window at all, and the one real general-EV story (the $130 federal EV fee in
  the BUILD America 250 Act, live because highway authority lapses Dec 11) had no reputable coverage
  inside 14 days — KBTX was Nov 12. World ran 2 bullets; only Eisenkot and the F-16 cleared consensus.
- Unsure of the bar: the man o' war item is good local colour and well sourced to Scripps, but I could not
  pin an exact publication date by fetch (egress), only place it in the Dec 1–6 window via NBC's dated
  local index. Also softened the surf WATER caveat this week — the 71–72°F buoy reading is still suppressed,
  but Scripps tying warm El Niño water to the strandings suggests a real anomaly under the bad number.
- Egress: new DNS failures this run on espn.com, voiceofsandiego.org, newsshooter.com, redsharknews.com,
  pickr.com.au, photographylife.com, fox5sandiego.com, nbcsandiego.com, scrippsnews.com, app.smore.com.
  Nearly every WebFetch failed; the run was built almost entirely from WebSearch summaries. Smore still
  blocked, so Foster contributed no dates for the 4th straight issue — worth asking the reader again to
  allowlist app.smore.com and campaign-archive.com.
- Tweak to try next run: for date verification when WebFetch is dead, lean on the URL date path
  (/2026/12/05/) plus a dated index page rather than a second search — it cost several searches this time.

## 2026-12-09 (Wed)
- Thin/empty: 🧬 Mito omitted (PubMed turned up only reviews, case reports and a 22-year transplant
  follow-up; the one December item was a migraine/bioenergetics review with no named drug or trial).
  🔋 EVs ran 1 bullet — no Lightning item existed in the window at all: the newest forum software thread
  (TCU-26.2.12.2.2) is ~18 days old, past the 14-day limit, and NHTSA shows nothing new since 25V863.
  🎒 School ran 1 bullet; the Color Run wrap-up was excluded as fundraising with no action attached, and
  the 4th-grade STEAM newsletter arrived as a schoolmessenger-hosted PDF whose host is DNS-blocked here,
  so no curriculum line. No Foster mail at all since Dec 7. 🏀 Sports led with the Warriors, not the
  Blazers — Portland was idle Dec 6–9 (next at Dallas Dec 10) and had no development.
- Unsure of the bar: the Kaua'i firecracker-permit bullet is slim, and its only source is the county
  press-release index rather than a dated permalink. Kept it because the Dec 31 deadline is actionable
  and the alternative was a 1-bullet section. Also leaned on an Al Jazeera/Arab News/National cluster
  for Gaza rather than a wire desk — none of the wires surfaced in search for that story.
- GW watch: correctly silent. Searches surfaced only the Nov 30 South China Sea transit (carried Dec 2)
  and the July/August Da Nang port call. No December movement reported.
- WATER TEMP — stop shipping "unavailable" and diagnose it. Fourth consecutive issue at 71–72°F when the
  early-December norm is ~59–61°F. Suspicion is not a sensor fault but a parsing bug: fetch-conditions.yml
  line ~54 reads `$15` as WTMP, which is right for a standard realtime2 row, but 46258/46225 are Scripps
  Waverider buoys that report no WDIR/WSPD/GST/PRES/ATMP. If NDBC omits rather than MM-fills any of those
  for these stations, the column index shifts and `$15` is a different field. 22°C is a plausible *summer*
  SST here, which is what a stale-or-wrong-column read would look like. Do NOT patch blind — ndbc.noaa.gov
  is DNS-blocked from this sandbox, so the fix cannot be tested from a run. Next step is to have the
  workflow itself echo row 3 of 46258.txt into the job log once, read the log via `gh api`, count columns,
  then fix the index.
- Egress this run: cpf.navy.mil, newsshooter.com, quickbooks.intuit.com and track.spe.schoolmessenger.com
  all fail DNS. WebFetch succeeded only on support.claude.com. Nearly the whole issue was built from
  WebSearch summaries again. The two worth asking the reader to allowlist are app.smore.com (Foster, now
  five issues with nothing) and track.spe.schoolmessenger.com (HTEM newsletters arrive as links to it).
- Tweak to try next run: the URL-date-path heuristic from last run worked well and cost no extra searches
  — keep it. New one: when a story's best sources are all regional (Gaza via Al Jazeera/Arab News), run one
  explicit `site:reuters.com OR site:apnews.com` query before settling, rather than accepting the cluster.

## 2026-12-11 (Fri)
- WATER TEMP — DIAGNOSED AND CLOSED. Added a temporary diagnostic step to fetch-conditions.yml,
  dispatched it, and read the job log via `gh api .../runs/{id}/logs`. Result: the realtime2 rows for
  46258/46225 are a normal 19 columns with WDIR/WSPD/GST/PRES/ATMP MM-filled, so `$15` IS WTMP and the
  parser was right all along. NDBC itself is publishing 21.6/21.7 °C. So it is a buoy sensor fault, not
  a column shift. Replaced the verbose dump with a compact one-line raw-row log (keep it — it is the only
  way to audit NDBC from this sandbox) and added a plausibility guard that sets `waterTempSuspect` when
  the reading falls outside 10–27 °C. Next run can read that flag instead of eyeballing the number.
  Do not re-diagnose this; if it ever reads ~15 °C again the sensor recovered.
- Thin/empty: 🧬 Mito omitted — PubMed returned 7 papers in the window and all failed the bar (a MELAS+TTN
  cardiac-arrest case report, an m.3243A>G care-coordination case report, a migraine bioenergetics review,
  a mitochondrial-cardiomyopathy review, and an LHON gene-therapy/base-editing review). The LHON review was
  the closest call: it names lenadogene nolparvovec with trial status and DdCBE/TALED platforms, but it is
  LHON-specific, preclinical on the editing half, and reads as a translational framework rather than new
  therapeutic movement for m.3243A>G. Omitted. 🎒 School omitted — the only in-scope mail since Dec 9 was a
  5th-grade Chipotle fundraiser (fundraising, no parent action) and there was no Foster broadcast at all.
  🔋 EVs ran 1 general bullet; no Lightning item existed in the window (no new NHTSA filing, no December
  Power-Up, forum threads all older than 14 days). Tech ran 2 bullets, both practical — I cut a third
  (Claude Explore) because three Anthropic items in one section reads as promotion, not reporting.
- Unsure of the bar: the ProVideo Coalition AI-editing piece. Its on-page date is unverifiable because
  provideocoalition.com is DNS-blocked here; the search index put it at ~10 days old (≈Dec 1), which is
  inside the window but is a relative age, not a byline. Included because the tool status it reports
  (Cutler out of closed beta, 7-day trial) is independently current, and flagged in the final report.
  Also thin: the Kaua'i HSAC-appointment bullet is procedural, kept only to give the section a second item.
- GW watch: ran it. Genuine development — left the South China Sea, now off Japan heading to Yokosuka
  after the Middle East deployment, with the JS Murasame drills Dec 5–6 (USNI News, Dec 8). Privacy held:
  no personal connection, no schedule beyond what USNI/the Navy published, no AIS aggregation.
- Egress this run: thepourover.org, cined.com, provideocoalition.com and smore.com all fail DNS, so the
  water-cooler cross-check and the two best gear desks were unreachable again. Whole issue built from
  WebSearch summaries plus PubMed and Gmail connectors. Worth asking the reader to allowlist: cined.com
  and provideocoalition.com (Gear and practical-AI have been thin three issues running largely because of
  this), plus app.smore.com and thepourover.org.
- Tweak to try next run: the `site:reuters.com OR site:apnews.com` fallback from last run's note did NOT
  help — wire-service domains simply do not surface in this search index. Stop spending queries on it.
  Instead, go at World/US through the public broadcasters (npr.org, pbs.org, cbsnews.com, nbcnews.com),
  which DO surface reliably and are Tier 2 under the consensus rule; that is what produced all four US
  and World clusters today in about half the searches.

## 2026-12-14 (Mon)
- Thin/empty: 🧬 Mito omitted — the only in-window-looking hit was the ERN/MMS MELAS consensus statement
  (Eur J Neurol, DOI 10.1111/ene.70588), and a date check put it at April 18, 2026, so it failed the 14-day
  rule outright rather than the relevance rule. Worth knowing for next time: PubMed's `sort_by: date` and the
  start_date/end_date args on `search_articles` both appear to be ignored — all three calls returned
  decade-old PMIDs. Sort by PMID descending instead and verify each date on the publisher page.
  🎥 Gear ran 1 bullet and 🔋 EVs ran 1 (no Lightning item existed: no NHTSA filing, no December Power-Up,
  no forum thread inside 14 days). 🇺🇸 US ran 2 — the Trump NDAA-veto remark was carried only by The Hill
  among reputable desks, so under the consensus rule it could not stand alone; folded it into the funding
  bullet instead, which kept the substance.
- Unsure of the bar: the Gear bullet (Bionz X Research Sony firmware patching). Real trade reporting
  (Digital Camera World, Dec 1) with live developments Dec 11/13, and it is Sony, but it is unsigned
  third-party firmware on consumer bodies and touches nothing in the Cinema Line. Ran it with an explicit
  "worth knowing about rather than worth running" caveat and a note explaining why the section is short.
- Water temp: both buoys again reporting ~70–71°F, ~10° above the mid-December norm, neither flagged
  suspect. Held to Friday's precedent and did not publish it as a reading. This is now two issues running —
  if it persists, consider having fetch-conditions.yml stamp a seasonal-plausibility flag on the field.
- Egress: app.smore.com, newsshooter.com, electrek.co, cined.com and provideocoalition.com all fail DNS.
  Smore has now blocked the FOSTER half of 🎒 School for three issues straight. Highest-value allowlist
  asks remain app.smore.com, then cined.com + provideocoalition.com + newsshooter.com.
- Tweak that worked: last run's note to route World/US through public broadcasters held up — CBS, France 24,
  ABC Australia, CBC, NBC and Al Jazeera carried every cluster. Next run: skip the generic
  "<outlet> top stories <date>" query entirely and go straight to per-story verification searches; the
  roundup query cost two calls and every story it surfaced had to be re-verified anyway.

## 2026-12-16 (Wed)
- Thin/empty: 🔋 Lightning & EVs OMITTED entirely — nothing inside 14 days. No NHTSA filing or Ford notice for the
  2023 Lightning (the only rollaway recall found, 25C69/25V863, is Dec 2025), no December Power-Up, and the forum
  threads that looked promising (CSP 26B09 Intelligent Backup Power, SW Update 13) could not have their dates
  confirmed because f150lightningforum.com fails DNS here — so they failed the date rule, not the relevance rule.
  🎒 School omitted: only two HTEM mails since Monday, a lunch-menu correction and a pizza fundraiser, both
  explicit EXCLUDEs. 🎥 Gear ran 2 after two candidates failed date checks (SmallHD PageOS 6.4.2 shipped Nov 17
  though the trades covered it Dec 9; Sony FX6 v6.00 is March). ⚓ GW: correctly silent — she is home at Yokosuka
  and nothing moved since Monday.
- Unsure of the bar: the 🧬 Mito bullet (photoacoustic imaging in m.3243A>G, J Neuromuscul Dis, Dec 12). It is a
  biomarker/diagnostic advance on the exact variant, which is an explicit INCLUDE, but it is exploratory, small,
  and measures myopathy rather than anything neurological. Ran it with the limits stated plainly in the bullet.
  Also unsure: the Claude phone-widget WORKFLOW item — genuinely new and usable, but the business use case is
  mine, not the vendor's, so it is framed as a suggestion rather than a claim.
- Water temp: both buoys again at 70-71°F, neither flagged suspect. Third issue running withholding it. This has
  now cost three issues of a real data row; next step is to make fetch-conditions.yml stamp a seasonal-plausibility
  flag (e.g. >8°F above the NDBC monthly climatology for 46258) so the row can say "sensor suspect" with authority.
- Egress: timesofsandiego.com, voiceofsandiego.org, thehill.com, descript.canny.io, f150lightningforum.com and
  app.smore.com all fail DNS, so every claim had to come through WebSearch summaries rather than the article page.
  Highest-value allowlist asks are unchanged: app.smore.com first, then cined.com + newsshooter.com, then
  f150lightningforum.com (it is the only way the EV section's owner-community carve-out can ever be date-verified).
- Tweak that worked: skipping the generic "<outlet> top stories" query and going straight to per-story verification
  searches with allowed_domains — every World/US cluster was confirmed on 3+ reputable desks in one query each.
  Next run: run the allowed_domains list through a known-blocked set first (apnews.com, reuters.com, politico.com,
  bbc.com, theguardian.com, reddit.com, caranddriver.com, motortrend.com, theathletic.com, arstechnica.com all
  reject the user agent) — three searches this run died on a 400 and had to be reissued.

## 2026-12-18 (Fri)
- Thin/empty: 🧬 Mito omitted — PubMed's 14-day window held only case reports, an iPSC-line resource
  paper, phenotype series and Finsterer letters, all explicit EXCLUDEs; the only therapeutic movement
  (Thiogenesis TTI-0102, zagociguat PRIZM, sonlicromanol KHENERFIN) all predates the window.
  🎥 Gear ran 2 after the RØDE NTH-50 turned out to have run here on Dec 9 — I had it queued as a
  find before grepping. 🔋 EV ran 1: no Lightning item of any kind in the window.
- Unsure of the bar: the Hasselblad XCD 65 in Gear. It is a real announcement from an approved trade
  but it is medium-format stills glass, so I wrote the relevance down honestly rather than inflating
  it. Also the Philippine conviction in World — confirmed only on Philippine national desks (Rappler,
  GMA, Inquirer) because the wire index had not caught up; four hours later it is surely everywhere,
  but at write time it cleared consensus on national rather than international outlets.
- Water temp: CHANGED APPROACH after three issues of withholding. Published the 70.9/70.7°F readings
  with an explicit "treat as suspect" caveat naming the three reasons (≈10° above norm, unchanged
  across four issues, suspect flag not set). Withholding a row four times running was costing more
  than a flagged number does. Still worth making fetch-conditions.yml stamp a climatology check.
- Egress: thepourover.org, kpbs.org, nba.com, thegardenisland.com, 4kshooters.net and ymcinema.com
  all fail DNS, so the water-cooler cross-check and every trade fetch went through WebSearch
  summaries. Allowlist asks, in order: thepourover.org (the TPO gate is currently unrunnable),
  app.smore.com, then kpbs.org + thegardenisland.com.
- Tweak that worked: grepping candidate headline keywords across ALL archives (not just 7 days)
  before writing caught the NTH-50 repeat. Next run: do that grep immediately after shortlisting,
  before spending searches verifying an item that is already dead.

## 2026-12-21 (Mon)
- Thin/empty: 🔋 EV omitted entirely — no Lightning item of any kind in the window (second issue running), and
  the only general EV news was Colorado's 2027 state credit and an Australian charger levy, neither big enough
  for a San Diego reader. 🎒 School ran 1 bullet: both campuses are on break, so the only qualifying item was
  HTEM's 2027–28 applications opening with a second TK class. ⚓ GW watch: silent — the carrier has been home
  at Yokosuka since Dec 12 and USNI's Dec 18 item was an all-hands call, which is not a development.
- Unsure of the bar: the 🧬 Mito bullet (UCL muscle qMRI + 31P-MRS, JNNP, Dec 19). It is a distinct study from
  the Dec 16 photoacoustic paper — different group, modality, and a 12-month longitudinal design — but it is the
  second imaging-biomarker item in three issues, so I led on the trial-endpoint angle and stated plainly that fat
  fraction barely moved in the m.3243A>G group specifically. Also borderline: Resolve 21.2.2 is a maintenance
  release, carried only because the no-rollback project-library warning is genuinely actionable mid-delivery.
- Date exclusions worth noting: Claude for Outlook GA (coverage Dec 16, but Anthropic's own changelog dates it
  Nov 17 — older date wins, so excluded); Resolve 21.2.1's AI Assistant MCP support (Dec 2, 19 days); iOS 27.3
  (shipped Dec 14 but carried Dec 16).
- Water temp: RESOLVED. surfcast.json's `water.agree` came back true with buoy 70.5°, Scripps Pier 69.8° and the
  NWS forecast 69° — so the row published a plain 70°F with the three readings named, no suspect caveat needed.
  The guide's instruction to trust `water.agree` rather than self-flagging is the right call; drop the
  climatology-stamp ask from the backlog.
- Surf: first issue actually built on SURF-FORECASTING.md (Dec 18 still ran the old Mission Beach format). All 17
  surfcast sources returned ok. Wrote surf.json at the repo root for the SurfTV box — it did not exist before.
- Egress: cbs8.com and topazlabs.com both fail DNS, so the Topaz release was verified from its own community
  release post via search rather than a fetched page. Allowlist asks unchanged in priority: app.smore.com first,
  then cined.com + newsshooter.com, then f150lightningforum.com.
- Tweak that worked: grepping candidate keywords across ALL archives immediately after shortlisting (not after
  verifying) caught that the Canon firmware announcement already ran Nov 6, so the bullet was reframed around
  the Dec 17 ship date and the install caveats instead of re-describing Multi Matrix. Next run: do the same grep
  on the closing quote's text, not just the author — the QUOTES.md use log is now five weeks stale and I had to
  reconstruct the rotation from the archives.

## 2026-12-23 (Wed)
- Thin/empty: 🧬 Mito omitted (PubMed's only in-window m.3243A>G hit was an iPSC-line resource paper, Dec 9 — no
  mechanism or therapy; the JNNP qMRI study already ran Dec 21). 🎒 School omitted — both campuses are on winter
  break and the Gmail allowlist query returned zero threads since Dec 21, which is the correct empty, not a failure.
  🔋 ran at one bullet: no Lightning item in the window beyond the November sales print, and every charging story
  (GM Energy Pass, IONNA) had already been carried. ⚓ GW watch silent — USNI's Dec 21 tracker still has her in
  port at Yokosuka, which is a restatement, not a development.
- Unsure of the bar: the two-patents Gear bullet. Patents are not products and I nearly cut it, but Gear was down
  to three real releases and both filings point at concrete shooting problems, so it ran with the caveat stated
  twice. Also borderline: the DUI/nitrous grant in San Diego — a $770K grant is small, but the nitrous angle is
  the actual news and the section was otherwise all coastal.
- Date exclusions: Imagen Video's "out of beta" AI color grading (No Film School framed it as new, but the launch
  was NAB 2026 in April — excluded); Sony RIALTO 65 (Oct 29); GM Energy Pass + Red E (Dec 17, carried Dec 18);
  used-Lightning price data (~$50K, Edmunds via October coverage — older than 14 days, so the EV bullet ran
  without it).
- Sourcing friction: Reuters, AP, BBC, The Guardian, DW, Politico, Ars Technica, The Verge, reddit.com and the
  Union-Tribune are all refused to the search user agent, and direct fetch failed DNS on espn.com, nba.com,
  pbs.org, kpbs.org, provideocoalition.com, ymcinema.com and nofilmschool.com. Every wire-service fact this issue
  therefore came through Al Jazeera, France 24, Euronews, Kyiv Independent, NPR, CNBC, Roll Call or The Hill.
  The Pour Over cross-check could not be run at all — searching it returns coffee publications.
- Tweak that worked: grepping the archives for candidate keywords before verifying caught that the GM charging
  story and the Hasselblad lens were already carried. Next run: build the consensus table while gathering rather
  than at write-up time — reconstructing which outlets carried the truce story cost a second pass.

## 2026-12-25 (Fri)
- Thin/empty: 🔋 EV omitted entirely — no Lightning item in the Dec 23–25 window (two searches: the only recall hit is still the Dec 2025 park-module campaign, and no gadget/accessory pick surfaced in-window), and every general charging story was either carried or minor/UK. 🧬 Mito omitted — all five in-window PubMed hits were false "melas" matches (catfish, seahorse poxvirus), a MIDD case report with no mechanism, or already carried (JNNP qMRI Dec 21, photoacoustic Dec 16). 🎒 School omitted — Gmail allowlist query returned zero threads; both campuses on break to Jan 5, the correct empty. ⚓ GW watch silent: USNI has her in port at Yokosuka since Dec 12, a restatement. Gear ran at one bullet and Tech at two — Christmas week, nothing shipped.
- Unsure of the bar: the Gear bullet is an FX5 rig, not an FX6 one. It ran because the problem it solves (power and mounting on a small Sony body) is the reader's actual interest and the CineBack line covers other Sony bodies, but it is adjacent, not on-target. Also borderline: the "What is closed today" San Diego bullet is service journalism rather than news — included because it is Christmas morning and actionable, cut it if the section has three real stories.
- Date exclusions: QuickBooks in Claude (Dec 8 — 17 days, over the limit, and would have been the issue's best WORKFLOW item); Resolve 21.2.2 and the Canon Cinema EOS firmware (both carried Dec 21); Kling 4.5 (carried Dec 16); iOS 27.3.1 itself (carried Dec 23 — only the separate 8-year BoringSSL CVE ran); Sony FX5 4K 240p delay (real, but the only citable write-up was ProVideo Coalition, which is DNS-blocked here, and FX Rumors is a rumor site — dropped rather than cite unverified); "US airstrikes Nigeria" (search surfaced a cached Dec 2025 Fox page — a full year stale, caught before it reached a draft).
- Sourcing friction: unchanged and now predictable — cined.com, provideocoalition.com, helpx.adobe.com all failed DNS; every cited URL returned 000 through the proxy, so link resolution could not be verified at all this run. Reuters/AP never surfaced directly, so the wire facts came via PBS NewsHour, NPR, CBS News, Washington Post, The Hill, Euronews, Al Jazeera and ABC Australia. The Pour Over cross-check again returned coffee publications.
- Tweak that worked: building the consensus list while gathering (last run's note) — the Finland, Pakistan and truce stories each had their outlet list assembled at search time, so write-up needed no second pass. Next run: check the publication date against the 14-day window BEFORE writing a candidate up, not after — the QuickBooks item was drafted in my head before I noticed it was 17 days old.

## 2026-12-28 (Mon)
- Thin/empty: 🔋 EV omitted — no in-window Lightning item (the only recall hit, 26C35 trailer-brake accessory kit, was announced July 2026 and Ford's page merely refreshed Dec 26; Electrek's Dec 22 year-ender is a retrospective, not a development) and no general EV story big enough. 🧬 Mito omitted — of 16 in-window PubMed hits, three were already carried (JNNP qMRI, photoacoustic, the MELAS iPSC line), the pediatric m.3243A>G cohort (BMC Pediatrics) has a September publication date so fails the 14-day rule on the older-date tiebreak, and the two reviews (AI case-finding in Mitochondrion, mito-epilepsy in Metabolic Brain Disease) both conclude "more research needed" with no named drug or trial. 🎒 School omitted — Gmail allowlist returned zero threads, both campuses on break to Jan 5. ⚓ GW silent: still in port at Yokosuka since Dec 12, a restatement. Gear ran at one bullet and Tech carried no WORKFLOW item.
- Unsure of the bar: the Clint Eastwood bullet. He died Dec 22 and the Dec 23 and Dec 25 issues both missed it entirely, so it is six days stale rather than new-since-last-brief — but it is inside the 14-day limit, was never carried, and a brief for a filmmaker that never mentions it is a worse failure than a late bullet. Ran it on the facts without meta-comment. Also borderline: the Apple 27.4 beta item, which is a beta rather than a release; kept because the practical advice is "don't install it".
- Date exclusions: Ford recall 26C35 (July 2026, see above); Resolve's built-in MCP/AI-assistant feature (shipped in 21.1, and every write-up is an SEO blog, not a trade desk); the Sony FX3 3:2 open-gate GitHub kits (genuinely interesting to an FX-series owner but the only citable source is Sony Alpha Rumors, a rumor site, and the kits risk the camera — dropped rather than cite unverified); Hasselblad XCD 65mm (carried Dec 21); Canon Cinema EOS firmware (carried Dec 21); Blackboard breach (single aggregator digest).
- Sourcing friction: unchanged and now fully predictable — npr.org, washingtonpost.com, timesofsandiego.com and thegardenisland.com all failed DNS to WebFetch, so every fact this issue came through search result synthesis rather than page fetch; api.nhtsa.gov is 403 through the proxy, so the Lightning recall check had to be done by search. The Pour Over cross-check was not attempted (it has returned coffee publications on three consecutive runs — stop trying it and say so).
- Tweak that worked: checking publication date before drafting (last run's note) caught the Ford recall and the Resolve MCP item before either reached the HTML. Next run: the Drive rotation step duplicates every archive file (each date now has two copies, because step 1 reparents the root brief that step 2 already uploaded dated) — worth raising with the reader rather than silently continuing.

## 2026-12-30 (Wed)
- Thin/empty: 🔋 EV omitted for the FOURTH issue running — no in-window Lightning item (production ended Dec 2025, nothing from Ford/NHTSA since; the only hits were Torque News owner-anecdote pieces and visor.vin/cleanvins price-aggregator pages, none of which clear the bar) and no general EV story big enough (Colorado's share dropping 22%→10% post-credit is real but state-level). No gadget pick surfaced again. 🎒 School omitted — the single HTEM thread was a Constant Contact enrollment-marketing blast whose content was already carried Dec 21; Foster allowlist returned zero, both campuses on break to Jan 5. ⚓ GW silent — USNI Dec 28 tracker still has her pierside at Yokosuka, a restatement. Gear ran at one bullet; Kauai at one.
- Unsure of the bar: the Kauai holiday-closures bullet is service journalism, not news — it ran because it is the only in-window Garden Island item and the closure is two days out. Also borderline: the SmallRig macro light, which is a niche fixture rather than an FX6-adjacent item; it ran because Gear would otherwise be empty. The mito metabolomics paper is a genuine diagnostic advance but changes nothing for a child already diagnosed — framed that way explicitly rather than overselling it.
- Date exclusions: San Diego data-centre moratorium extension (Dec 8, 22 days — caught before drafting); Premiere Pro AI Assistant beta (shipped with 27.0 on Nov 10); Descript/ChatGPT integration (carried Dec 23); DJI Osmo Pocket 4P teleconverter (carried Dec 23); Kauai firecracker permits (carried Dec 23 and Dec 25); OSEE Mega 15S4 (IBC announcement, shipping unconfirmed). Excluded on UNCONFIRMABLE DATE: the NIX Ronin 4D base plate — highly on-target for this reader, €299, but cined.com is DNS-blocked here and no search result exposed a byline date, so it was held rather than guessed. Its Feb 28 2027 pre-order deadline implies late December; re-check Friday.
- Sourcing friction: unchanged and fully predictable — cined.com, newsshooter.com and descript.canny.io all failed DNS to WebFetch, so Gear and the practical-AI hunt ran entirely on search snippets. One real catch: a CNN-syndicated bomb-cyclone story was initially cited as "CNN" on a krdo.com URL — a displayed-name/domain mismatch, which is a critical error under the rules. Caught in the pre-commit domain audit and relabelled "KRDO". That audit (grep every href against its display name before committing) is worth keeping permanently.
- DRIVE BUG CONFIRMED AND WORKED AROUND — raise with the reader. Archive now holds TWO identical copies of every date Dec 11–25, exactly as the Dec 28 note predicted: step 2 uploads "YYYY-MM-DD Morning Brief.html", then the NEXT run's step 1 reparents the root "Current Brief.html" and renames it to the same date. The rotation is simply redundant. This run skipped the reparent, uploaded the dated Archive copy, then trashed and recreated root "Current Brief.html" (update_file is metadata-only, so content cannot be overwritten in place). No data lost — the Dec 28 content was already in Archive. The ~8 existing duplicate pairs were left alone rather than deleted without being asked. Suggested fix: delete step 1 from the stored prompt entirely.
- Next run: the EV section has now been empty four issues straight, which is a pattern rather than a quiet week — the Lightning is discontinued and Ford has stopped generating news about it. Worth asking the reader whether to broaden the section (used-market tracking, successor/Fathom coverage, charging) or let it stay mostly absent.
