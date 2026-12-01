---
layout: base
title: Desktop Engineering Support Summary — December 2026
---

# Thunderbird Desktop — Monthly Engineering Support Summary

## December 2026 vs November 2026

_For **engineering**: the support signals worth investigating this month vs last — flagged incidents, moving cause clusters, and release adoption. (Community/support-ops KPIs — answered & solved rates, response time — are a separate upcoming report.) Non-AI: regex + traditional stats._

> ⚠️ **December 2026 is in progress** — data through day 1 of 31. Counts are partial, so the deltas below understate December 2026; treat volume changes as directional until the month closes.

## Headline

| | November 2026 | December 2026 | Change |
|:--|--:|--:|:--|
| Support questions (load) | 801 | 5 | ▼ -796 (-99%) |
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
| m:gmail | 85 | 2 | ▼ -83 (-98%) |
| proto:imap | 82 | 1 | ▼ -81 (-99%) |
| m:microsoftemail | 53 | 1 | ▼ -52 (-98%) |
| proto:smtp | 51 | 1 | ▼ -50 (-98%) |
| proto:pop | 41 | 1 | ▼ -40 (-98%) |
| m:spectrum | 29 | 1 | ▼ -28 (-97%) |
| m:yahooemail | 28 | 0 | ▼ -28 (-100%) |
| feat:calendar | 24 | 0 | ▼ -24 (-100%) |

### 🆕 New cause clusters (first appearance ever)

_None — every cause cluster in December 2026 has appeared in a prior month._

### Release adoption (version mix)

| Release adoption (version mix) | November 2026 | December 2026 | Change |
|:--|--:|--:|:--|
| v153 | 189 | 3 | ▼ -186 (-98%) |
| v159 | 158 | 0 | ▼ -158 (-100%) |
| v160 | 158 | 0 | ▼ -158 (-100%) |
| v161 | 53 | 0 | ▼ -53 (-100%) |
| v140 | 34 | 0 | ▼ -34 (-100%) |
| v115 | 19 | 0 | ▼ -19 (-100%) |

### Operating-system mix

| Operating-system mix | November 2026 | December 2026 | Change |
|:--|--:|--:|:--|
| os:windows | 645 | 5 | ▼ -640 (-99%) |
| os:linux | 68 | 0 | ▼ -68 (-100%) |
| os:macos | 64 | 0 | ▼ -64 (-100%) |
| os:android | 9 | 0 | ▼ -9 |
| os:other | 3 | 0 | ▼ -3 |

### Topic mix

| Topic mix | November 2026 | December 2026 | Change |
|:--|--:|--:|:--|
| send-and-receive-email | 194 | 1 | ▼ -193 (-99%) |
| email-and-messaging | 80 | 0 | ▼ -80 (-100%) |
| account-management | 75 | 0 | ▼ -75 (-100%) |
| connectivity | 58 | 0 | ▼ -58 (-100%) |
| customization | 56 | 0 | ▼ -56 (-100%) |
| passwords-and-sign-in | 37 | 1 | ▼ -36 (-97%) |

---

_Prototype engineering month-over-month summary · from SUMO Spike Detector feature tables + spike detectors · December 2026 vs November 2026._

_Last updated: 2026-12-01 08:07 UTC_
