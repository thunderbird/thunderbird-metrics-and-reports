---
layout: base
title: Desktop Engineering Support Summary — December 2026
---

# Thunderbird Desktop — Monthly Engineering Support Summary

## December 2026 vs November 2026

_For **engineering**: the support signals worth investigating this month vs last — flagged incidents, moving cause clusters, and release adoption. (Community/support-ops KPIs — answered & solved rates, response time — are a separate upcoming report.) Non-AI: regex + traditional stats._

> ⚠️ **December 2026 is in progress** — data through day 24 of 31. Counts are partial, so the deltas below understate December 2026; treat volume changes as directional until the month closes.

## Headline

| | November 2026 | December 2026 | Change |
|:--|--:|--:|:--|
| Support questions (load) | 802 | 577 | ▼ -225 (-28%) |
| Version × cause spikes flagged | 6 | 3 | ▼ -3 |
| — of which **new** regressions | 0 | 0 | ▬ 0 |
| Cause-level surges flagged | 1 | 1 | ▬ 0 |

## 🚨 Incidents to investigate

> ⏱ **Reading spike timing:** a spike dates when users **piled in** — a *lagging* signal, usually days after an incident's onset and often near its resolution (e.g. the Jun 2023 Libero outage began ~Jun 14; the questions spiked Jun 19). Treat these as pain-cluster / triage signals, **not** real-time incident detection.

### Version × cause — possible release regressions

Ranked new → spreading → recurring, then by lift (× above what release adoption alone explains).

| Signal | When | Version × Cause | Qs | Lift | Served | Example questions |
|:--|:--|:--|--:|--:|:--|:--|
| ↗ spreading | 2026-12-08 | v161 × proto:imap | 4 | 5.0× | 75% ans · 2.4h | [1622268](https://support.mozilla.org/questions/1622268 "Maybe maybe not when sending gmail") [1622298](https://support.mozilla.org/questions/1622298 "What email to use when creating a Thunderbird Account") [1622376](https://support.mozilla.org/questions/1622376 "Recovery of address books after PC crash, Windows reinstallation, and Tbird rein") [1622393](https://support.mozilla.org/questions/1622393 "Thunderbird installation problem on new computer") |
| ↗ spreading | 2026-12-04 | v161 × m:microsoftemail | 4 | 4.0× | 75% ans · 7.7h | [1621661](https://support.mozilla.org/questions/1621661 "Not recieving emails from one of my hotmail addresses.") [1621695](https://support.mozilla.org/questions/1621695 "Outlook emails  when downloaded to the inbox is blank when opening (takes a very") [1621711](https://support.mozilla.org/questions/1621711 "configurazione posta in uscita thunderbird con outlook") [1621780](https://support.mozilla.org/questions/1621780 "Why does tabbing between time fields not immediately enter the field?") |
| ↗ spreading | 2026-12-23 | v162 × proto:imap | 4 | 3.2× | 100% ans · 2.5h | [1624751](https://support.mozilla.org/questions/1624751 "Authentications Error with Mail.com") [1624825](https://support.mozilla.org/questions/1624825 "Not receiving messages") [1624838](https://support.mozilla.org/questions/1624838 "Microsoft Graph Authentication Issues") [1624877](https://support.mozilla.org/questions/1624877 "Thunderbird 162.0 and Yahoo Mail: Intermittent SMTP Authentication During Mail M") |

### Cause-level surges — provider / protocol / AV / feature (any version)

Version-agnostic (a provider outage spans versions), vs a trailing-month baseline.

| Cause | Qs | Served | vs baseline | Rise | Example questions |
|:--|--:|:--|--:|:--|:--|
| m:mailcom | 15 | 100% ans · 1.0h | 1.0 | 15.0× | [1624145](https://support.mozilla.org/questions/1624145 "Sign in problem with mail.com") [1624146](https://support.mozilla.org/questions/1624146 "my thunderbird is being deluged with failed login attempts") [1624161](https://support.mozilla.org/questions/1624161 "Login to server imap.mail.com with username datatek@email.com failed.") [1624191](https://support.mozilla.org/questions/1624191 "In all my accounts that i have in thunderbird the @mail.com stopped working. ove") [1624194](https://support.mozilla.org/questions/1624194 "can sign in to mail.com but you reject the same password") +10 |

## What moved

### Cause clusters (provider / protocol / AV / feature)

| Cause clusters (provider / protocol / AV / feature) | November 2026 | December 2026 | Change |
|:--|--:|--:|:--|
| m:gmail | 85 | 48 | ▼ -37 (-44%) |
| proto:imap | 82 | 46 | ▼ -36 (-44%) |
| m:spectrum | 29 | 7 | ▼ -22 (-76%) |
| proto:smtp | 51 | 34 | ▼ -17 (-33%) |
| m:mailcom | 0 | 15 | ▲ +15 |
| feat:calendar | 24 | 9 | ▼ -15 (-62%) |
| proto:pop | 41 | 29 | ▼ -12 (-29%) |
| feat:search | 12 | 6 | ▼ -6 (-50%) |

### 🆕 New cause clusters (first appearance ever)

_None — every cause cluster in December 2026 has appeared in a prior month._

### Release adoption (version mix)

| Release adoption (version mix) | November 2026 | December 2026 | Change |
|:--|--:|--:|:--|
| v153 | 190 | 143 | ▼ -47 (-25%) |
| v160 | 158 | 13 | ▼ -145 (-92%) |
| v162 | 1 | 165 | ▲ +164 |
| v159 | 158 | 3 | ▼ -155 (-98%) |
| v161 | 53 | 81 | ▲ +28 (+53%) |
| v140 | 34 | 20 | ▼ -14 (-41%) |

### Operating-system mix

| Operating-system mix | November 2026 | December 2026 | Change |
|:--|--:|--:|:--|
| os:windows | 646 | 465 | ▼ -181 (-28%) |
| os:linux | 68 | 60 | ▼ -8 (-12%) |
| os:macos | 64 | 33 | ▼ -31 (-48%) |
| os:android | 9 | 4 | ▼ -5 |
| os:other | 3 | 3 | ▬ 0 |

### Topic mix

| Topic mix | November 2026 | December 2026 | Change |
|:--|--:|--:|:--|
| send-and-receive-email | 194 | 132 | ▼ -62 (-32%) |
| email-and-messaging | 81 | 58 | ▼ -23 (-28%) |
| account-management | 75 | 42 | ▼ -33 (-44%) |
| customization | 56 | 45 | ▼ -11 (-20%) |
| connectivity | 58 | 27 | ▼ -31 (-53%) |
| passwords-and-sign-in | 37 | 48 | ▲ +11 (+30%) |

---

_Prototype engineering month-over-month summary · from SUMO Spike Detector feature tables + spike detectors · December 2026 vs November 2026._

_Last updated: 2026-12-25 08:04 UTC_
