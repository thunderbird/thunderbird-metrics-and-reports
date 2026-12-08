---
layout: base
title: Desktop Engineering Support Summary — December 2026
---

# Thunderbird Desktop — Monthly Engineering Support Summary

## December 2026 vs November 2026

_For **engineering**: the support signals worth investigating this month vs last — flagged incidents, moving cause clusters, and release adoption. (Community/support-ops KPIs — answered & solved rates, response time — are a separate upcoming report.) Non-AI: regex + traditional stats._

> ⚠️ **December 2026 is in progress** — data through day 8 of 31. Counts are partial, so the deltas below understate December 2026; treat volume changes as directional until the month closes.

## Headline

| | November 2026 | December 2026 | Change |
|:--|--:|--:|:--|
| Support questions (load) | 802 | 187 | ▼ -615 (-77%) |
| Version × cause spikes flagged | 6 | 1 | ▼ -5 |
| — of which **new** regressions | 0 | 0 | ▬ 0 |
| Cause-level surges flagged | 1 | 0 | ▼ -1 |

## 🚨 Incidents to investigate

> ⏱ **Reading spike timing:** a spike dates when users **piled in** — a *lagging* signal, usually days after an incident's onset and often near its resolution (e.g. the Jun 2023 Libero outage began ~Jun 14; the questions spiked Jun 19). Treat these as pain-cluster / triage signals, **not** real-time incident detection.

### Version × cause — possible release regressions

Ranked new → spreading → recurring, then by lift (× above what release adoption alone explains).

| Signal | When | Version × Cause | Qs | Lift | Served | Example questions |
|:--|:--|:--|--:|--:|:--|:--|
| ↗ spreading | 2026-12-04 | v161 × m:microsoftemail | 4 | 4.1× | 75% ans · 7.7h | [1621661](https://support.mozilla.org/questions/1621661 "Not recieving emails from one of my hotmail addresses.") [1621695](https://support.mozilla.org/questions/1621695 "Outlook emails  when downloaded to the inbox is blank when opening (takes a very") [1621711](https://support.mozilla.org/questions/1621711 "configurazione posta in uscita thunderbird con outlook") [1621780](https://support.mozilla.org/questions/1621780 "Why does tabbing between time fields not immediately enter the field?") |

## What moved

### Cause clusters (provider / protocol / AV / feature)

| Cause clusters (provider / protocol / AV / feature) | November 2026 | December 2026 | Change |
|:--|--:|--:|:--|
| m:gmail | 85 | 14 | ▼ -71 (-84%) |
| proto:imap | 82 | 14 | ▼ -68 (-83%) |
| proto:smtp | 51 | 8 | ▼ -43 (-84%) |
| m:microsoftemail | 53 | 17 | ▼ -36 (-68%) |
| proto:pop | 41 | 12 | ▼ -29 (-71%) |
| m:spectrum | 29 | 3 | ▼ -26 (-90%) |
| feat:calendar | 24 | 3 | ▼ -21 (-88%) |
| m:yahooemail | 28 | 8 | ▼ -20 (-71%) |

### 🆕 New cause clusters (first appearance ever)

_None — every cause cluster in December 2026 has appeared in a prior month._

### Release adoption (version mix)

| Release adoption (version mix) | November 2026 | December 2026 | Change |
|:--|--:|--:|:--|
| v153 | 190 | 56 | ▼ -134 (-71%) |
| v160 | 158 | 7 | ▼ -151 (-96%) |
| v159 | 158 | 1 | ▼ -157 (-99%) |
| v161 | 53 | 64 | ▲ +11 (+21%) |
| v140 | 34 | 7 | ▼ -27 (-79%) |
| v150 | 18 | 5 | ▼ -13 (-72%) |

### Operating-system mix

| Operating-system mix | November 2026 | December 2026 | Change |
|:--|--:|--:|:--|
| os:windows | 646 | 154 | ▼ -492 (-76%) |
| os:linux | 68 | 20 | ▼ -48 (-71%) |
| os:macos | 64 | 9 | ▼ -55 (-86%) |
| os:android | 9 | 0 | ▼ -9 |
| os:other | 3 | 1 | ▼ -2 |

### Topic mix

| Topic mix | November 2026 | December 2026 | Change |
|:--|--:|--:|:--|
| send-and-receive-email | 194 | 42 | ▼ -152 (-78%) |
| email-and-messaging | 81 | 18 | ▼ -63 (-78%) |
| account-management | 75 | 15 | ▼ -60 (-80%) |
| customization | 56 | 18 | ▼ -38 (-68%) |
| connectivity | 58 | 6 | ▼ -52 (-90%) |
| passwords-and-sign-in | 37 | 9 | ▼ -28 (-76%) |

---

_Prototype engineering month-over-month summary · from SUMO Spike Detector feature tables + spike detectors · December 2026 vs November 2026._

_Last updated: 2026-12-08 20:04 UTC_
