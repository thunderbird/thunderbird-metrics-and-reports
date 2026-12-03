---
layout: base
title: Desktop LLM Insights — November 2026
---

# Thunderbird Desktop — LLM Insights (Engineering)

## November 2026 against October 2026

## TL;DR: the five issues to look at first {#tldr}

| # | Issue | October 2026 | November 2026 | Severity | Resolved | Known status |
|--:|:--|--:|--:|--:|--:|:--|
| [1](#issue-1) | [Cannot receive mail / no new messages arriving (generic)](#issue-1) | 19 | 35 | 4.0 | 63% | — |
| [2](#issue-2) | [Account setup wizard/Account Hub failures with correct credentials](#issue-2) | 24 | 34 | 3.7 | 59% | — |
| [3](#issue-3) | [Mail problem that cannot be diagnosed without troubleshooting tools (m:spectrum)](#issue-3) | 1 | 16 | 4.6 | 69% | A recurring problem with no fix in sight. [More](#issue-3). |
| [4](#issue-4) | [Mail problem that cannot be diagnosed without troubleshooting tools (m:gmail)](#issue-4) | 29 | 23 | 4.2 | 30% (below 50%) | Same as [issue 3](#issue-3). |
| [5](#issue-5) | [POP3 download stalls/timeouts and duplicate downloads](#issue-5) | 7 | 14 | 4.1 | 21% (below 50%) | — |

Each number links to the same issue in [Issues to investigate](#issues-to-investigate) below, which carries the reason, what to look at, and the example questions.

Claude read every support question of both months. For each question it named the concrete problem, guessed a root cause and rated how much the problem hurts the user. It also read the answers: the follow-ups from the person who asked, the accepted solution, and the replies from trusted contributors.

Python did the counting and the ranking. Claude grouped the named problems and wrote the prose. Read this page as a pointer for triage, not as proof.

<details markdown="1">
<summary>Glossary</summary>

| Term | Meaning |
|:--|:--|
| question | One post by a user on the Thunderbird support site. |
| cluster | A group of questions that describe the same concrete problem. Claude reads each question and names the problem, and questions with the same named problem form one cluster. |
| new cluster | A cluster with no questions in the previous month. |
| severity | How much the problem hurts the user, from 1 (cosmetic or a how-to) to 5 (data loss or no mail at all). Claude rates each question. |
| resolved | The question has an accepted solution, or a trusted contributor gave the last answer. |
| unanswered | Nobody except the person who asked has replied. |
| rank | A Python score, not a Claude opinion. It weights new clusters, badly served clusters, severity and volume, in that order. |
| SUMO Spike Detector signal | A spike that the SUMO Spike Detector, a separate tool with no AI, found for a mail host, antivirus, protocol or feature tag that this issue's questions carry. |

</details>

## Headline

| | October 2026 | November 2026 | Change |
|:--|--:|--:|:--|
| Support questions (load) | 1030 | 801 | ▼ -229 (-22%) |
| Distinct issue clusters | 138 | 138 | ▬ 0 |
| New issue clusters this month | — | 0 | |

Volume fell by a fifth, but POP3 and Gmail users still leave without a working fix.

Support questions dropped from 1030 in October to 801 in November. One category caused most of that fall. Attachment questions went from 190 to 12. No new issue clusters appeared this month. Send and receive questions still grew, from 160 to 176.

The worst user pain sits in three places. POP3 stalls and duplicate downloads resolved only 21 percent of the time. Resolved means the user reported a working fix. Gmail problems that need log files resolved 30 percent of the time, with 35 percent never answered. Missing messages in folders resolved 44 percent, with 33 percent never answered. These three leave users stuck.

The fastest growth points at one provider. Undiagnosable mail problems tied to Spectrum went from 1 to 15 questions, at mean severity 4.6 out of 5. A separate Spectrum connection and SMTP outage cluster doubled to 12. A server-side change at Spectrum, Charter and Time Warner Cable is the likely cause. Engineering should consider looking at this pair together.

This signal comes from a language model reading free-text support posts. Treat it as a triage pointer, not as proof.

## Issues to investigate {#issues-to-investigate}

The order comes from a Python score. It weights new clusters, badly served clusters, severity and volume, in that order. Resolved means the question has an accepted solution, or a trusted contributor gave the last answer. A resolved figure under 50% is marked.

### 1. Cannot receive mail / no new messages arriving (generic) {#issue-1}

| Cluster | October 2026 | November 2026 | Change | Sev (≥4) | Resolved | Unanswered |
|:--|--:|--:|:--|:--|:--|--:|
| Cannot receive mail / no new messages arriving (generic) (send-receive) | 19 | 35 | ▲ +16 (+84%) | 4.0 (26) | 63% | 11% |

- Why it matters: Generic reports of no new mail arriving nearly doubled, from 19 to 35, at mean severity 4.0.
- What to look at: Engineering should consider looking at recent changes to IMAP and POP folder polling in the current release.
- Example questions: [1615420](https://support.mozilla.org/questions/1615420 "I do not receive mails since 2 days") [1619594](https://support.mozilla.org/questions/1619594 "I cannot get Thunderbird to download email on my windows 10 laptop.") [1617595](https://support.mozilla.org/questions/1617595 "My Thunderbird email is not updating the inbox and it is not delivering any conf") [1619132](https://support.mozilla.org/questions/1619132 "Im Posteingamg sind alle E-mails weg, es kommen auch keine neuen E-mails mrhr an") [1617116](https://support.mozilla.org/questions/1617116 "A timeout in the connection to the server means that I can neither receive nor s") +1

### 2. Account setup wizard/Account Hub failures with correct credentials {#issue-2}

| Cluster | October 2026 | November 2026 | Change | Sev (≥4) | Resolved | Unanswered |
|:--|--:|--:|:--|:--|:--|--:|
| Account setup wizard/Account Hub failures with correct credentials (account-login) | 24 | 34 | ▲ +10 (+42%) | 3.7 (24) | 59% | 18% |

- Why it matters: Account setup fails for 34 users who enter correct credentials, and 18 percent of those posts get no reply.
- What to look at: Engineering should consider looking at autoconfig server lookup and OAuth sign-in handling inside the new Account Hub setup screen.
- Example questions: [1617543](https://support.mozilla.org/questions/1617543 "How to remedy dysfunctional domain name accounts in Thunderbird") [1617717](https://support.mozilla.org/questions/1617717 "I cannot send (or receive) email.  Password will not work for connecting to cent") [1615487](https://support.mozilla.org/questions/1615487 "nereagujete při přihlášení na mé heslo emailu") [1618456](https://support.mozilla.org/questions/1618456 "thunderbird mail works on my mobile and laptop but I can't get it to work on a n") [1620348](https://support.mozilla.org/questions/1620348 "How to stop Tbird imapping and start it popping only?") +1

<a id="p1-m-spectrum"></a>

### 3. Mail problem that cannot be diagnosed without troubleshooting tools (m:spectrum) {#issue-3}

| Cluster | October 2026 | November 2026 | Change | Sev (≥4) | Resolved | Unanswered |
|:--|--:|--:|:--|:--|:--|--:|
| Mail problem that cannot be diagnosed without troubleshooting tools (m:spectrum) (send-receive) | 1 | 16 | ▲ +15 | 4.6 (15) | 69% | 6% |

- Known status: A recurring problem with no fix in sight. These users give too few details to find the cause, which can be antivirus, the network, an add-on, POP3, a Thunderbird bug or the provider. Thunderbird has no self-diagnosis or repair tools that would collect those details for them.
- SUMO Spike Detector signal: `m:spectrum`, weekly spike in the week of 2026-11-16: 11 questions against a baseline of 2.0. 16 of this issue's 16 questions carry the tag. [explore ↗](../../../PROJECT1/REPORTS/desktop/explorer.html#grain=weekly&cause=m:spectrum&period=2026-11-16)
- Why it matters: Spectrum mail problems that need log files jumped from 1 to 15, at the highest mean severity of 4.6.
- What to look at: Engineering should consider looking at connection logs from Spectrum users, checking server certificates and authentication methods against last month.
- Example questions: [1616383](https://support.mozilla.org/questions/1616383 "Not able to send mail") [1616559](https://support.mozilla.org/questions/1616559 "ACCESS TO INCOMING SERVER FAILED") [1617962](https://support.mozilla.org/questions/1617962 "Cannot send email from T-bird; get an outgoing server port error. This is a rece") [1618112](https://support.mozilla.org/questions/1618112 "Can't send emails since about Nov 1") [1618127](https://support.mozilla.org/questions/1618127 "Thunderbird --- connection to server mail.twc.com was reset") +1

<a id="p1-m-gmail"></a>

### 4. Mail problem that cannot be diagnosed without troubleshooting tools (m:gmail) {#issue-4}

| Cluster | October 2026 | November 2026 | Change | Sev (≥4) | Resolved | Unanswered |
|:--|--:|--:|:--|:--|:--|--:|
| Mail problem that cannot be diagnosed without troubleshooting tools (m:gmail) (send-receive) | 29 | 23 | ▼ -6 (-21%) | 4.2 (18) | 30% (below 50%) | 35% |

- Known status: Same as [issue 3](#issue-3).
- SUMO Spike Detector signal: `v153 × m:gmail`, daily spike on 2026-11-10: 5 questions, 6.0 times the expected 0.8. 23 of this issue's 23 questions carry the tag. [explore ↗](../../../PROJECT1/REPORTS/desktop/explorer.html#grain=daily&version=153&cause=m:gmail&period=2026-11-10)
- Why it matters: Gmail users are served worst by reply rate, with 35 percent of questions unanswered and only 30 percent resolved.
- What to look at: Engineering should consider looking at OAuth token refresh failures and at shipping a one-click log collector for Gmail accounts.
- Example questions: [1620705](https://support.mozilla.org/questions/1620705 "Folders disappeared after your update") [1619509](https://support.mozilla.org/questions/1619509 "Non riesco più a scaricare le mail su gmail") [1620362](https://support.mozilla.org/questions/1620362 "Yesterday all my gmail accounts (POP) on thunderbird hang and timeout when tryin") [1617168](https://support.mozilla.org/questions/1617168 "email scomparse") [1617219](https://support.mozilla.org/questions/1617219 "missing emails") +1

### 5. POP3 download stalls/timeouts and duplicate downloads {#issue-5}

| Cluster | October 2026 | November 2026 | Change | Sev (≥4) | Resolved | Unanswered |
|:--|--:|--:|:--|:--|:--|--:|
| POP3 download stalls/timeouts and duplicate downloads (send-receive) | 7 | 14 | ▲ +7 | 4.1 (12) | 21% (below 50%) | 14% |

- Why it matters: POP3 download stalls resolved only 21 percent of the time, the lowest figure in the list, and doubled to 14 questions.
- What to look at: Engineering should consider looking at UIDL tracking for leave-on-server accounts and at socket timeout and retry behaviour.
- Example questions: [1616323](https://support.mozilla.org/questions/1616323 "Kan geen mail dturen/ontvangen, programma zegt ``herinitialiseren`` (ook de pop ") [1616770](https://support.mozilla.org/questions/1616770 "PCのSSDを新たに変更し、ThunderbirdをDL、インストールしたが、「サーバーの認証エラー」でメールができない") [1618748](https://support.mozilla.org/questions/1618748 "Juno email - can send but cannot receive emails") [1618913](https://support.mozilla.org/questions/1618913 "Certain emails cause pop download to fail. (bug2080830)") [1619635](https://support.mozilla.org/questions/1619635 "Connection at my thunderbird mail box") +1

### 6. Messages missing from folders / folder view empty {#issue-6}

| Cluster | October 2026 | November 2026 | Change | Sev (≥4) | Resolved | Unanswered |
|:--|--:|--:|:--|:--|:--|--:|
| Messages missing from folders / folder view empty (search-folders) | 11 | 18 | ▲ +7 (+64%) | 3.7 (10) | 44% (below 50%) | 33% |

- Why it matters: Users lost sight of mail in folders in 18 cases, and a third of those questions drew no answer.
- What to look at: Engineering should consider looking at IMAP folder cache files and the global message index for corruption after update.
- Example questions: [1615480](https://support.mozilla.org/questions/1615480 "where are my incoming mails from tiscali?") [1619170](https://support.mozilla.org/questions/1619170 "Emails missing in display but can be found on search") [1616097](https://support.mozilla.org/questions/1616097 "Thunderbird ha perso le mie cartelle di posta elettronica") [1616112](https://support.mozilla.org/questions/1616112 "missing local foolders") [1617841](https://support.mozilla.org/questions/1617841 "Emails have disappeared!") +1

### 7. Forgotten account/master password recovery {#issue-7}

| Cluster | October 2026 | November 2026 | Change | Sev (≥4) | Resolved | Unanswered |
|:--|--:|--:|:--|:--|:--|--:|
| Forgotten account/master password recovery (account-login) | 13 | 24 | ▲ +11 (+85%) | 2.7 (6) | 79% | 8% |

- Why it matters: Forgotten password requests rose to 24, but 79 percent resolve and severity stays low at 2.7.
- What to look at: Engineering should consider looking at clearer in-product wording about master password recovery, and otherwise rank this below the other items.
- Example questions: [1615408](https://support.mozilla.org/questions/1615408 "I need a Mozilla Thunderbird password") [1620783](https://support.mozilla.org/questions/1620783 "lost my thunderbird and password does not work") [1620178](https://support.mozilla.org/questions/1620178 "Urgent – Thunderbird keeps requesting Primary Password") [1615945](https://support.mozilla.org/questions/1615945 "mot de passe non reconnu") [1619873](https://support.mozilla.org/questions/1619873 "Thunderbird works at home, but not at work.") +1

### 8. Profile not loaded / new empty profile after update, accounts and mail missing {#issue-8}

| Cluster | October 2026 | November 2026 | Change | Sev (≥4) | Resolved | Unanswered |
|:--|--:|--:|:--|:--|:--|--:|
| Profile not loaded / new empty profile after update, accounts and mail missing (migration-import) | 9 | 15 | ▲ +6 | 4.6 (15) | 73% | 7% |

- Why it matters: Fifteen users started in an empty profile after an update, losing accounts and mail, at mean severity 4.6.
- What to look at: Engineering should consider looking at how the updater reads profiles.ini and picks the profile directory across install paths.
- Example questions: [1615841](https://support.mozilla.org/questions/1615841 "Thunderbird resets and redownloads all my emails everytime I open the program") [1616090](https://support.mozilla.org/questions/1616090 "se me ha perdido el perfil de thunderbird") [1617705](https://support.mozilla.org/questions/1617705 "Na de update van Thunderbird vandaag zijn al mijn gegevens verdwenen") [1618996](https://support.mozilla.org/questions/1618996 "Closed the computer last night and all was well, this morning everything is gone") [1619044](https://support.mozilla.org/questions/1619044 "Downgraded from Thunderbird 160 (64-bit) release to 153.7.0esr (64-bit). Backed ") +1

<a id="p1-proto-smtp"></a>

### 9. SMTP sending authentication/relay rejection {#issue-9}

| Cluster | October 2026 | November 2026 | Change | Sev (≥4) | Resolved | Unanswered |
|:--|--:|--:|:--|:--|:--|--:|
| SMTP sending authentication/relay rejection (send-receive) | 21 | 22 | ▲ +1 (+5%) | 4.0 (18) | 68% | 5% |

- SUMO Spike Detector signal: `v153 × proto:smtp`, daily spike on 2026-11-15: 4 questions, 7.1 times the expected 0.6. 7 of this issue's 22 questions carry the tag. [explore ↗](../../../PROJECT1/REPORTS/desktop/explorer.html#grain=daily&version=153&cause=proto:smtp&period=2026-11-15)
- Why it matters: SMTP relay rejections hold flat at 22 questions with 68 percent resolved, so the load is handled.
- What to look at: Engineering should consider looking at mapping server rejection codes to plain error text, which will cut repeat posts.
- Example questions: [1615428](https://support.mozilla.org/questions/1615428 "Kan geen email verzenden, wel ontvangen") [1616331](https://support.mozilla.org/questions/1616331 "Cannot send outgoing mail, cannot connect to outgoing server.") [1619491](https://support.mozilla.org/questions/1619491 "waarom kan ik geen mails meer versturen") [1615751](https://support.mozilla.org/questions/1615751 "non riesco più ad inviare ne ricevere posta, non è un problema di linea") [1617945](https://support.mozilla.org/questions/1617945 "OTENET (Greece) POP3 account receives mail fine, but outgoing smtp.otenet.gr fai") +1

### 10. Thunderbird will not launch / 'already running' lingering process {#issue-10}

| Cluster | October 2026 | November 2026 | Change | Sev (≥4) | Resolved | Unanswered |
|:--|--:|--:|:--|:--|:--|--:|
| Thunderbird will not launch / 'already running' lingering process (performance-crash) | 5 | 13 | ▲ +8 | 4.4 (13) | 77% | 23% |

- Why it matters: Launch failures from a lingering background process rose from 5 to 13, and 23 percent went unanswered.
- What to look at: Engineering should consider looking at the shutdown path that leaves the process alive and holds the profile lock file.
- Example questions: [1615338](https://support.mozilla.org/questions/1615338 "Mozilla thunderbird reageert niet bij opstarten") [1617573](https://support.mozilla.org/questions/1617573 "Cannot reinstall Thunderbird") [1617600](https://support.mozilla.org/questions/1617600 "I had an update on my pc how getmessage: : couldn't load XPCOM.＂ WORKS ON MY MOB") [1618519](https://support.mozilla.org/questions/1618519 "When I click on the Thunderbird icon on my computer, a notice comes up that says") [1619057](https://support.mozilla.org/questions/1619057 "How can I fix ＂race condition detected＂?") +1

### 11. Global search / Search Messages dialog broken (TB160 add-on conflict) {#issue-11}

| Cluster | October 2026 | November 2026 | Change | Sev (≥4) | Resolved | Unanswered |
|:--|--:|--:|:--|:--|:--|--:|
| Global search / Search Messages dialog broken (TB160 add-on conflict) (search-folders) | 4 | 13 | ▲ +9 | 3.1 (5) | 54% | 0% |

- Known status: Fixed for Thunderbird 162 (Bugzilla [2093282](https://bugzilla.mozilla.org/show_bug.cgi?id=2093282)), in beta 162.0b3 on 2026-12-01 but in no release yet. It is expected in Thunderbird 162.0 on about 2026-12-08, the release date of Firefox 162. Thunderbird 160 and 161 are affected, and ESR 153 is not. The Search Messages dialog breaks when an add-on adds a column to the message list, for example Show InOut, CardBook or QNote. The bug cites [1617896](https://support.mozilla.org/questions/1617896).
- Why it matters: Spectrum connection and SMTP outage reports more than doubled to 12, matching the pattern in rank 3.
- What to look at: Engineering should consider looking at this cluster alongside rank 3 and opening contact with the Spectrum mail operations team.
- Example questions: [1617427](https://support.mozilla.org/questions/1617427 "filtro non funzionante, mail mancanti e blocchi") [1617896](https://support.mozilla.org/questions/1617896 "Search Messages function seems to be broken on TB 160.0 (Meadow)") [1619548](https://support.mozilla.org/questions/1619548 "After update I am facing issue with search. it malfunctioning and not working.") [1620419](https://support.mozilla.org/questions/1620419 "Find message no longer works properly") [1620562](https://support.mozilla.org/questions/1620562 "TB will no longer search messages") +1

<a id="p1-feat-import-export"></a>

### 12. Profile/mail migration to a new computer {#issue-12}

| Cluster | October 2026 | November 2026 | Change | Sev (≥4) | Resolved | Unanswered |
|:--|--:|--:|:--|:--|:--|--:|
| Profile/mail migration to a new computer (migration-import) | 21 | 26 | ▲ +5 (+24%) | 3.0 (7) | 88% | 0% |

- SUMO Spike Detector signal: `v159 × feat:import_export`, weekly spike in the week of 2026-11-09: 4 questions, 3.3 times the expected 1.2. 7 of this issue's 26 questions carry the tag. [explore ↗](../../../PROJECT1/REPORTS/desktop/explorer.html#grain=weekly&version=159&cause=feat:import_export&period=2026-11-09)
- Why it matters: The Search Messages dialog broke for 13 users after version 160, apparently through an add-on conflict.
- What to look at: Engineering should consider looking at which add-on interface changed in version 160 and whether the search dialog can fail safely instead.
- Example questions: [1617385](https://support.mozilla.org/questions/1617385 "Why my email have disappear?") [1615534](https://support.mozilla.org/questions/1615534 "Lost adressbook") [1620729](https://support.mozilla.org/questions/1620729 "Unsuccessful in transfer the account to a new computer") [1616089](https://support.mozilla.org/questions/1616089 "I just transferred Thunderbird to new laptop. emails are still there but not con") [1619610](https://support.mozilla.org/questions/1619610 "Récupération archives") +1

## Seen by one side only {#seen-by-one-side-only}

The SUMO Spike Detector is a separate tool with no AI. It flags a spike when a mail host, antivirus, protocol or feature tag rises well above its usual level. Where a spike and an issue on this page share questions, the issue carries a SUMO Spike Detector signal line. The [SUMO Spike Detector executive summary for November 2026](../../../PROJECT1/REPORTS/desktop/2026-11-exec-summary.html) has the numbers.

Spikes from the SUMO Spike Detector that have no issue on this page. Their questions are too few, or they spread over clusters below the featured list:

- `v159 × feat:calendar`, daily spike on 2026-11-01: 4 questions, 9.0 times the expected 0.4
- `v158 × proto:oauth`, weekly spike in the week of 2026-10-26: 5 questions, 7.1 times the expected 0.7
- `v160 × proto:imap`, daily spike on 2026-11-21: 4 questions, 6.5 times the expected 0.6
- `v160 × m:comcast`, weekly spike in the week of 2026-11-16: 4 questions, 3.7 times the expected 1.1
- `m:thundermail`, monthly spike in November 2026: 8 questions against a baseline of 2.5

Issues with 10 or more questions and no SUMO Spike Detector spike. No spiking tag covers a quarter of their questions, so the SUMO Spike Detector does not flag them:

- [Issue 1](#issue-1), Cannot receive mail / no new messages arriving (generic), 35 questions
- [Issue 2](#issue-2), Account setup wizard/Account Hub failures with correct credentials, 34 questions
- [Issue 5](#issue-5), POP3 download stalls/timeouts and duplicate downloads, 14 questions
- [Issue 6](#issue-6), Messages missing from folders / folder view empty, 18 questions
- [Issue 7](#issue-7), Forgotten account/master password recovery, 24 questions
- [Issue 8](#issue-8), Profile not loaded / new empty profile after update, accounts and mail missing, 15 questions
- [Issue 10](#issue-10), Thunderbird will not launch / 'already running' lingering process, 13 questions
- [Issue 11](#issue-11), Global search / Search Messages dialog broken (TB160 add-on conflict), 13 questions

## Category mix, month over month

| Category | October 2026 | November 2026 | Change |
|:--|--:|--:|:--|
| send-receive | 160 | 176 | ▲ +16 (+10%) |
| account-login | 135 | 133 | ▼ -2 (-1%) |
| ui-ux | 111 | 95 | ▼ -16 (-14%) |
| search-folders | 55 | 64 | ▲ +9 (+16%) |
| other | 54 | 61 | ▲ +7 (+13%) |
| migration-import | 43 | 58 | ▲ +15 (+35%) |
| settings-config | 70 | 55 | ▼ -15 (-21%) |
| performance-crash | 46 | 44 | ▼ -2 (-4%) |
| sync-oauth | 50 | 39 | ▼ -11 (-22%) |
| calendar-tasks | 37 | 26 | ▼ -11 (-30%) |
| spam-filters | 28 | 14 | ▼ -14 (-50%) |
| addons-extensions | 20 | 12 | ▼ -8 (-40%) |
| encryption-security | 31 | 12 | ▼ -19 (-61%) |
| attachments | 190 | 12 | ▼ -178 (-94%) |

---

This is a prototype. Claude claude-opus-5 wrote the labels for each question, and this run reused the cached LLM output and cost $0.00 (the full cost is in `LLM_INSIGHTS/COSTS.md`). The page covers November 2026 against October 2026. Facts the corpus cannot know, such as a shipped fix, come from `LLM_INSIGHTS/known-status.csv` and appear as Known status.

Last updated: 2026-12-03 04:03 UTC
