---
layout: base
title: Desktop Engineering Support Summary — December 2026
---

# Thunderbird Desktop — Monthly Engineering Support Summary

## December 2026 vs November 2026

_For **engineering**: the support signals worth investigating this month vs last — flagged incidents, moving cause clusters, and release adoption. (Community/support-ops KPIs — answered & solved rates, response time — are a separate upcoming report.) Non-AI: regex + traditional stats._

> ⚠️ **December 2026 is in progress** — data through day 6 of 31. Counts are partial, so the deltas below understate December 2026; treat volume changes as directional until the month closes.

## Headline

| | November 2026 | December 2026 | Change |
|:--|--:|--:|:--|
| Support questions (load) | 802 | 139 | ▼ -663 (-83%) |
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
| m:gmail | 85 | 8 | ▼ -77 (-91%) |
| proto:imap | 82 | 8 | ▼ -74 (-90%) |
| proto:smtp | 51 | 6 | ▼ -45 (-88%) |
| m:microsoftemail | 53 | 14 | ▼ -39 (-74%) |
| proto:pop | 41 | 8 | ▼ -33 (-80%) |
| m:spectrum | 29 | 3 | ▼ -26 (-90%) |
| feat:calendar | 24 | 0 | ▼ -24 (-100%) |
| m:yahooemail | 28 | 6 | ▼ -22 (-79%) |

### 🆕 New cause clusters (first appearance ever)

_None — every cause cluster in December 2026 has appeared in a prior month._

### Release adoption (version mix)

| Release adoption (version mix) | November 2026 | December 2026 | Change |
|:--|--:|--:|:--|
| v153 | 190 | 41 | ▼ -149 (-78%) |
| v160 | 158 | 6 | ▼ -152 (-96%) |
| v159 | 158 | 1 | ▼ -157 (-99%) |
| v161 | 53 | 49 | ▼ -4 (-8%) |
| v140 | 34 | 3 | ▼ -31 (-91%) |
| v150 | 18 | 3 | ▼ -15 (-83%) |

### Operating-system mix

| Operating-system mix | November 2026 | December 2026 | Change |
|:--|--:|--:|:--|
| os:windows | 646 | 111 | ▼ -535 (-83%) |
| os:linux | 68 | 18 | ▼ -50 (-74%) |
| os:macos | 64 | 8 | ▼ -56 (-88%) |
| os:android | 9 | 0 | ▼ -9 |
| os:other | 3 | 0 | ▼ -3 |

### Topic mix

| Topic mix | November 2026 | December 2026 | Change |
|:--|--:|--:|:--|
| send-and-receive-email | 194 | 30 | ▼ -164 (-85%) |
| email-and-messaging | 81 | 15 | ▼ -66 (-81%) |
| account-management | 75 | 13 | ▼ -62 (-83%) |
| customization | 56 | 14 | ▼ -42 (-75%) |
| connectivity | 58 | 5 | ▼ -53 (-91%) |
| import-and-export-email | 34 | 8 | ▼ -26 (-76%) |

---

_Prototype engineering month-over-month summary · from SUMO Spike Detector feature tables + spike detectors · December 2026 vs November 2026._

_Last updated: 2026-12-06 08:05 UTC_
