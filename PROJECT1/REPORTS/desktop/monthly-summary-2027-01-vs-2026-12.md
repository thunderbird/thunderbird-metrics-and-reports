---
layout: base
title: Desktop Engineering Support Summary — January 2027
---

# Thunderbird Desktop — Monthly Engineering Support Summary

## January 2027 vs December 2026

_For **engineering**: the support signals worth investigating this month vs last — flagged incidents, moving cause clusters, and release adoption. (Community/support-ops KPIs — answered & solved rates, response time — are a separate upcoming report.) Non-AI: regex + traditional stats._

> ⚠️ **January 2027 is in progress** — data through day 2 of 31. Counts are partial, so the deltas below understate January 2027; treat volume changes as directional until the month closes.

## Headline

| | December 2026 | January 2027 | Change |
|:--|--:|--:|:--|
| Support questions (load) | 678 | 16 | ▼ -662 (-98%) |
| Version × cause spikes flagged | 3 | 0 | ▼ -3 |
| — of which **new** regressions | 0 | 0 | ▬ 0 |
| Cause-level surges flagged | 1 | 0 | ▼ -1 |

## 🚨 Incidents to investigate

> ⏱ **Reading spike timing:** a spike dates when users **piled in** — a *lagging* signal, usually days after an incident's onset and often near its resolution (e.g. the Jun 2023 Libero outage began ~Jun 14; the questions spiked Jun 19). Treat these as pain-cluster / triage signals, **not** real-time incident detection.

_No spikes flagged this month at current thresholds._

## What moved

### Cause clusters (provider / protocol / AV / feature)

| Cause clusters (provider / protocol / AV / feature) | December 2026 | January 2027 | Change |
|:--|--:|--:|:--|
| m:gmail | 64 | 1 | ▼ -63 (-98%) |
| proto:imap | 55 | 1 | ▼ -54 (-98%) |
| m:microsoftemail | 56 | 2 | ▼ -54 (-96%) |
| proto:smtp | 37 | 1 | ▼ -36 (-97%) |
| proto:pop | 34 | 0 | ▼ -34 (-100%) |
| m:yahooemail | 32 | 0 | ▼ -32 (-100%) |
| feat:import_export | 18 | 1 | ▼ -17 (-94%) |
| proto:oauth | 17 | 1 | ▼ -16 (-94%) |

### 🆕 New cause clusters (first appearance ever)

_None — every cause cluster in January 2027 has appeared in a prior month._

### Release adoption (version mix)

| Release adoption (version mix) | December 2026 | January 2027 | Change |
|:--|--:|--:|:--|
| v162 | 218 | 7 | ▼ -211 (-97%) |
| v153 | 157 | 5 | ▼ -152 (-97%) |
| v161 | 84 | 0 | ▼ -84 (-100%) |
| v140 | 24 | 1 | ▼ -23 (-96%) |
| v115 | 15 | 1 | ▼ -14 (-93%) |
| v160 | 14 | 0 | ▼ -14 (-100%) |

### Operating-system mix

| Operating-system mix | December 2026 | January 2027 | Change |
|:--|--:|--:|:--|
| os:windows | 545 | 13 | ▼ -532 (-98%) |
| os:linux | 68 | 2 | ▼ -66 (-97%) |
| os:macos | 40 | 0 | ▼ -40 (-100%) |
| os:android | 7 | 0 | ▼ -7 |
| os:other | 4 | 0 | ▼ -4 |

### Topic mix

| Topic mix | December 2026 | January 2027 | Change |
|:--|--:|--:|:--|
| send-and-receive-email | 150 | 5 | ▼ -145 (-97%) |
| email-and-messaging | 70 | 1 | ▼ -69 (-99%) |
| passwords-and-sign-in | 58 | 0 | ▼ -58 (-100%) |
| customization | 51 | 5 | ▼ -46 (-90%) |
| account-management | 56 | 0 | ▼ -56 (-100%) |
| connectivity | 30 | 1 | ▼ -29 (-97%) |

---

_Prototype engineering month-over-month summary · from SUMO Spike Detector feature tables + spike detectors · January 2027 vs December 2026._

_Last updated: 2027-01-02 08:04 UTC_
