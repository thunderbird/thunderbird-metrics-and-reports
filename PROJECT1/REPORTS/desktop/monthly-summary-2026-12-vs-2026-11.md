---
layout: base
title: Desktop Engineering Support Summary — December 2026
---

# Thunderbird Desktop — Monthly Engineering Support Summary

## December 2026 vs November 2026

_For **engineering**: the support signals worth investigating this month vs last — flagged incidents, moving cause clusters, and release adoption. (Community/support-ops KPIs — answered & solved rates, response time — are a separate upcoming report.) Non-AI: regex + traditional stats._

> ⚠️ **December 2026 is in progress** — data through day 11 of 31. Counts are partial, so the deltas below understate December 2026; treat volume changes as directional until the month closes.

## Headline

| | November 2026 | December 2026 | Change |
|:--|--:|--:|:--|
| Support questions (load) | 802 | 261 | ▼ -541 (-67%) |
| Version × cause spikes flagged | 6 | 2 | ▼ -4 |
| — of which **new** regressions | 0 | 0 | ▬ 0 |
| Cause-level surges flagged | 1 | 0 | ▼ -1 |

## 🚨 Incidents to investigate

> ⏱ **Reading spike timing:** a spike dates when users **piled in** — a *lagging* signal, usually days after an incident's onset and often near its resolution (e.g. the Jun 2023 Libero outage began ~Jun 14; the questions spiked Jun 19). Treat these as pain-cluster / triage signals, **not** real-time incident detection.

### Version × cause — possible release regressions

Ranked new → spreading → recurring, then by lift (× above what release adoption alone explains).

| Signal | When | Version × Cause | Qs | Lift | Served | Example questions |
|:--|:--|:--|--:|--:|:--|:--|
| ↗ spreading | 2026-12-08 | v161 × proto:imap | 4 | 5.0× | 75% ans · 2.4h | [1622268](https://support.mozilla.org/questions/1622268 "Maybe maybe not when sending gmail") [1622298](https://support.mozilla.org/questions/1622298 "What email to use when creating a Thunderbird Account") [1622376](https://support.mozilla.org/questions/1622376 "Recovery of address books after PC crash, Windows reinstallation, and Tbird rein") [1622393](https://support.mozilla.org/questions/1622393 "Thunderbird installation problem on new computer") |
| ↗ spreading | 2026-12-04 | v161 × m:microsoftemail | 4 | 4.0× | 75% ans · 7.7h | [1621661](https://support.mozilla.org/questions/1621661 "Not recieving emails from one of my hotmail addresses.") [1621695](https://support.mozilla.org/questions/1621695 "Outlook emails  when downloaded to the inbox is blank when opening (takes a very") [1621711](https://support.mozilla.org/questions/1621711 "configurazione posta in uscita thunderbird con outlook") [1621780](https://support.mozilla.org/questions/1621780 "Why does tabbing between time fields not immediately enter the field?") |

## What moved

### Cause clusters (provider / protocol / AV / feature)

| Cause clusters (provider / protocol / AV / feature) | November 2026 | December 2026 | Change |
|:--|--:|--:|:--|
| m:gmail | 85 | 18 | ▼ -67 (-79%) |
| proto:imap | 82 | 22 | ▼ -60 (-73%) |
| proto:smtp | 51 | 15 | ▼ -36 (-71%) |
| m:microsoftemail | 53 | 25 | ▼ -28 (-53%) |
| m:spectrum | 29 | 3 | ▼ -26 (-90%) |
| proto:pop | 41 | 16 | ▼ -25 (-61%) |
| feat:calendar | 24 | 4 | ▼ -20 (-83%) |
| m:yahooemail | 28 | 14 | ▼ -14 (-50%) |

### 🆕 New cause clusters (first appearance ever)

_None — every cause cluster in December 2026 has appeared in a prior month._

### Release adoption (version mix)

| Release adoption (version mix) | November 2026 | December 2026 | Change |
|:--|--:|--:|:--|
| v153 | 190 | 75 | ▼ -115 (-61%) |
| v160 | 158 | 7 | ▼ -151 (-96%) |
| v159 | 158 | 1 | ▼ -157 (-99%) |
| v161 | 53 | 76 | ▲ +23 (+43%) |
| v140 | 34 | 9 | ▼ -25 (-74%) |
| v115 | 19 | 10 | ▼ -9 (-47%) |

### Operating-system mix

| Operating-system mix | November 2026 | December 2026 | Change |
|:--|--:|--:|:--|
| os:windows | 646 | 209 | ▼ -437 (-68%) |
| os:linux | 68 | 30 | ▼ -38 (-56%) |
| os:macos | 64 | 15 | ▼ -49 (-77%) |
| os:android | 9 | 0 | ▼ -9 |
| os:other | 3 | 2 | ▼ -1 |

### Topic mix

| Topic mix | November 2026 | December 2026 | Change |
|:--|--:|--:|:--|
| send-and-receive-email | 194 | 60 | ▼ -134 (-69%) |
| email-and-messaging | 81 | 22 | ▼ -59 (-73%) |
| account-management | 75 | 25 | ▼ -50 (-67%) |
| customization | 56 | 25 | ▼ -31 (-55%) |
| connectivity | 58 | 11 | ▼ -47 (-81%) |
| passwords-and-sign-in | 37 | 15 | ▼ -22 (-59%) |

---

_Prototype engineering month-over-month summary · from SUMO Spike Detector feature tables + spike detectors · December 2026 vs November 2026._

_Last updated: 2026-12-11 08:06 UTC_
