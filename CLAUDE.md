# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository Overview

This repository generates the following from Thunderbird's Mozilla SUMO (Support
Mozilla) data and publishes them as a Jekyll site on GitHub Pages:

1. **Monthly reports** — per-month support-volume and community-activity metrics
   (desktop + android).
2. **Unanswered-questions triage** — twice-daily reports of questions with no
   non-creator answer in 72+ hours, with a Claim/Release self-assignment UI.
3. **Project 1 — version × cause spike detector** (no-AI; experimental, desktop
   only so far). See the "Project 1" section below. Auto-regenerated twice daily by
   `gha-project1-desktop-spike-reports.yml` and committed to `main`. **PAUSED** —
   see the "Project 1 — RESUME POINT" note below; work resumes after Project
   "LLM insights".
4. **Project "LLM insights"** (IN PROGRESS, desktop + android prototypes shipped).
   LLM-assisted insights over the questions and answers, the AI counterpart to
   Project 1's no-AI detectors. `scripts/llm_insights_classify.py` labels each
   question (Claude Opus 5, structured outputs). Its pages call Project 1 the
   "SUMO Spike Detector" (#97). If a run prints "returned no
   label", rerun it with `--only-missing` (#94): it labels only the absent
   questions one per call, keeps the paid-for rows, refreshes their signal
   columns, and exits 1 if a gap remains. New labels reach the report only after
   `llm_insights_mom_report.py --refresh`, because its cache is keyed by month
   pair. `scripts/llm_insights_mom_report.py` clusters the labels and writes the
   month-over-month page under `LLM_INSIGHTS/REPORTS/{product}/`. **Plain English
   is the only style (#83)**, the page opens with a TL;DR table of the top five,
   both LLM calls are cached under `LLM_INSIGHTS/cache/` (so layout changes are
   free; `--refresh` pays again), and `LLM_INSIGHTS/known-status.csv` carries
   facts the corpus cannot know, such as "printing fixed in 155". **Clustering is
   nondeterministic**, so Project 1's cause tags are fed in as hints AND a
   deterministic `split_by_cause()` keeps any SPIKING cause (per the Project 1
   spike CSVs) in its own cluster, over both months. Costs are logged per run in
   `LLM_INSIGHTS/COSTS.md`; a $50 pre-spend gate lives in
   `scripts/llm_insights_cost.py`. The LLM runs stay manual, but on the 2nd of
   each month **`gha-llm-insights-cost-preview.yml`** runs
   `scripts/llm_insights_monthly_issue.py`. The script previews the cost for the
   month that just closed and opens an approval issue assigned to rtanglao, with
   the estimate and the #84 checklist (#88). It needs no API key, because the
   preview estimates tokens from text length ($5.80 against $6.17 spent in Sep
   2026). It does not open a second issue with the same title. Dispatch it with
   `dry_run` (the default) to see the body without opening anything.
   `llm_insights_mom_report.py` also rewrites `LLM_INSIGHTS/REPORTS/archive.md`
   on every run (#87).
   **Undiagnosable provider questions get their own cluster (2026-11-03).** A
   cheap yes/no LLM pass (`diagnosable_pass()`, cached per MONTH in
   `LLM_INSIGHTS/cache/{product}-{month}-diagnosable.json`) marks provider
   questions with too few details to diagnose. Each provider with 3+ such
   questions in either month gets a cluster "Mail problem that cannot be
   diagnosed without troubleshooting tools (m:X)". A question naming two
   providers moves only when Claude's theme names exactly one. When the issue
   order changes, pass `--refresh-narrative` (about $0.10) so the narrative's
   per-rank prose matches. `LLM_INSIGHTS/reviewer-notes.csv`
   (`product,month,pattern,note,tldr`) holds a reviewer's comment for ONE
   month's page, unlike `known-status.csv`, which applies to every month. The
   optional `tldr` short form is appended to the TL;DR Known status cell.
   Thunderbird for Android has no add-ons, so android text never names them.
   **Project 1 cross-links (#95).** `scripts/project1_crosslink.py` is the
   shared core. The LLM report matches each Project 1 spike of the month to the
   featured issue whose questions it describes (2+ questions AND 25%+ of the
   issue), prints a "Project 1 signal" line and a stable `<a id="p1-<tag>">`
   anchor on it, adds a "Seen by one side only" section, and writes a sidecar
   `LLM_INSIGHTS/REPORTS/{product}/monthly-summary-{cur}-vs-{prev}.json`. The
   executive summary reads that sidecar (never re-derives it) to link each
   "What stands out" item to its LLM issue and to list what only one side
   found. No sidecar, no links. The sidecar reflects the spike files of the day
   the LLM report ran; the exec summary says so.

#1 and #2 are regenerated automatically by GitHub Actions and committed to `main`.

## Data Source (important)

The SUMO AAQ API is blocked. Data now comes from a browser-based scraper in a
**separate repo: https://github.com/thunderbird/aaq-scraper** (primary scripts
`scrape_questions.py` / `scrape_answers.py`). It commits **one CSV per product
per day** into its `<year>/` directory, updated hourly:

- `questions-thunderbird-{desktop,android}-YYYY-MM-DD.csv`
- `answers-thunderbird-{desktop,android}-YYYY-MM-DD.csv`

GitHub Actions in this repo check that scraper repo out into `aaq-data/`
(gitignored) and concatenate the per-day files into the monthly inputs under
`CONCATENATED_FILES/`. **Only April 2026 onward uses the scraper**; earlier
reports were built from the old (now-dead) API and are frozen.

Questions CSV columns include: `id, created, updated, locale, product, title,
is_solved, solution, solved_by, is_spam, last_answer, answers, topic, tags,
creator, content, … metadata, num_answers, … operating_system,
thunderbird_version`. Answers: `id, question_id, created, updated, content,
creator, is_spam, num_helpful, num_unhelpful`. Dates are ISO 8601; tags are
semicolon-delimited. `operating_system` / `thunderbird_version` are derived by
the scraper and used by the unanswered-questions triage table.

## Monthly Reports Pipeline

Chained GitHub Actions, all committing to `main`:

1. **Concat** — `sumo-tb-{product}-concat-all-questions-answers` concatenates the
   scraper's per-day files for the current (and previous) month into
   `CONCATENATED_FILES/{DESKTOP,ANDROID}/{YYYY-MM}-sumo-{product}-{questions,answers}.csv`,
   preserving all columns (incl. `operating_system`/`thunderbird_version`) and
   deduping on `id`. (`gha-sumo-tb-{product}-concat-all-questions-answers.yml`,
   4×/day.)
2. **Compute** — `sumo-tb-{product}-create-monthly-csv` reads those concat files
   plus the trusted-contributors list and writes the one-row monthly report
   `REPORTS/{PRODUCT}/{YYYY-MM}-sumo-{product}-report.csv`. Triggered on
   completion of the concat workflow (also runs current + previous month).
3. **Render** — `scripts/generate_reports.py` renders every
   `REPORTS/**/*-sumo-*-report.csv` to markdown in `html_reports/{product}/`,
   converting the semicolon-delimited question IDs to links (titles pulled from
   the matching concat questions file).
4. **Publish** — `gha-tb-update-website.yml` (hourly) runs generate_reports,
   commits, and builds/deploys the Jekyll site.

Report row columns: `num_questions, num_solved, solved-percentage, num_ignored,
ignored-percentage, synthetic_solved_by_random_contributors (+%),
synthetic_solved_by_trusted_contributors (+%), synthetic_solved_rate`, plus
three question-ID buckets by who answered last (creator / trusted / random).
**"Synthetic solved"** is a heuristic — an unsolved question whose last answer is
by someone other than the creator — computed inside
`sumo-tb-{product}-create-monthly-csv`. It is kept unchanged for trend
continuity even though the scraper now provides real `is_solved`/`solved_by`.

## Unanswered-Questions Pipeline

`scripts/sumo-tb-{product}-questions-not-answered-report.py` reads the scraper's
per-day files from `aaq-data/<year>/` over a rolling window (questions created
between `WINDOW_DAYS` = 14 days and `WINDOW_HOURS` = 72 hours ago), filters out
spam, and keeps questions with no answer from a non-creator. It emits
CSV/Markdown/HTML into `UNANSWERED_QUESTIONS/{CSV,MARKDOWN,HTML}_REPORTS/`, plus
`index.html` and `*-latest-*` redirects. Run twice daily by
`gha-sumo-tb-{product}-questions-not-answered-report.yml` (staggered to avoid an
`index.html` race; both check out `aaq-scraper` into `aaq-data/`). The Version
and OS columns come from the scraper's native `thunderbird_version` /
`operating_system` columns, falling back to parsing the legacy `metadata` column
only when a native value is blank.

## Unanswered Questions Self-Assignment

The unanswered-questions reports have an **Assignee** column. Assignments live in
`UNANSWERED_QUESTIONS/desktop-assignments.csv` and `android-assignments.csv`
(schema: `question_id,assignee,assigned_at,assigned_by`).

- **These CSVs are the persistent source of truth.** The report scripts only
  READ them via `load_assignments()` in `scripts/assignments.py`, so the
  twice-daily regeneration never clobbers a manual claim.
- The HTML report's **Claim/Release** buttons WRITE the CSV directly via the
  GitHub API using each user's own fine-grained PAT (stored in browser
  sessionStorage, one tab only since #105) — no backend. Concurrency is handled with optimistic locking
  (GET→PUT with SHA, retry on 409). The HTML also has a live client-side
  **filter box** (matches creator/version/OS/title) and a **confirm() on
  Release**.
- `ASSIGNEES` in `scripts/assignments.py` holds the real GitHub usernames
  allowed to claim (`rtanglao`, `lisajill`, `wsmwk`, `monica-thunderbird`,
  `madhattermattic`) — go-live is done, the allowlist is active. The list is
  also injected into the report HTML (`window.TBQ.assignees`) so the Claim
  button can be disabled client-side for signed-in users who aren't on it
  (rather than letting their claim be silently auto-reverted). The column
  renders whatever is in the CSV regardless.
- Because the token lives in sessionStorage on the shared `thunderbird.github.io`
  origin, HTML escaping of SUMO-derived fields
  in `write_html` is security-critical (an escaping bug = token theft).
- **Token validation (`validateToken` in `ASSIGN_JS`):** authenticates via
  `GET /user` and, at set-time, runs `probeWrite()` — a bogus-SHA `PUT` (403 = no
  write → reject; 409/422 = has write → accept). This is the authoritative,
  scope-accurate check. Do **not** reinstate a `GET /user/repos` "single-repo
  scope" guard: every fine-grained PAT carries implicit read-only access to all
  public repos, and `/user/repos` lists the user's affiliations rather than the
  token's selected-repo grant, so it returns many repos even for a correctly
  scoped single-repo token and falsely rejects it (verified empirically
  2026-06). The implicit public-read is read-only and can't be prevented; the
  guarantee that matters — single-repo *write* — is what `probeWrite` confirms.
- **Allowlist enforcement:** `gha-validate-assignments` (push-triggered on the
  two `*-assignments.csv`) runs `scripts/validate_assignments.py`, which removes
  any row whose assignee isn't in `ASSIGNEES`, commits the correction (via
  `GITHUB_TOKEN`, which doesn't re-trigger the workflow), and files an issue
  assigned to rtanglao. **Active** now that `ASSIGNEES` holds real usernames.
- See `UNANSWERED_QUESTIONS/README.md` for the user-facing workflow.

## Project 1 — Version × Cause Spike Detector (no-AI)

**Reader-facing name: "SUMO Spike Detector" (#97, 2026-11-03).** Generated pages,
`index.md` and the explorer say "SUMO Spike Detector", never "Project 1". "Project 1"
stays the internal name in code comments, docstrings and this file. The
`PROJECT1/` folder, the `project1_*.py` scripts, the workflow names and the
`p1-<tag>` anchors keep their names, so that no published URL breaks.

**Status:** experimental, desktop only. Parent tracking issue **#65** — do all
future Project 1 work as **sub-issues of #65**. Auto-regenerated twice daily
(0430/1630 UTC) by **`gha-project1-desktop-spike-reports.yml`**, which checks out
`aaq-scraper` into `aaq-data/`, does an incremental feature refresh
(previous+current month via `project1_backfill_features.py --start`), runs all
detector + report grains, and commits `PROJECT1/`. It reads the aaq-scraper
per-day files directly (NOT `CONCATENATED_FILES/`), so it's independent of the
monthly-concat pipeline; the hourly website workflow publishes the `.md` reports.
All outputs go under `PROJECT1/`. **After editing `regexes/tags.toml` or `project1_regexes.py`**, the
cached feature tables are stale — regexes are applied at extraction time — so run
this workflow via **`workflow_dispatch` with `full_backfill: true`** to re-extract
ALL history (the scheduled runs only re-tag prev+current month, which would leave
the detector baselines half old-/half new-tagged).

**Goal / the one decision it drives:** surface to Thunderbird *engineering*
(audience priority #1) the support-question spikes worth investigating *right
now*. A spike is actionable only when it is **cause-clustered** (mail provider /
protocol / AV / feature area) **and version-correlated**, rises a real margin above
baseline, and links to **clickable example questions**. **Responsiveness**
(answered-rate / first-answer-time) is the chosen amplifier, not the headline
(#68); sentiment was evaluated and deferred (uniformly-negative + 16% non-English
corpus makes lexicon sentiment weak). **OS is a secondary filter, not a primary
cause.** No AI/LLM — regex dictionaries + traditional stats only.

**Pipeline** (`scripts/project1_*.py`, run in order):

1. `project1_extract_features.py {YYYY-MM} {desktop|android}` → per-question
   feature table `PROJECT1/{month}-{product}-features.csv`. Native
   `operating_system`/`thunderbird_version` (regex fallback) + regex
   provider/isp/protocol/av over title+content; drops spam. Run **per month**
   from the committed monthly concat. **`project1_backfill_features.py {product}`**
   is the full-history companion: it reads the aaq-scraper per-day files directly
   from `aaq-data/` (concats in memory, never touching the frozen
   `CONCATENATED_FILES/`) and emits one feature table per month for ALL scraper
   history (2023-01+) via the shared `build_features()` core. Run it once after a
   backfill; the two share code.
2. `project1_spike_detect.py {product} [--grain daily|weekly|monthly]` →
   single-dimension spikes `PROJECT1/{product}-{grain}-single-spikes.csv` vs a
   trailing-median baseline. The **cause dims** (provider/protocol/AV/feature) feed
   the report's cause-level signal; version/os spikes stay a manual-checking dump
   (bare version spikes ≈ release-adoption noise).
3. `project1_joint_spike_detect.py {product} [--grain ...]` → **headline**
   version×cause spikes `PROJECT1/{product}-{grain}-version-cause-spikes.csv`,
   ranked by **lift = observed / (version_volume_in_period × cause_overall_rate)**
   so release adoption cancels out and only genuine over-representation survives.
   Flags `observed>=min_count & lift>=lift_min` (per-grain). Validated on
   `v151 × m:spectrum` cert errors. Each spike also carries a **`novelty`** tag
   (`new`/`spreading`/`recurring`, computed within the grain's spike history) so
   the report can float genuine new regressions above chronic provider load.
   **Multi-grain (both detectors):** daily/weekly/monthly grains share
   `scripts/project1_grains.py` (period mapping + per-grain thresholds). Run each
   detector once per grain. Rationale: a slow-burn incident never clears a daily
   floor — the March 2026 **GMX provider outage** (~1–2 qs/day for a month, split
   across v140/v148, half unversioned) is invisible daily but an obvious **4.3×
   cause-level spike at monthly grain** (validated against
   `REPORTS/DESKTOP/2026-03-desktop-gmx-oauth-issues.csv`). GMX spans versions, so
   it's a CAUSE-level, not version×cause, signal. **Second cause-level back-test:
   the Aug 11–14 2025 Bitdefender breakage** (AV update made mail render as raw
   HTML with no subject/sender) — caught **on day one at all three grains**
   (`av:bitdefender` 11/19/15 qs, baseline 0, `new/dormant`; 49× at monthly), but
   **invisible to version×cause** because Aug 2025 has ~0% version coverage. AV
   incidents are never version-correlated in principle. See
   `PROJECT1/validation/detector-backtest-bitdefender-2025-08.md`.
4. `project1_report.py {product} [--grain hourly|daily|weekly|monthly|quarterly|yearly]
   [--window N]` → long-format rollup `PROJECT1/{product}-{grain}-rollup.csv` +
   Jekyll page `PROJECT1/REPORTS/{product}/{grain}-spike-report.md` (Unicode-block
   sparklines, clickable IDs). **All six report grains live.** Two engineering
   signals per page: **version×cause** (release regressions) and **cause-level**
   (provider/protocol/AV outages regardless of version). Each report grain
   reads the detector grain it maps to via `DETECTOR_GRAIN` (fine→daily,
   coarse→monthly, weekly→weekly). Volume/cause/OS trends span full history;
   version×cause is limited to versioned rows (2026-02+); cause-level uses all
   history. Per-grain trailing `WINDOW_DEFAULTS`; `--window 0` = all history. All
   grains linked from `index.md`. **The weekly report grain was added 2026-08**
   after an audit found the weekly DETECTOR had been running twice daily since the
   workflow was wired up but no report consumed its output. Audit as of 2026-08-03
   (the detectors re-run twice daily, so exact counts drift — the ratio is the
   point): **32 of 44 cause-dim weekly spikes (73%, ~9/yr) and 6 of 9 weekly
   version×cause spikes appear at no other grain** — including the highest-lift
   spike in the corpus (`v151 × m:icloud`, 7.5×, `new`, only 25% answered) and
   `m:earthlink` 2025-06 (7 qs from a baseline of 0 — a Bitdefender-shaped
   new/dormant cause cluster that both the daily floor of 8 and the monthly floor
   of 8 miss). Weekly's `single_min_count=6` is the lowest floor of the three
   grains; it is the grain for mid-duration incidents.

**One-month executive summary** (`scripts/project1_exec_summary.py {YYYY-MM}
{product} [--latest]`) → `PROJECT1/REPORTS/{product}/{YYYY-MM}-exec-summary.md`
(+ `exec-summary-latest.md`). Answers **"was <month> clean?"** verdict-first for
engineering: a one-line verdict heading, a **detector × grain count table** (version×cause and
cause-level across daily/weekly/monthly), volume/answered context, then ALL the
month's detail inside collapsed `<details markdown="1">` blocks (joint spikes,
cause-level spikes, the release-adoption version/OS dump, and per-day trends).
**STYLE — plain English is the default (decided 2026-09-09, #81).** The page is
written in the simple-english house style (in the spirit of ASD-STE100): short
sentences, active voice, simple tenses, no emoji, no bold for emphasis, and every
term of art defined in a collapsed **Glossary** table at the top (`GLOSSARY` in
the script). `served` reads `43% answered (below 60%), 3.2h` instead of the old
`⚠️ 43% ans · 3.2h`; the Qs/Signal columns are `Questions`/`Novelty`. Two
generated additions came with it: a mechanical **What stands out** section (a
NUMBERED LIST, one line per distinct CAUSE that fired, ranked by its strongest
rise, five at most plus a "N more" line, each giving spike count, month total and
peak, then the clusters served under 60% — never interpretation; the cause tag in
each item deep-links to the explorer at monthly grain. A one-line **"In short:"**
sits directly under the verdict, naming the top two clusters — it is written late
but `out.insert()`ed into a slot recorded early. Grouping by cause is what makes a
cross-version incident like the Aug 2026 Spectrum cluster visible above the fold,
since its rows split across v153/v154 and three grains; before that the section
named only the top pair and top cause, which in Aug 2026 were both printing), and a note under the detector table when a month has <20%
version coverage, so a 0 in the version×cause row is not misread as clean. Titles
for example questions are looked up over ALL history, because a week that
straddles the month end links next month's questions (they used to render with an
empty tooltip). The spike reports (`project1_report.py`) and the MoM report are
NOT converted yet — that is the next bucket. Auto-generated **daily** (0530 UTC)
by **`gha-project1-desktop-exec-summary.yml`**,
which is lightweight (reads the committed feature/spike CSVs) and **auto-rolls**:
each run does the most recent COMPLETE month (`--latest`) plus the in-progress one,
so July keeps refreshing through August and the target advances on the 1st. Linked
first from `index.md`. The page also carries a collapsed **near-miss block** right
after the verdict (see below). Three things to know:

**(a) A closed month's verdict is NOT frozen — and the driver is the denominator.**
Lift = `observed / (version_volume_in_period × cause_rate_overall)`, and a PAST
period keeps gaining questions as the scraper backfills and versions get
re-derived. Measured 2026-08-03: the July `v140 × proto:smtp` week of 07-20 read
lift **3.00 in the morning and 1.8 that evening** — the cause rate barely moved
(0.0493→0.0480), but that week's v140 volume went **27→46**, pushing expected
1.33→2.21. So rows cross the threshold in either direction for weeks after a month
closes; that is the whole reason for daily regeneration. Because each day's page is
committed, `git log -p` on it shows how the verdict evolved.

**(b) Near-miss = relax the MAGNITUDE bar only, never `min_count`.** The block runs
the same detectors a second time at `--near-miss-factor` (default 0.75) × the
lift/mult thresholds, into a temp dir via the detectors' `--out` flag, and reports
the set difference — so there is exactly one implementation of the detection maths.
Relaxing `min_count` too was tried and rejected: it floods the block with tiny
clusters carrying huge ratios (July 2026 went from 4 useful rows to 18, topped by
"10.4×" on **three** questions), which is precisely the noise `min_count` exists to
suppress. The interesting near-miss is "big enough to matter, not over-represented
enough to fire".

**(c) `month_bounds()` must not use `MonthEnd(1)`** — it returns the last DAY at
00:00, so an inclusive `<= end` silently drops the entire final day of the month
(32 of July's 731 questions when first written). A weekly detector period counts
toward a month when its week **overlaps** it, not when its Monday falls in it.

**Engineering-management month-over-month summary** (`scripts/project1_mom_report.py
{current} {previous} {product} [--latest]`): a management-facing page (distinct from
the engineering spike reports and from the *future community* report) — current
calendar month vs previous, led by headline deltas, then 🚨 incidents to
investigate (version×cause + cause-level), then what moved (cause clusters,
new-this-month causes, release adoption, OS mix, topic mix). Audience is
**engineering** management, so community/support-ops KPIs (answered/solved/response
time) are deliberately EXCLUDED (a separate community report is planned). Partial
current months get an "in progress" banner (deltas understate them). `--latest`
also writes `monthly-summary-latest.md` (the bookmarkable copy). Auto-generated
twice daily (0800/2000 UTC) by **`gha-project1-desktop-monthly-summary.yml`**,
which is lightweight (reads the committed feature/spike CSVs, no regeneration):
current-vs-previous every run, and during a month's **first 14 days** also
previous-vs-prev-previous (the just-closed month keeps finalizing); `-latest`
tracks the freshest complete comparison (prev-vs-prev-prev in days 1-14,
current-vs-prev from day 15). Linked from `index.md`.

**Interactive explorer** (`scripts/project1_explorer_data.py` +
`PROJECT1/REPORTS/desktop/explorer.html`, built 2026-08-08). **The gap it closes:**
a spike row links only the questions of the ONE period that fired, and the
sparklines are dead text (Unicode blocks in a code span), so a reader who spots an
interesting bump elsewhere has nowhere to click. The explorer is a standalone page —
**vanilla JS, no framework, no build step**, same pattern as the unanswered-questions
triage HTML — with grain / version / cause / OS dropdowns over an inline SVG chart:
**click any point to list that period's questions as links**, hover for a tooltip,
drag to zoom, ← → to step. Seven things to know:

- **The data script does NOT pre-aggregate.** It emits one index-encoded row per
  question (`[id, day, versionIdx, flags, first_answer_h, [tagIdxs], title]`, one
  flat `tags` vocabulary across all dims) into a **sibling `explorer.json`** the page
  fetches and buckets in the browser. That is what makes every grain × version ×
  cause × period combination reachable from one cached fetch; pre-aggregating would
  enumerate 24 versions × 113 tags × 5 grains and still carry the ids and titles.
  ~48k desktop questions → 3.5 MB (1.2 MB gzipped on Pages).
- **`day`-offset resolution, so there is no hourly grain** (deliberate: hourly over
  3.5 years is unreadable and the hourly spike report covers the trailing week).
- **The deep-link contract is the fragile part.** `project1_report.py` appends
  ` · [explore ↗](explorer.html#grain=…&version=…&cause=…&period=…)` to each spike
  row's *Example questions* cell (no new column — a trailing column pushes the
  168-char hourly sparkline off the page), using the **DETECTOR grain, not the report
  grain**, because `period` comes out of the spike CSV keyed that way (a week by its
  Monday). The page derives its bucket labels identically. Get this wrong and it
  fails **silently**: the page loads, the chart draws, every link selects nothing.
- Hence **`--verify` gates the workflow**: it cross-checks every committed spike's
  bucket against the emitted JSON. Two severities — a bucket resolving to **zero** is
  a hard exit 1; a non-zero count that merely *differs* is a warning (feature tables
  get re-extracted, so a spike CSV's `observed` legitimately lags). Verified by
  shifting the epoch one day and confirming it fires.
- **Its own workflow** (`gha-project1-desktop-explorer.yml`, 0600/1800 UTC, ~90 min
  after the spike refresh), NOT a step in the spike workflow — accepted trade: the
  worst case is a stale explorer instead of risking the working report pipeline. It
  is lightweight (reads the committed feature tables, no `aaq-scraper` checkout) and
  commits only `explorer.json`. Repo size is a non-issue: consecutive versions are
  ~99% identical and git deltas them to **under 1 KiB per commit** (measured — seven
  versions of the 3.5 MB file repack to 1216 KiB).
- **`explorer.html` is hand-maintained and committed once** — nothing generates it.
  `project1_report.py` links the explorer only when that file exists, so android
  reports never emit dead links, and there is no ordering dependency between the
  two workflows.
- **One y-axis, one series, on purpose.** Overlaying total volume would need a second
  scale (15 GMX questions vs ~700/month), so the bucket's *share of total* is in the
  tooltip / stat tile / data table instead. Form follows density: ≤130 buckets →
  bars, denser → area+line. **No render gate applies** (it's HTML, not kramdown) —
  verify changes in a real browser; a `hashchange` handler and a persistent hover
  overlay are both load-bearing (see the comments in the file for what broke without
  them).

**The `feature` cause dimension (`feat:` tags, #76 — added 2026-09-09)** covers
WHICH PART of Thunderbird the question is about (13 tags: printing, calendar,
addressbook, attachments, search, filters, import_export, addons, encryption,
spellcheck, notifications, junk, signature; each multilingual). It exists because
the **v154 blank-printing regression (Bugzilla 2065922, Aug–Sep 2026)** was
structurally invisible: the other cause dims are all EXTERNAL (mail host /
protocol / AV), so a feature-area regression had nowhere to cluster — 41 of the 50
questions on 2026-08-31 carried no cause tag at all. No threshold could have
caught it. With the dimension it fires on its ONSET DAY (2026-08-20, v154 ×
feat:printing, 4 qs, 24.3× lift, `new`) and at 10.5× for the month. **`feature` is
the ONLY dimension matched against the TITLE ALONE** — content matching is
unusable for feature words, verified on the corpus: Thunderbird's own pasted
Troubleshooting Information blob contains a literal "Printing / Modified print
settings" section (so every paste false-matches), "please find the attached
screenshot" inflates feat:attachments from 82 to 237, and "according to a search
engine" inflates feat:search. A brand name in the body is *evidence*; a feature
word in the body is *vocabulary*. `TITLE_ONLY_DIMENSIONS` in
`project1_regexes.py` carries this and `build_features()`'s `dim_text()` honours
it. `feat:folders` was evaluated and REJECTED (8.4% of ALL titles, usually
incidental context). See
`PROJECT1/validation/detector-backtest-printing-2026-08.md` — the back-test also
reproduces the Bugzilla verdict from support data alone (printing rate 14.7% for
v154 users vs 0.8% for post-fix v155 users vs 0.6% baseline — version-specific,
not time-specific). NOTE the same incident also lights up `feat:attachments`
("print **attachments**"): intended multi-tag behaviour, but read the two rows as
one incident.

**The tag patterns live in `regexes/tags.toml` (#112).** The mail provider (`m:`),
antivirus (`av:`), protocol (`proto:`) and feature (`feat:`) patterns, and the comments
that explain them, are in that TOML file, one table per dimension with `title_only`
set on `feature`. `scripts/project1_regexes.py` loads it with `tomllib` and keeps only
the macOS release and OS fallback patterns. **Edit the TOML, never the Python.** After
an edit, `uv run scripts/build_tags_json.py` rebuilds `regexes/1/tags.json`, which
GitHub Pages serves at
`https://thunderbird.github.io/thunderbird-metrics-and-reports/regexes/1/tags.json`
for other repos (the support blog auto-tags posts with it, thunderbird-support-blog#66).
`gha-build-tags-json.yml` does the rebuild on every push that touches the TOML.
Each JSON entry has `pattern` (Python) and `pattern_js`: Python's `\b` counts accented
letters as word characters and JavaScript's does not, so `pattern_js` spells the boundary
with Unicode classes and needs the `iu` flags (`js_flags`). Without it, JavaScript
matched `m:att` inside the Turkish word "attığım". Python and JavaScript agree on all
20,086 texts of the 2026 desktop corpus. Keep patterns free of `(?i)` and other
Python-only syntax, and free of single quotes (TOML literal strings). The major number
in the JSON path is the `version` in the TOML: raise it only for a change that breaks
readers. Run `uv run python -m unittest discover tests` after any change.

`scripts/project1_regexes.py` holds the macOS release and OS fallback dictionaries and
loads the rest. The dictionaries were ported from
`thunderbird/github-action-thunderbird-aaq/regexes.rb` (the `os:`/`av:`/`m:` tag
convention), plus a net-new `proto:` dimension, an expanded `mail_provider` covering
webmail + ISP-provided email (~59 brands, sourced from Thunderbird's ISPDB +
regionals; **the separate `isp:` cause dimension was retired — see #70 / Locked
decisions**), an expanded `av` (~32 vendors from the Wikipedia antivirus
category), and a **`macos_release`** dimension (`macos:sequoia`/`sonoma`/… from
the Wikipedia macOS timeline, 10.0 Cheetah → 27 Golden Gate). `macos_release`
REFINES the `os:macos` filter — it is NOT a cause, so it does not feed the joint
detector; it appears only as a report **trend**. Every `10.x` in those patterns is
anchored to a `mac os`/`os x` prefix (a bare `10.N` false-matches private IPs
`10.0.0.0/8` and version strings — caught in testing), and lookbehinds stop
`high sierra`/`snow leopard`/`mountain lion` from also matching the shorter tags.
All spike CSVs carry a `question_ids` column (ALL ids) for manual checking; spike
CSVs are keyed by a `period` column (day/Monday/`YYYY-MM`).

**Locked decisions:** **`feature` (`feat:`) is a CAUSE dimension and is matched
TITLE-ONLY** (#76 — a release regression in a feature area is a root cause, and
version×feature is the most actionable signal there is; see the paragraph above
for why content matching is unusable). **email hosts (webmail AND ISP-provided)
all live in the `mail_provider` cause dimension; the separate `isp:` dimension was RETIRED (#70)**
— many brands are both an ISP and a mail host, and two cause dimensions
double-reported the same spike. AV expanded to ~32 vendors (was 14). multi-tag
questions count toward each value; OS is a filter not a cause; sparklines are
Unicode blocks (can swap
to SVG later). **Thresholds calibrated on the post-backfill baseline (2026-07),
per-grain in `project1_grains.py::GRAIN_DEFAULTS`:** daily joint
`min_count=4/lift>=3` (~2 high-lift clusters/month, no floods); daily single-dim
floor raised to `min_count=8/mult=3` (was 5); weekly/monthly floors set so
provider incidents surface (e.g. monthly single `min_count=8/mult=3` catches GMX
at 4.3×). All are CLI args — retune anytime.

**Data caveats (critical):**
- **Spike timing is a LAGGING indicator.** A spike dates when users *piled in*,
  not the incident's onset — usually days later, often near resolution (users
  retry/wait before posting; Monday aggregates the weekend). Validated on the
  Jun 2023 Libero outage: began ~Jun 14, our questions spiked Jun 19 (its
  resolution date). So Project 1 is a pain-cluster / triage signal, NOT real-time
  incident detection. The reports carry a ⏱ note saying so. **The lag is a
  property of the incident, not of the method** — total, unmistakable breakage
  surfaces immediately (Aug 2025 Bitdefender fired on day 1).
- Native version/OS columns were added by Kitsune **PR #7443 on 2026-04-23**. The
  **backfill (done ~2026-07) re-derived `thunderbird_version` for all scraper
  history**, but it is only meaningfully populated from **2026-02 onward** (~27%
  Feb → 40% Mar → 73% Apr → ~85% May+; ~0% before Feb 2026). So **version×cause
  spikes cover 2026-02+**, while volume/cause/OS trends use the full history
  (2023-01+). Note the committed monthly `CONCATENATED_FILES/` for pre-2026-04 are
  still frozen old-API files WITHOUT the version column — Project 1's full history
  comes from `project1_backfill_features.py` reading `aaq-data/` directly, not
  from those concat files. (Also: the old scraper day-files carry no `is_spam`
  flag, so pre-2026 volume includes a little unfiltered spam.)
- The `created` column has **mixed formats** across months (old-API
  `2026-03-31 17:30:43 -0700` vs scraper ISO `...Z`). Any **cross-month**
  timestamp parse MUST use `pd.to_datetime(..., format="mixed", utc=True)` or
  May/June rows silently become `NaT`. (The detectors are safe — they group on
  the already-normalized `created_date` string, not the raw timestamp.)
- `tb_version_major` keeps only `\b1\d\d\b` (100–199) found anywhere in the
  string — recovers "Version 150.0.2" forms, rejects junk (333333) and EOL/typo
  majors (91/78/18/10). ~15% of questions have no usable version
  (`unknown`/`latest`/`I don't know`).
- Kramdown (GitHub Pages) needs a **blank line before every table block** — the
  report generator emits one. There is no local `jekyll-feed` gem, so verify the
  page renders with `ruby -e 'require "kramdown"...'` rather than `jekyll build`.
- **Verifying a page renders is NOT "kramdown didn't raise" or "it produced N
  tables".** Kramdown degrades a malformed table to *paragraphs* silently — no
  exception, no `warnings`. Compare **separator rows in the source**
  (`/^\|[-: |]+\|\s*$/`) against `<table` in the HTML, and assert no `<p>|` in the
  output. Counting tables alone passes a page that lost two of them.
  **`scripts/check_report_render.py` does this** — per-block cell-count and
  balanced-backtick checks (pure stdlib), plus the authoritative kramdown render
  cross-check when Ruby+kramdown are present (skipped gracefully on CI runners,
  which have no kramdown gem — the structural check is the one that catches this
  bug class anyway). It **gates the commit** in both
  `gha-project1-desktop-spike-reports.yml` and `-monthly-summary.yml`: a failure
  leaves the reports stale and the run red rather than publishing broken pages.
  Run it after any change to report generation.
- **Any `|`, `"` or `` ` `` from SUMO text must go through `md_safe()`.** The
  backtick is the subtle one: SUMO titles occasionally use it as an apostrophe
  (`won`t download e-mail from xfinity` — 16 of 48k desktop titles have one), and a
  single stray backtick opens a code span that runs PAST its row, eating the pipes
  of following rows until it pairs with a later backtick (every spike row has two,
  from the sparkline). The result is a table that collapses to paragraphs only when
  particular rows co-occur — it renders fine in isolation, which makes row-level
  bisection misleading. This silently broke both spike tables on the weekly page
  (2026-08-03); `md_safe` now maps `` ` `` → `｀` in both `project1_report.py` and
  `project1_mom_report.py`.

**Post-backfill status (2026-07):** ✅ full-history feature backfill
(`project1_backfill_features.py`, 43 months 2023-01→2026-07), ✅ all five report
grains live, ✅ thresholds recalibrated (see Locked decisions), ✅ **multi-grain
detection** (daily/weekly/monthly, `project1_grains.py`) + a **cause-level report
signal** so slow-burn provider incidents (GMX) that the daily version×cause
detector misses now surface at monthly grain, ✅ **novel-vs-recurring tag** on
joint spikes (each tagged `new` / `spreading` [known cause, new version] /
`recurring` [chronic, e.g. microsoftemail across v150/151/152] within the grain's
spike history; the report ranks new→spreading→recurring so genuine new regressions
float above chronic provider load), ✅ **volume decline validated** against
BigQuery ground truth (#67 — real, not a scraper artifact; the one 2023-11 gap is
aaq-scraper#19), ✅ **wired into a GitHub Action**
(`gha-project1-desktop-spike-reports.yml`, twice daily), ✅ **Bucket 4 —
responsiveness amplifier** (#68: each spike carries `answered_pct` / `unanswered`
/ `median_first_answer_h` from its own questions; the reports show a **Served**
column, ⚠️ when answered <60% — so "large AND poorly-served" clusters stand out.
Chosen over sentiment, which the data showed would be weak: uniformly-negative +
16% non-English corpus. It's an amplifier, not the headline — it does NOT reorder
the primary ranking). Insight from the wide baseline: desktop support volume is
in a sustained decline (~1.4k/mo mid-2025 → ~720/mo mid-2026), and the cause mix
is stable across 3.5 years (validating the lift-based detector).

**▶ Project 1 — RESUME POINT (paused 2026-07; resume AFTER Project "LLM insights").** Project 1
is feature-complete and shipping (desktop, no-AI). Next steps, in priority order:

1. **#69 — community-management MoM report** (support-ops KPIs: answered/solved
   rates, response-time median/p75/p90, backlog, contributor activity incl.
   trusted-vs-random via the trusted-contributors list + answers CSVs). Clone the
   engineering MoM infra (`project1_mom_report.py` + its workflow); the
   responsiveness amplifier (#68) already built the per-question answered/FAT
   plumbing. Distinct audience from the engineering MoM — keep separate.
2. **Port to android** — PARTLY DONE 2026-09-09. Features backfilled (25 months,
   1393 questions), both detectors run at all three grains, the **executive
   summary** is generated and linked from `index.md`, and
   **`gha-project1-android.yml`** (daily 0700 UTC) does features → detectors →
   exec summary → render-check → commit in ONE job (desktop's split into
   spike-reports + exec-summary buys nothing at this size). STILL TO DO: the six
   spike report grains, the MoM report, an android explorer, android
   trusted-contributors, and **thresholds tuned for android volume** — android
   runs ~40 questions/month against desktop floors of 8/6/8, has 17 spikes in its
   whole history and none since 2024, and only 2% of its questions carry a
   version. The exec summary therefore says "no spike cleared the threshold"
   rather than "was clean" whenever a month holds fewer than 20× the monthly
   floor, and prints the floors.
3. **Non-coding / cross-repo:** #67 (WHY the volume decline — BQ-confirmed real,
   a product/support-strategy question) and **aaq-scraper#19** (2023-11 scraper
   backfill gap, the only history gap).

**Crucial locked decisions (this session) — do NOT relitigate on resume:**
- **One `mail_provider` cause dimension** for all email hosts (webmail + ISP-mail,
  ~59 brands incl. iCloud/Thundermail); the separate `isp:` dimension was RETIRED
  (#70) — a brand in two cause dims double-reports the same spike.
- `macos_release` and `os` are **filters, not causes** (report trends only; never
  feed the joint detector). AV expanded to ~32 vendors.
- **Responsiveness (not sentiment)** is the Bucket-4 amplifier; sentiment rejected
  (uniformly-negative + 16% non-English corpus). Amplifier = display-only.
- **Spike timing is a lagging indicator** (marks when users piled in, not onset;
  validated on Jun-2023 Libero). Reports carry a ⏱ note.
- **Thresholds** left at joint `min_count=4/lift≥3`, single-dim daily `min_count=8`,
  monthly `min_count=8` (deliberately NOT bumped — a concentration check would
  wrongly kill diffuse incidents like GMX; magnitude is the right lever).
- **Pages use `layout: base`** (minima 3.x renamed `default`→`base`; #72/#73).
- Regex changes propagate via the spike workflow's **`full_backfill: true`**
  dispatch (re-tags all history); validate new regexes on the corpus for FALSE
  POSITIVES first (mail.com-in-gmail, g-data-in-"big data", thunderbird-pro-in-
  "profile", bare-10.x-in-IPs were all caught this way).

## Data Structure

### CONCATENATED_FILES/
Monthly concatenated CSVs per product (`DESKTOP`/`ANDROID`):
- `{YYYY-MM}-sumo-{product}-questions.csv`
- `{YYYY-MM}-sumo-{product}-answers.csv`

Answers link to questions via the answer's `question_id` → the question's `id`.
All timestamps are treated as UTC for analysis.

### REPORTS/ and html_reports/
`REPORTS/{PRODUCT}/` holds the computed monthly report CSVs;
`html_reports/{product}/` holds the rendered markdown the Jekyll site serves.

### Trusted Contributors
`CONCATENATED_FILES/{PRODUCT}/thunderbird-{product}-trusted-contributors.csv`
(desktop 31, android 3). The monthly report's synthetic-solved computation uses
this list to distinguish trusted vs random contributors. `count` is that
contributor's number of answers at the time the list was generated. Consumers
read only the `creator` column into a set, so row order and `count` do not
affect any report.

**The generated rows are stale, and two rows are hand-added.** The list has not
been regenerated in months: it lists `davidsk` at 4,669 answers where the current
`CONCATENATED_FILES/DESKTOP/*-sumo-desktop-answers.csv` give 7,431. The last two
rows — `shopov.bogomil,225` and `rtanglao,123` — were appended by hand on
2026-08-03, counted over the full 2023-01-01→2026-08-04 desktop corpus rather
than over whatever window the generator used, so their counts are not comparable
to the rows above them. They sit out of count order deliberately, to make the
hand-edit visible. **Regenerating the list will drop them** unless they are
re-added or the generator is taught about them. See the tracking issue for
revisiting the script and its algorithm.

## Python Environment

This project uses `uv`. Run scripts with `uv run scripts/<name>.py`; CI installs
`requirements.txt` (pandas, matplotlib, anthropic).

## One-off checks

`scripts/quad9_check.py` checks if Quad9 DNS resolves Spectrum's mail server
`mail.twc.com` again. Since about 2026-11-03, Quad9 returns SERVFAIL for the
`twc.com` and `rr.com` zones, so Spectrum users on Quad9 cannot connect. Run
`uv run scripts/quad9_check.py`. It prints one line per name and resolver,
and exits 1 while Quad9 still fails. Issue #101 tracks the recheck, and #102
holds a draft email to Quad9 support. When Quad9 is fixed, add the date to the
Spectrum reviewer note in `LLM_INSIGHTS/reviewer-notes.csv`.

## Deprecated scripts

`scripts/` also contains older **exploratory analysis scripts that are obsolete
and unused** — pain-point reports, OAuth/send-receive "by provider" breakdowns,
missing-emails clustering (keyword / manual / LLM), question and Q&A summaries,
keyword/regex plots, and their `compare-*` variants. Only the monthly-report and
unanswered-questions pipelines described above are maintained. Ignore the rest
unless explicitly asked to work on one.

## Important Notes

- **CRUCIAL LOCKED DECISION — always link a SUMO question.** Every question id
  named in any generated or hand-written report, markdown or HTML, must be a
  link to `https://support.mozilla.org/questions/{id}`. This holds for prose
  ("the first question of the cluster is 1599516"), for table cells, for quoted
  titles (put the linked id in parentheses after the quote), and for validation
  and analysis pages under `PROJECT1/validation/`, not only for the automated
  spike reports. A report that names a question the reader cannot open makes the
  reader search SUMO by hand. When a page discusses a whole cluster, also give
  the full list: a collapsed `<details markdown="1">` table of every question in
  it, with date, linked id, version, 80-character title, answered, solved (the
  SUMO `is_solved` flag) and whether the most recent answer came from somebody
  on the trusted-contributors list (see
  `PROJECT1/validation/incident-spectrum-2026-08.md`). A person is trusted only
  when they are on that CSV; a helper with a handful of answers is correctly
  "no", which is not a staleness artefact of the list.
- **Always link a Bugzilla bug.** Every bug number in any generated or
  hand-written report, and in `LLM_INSIGHTS/known-status.csv`, must be a link to
  `https://bugzilla.mozilla.org/show_bug.cgi?id={id}` (Roland, 2026-11-03).
  `link_bugs()` in `llm_insights_mom_report.py` links the "bug N" numbers that
  the LLM writes into labels and prose, except inside the TL;DR link text, where
  a nested link would not render.
- CSV field size limits are raised to `sys.maxsize` in the analysis scripts to
  handle large content fields.
- Question titles are truncated to 80 characters for markdown tooltips.
- Keyword/regex matching is case-insensitive by convention (use the `(?i)` flag).
- In markdown, pipe characters (`|`) are replaced with broken bar (`¦`) and
  double quotes (`"`) with U+FF02 (fullwidth quotation mark) to avoid breaking
  table parsing and link tooltips.
- The concat step dedups on `id`; date/time parsing uses UTC throughout.
