# Project "LLM Insights" — API cost tracking

_Last updated: 2026-07-25. Model: `claude-opus-5` ($5 / $25 per 1M input/output tokens)._
_Moved from `claude-opus-4-8` on 2026-07-25; **rates are identical**, so every measured and projected figure below carries over. One behavioural difference matters for cost: opus-5 thinks by default (opus-4-8 did not), so the two mechanical stages — per-question classification and theme clustering — now pass `thinking={"type": "disabled"}` explicitly to keep their token spend where it was. The narrative stage still uses adaptive thinking at `effort: high`._
_Every LLM step estimates cost via the free `count_tokens` endpoint and aborts above a **$50/run** ceiling (`scripts/llm_insights_cost.py`); actual cost is read from `response.usage` (cache-read tier included)._

## Measured unit rate

- **Classification (Stage 1, "map"):** **~$0.0066 per question** (desktop May $0.006652/q, June $0.006528/q — enriched question text = question + creator follow-ups + accepted solution + trusted replies).
- **Report (Stage 2, "reduce" = semantic clustering + narrative):** **~$0.60 per report** (largely fixed; scales with the number of distinct themes, not question count).

## Actual spend to date

### Desktop — $10.85 total this month

| Step | Questions | Cost |
|:--|--:|--:|
| Bucket 1 sample (validation) | 20 | $0.13 |
| May 2026 classify | 812 | $5.40 |
| June 2026 classify | 724 | $4.73 |
| Bucket 3 report (June vs May) | — | $0.60 |
| **Total** | | **$10.85** |

> **One-time double cost:** the first run classified *both* May and June. In steady state only the **new** month is classified (the prior month's labels are reused), so the recurring cost of one monthly desktop report is **~$5**, not $10.85.

### Android — $0.65 total (PoC)

| Step | Questions | Cost |
|:--|--:|--:|
| May 2026 classify | 47 | $0.27 |
| June 2026 classify | 46 | $0.26 |
| Report (June vs May) | — | $0.12 |
| **Total** | | **$0.65** |

## Projected cost per monthly report (steady state)

Recurring = classify the **new** month only + one reduce (prior month already labeled).

| Product | ~Questions/mo | Live API | Batch API (−50% classify) |
|:--|--:|--:|--:|
| Desktop | ~660–720 (declining) | **~$5.0–5.4** | **~$2.9** |
| Android | ~46 | **~$0.38** (classify ~$0.26 + reduce ~$0.12) | **~$0.25** |

### July 2026 desktop report (July vs June)
- June already labeled, so only July needs classifying + the reduce.
- Full month, live: **≈ $5.0–5.4** (128 questions in through day 6; projecting ~660–720 for the month at ~$0.0066/q + ~$0.60 reduce).
- Full month, Batch API: **≈ $2.9**.
- If generated *today* (partial, 128 q so far): **≈ $1.4** — but understates July (month ~20% elapsed).

### July 2026 android report (July vs June)
- June already labeled, so only July needs classifying + the reduce.
- Full month, live: classify ~46 q × ~$0.0057/q ≈ **$0.26** + reduce **~$0.12** = **≈ $0.38**.
- If generated *today* (partial, 7 q so far): **≈ $0.16** — badly understates July (7 of ~46).
- Android stays **live** (see decision below); batching saves ~$0.13, not worth the complexity.

## Batch API — caveats and current decision

**Decision (2026-07-06): stay on the live (synchronous) API for now.** The 50% saving
is real but small in absolute terms (~$2/month desktop), and the added complexity isn't
worth it until the pipeline is automated and stable. Revisit when building Bucket 4.

The Batch API is not "just slower" — it's a different, asynchronous execution model:

- **Asynchronous, up to 24 h SLA** (usually <1 h). You submit, then poll until `ended`.
  Fine for a scheduled report; wrong for anything interactive. Results kept 29 days.
- **Results come back unordered** — must key every request by a `custom_id` and match on
  it, never by position.
- **Per-request outcomes vary within one batch** (`succeeded` / `errored` / `canceled` /
  `expired`) — a batch can partially fail, so the code must handle mixed results and
  re-submit expired/errored items, not assume all-or-nothing.
- **It's a code change, not a flag** — `messages.batches.create` → poll `retrieve` →
  stream `results()`, replacing the current synchronous `messages.create` loop.
- **Prompt caching is less predictable** — the server controls timing/concurrency, so the
  cross-request cache hits on the shared system prompt aren't guaranteed the way they are
  in a sequential run (the 50% batch discount usually dominates anyway).
- **Unchanged / fine for us:** 50% off both input and output; all features supported
  (structured outputs, our schema, thinking); 100k requests / 256 MB per batch limit;
  available on the first-party API (not Bedrock/Vertex/Foundry — irrelevant here); the
  $50 pre-spend `count_tokens` gate still applies.

**When we do adopt it (Bucket 4):** batch the **classify** stage (many calls, latency-
insensitive → biggest saving); keep the **reduce** stage (2 calls) **live** (batching a
couple of calls saves pennies and adds latency); **Android stays live** (saving ~$0.15
isn't worth the complexity at ~46 q/mo).

## August 2026 run (2026-09-10)

First run after the May/June proof of concept, and the first two-style run.

| Stage | Month | Questions | Cost |
|:--|:--|--:|--:|
| Stage 1 classify | 2026-07 | 731 | $4.93 |
| Stage 1 classify | 2026-08 | 940 | $6.25 |
| Stage 2 clustering + two narratives | 2026-08 vs 2026-07 | 1,671 | $0.64 |
| **Total** | | | **$11.82** |

Per question the classify stage held its unit rate: $0.00674 for July and
$0.00665 for August, against $0.00665 for May in Bucket 2. The two-style run
(`--style both`) narrates twice over ONE clustering pass, so the second page
cost about $0.11, not a second $0.64.

Two of August's 941 questions carry no label (`1598608`, `1601275`) and one
label belongs to a neighbouring id (`1598609`). That is 0.2% of the month. The
classify script has no resume flag, so fixing it means paying $6.25 again for two
questions. Left alone; the report says 940.

### Follow-up run the same day: plain-only + TL;DR ($0.55)

Plain English became the only style (#83), the page gained a TL;DR table of the
top five, and both Stage-2 calls are now **cached on disk** under
`LLM_INSIGHTS/cache/`. Re-rendering for a layout change therefore costs **$0**;
`--refresh` pays for the two calls again. Day total: **$12.37**.

One caveat found by re-running: **clustering is not deterministic.** The same
labels gave 65 clusters on the first pass and 68 on the second, and the
Spectrum/Charter/Roadrunner cluster (2→36, severity 4.4) merged into the broader
"Cannot send or receive at all" cluster on the second pass, dropping out of the
top five. The disk cache pins whichever pass is kept, which is the point of it.

### Third run: cause-tag hints + a deterministic split ($0.68)

Fixing the nondeterministic clustering above. Three layers, cheapest last:

1. Project 1's `mail_provider` / `av` / `protocol` tags are appended to every
   theme line in the clustering prompt (`tags=m:spectrum`). 510 of the 1,633
   themes carry one. The threshold for showing a tag is **1** question, not 2:
   themes are almost all unique, so a tag can never cover two questions of the
   same theme.
2. The clustering prompt says to keep a host-specific or antivirus-specific
   problem in its own cluster, because a provider incident and a client defect
   go to different people.
3. `split_by_cause()` then splits, in Python, any cluster mixing a **spiking**
   cause (one Project 1 flagged this month, at any grain) with other themes. No
   LLM involved, so the separation does not depend on the model. It runs over
   BOTH months: splitting only the current month would leave the previous
   month's questions in the base cluster and make every split cluster read "new
   this month" with growth measured from zero.

Result: the Spectrum cluster is back, at **34 questions, 3 in July, mean severity
4.3**, which matches Project 1's `m:spectrum` count of 34 exactly. A
Yahoo/AT&T/AOL app-specific-password cluster also separated out at 29% resolved,
the worst-served cluster of the month. The run also prints a warning when a
spiking cause has no cluster of its own.

| Call | Cost |
|:--|--:|
| Re-cluster with hints (`--refresh`) | $0.62 |
| Narrative for the new ranking | $0.06 |
| **Day total, all runs** | **$13.05** |

### Android, August 2026 vs July 2026 ($0.66)

| Stage | Questions | Cost |
|:--|--:|--:|
| Classify 2026-07 | 44 | $0.29 |
| Classify 2026-08 | 40 | $0.25 |
| Clustering + narrative | 84 | $0.12 |
| **Total** | | **$0.66** |

Android is cheap because it is small, and small is also its problem: 40 questions
spread over 33 clusters, so most clusters hold one or two questions. The page now
carries a note saying to read it as a list of the month's problems rather than as
a trend, and that the severity and resolved figures carry the signal, not the
month-over-month change. Below `LOW_VOLUME = 150` questions that note appears
automatically, so desktop never shows it.

`known-status.csv` gained a `product` column at the same time: a fix that shipped
in the desktop client must not annotate an android cluster whose label happens to
match the pattern.

## September 2026 run (2026-10-08, #84)

August was already labelled, so only September needed a classification pass. The approved estimate was about $10.20 at the high end.

| Stage | Questions | Cost |
|:--|--:|--:|
| Classify desktop 2026-09 | 976 | $6.17 |
| Desktop clustering and narrative | | $0.71 |
| Classify android 2026-09 | 41 | $0.30 |
| Android clustering and narrative | | $0.11 |
| **Total** | | **$7.28** |

Every android question has a label. Desktop had 976 labels for 977 questions: question [1603596](https://support.mozilla.org/questions/1603596) got no label, and the gap was found and filled on 2026-11-03 (see below). Three desktop causes were spiking in September (`m:alice_it`, `m:microsoftemail`, `m:shaw`), and `split_by_cause()` moved 142 themes into cause-specific clusters. The run printed no "spiking cause has no cluster" warning.

A layout rerun reads both Stage-2 calls from the cache. The page footer used to say "this run of the report cost $0.00" after such a rerun. It now says that the run reused the cache and points to this file.

## September 2026 desktop gap repair (2026-11-03, #94)

The first run of `--only-missing` labelled the one September desktop question that had no label, [1603596](https://support.mozilla.org/questions/1603596). The same run refreshed the signal columns of 19 other rows from the current corpus and changed no label.

| Stage | Questions | Cost |
|:--|--:|--:|
| Classify desktop 2026-09, missing only | 1 | $0.0046 |

The September report was not rerun. One question in 977 does not change its clusters, and a `--refresh` rerun costs about $0.71.

## October 2026 run (2026-11-02 to 2026-11-03, #90)

Roland ran the desktop classification by hand on the night of 2026-11-02. It labelled 1,029 of 1,030 questions. Question [1614889](https://support.mozilla.org/questions/1614889) got no label, and `--only-missing` labelled it the next morning.

| Stage | Questions | Cost |
|:--|--:|--:|
| Classify desktop 2026-10 | 1,029 | $6.5779 |
| Classify desktop 2026-10, missing only | 1 | $0.0138 |
| Desktop clustering and narrative | | $0.69 |
| Classify android 2026-10 | 56 | $0.32 |
| Android clustering and narrative | | $0.13 |
| **Total** | | **$7.72** |

Every October question of both products has a label. Three desktop causes were spiking in October (`m:att`, `m:gmail`, `m:thundermail`), and `split_by_cause()` moved 199 themes into cause-specific clusters. No android cause was spiking.

## Diagnosability pass, October and September 2026 (2026-11-03)

Roland asked that provider questions with too few details to diagnose get their own cluster per provider. A new yes/no pass reads the provider questions in the login, send-receive, sync, folder and security categories. Its answers are cached per month in `LLM_INSIGHTS/cache/{product}-{month}-diagnosable.json`, so the next month pair pays only for its new month. The October narrative was written again, because the issue order changed.

| Stage | Questions | Cost |
|:--|--:|--:|
| Desktop diagnosability pass, 2026-09 and 2026-10, plus narrative | 429 | $0.92 |
| Desktop narrative again after the multi-provider fix, plus 1 question | 1 | $0.07 |
| Android diagnosability pass, 2026-09 and 2026-10 | 15 | $0.03 |
| **Total** | | **$1.02** |

On the same day, a rebuild of the older android pages ran the pass on July and August 2026 as well, for about $0.02. It moved no questions.

## November 2026 run (2026-12-03, #100)

Roland ran this month by hand, because the `ANTHROPIC_API_KEY` secret for the automatic run (#91) is not set yet.

| Stage | Questions | Cost |
|:--|--:|--:|
| Classify desktop 2026-11 | 800 | $5.3008 |
| Classify desktop 2026-11, missing only | 1 | about $0.01 |
| Desktop clustering, diagnosability pass and narrative | | $0.9670 |
| Desktop rebuild after two known-status rows | | $0.0047 |
| Desktop narrative again, because the issue order changed | | $0.0763 |
| Classify android 2026-11 | 44 | $0.2902 |
| Android clustering, diagnosability pass and narrative | | $0.1406 |
| **Total** | | **about $6.79** |

Every November question of both products has a label. The run printed the exact cost of the missing-only step, but the log line was not kept, so the figure is an estimate. The estimate on #100 was $6.07, with $8.52 as the high figure. Three desktop causes were spiking in November (`m:gmail`, `m:spectrum`, `m:thundermail`). No spiking cause was left without a cluster. No android cause was spiking.

## Notes
- All figures are well under the $50/run circuit-breaker.
- Cost scales with the enriched text size; if it ever grows, re-baseline the unit rate with the Bucket-0 preview: `uv run scripts/llm_insights_cost.py <month> <month> <product>`.
