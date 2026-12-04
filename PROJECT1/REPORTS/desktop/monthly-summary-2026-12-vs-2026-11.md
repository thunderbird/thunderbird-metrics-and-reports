---
layout: base
title: Desktop Engineering Support Summary — December 2026
---

# Thunderbird Desktop — Monthly Engineering Support Summary

## December 2026 vs November 2026

_For **engineering**: the support signals worth investigating this month vs last — flagged incidents, moving cause clusters, and release adoption. (Community/support-ops KPIs — answered & solved rates, response time — are a separate upcoming report.) Non-AI: regex + traditional stats._

> ⚠️ **December 2026 is in progress** — data through day 4 of 31. Counts are partial, so the deltas below understate December 2026; treat volume changes as directional until the month closes.

## Headline

| | November 2026 | December 2026 | Change |
|:--|--:|--:|:--|
| Support questions (load) | 801 | 94 | ▼ -707 (-88%) |
| Version × cause spikes flagged | 6 | 0 | ▼ -6 |
| — of which **new** regressions | 0 | 0 | ▬ 0 |
| Cause-level surges flagged | 1 | 0 | ▼ -1 |

## 🚨 Incidents to investigate

> ⏱ **Reading spike timing:** a spike dates when users **piled in** — a *lagging* signal, usually days after an incident's onset and often near its resolution (e.g. the Jun 2023 Libero outage began ~Jun 14; the questions spiked Jun 19). Treat these as pain-cluster / triage signals, **not** real-time incident detection.

_No spikes flagged this month at current thresholds._

## What moved

### Cause clusters (provider / protocol / AV / feature)

| Cause clusters (provider / protocol / AV / feature) | November 2026 | December 2026 | Change |
|:--|--:|--:|:--|
| m:gmail | 85 | 6 | ▼ -79 (-93%) |
| proto:imap | 82 | 4 | ▼ -78 (-95%) |
| proto:smtp | 51 | 3 | ▼ -48 (-94%) |
| m:microsoftemail | 53 | 8 | ▼ -45 (-85%) |
| proto:pop | 41 | 4 | ▼ -37 (-90%) |
| m:spectrum | 29 | 2 | ▼ -27 (-93%) |
| m:yahooemail | 28 | 2 | ▼ -26 (-93%) |
| feat:calendar | 24 | 0 | ▼ -24 (-100%) |

### 🆕 New cause clusters (first appearance ever)

_None — every cause cluster in December 2026 has appeared in a prior month._

### Release adoption (version mix)

| Release adoption (version mix) | November 2026 | December 2026 | Change |
|:--|--:|--:|:--|
| v153 | 189 | 30 | ▼ -159 (-84%) |
| v160 | 158 | 2 | ▼ -156 (-99%) |
| v159 | 158 | 1 | ▼ -157 (-99%) |
| v161 | 53 | 29 | ▼ -24 (-45%) |
| v140 | 34 | 1 | ▼ -33 (-97%) |
| v115 | 19 | 2 | ▼ -17 (-89%) |

### Operating-system mix

| Operating-system mix | November 2026 | December 2026 | Change |
|:--|--:|--:|:--|
| os:windows | 645 | 80 | ▼ -565 (-88%) |
| os:linux | 68 | 9 | ▼ -59 (-87%) |
| os:macos | 64 | 4 | ▼ -60 (-94%) |
| os:android | 9 | 0 | ▼ -9 |
| os:other | 3 | 0 | ▼ -3 |

### Topic mix

| Topic mix | November 2026 | December 2026 | Change |
|:--|--:|--:|:--|
| send-and-receive-email | 194 | 18 | ▼ -176 (-91%) |
| email-and-messaging | 80 | 10 | ▼ -70 (-88%) |
| account-management | 75 | 8 | ▼ -67 (-89%) |
| customization | 56 | 10 | ▼ -46 (-82%) |
| connectivity | 58 | 3 | ▼ -55 (-95%) |
| import-and-export-email | 34 | 7 | ▼ -27 (-79%) |

---

_Prototype engineering month-over-month summary · from SUMO Spike Detector feature tables + spike detectors · December 2026 vs November 2026._

_Last updated: 2026-12-04 08:05 UTC_
