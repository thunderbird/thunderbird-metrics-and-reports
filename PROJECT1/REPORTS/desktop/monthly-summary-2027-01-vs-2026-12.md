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
| Support questions (load) | 678 | 30 | ▼ -648 (-96%) |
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
| m:gmail | 64 | 2 | ▼ -62 (-97%) |
| m:microsoftemail | 56 | 3 | ▼ -53 (-95%) |
| proto:imap | 55 | 2 | ▼ -53 (-96%) |
| proto:smtp | 37 | 3 | ▼ -34 (-92%) |
| proto:pop | 34 | 1 | ▼ -33 (-97%) |
| m:yahooemail | 32 | 2 | ▼ -30 (-94%) |
| feat:import_export | 18 | 1 | ▼ -17 (-94%) |
| m:mailcom | 15 | 0 | ▼ -15 (-100%) |

### 🆕 New cause clusters (first appearance ever)

_None — every cause cluster in January 2027 has appeared in a prior month._

### Release adoption (version mix)

| Release adoption (version mix) | December 2026 | January 2027 | Change |
|:--|--:|--:|:--|
| v162 | 218 | 10 | ▼ -208 (-95%) |
| v153 | 157 | 10 | ▼ -147 (-94%) |
| v161 | 84 | 1 | ▼ -83 (-99%) |
| v140 | 24 | 1 | ▼ -23 (-96%) |
| v115 | 15 | 1 | ▼ -14 (-93%) |
| v160 | 14 | 0 | ▼ -14 (-100%) |

### Operating-system mix

| Operating-system mix | December 2026 | January 2027 | Change |
|:--|--:|--:|:--|
| os:windows | 545 | 22 | ▼ -523 (-96%) |
| os:linux | 68 | 4 | ▼ -64 (-94%) |
| os:macos | 40 | 3 | ▼ -37 (-92%) |
| os:android | 7 | 0 | ▼ -7 |
| os:other | 4 | 0 | ▼ -4 |

### Topic mix

| Topic mix | December 2026 | January 2027 | Change |
|:--|--:|--:|:--|
| send-and-receive-email | 150 | 10 | ▼ -140 (-93%) |
| email-and-messaging | 70 | 1 | ▼ -69 (-99%) |
| passwords-and-sign-in | 58 | 0 | ▼ -58 (-100%) |
| customization | 51 | 6 | ▼ -45 (-88%) |
| account-management | 56 | 0 | ▼ -56 (-100%) |
| connectivity | 30 | 2 | ▼ -28 (-93%) |

---

_Prototype engineering month-over-month summary · from SUMO Spike Detector feature tables + spike detectors · January 2027 vs December 2026._

_Last updated: 2027-01-02 20:03 UTC_
