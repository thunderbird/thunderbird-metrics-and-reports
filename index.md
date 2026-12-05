---
layout: page
title: Thunderbird Support Metrics
---

## Unanswered Questions

Updated twice daily:

- [Latest Desktop Report](UNANSWERED_QUESTIONS/HTML_REPORTS/desktop-latest-unanswered-questions.html)
- [Latest Android Report](UNANSWERED_QUESTIONS/HTML_REPORTS/android-latest-unanswered-questions.html)
- [Full report history](UNANSWERED_QUESTIONS/)

[Monthly reports archive](reports.html)

## Android reports

Thunderbird for Android carries about 40 support questions a month, so the two
reports answer different questions. Read the AI one first: at this volume the
per-issue detail is the signal, and a month-over-month change of one or two
questions is noise.

- [Android — LLM Insights, monthly (AI)](LLM_INSIGHTS/REPORTS/android/monthly-summary-latest.html) — Claude reads every question, names the problem, rates severity, and lists the issues to look at first. September 2026 found six new clusters, led by background sync and notifications that fail unless the app is open, and message bodies that show blank.
- [Android — executive summary (no AI)](PROJECT1/REPORTS/android/exec-summary-latest.html) — volume, answered rate, cause and version mix from regex and statistics. Nothing has cleared a spike threshold since 2024, which is a volume fact rather than a health fact, and the page says so.
- [Android — unanswered questions](UNANSWERED_QUESTIONS/HTML_REPORTS/android-latest-unanswered-questions.html) — the triage list, updated twice daily.

## SUMO Spike Detector (experimental)

Engineering-focused spike detection (no AI; regex + traditional stats) over the
full scraper history (2023-01+). Two signals per report: **version × cause**
(release regressions, 2026-02+ when the native version field became populated) and
**cause-level** (provider/ISP/protocol/AV outages regardless of version — e.g. the
March 2026 GMX incident). Spikes are detected at multiple grains so slow-burn
incidents that a daily threshold misses surface at the monthly report.

**Start here** — [Executive summary (last complete month)](PROJECT1/REPORTS/desktop/exec-summary-latest.html): was last month clean? A single verdict and a detector × grain count table, with all the month's detail collapsed underneath. Regenerated daily, because a closed month's verdict keeps moving as later questions shift the baselines. (Bookmark this.)

**For engineering management** — [Monthly summary (current vs previous month)](PROJECT1/REPORTS/desktop/monthly-summary-latest.html): incidents to investigate, moving cause clusters, and release adoption, month over month. (Bookmark this — it always points to the latest complete comparison.)

**To explore any bump, not just the ones that fired** — [Interactive spike explorer](PROJECT1/REPORTS/desktop/explorer.html): pick a grain, version and cause, then **click any point on the chart** to read that period's questions. The spike reports below can only link the questions of the periods that cleared a threshold; their sparklines are static text. Each spike row links straight to its own bucket here.

Desktop spike report by time grain:

- [Hourly](PROJECT1/REPORTS/desktop/hourly-spike-report.html) (trailing 7 days)
- [Daily](PROJECT1/REPORTS/desktop/daily-spike-report.html) (trailing 90 days)
- [Weekly](PROJECT1/REPORTS/desktop/weekly-spike-report.html) (trailing 26 weeks) — the mid-duration incident: too diffuse for the daily floor, resolved before a month closes
- [Monthly](PROJECT1/REPORTS/desktop/monthly-spike-report.html) (trailing 24 months)
- [Quarterly](PROJECT1/REPORTS/desktop/quarterly-spike-report.html) (trailing 12 quarters)
- [Yearly](PROJECT1/REPORTS/desktop/yearly-spike-report.html) (all history)

### Back-tests and historical episodes

Known incidents used to check that the detector fires on real events, plus the
one-month pages for past episodes worth a look. Pre-2026-02 months have almost no
version data, so their signal is **cause-level only** (version×cause reads 0 —
that is missing data, not a clean month).

- [Aug 2025 — Bitdefender AV breakage](https://github.com/thunderbird/thunderbird-metrics-and-reports/blob/main/PROJECT1/validation/detector-backtest-bitdefender-2025-08.md) (back-test: caught, day one, all three grains)
- [Aug 2026 — v154 blank-printing regression](https://github.com/thunderbird/thunderbird-metrics-and-reports/blob/main/PROJECT1/validation/detector-backtest-printing-2026-08.md) (back-test: missed until the `feature` dimension existed, then caught on the onset day)
- [Apr 2025 exec summary](PROJECT1/REPORTS/desktop/2025-04-exec-summary.html) — `feat:printing` 24 questions, 3.0× ([vs Mar 2025](PROJECT1/REPORTS/desktop/monthly-summary-2025-04-vs-2025-03.html))
- [Oct 2023 exec summary](PROJECT1/REPORTS/desktop/2023-10-exec-summary.html) — `feat:search` 4.5× and `feat:addons` 4.0×, the Thunderbird 115 "Supernova" fallout ([vs Sep 2023](PROJECT1/REPORTS/desktop/monthly-summary-2023-10-vs-2023-09.html))
- [Spectrum / Charter, from Aug 21 2026](https://github.com/thunderbird/thunderbird-metrics-and-reports/blob/main/PROJECT1/validation/incident-spectrum-2026-08.md) — incident analysis of a **still-open** cluster: 6× baseline, provider-side (cross-provider control test), the third distinct Spectrum episode of 2026
- [AT&T POP certificate, from Oct 5 2026](https://github.com/thunderbird/thunderbird-metrics-and-reports/blob/main/PROJECT1/validation/incident-att-2026-10.md) — incident analysis of a **still-open** cluster: 23 questions in three days, POP only, provider-side (no other host moved, Linux users without antivirus fail too)
- [Attach button does nothing, from Oct 2 2026](https://github.com/thunderbird/thunderbird-metrics-and-reports/blob/main/PROJECT1/validation/incident-attach-dialog-2026-10.md) — incident analysis of bug 2077590: 32 questions on 157.0.1 and 153.4.0esr, fix planned for the 2026-10-13 releases, workaround available
- [Why volume rose in Aug 2026](https://github.com/thunderbird/thunderbird-metrics-and-reports/blob/main/PROJECT1/validation/volume-rise-2026-08-analysis.md) — 731 → 941 questions (+29%), and still climbing in September: what the corpus can and cannot explain

### Android (new, low volume)

Android carries about 40 support questions a month, against detector floors of 8
questions of one kind in a day, 6 in a week and 8 in a month. Nothing has cleared
those floors since 2024, and only 2% of android questions carry a Thunderbird
version, so the page reads "no spike cleared the threshold" rather than "clean".
Read it as a volume and answered-rate page for now. Thresholds tuned for android
are the open question.

- [Android executive summary (last complete month)](PROJECT1/REPORTS/android/exec-summary-latest.html)

## LLM Insights (experimental — AI)

The AI counterpart to the SUMO Spike Detector. Claude reads each support question (plus the
creator's own follow-ups, the accepted solution, and trusted-contributor replies),
names the concrete problem, hypothesises a root cause, and rates severity —
surfacing **emerging and worst-served** issues that regex + stats can't. A
prototype for review.

**For engineering** — ranked issues to investigate, each with severity,
resolved-rate, and clickable example questions:

- [Desktop — LLM Insights monthly summary (latest)](LLM_INSIGHTS/REPORTS/desktop/monthly-summary-latest.html) — plain English, and it opens with a TL;DR table of the five issues to look at first
- [Android — LLM Insights monthly summary (latest)](LLM_INSIGHTS/REPORTS/android/monthly-summary-latest.html) — plain English, same TL;DR table. At ~40 questions a month the per-issue detail is the signal, not the month-over-month change, and the page says so

- [LLM Insights archive](LLM_INSIGHTS/REPORTS/archive.html) — every monthly report for both products, newest first

_(Prototype — feedback welcome.)_

## Code audits

- [Codex adversarial audit of scripts and workflows, 2026-12-04](audits/2026-12-04-codex-adversarial-audit.html) — a read-only review by OpenAI Codex that questions the design and the failure modes. Finding 1, raw HTML in report pages, is fixed. The other 13 findings are open.
- [How to run a Codex adversarial audit](audits/) — the setup, the exact command and how to publish the result.
