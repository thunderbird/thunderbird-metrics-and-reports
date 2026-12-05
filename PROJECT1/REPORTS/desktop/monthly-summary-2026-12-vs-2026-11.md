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
| Support questions (load) | 802 | 117 | ▼ -685 (-85%) |
| Version × cause spikes flagged | 6 | 1 | ▼ -5 |
| — of which **new** regressions | 0 | 0 | ▬ 0 |
| Cause-level surges flagged | 1 | 0 | ▼ -1 |

## 🚨 Incidents to investigate

> ⏱ **Reading spike timing:** a spike dates when users **piled in** — a *lagging* signal, usually days after an incident's onset and often near its resolution (e.g. the Jun 2023 Libero outage began ~Jun 14; the questions spiked Jun 19). Treat these as pain-cluster / triage signals, **not** real-time incident detection.

### Version × cause — possible release regressions

Ranked new → spreading → recurring, then by lift (× above what release adoption alone explains).

| Signal | When | Version × Cause | Qs | Lift | Served | Example questions |
|:--|:--|:--|--:|--:|:--|:--|
| ↗ spreading | 2026-12-04 | v161 × m:microsoftemail | 4 | 4.1× | ⚠️ 50% ans · 5.2h | [1621661](https://support.mozilla.org/questions/1621661 "Not recieving emails from one of my hotmail addresses.") [1621695](https://support.mozilla.org/questions/1621695 "Outlook emails  when downloaded to the inbox is blank when opening (takes a very") [1621711](https://support.mozilla.org/questions/1621711 "configurazione posta in uscita thunderbird con outlook") [1621780](https://support.mozilla.org/questions/1621780 "Why does tabbing between time fields not immediately enter the field?") |

## What moved

### Cause clusters (provider / protocol / AV / feature)

| Cause clusters (provider / protocol / AV / feature) | November 2026 | December 2026 | Change |
|:--|--:|--:|:--|
| m:gmail | 85 | 7 | ▼ -78 (-92%) |
| proto:imap | 82 | 5 | ▼ -77 (-94%) |
| proto:smtp | 51 | 4 | ▼ -47 (-92%) |
| m:microsoftemail | 53 | 13 | ▼ -40 (-75%) |
| proto:pop | 41 | 7 | ▼ -34 (-83%) |
| m:spectrum | 29 | 3 | ▼ -26 (-90%) |
| feat:calendar | 24 | 0 | ▼ -24 (-100%) |
| m:yahooemail | 28 | 4 | ▼ -24 (-86%) |

### 🆕 New cause clusters (first appearance ever)

_None — every cause cluster in December 2026 has appeared in a prior month._

### Release adoption (version mix)

| Release adoption (version mix) | November 2026 | December 2026 | Change |
|:--|--:|--:|:--|
| v153 | 190 | 33 | ▼ -157 (-83%) |
| v160 | 158 | 3 | ▼ -155 (-98%) |
| v159 | 158 | 1 | ▼ -157 (-99%) |
| v161 | 53 | 41 | ▼ -12 (-23%) |
| v140 | 34 | 2 | ▼ -32 (-94%) |
| v150 | 18 | 3 | ▼ -15 (-83%) |

### Operating-system mix

| Operating-system mix | November 2026 | December 2026 | Change |
|:--|--:|--:|:--|
| os:windows | 646 | 95 | ▼ -551 (-85%) |
| os:linux | 68 | 13 | ▼ -55 (-81%) |
| os:macos | 64 | 7 | ▼ -57 (-89%) |
| os:android | 9 | 0 | ▼ -9 |
| os:other | 3 | 0 | ▼ -3 |

### Topic mix

| Topic mix | November 2026 | December 2026 | Change |
|:--|--:|--:|:--|
| send-and-receive-email | 194 | 26 | ▼ -168 (-87%) |
| email-and-messaging | 81 | 13 | ▼ -68 (-84%) |
| account-management | 75 | 12 | ▼ -63 (-84%) |
| customization | 56 | 13 | ▼ -43 (-77%) |
| connectivity | 58 | 3 | ▼ -55 (-95%) |
| import-and-export-email | 34 | 7 | ▼ -27 (-79%) |

---

_Prototype engineering month-over-month summary · from SUMO Spike Detector feature tables + spike detectors · December 2026 vs November 2026._

_Last updated: 2026-12-05 08:04 UTC_
