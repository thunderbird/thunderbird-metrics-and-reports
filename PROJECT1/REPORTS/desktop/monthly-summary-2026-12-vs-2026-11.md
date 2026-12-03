---
layout: base
title: Desktop Engineering Support Summary — December 2026
---

# Thunderbird Desktop — Monthly Engineering Support Summary

## December 2026 vs November 2026

_For **engineering**: the support signals worth investigating this month vs last — flagged incidents, moving cause clusters, and release adoption. (Community/support-ops KPIs — answered & solved rates, response time — are a separate upcoming report.) Non-AI: regex + traditional stats._

> ⚠️ **December 2026 is in progress** — data through day 3 of 31. Counts are partial, so the deltas below understate December 2026; treat volume changes as directional until the month closes.

## Headline

| | November 2026 | December 2026 | Change |
|:--|--:|--:|:--|
| Support questions (load) | 801 | 58 | ▼ -743 (-93%) |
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
| proto:imap | 82 | 1 | ▼ -81 (-99%) |
| m:gmail | 85 | 5 | ▼ -80 (-94%) |
| m:microsoftemail | 53 | 4 | ▼ -49 (-92%) |
| proto:smtp | 51 | 3 | ▼ -48 (-94%) |
| proto:pop | 41 | 4 | ▼ -37 (-90%) |
| m:yahooemail | 28 | 0 | ▼ -28 (-100%) |
| m:spectrum | 29 | 1 | ▼ -28 (-97%) |
| feat:calendar | 24 | 0 | ▼ -24 (-100%) |

### 🆕 New cause clusters (first appearance ever)

_None — every cause cluster in December 2026 has appeared in a prior month._

### Release adoption (version mix)

| Release adoption (version mix) | November 2026 | December 2026 | Change |
|:--|--:|--:|:--|
| v153 | 189 | 22 | ▼ -167 (-88%) |
| v160 | 158 | 1 | ▼ -157 (-99%) |
| v159 | 158 | 1 | ▼ -157 (-99%) |
| v161 | 53 | 13 | ▼ -40 (-75%) |
| v140 | 34 | 1 | ▼ -33 (-97%) |
| v150 | 18 | 2 | ▼ -16 (-89%) |

### Operating-system mix

| Operating-system mix | November 2026 | December 2026 | Change |
|:--|--:|--:|:--|
| os:windows | 645 | 51 | ▼ -594 (-92%) |
| os:linux | 68 | 3 | ▼ -65 (-96%) |
| os:macos | 64 | 3 | ▼ -61 (-95%) |
| os:android | 9 | 0 | ▼ -9 |
| os:other | 3 | 0 | ▼ -3 |

### Topic mix

| Topic mix | November 2026 | December 2026 | Change |
|:--|--:|--:|:--|
| send-and-receive-email | 194 | 11 | ▼ -183 (-94%) |
| email-and-messaging | 80 | 5 | ▼ -75 (-94%) |
| account-management | 75 | 3 | ▼ -72 (-96%) |
| customization | 56 | 7 | ▼ -49 (-88%) |
| connectivity | 58 | 2 | ▼ -56 (-97%) |
| passwords-and-sign-in | 37 | 3 | ▼ -34 (-92%) |

---

_Prototype engineering month-over-month summary · from SUMO Spike Detector feature tables + spike detectors · December 2026 vs November 2026._

_Last updated: 2026-12-03 08:07 UTC_
