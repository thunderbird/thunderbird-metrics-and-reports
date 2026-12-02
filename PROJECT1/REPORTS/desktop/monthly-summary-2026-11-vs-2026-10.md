---
layout: base
title: Desktop Engineering Support Summary — November 2026
---

# Thunderbird Desktop — Monthly Engineering Support Summary

## November 2026 vs October 2026

_For **engineering**: the support signals worth investigating this month vs last — flagged incidents, moving cause clusters, and release adoption. (Community/support-ops KPIs — answered & solved rates, response time — are a separate upcoming report.) Non-AI: regex + traditional stats._

## Headline

| | October 2026 | November 2026 | Change |
|:--|--:|--:|:--|
| Support questions (load) | 1030 | 801 | ▼ -229 (-22%) |
| Version × cause spikes flagged | 15 | 6 | ▼ -9 |
| — of which **new** regressions | 2 | 0 | ▼ -2 |
| Cause-level surges flagged | 3 | 1 | ▼ -2 |

## 🚨 Incidents to investigate

> ⏱ **Reading spike timing:** a spike dates when users **piled in** — a *lagging* signal, usually days after an incident's onset and often near its resolution (e.g. the Jun 2023 Libero outage began ~Jun 14; the questions spiked Jun 19). Treat these as pain-cluster / triage signals, **not** real-time incident detection.

### Version × cause — possible release regressions

Ranked new → spreading → recurring, then by lift (× above what release adoption alone explains).

| Signal | When | Version × Cause | Qs | Lift | Served | Example questions |
|:--|:--|:--|--:|--:|:--|:--|
| ↗ spreading | 2026-11-01 | v159 × feat:calendar | 4 | 9.0× | ⚠️ 25% ans · 0.5h | [1615309](https://support.mozilla.org/questions/1615309 "When I create an event in the Thunderbird calendar and enter text in the “Detail") [1615363](https://support.mozilla.org/questions/1615363 "TB 159 - Graph Calendar not automatically detected on account setup") [1615397](https://support.mozilla.org/questions/1615397 "Make Calendar Notification Window AlwaysOnTop") [1615399](https://support.mozilla.org/questions/1615399 "＂Thunderbird＂ access to Calendar functions are NOT FUNCTIONING at all. Thanks fo") |
| ↗ spreading | 2026-11-15 | v153 × proto:smtp | 4 | 7.1× | 75% ans · 1.9h | [1618157](https://support.mozilla.org/questions/1618157 "I can receive Thunderbird message but I cannot send.") [1618242](https://support.mozilla.org/questions/1618242 "Email body is not showing in Thundirbird, but is visible in Apple Mail") [1618251](https://support.mozilla.org/questions/1618251 "Ogni volta che apro Thunderbird con più finestre aperte, si blocca con il menu v") [1618325](https://support.mozilla.org/questions/1618325 "New Outlook.com account – SMTP OAuth2 fails with “SmtpClientAuthentication is di") |
| ↗ spreading | 2026-11-21 | v160 × proto:imap | 4 | 6.5× | 75% ans · 23.1h | [1619242](https://support.mozilla.org/questions/1619242 "Incoming emails are duplicated") [1619318](https://support.mozilla.org/questions/1619318 "problem with deleted items") [1619329](https://support.mozilla.org/questions/1619329 "Cannot setup Cogeco email in Thunderbird....error ＂cannot find server＂ all setti") [1619368](https://support.mozilla.org/questions/1619368 "Deletes and moves of e-mail messages from IMAP-inbox not synced to server") |
| ↗ spreading | 2026-11-10 | v153 × m:gmail | 5 | 6.0× | ⚠️ 40% ans · 2.0h | [1617146](https://support.mozilla.org/questions/1617146 "I have one email that will not allow other emails to forward to it (inbox doesn'") [1617152](https://support.mozilla.org/questions/1617152 "Thunderbird cannot send emails from multiple accounts – SMTP timeouts and OAuth2") [1617168](https://support.mozilla.org/questions/1617168 "email scomparse") [1617219](https://support.mozilla.org/questions/1617219 "missing emails") [1617255](https://support.mozilla.org/questions/1617255 "su un PC non scarico più la posta di una casella Aruba e di una casella Gmail") |
| ↗ spreading | 2026-11-15 | v153 × proto:imap | 4 | 4.1× | 100% ans · 1.2h | [1618159](https://support.mozilla.org/questions/1618159 "Error on login to server") [1618251](https://support.mozilla.org/questions/1618251 "Ogni volta che apro Thunderbird con più finestre aperte, si blocca con il menu v") [1618320](https://support.mozilla.org/questions/1618320 "Reordering accounts in left pane; non-GUI method feasible?") [1618325](https://support.mozilla.org/questions/1618325 "New Outlook.com account – SMTP OAuth2 fails with “SmtpClientAuthentication is di") |
| ↗ spreading | 2026-11-05 | v159 × m:gmail | 4 | 3.1× | 75% ans · 8.4h | [1616042](https://support.mozilla.org/questions/1616042 "How do I unsync my old email account that no longer exists from Thunderbird?") [1616054](https://support.mozilla.org/questions/1616054 "About the Gmail Data Transfer to Thunderbird") [1616142](https://support.mozilla.org/questions/1616142 "Google Caldav: Microsoft meeting notices stored locally but not on Google calend") [1616165](https://support.mozilla.org/questions/1616165 "One email account will not open.") |

### Cause-level surges — provider / protocol / AV / feature (any version)

Version-agnostic (a provider outage spans versions), vs a trailing-month baseline.

| Cause | Qs | Served | vs baseline | Rise | Example questions |
|:--|--:|:--|--:|:--|:--|
| m:thundermail | 8 | 75% ans · 8.9h | 2.5 | 3.2× | [1615316](https://support.mozilla.org/questions/1615316 "Folders disappear (bug2087454)") [1616030](https://support.mozilla.org/questions/1616030 "How to add an additional e-dress to my Thundermail account.") [1616772](https://support.mozilla.org/questions/1616772 "Thunderbird / Thundermail") [1618251](https://support.mozilla.org/questions/1618251 "Ogni volta che apro Thunderbird con più finestre aperte, si blocca con il menu v") [1618778](https://support.mozilla.org/questions/1618778 "I installed Thunderbird without Thundermail account. Now I'm locked out of my em") +3 |

## What moved

### Cause clusters (provider / protocol / AV / feature)

| Cause clusters (provider / protocol / AV / feature) | October 2026 | November 2026 | Change |
|:--|--:|--:|:--|
| feat:attachments | 107 | 11 | ▼ -96 (-90%) |
| m:yahooemail | 53 | 28 | ▼ -25 (-47%) |
| m:att | 28 | 5 | ▼ -23 (-82%) |
| m:spectrum | 8 | 29 | ▲ +21 |
| proto:smtp | 36 | 51 | ▲ +15 (+42%) |
| proto:pop | 55 | 41 | ▼ -14 (-25%) |
| proto:oauth | 32 | 18 | ▼ -14 (-44%) |
| feat:addressbook | 23 | 11 | ▼ -12 (-52%) |

### 🆕 New cause clusters (first appearance ever)

_None — every cause cluster in November 2026 has appeared in a prior month._

### Release adoption (version mix)

| Release adoption (version mix) | October 2026 | November 2026 | Change |
|:--|--:|--:|:--|
| v153 | 251 | 189 | ▼ -62 (-25%) |
| v157 | 262 | 4 | ▼ -258 (-98%) |
| v159 | 48 | 158 | ▲ +110 (+229%) |
| v158 | 169 | 16 | ▼ -153 (-91%) |
| v160 | 2 | 158 | ▲ +156 |
| v140 | 43 | 34 | ▼ -9 (-21%) |

### Operating-system mix

| Operating-system mix | October 2026 | November 2026 | Change |
|:--|--:|--:|:--|
| os:windows | 848 | 645 | ▼ -203 (-24%) |
| os:linux | 83 | 68 | ▼ -15 (-18%) |
| os:macos | 66 | 64 | ▼ -2 (-3%) |
| os:android | 8 | 9 | ▲ +1 |
| os:other | 9 | 3 | ▼ -6 |

### Topic mix

| Topic mix | October 2026 | November 2026 | Change |
|:--|--:|--:|:--|
| send-and-receive-email | 246 | 194 | ▼ -52 (-21%) |
| attachments | 183 | 12 | ▼ -171 (-93%) |
| email-and-messaging | 88 | 80 | ▼ -8 (-9%) |
| customization | 90 | 56 | ▼ -34 (-38%) |
| account-management | 38 | 75 | ▲ +37 (+97%) |
| connectivity | 39 | 58 | ▲ +19 (+49%) |

---

_Prototype engineering month-over-month summary · from SUMO Spike Detector feature tables + spike detectors · November 2026 vs October 2026._

_Last updated: 2026-12-02 08:07 UTC_
