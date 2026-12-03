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
| [3](#issue-3) | [Mail problem that cannot be diagnosed without troubleshooting tools (m:spectrum)](#issue-3) | 1 | 16 | 4.6 | 69% | A recurring problem with no fix in sight. [More](#issue-3). Reviewer: Users on Quad9 DNS cannot reach mail.twc.com. Another DNS, such as Cloudflare or Google, fixes it. |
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

Mail intake is the pain point: Spectrum breakage jumped 1 to 16 and POP3 stalls resolve only 21 percent of the time

Total support questions fell from 1030 in October to 801 in November. No new issue clusters appeared. The drop is driven almost entirely by attachments, which collapsed from 190 questions to 12. Send-receive moved the other way, rising from 160 to 176, and migration-import rose from 43 to 58.

The worst-served users are the ones who cannot pull their mail down. POP3 is the older protocol that downloads mail to one computer. POP3 stalls, timeouts and duplicate downloads doubled to 14 questions and resolve at 21 percent (rank 5). Gmail problems that need log files to diagnose resolve at 30 percent, and 35 percent of them get no reply at all (rank 4). Missing messages in folders sit at 44 percent resolved and 33 percent unanswered (rank 6).

Two clusters grew fast and hurt badly. Mail breakage on Spectrum, a United States internet provider, went from 1 question to 16 with a mean severity of 4.6 out of 5 (rank 3). Thunderbird refusing to launch because an old process lingers went from 5 to 13, severity 4.4 (rank 10). Empty profiles after an update also grew to 15 at severity 4.6 (rank 8). A profile holds all accounts and stored mail, so users see everything vanish.

This signal comes from a language model reading free-text support questions. Treat it as a place to start digging, not as proof of a bug.

## Issues to investigate {#issues-to-investigate}

The order comes from a Python score. It weights new clusters, badly served clusters, severity and volume, in that order. Resolved means the question has an accepted solution, or a trusted contributor gave the last answer. A resolved figure under 50% is marked.

### 1. Cannot receive mail / no new messages arriving (generic) {#issue-1}

| Cluster | October 2026 | November 2026 | Change | Sev (≥4) | Resolved | Unanswered |
|:--|--:|--:|:--|:--|:--|--:|
| Cannot receive mail / no new messages arriving (generic) (send-receive) | 19 | 35 | ▲ +16 (+84%) | 4.0 (26) | 63% | 11% |

- Why it matters: Generic reports of no incoming mail grew from 19 to 35 and carry a mean severity of 4.0, the largest single cluster this month.
- What to look at: Engineering should consider looking at whether these reports share a provider, a Thunderbird version or an IMAP connection failure mode, since the current label hides the real cause.
- Example questions: [1615420](https://support.mozilla.org/questions/1615420 "I do not receive mails since 2 days") [1619594](https://support.mozilla.org/questions/1619594 "I cannot get Thunderbird to download email on my windows 10 laptop.") [1617595](https://support.mozilla.org/questions/1617595 "My Thunderbird email is not updating the inbox and it is not delivering any conf") [1619132](https://support.mozilla.org/questions/1619132 "Im Posteingamg sind alle E-mails weg, es kommen auch keine neuen E-mails mrhr an") [1617116](https://support.mozilla.org/questions/1617116 "A timeout in the connection to the server means that I can neither receive nor s") +1

### 2. Account setup wizard/Account Hub failures with correct credentials {#issue-2}

| Cluster | October 2026 | November 2026 | Change | Sev (≥4) | Resolved | Unanswered |
|:--|--:|--:|:--|:--|:--|--:|
| Account setup wizard/Account Hub failures with correct credentials (account-login) | 24 | 34 | ▲ +10 (+42%) | 3.7 (24) | 59% | 18% |

- Why it matters: Account setup fails for 34 users who enter correct credentials, and 18 percent of those questions get no answer.
- What to look at: Engineering should consider looking at Account Hub autoconfiguration, meaning the step that guesses server settings, and at the error text it shows when the guess is wrong.
- Example questions: [1617543](https://support.mozilla.org/questions/1617543 "How to remedy dysfunctional domain name accounts in Thunderbird") [1617717](https://support.mozilla.org/questions/1617717 "I cannot send (or receive) email.  Password will not work for connecting to cent") [1615487](https://support.mozilla.org/questions/1615487 "nereagujete při přihlášení na mé heslo emailu") [1618456](https://support.mozilla.org/questions/1618456 "thunderbird mail works on my mobile and laptop but I can't get it to work on a n") [1620348](https://support.mozilla.org/questions/1620348 "How to stop Tbird imapping and start it popping only?") +1

<a id="p1-m-spectrum"></a>

### 3. Mail problem that cannot be diagnosed without troubleshooting tools (m:spectrum) {#issue-3}

| Cluster | October 2026 | November 2026 | Change | Sev (≥4) | Resolved | Unanswered |
|:--|--:|--:|:--|:--|:--|--:|
| Mail problem that cannot be diagnosed without troubleshooting tools (m:spectrum) (send-receive) | 1 | 16 | ▲ +15 | 4.6 (15) | 69% | 6% |

- Known status: A recurring problem with no fix in sight. These users give too few details to find the cause, which can be antivirus, the network, an add-on, POP3, a Thunderbird bug or the provider. Thunderbird has no self-diagnosis or repair tools that would collect those details for them.
- Reviewer note: Roland Tanglao: If a Thunderbird Desktop user uses Quad9 for DNS, mail.twc.com does not resolve, so Thunderbird cannot connect to their Spectrum mail account. This was still not fixed on 2026-12-02 (Pacific time). Quad9's DNS servers (9.9.9.9 and 9.9.9.10) return "SERVFAIL" for mail.twc.com, so Thunderbird cannot find the Spectrum mail server's address and the connection fails. Webmail still works. Cloudflare and Google DNS return the correct address (47.43.26.4), so switching DNS fixes it. The problem started around 2026-11-03. Quad9 is a free public DNS service run by the Quad9 Foundation, a Swiss non-profit. Quad9 estimates that it has more than 100 million users a day ([interview](https://commongoodcyber.org/news/interview-john-todd-quad9/)). Source: a [Reddit post](https://www.reddit.com/r/Spectrum/comments/1xrvnuz/) and a DNS test on 2026-12-02 (Pacific time). A second, separate problem: connections to mail.twc.com on port 993 failed 5 to 8 times out of 10 from about September, worked again around 2026-11-23 and failed again on 2026-11-30, while mail.spectrum.net worked ([Spectrum Community thread](https://community.spectrum.net/discussion/180125/intermittent-imap-connection-failures-to-mail-twc-com-on-port-993)). An earlier Spectrum incident started on 2026-08-21 ([incident page](https://thunderbird.github.io/thunderbird-metrics-and-reports/PROJECT1/validation/incident-spectrum-2026-08.html)).
- SUMO Spike Detector signal: `m:spectrum`, weekly spike in the week of 2026-11-16: 11 questions against a baseline of 2.0. 16 of this issue's 16 questions carry the tag. [explore ↗](../../../PROJECT1/REPORTS/desktop/explorer.html#grain=weekly&cause=m:spectrum&period=2026-11-16)
- Why it matters: Spectrum mail breakage went from 1 question to 16 at severity 4.6, which points at a provider-side change that Thunderbird does not handle.
- What to look at: Engineering should consider looking at recent Spectrum server or authentication changes and at what diagnostic output Thunderbird gives users in this case.
- Example questions: [1616383](https://support.mozilla.org/questions/1616383 "Not able to send mail") [1616559](https://support.mozilla.org/questions/1616559 "ACCESS TO INCOMING SERVER FAILED") [1617962](https://support.mozilla.org/questions/1617962 "Cannot send email from T-bird; get an outgoing server port error. This is a rece") [1618112](https://support.mozilla.org/questions/1618112 "Can't send emails since about Nov 1") [1618127](https://support.mozilla.org/questions/1618127 "Thunderbird --- connection to server mail.twc.com was reset") +1

<a id="p1-m-gmail"></a>

### 4. Mail problem that cannot be diagnosed without troubleshooting tools (m:gmail) {#issue-4}

| Cluster | October 2026 | November 2026 | Change | Sev (≥4) | Resolved | Unanswered |
|:--|--:|--:|:--|:--|:--|--:|
| Mail problem that cannot be diagnosed without troubleshooting tools (m:gmail) (send-receive) | 29 | 23 | ▼ -6 (-21%) | 4.2 (18) | 30% (below 50%) | 35% |

- Known status: Same as [issue 3](#issue-3).
- SUMO Spike Detector signal: `v153 × m:gmail`, daily spike on 2026-11-10: 5 questions, 6.0 times the expected 0.8. 23 of this issue's 23 questions carry the tag. [explore ↗](../../../PROJECT1/REPORTS/desktop/explorer.html#grain=daily&version=153&cause=m:gmail&period=2026-11-10)
- Why it matters: Gmail problems resolve only 30 percent of the time and 35 percent go unanswered, the worst answer rate in the list.
- What to look at: Engineering should consider looking at making Gmail connection logs easy for a user to capture and attach, so helpers can diagnose without guesswork.
- Example questions: [1620705](https://support.mozilla.org/questions/1620705 "Folders disappeared after your update") [1619509](https://support.mozilla.org/questions/1619509 "Non riesco più a scaricare le mail su gmail") [1620362](https://support.mozilla.org/questions/1620362 "Yesterday all my gmail accounts (POP) on thunderbird hang and timeout when tryin") [1617168](https://support.mozilla.org/questions/1617168 "email scomparse") [1617219](https://support.mozilla.org/questions/1617219 "missing emails") +1

### 5. POP3 download stalls/timeouts and duplicate downloads {#issue-5}

| Cluster | October 2026 | November 2026 | Change | Sev (≥4) | Resolved | Unanswered |
|:--|--:|--:|:--|:--|:--|--:|
| POP3 download stalls/timeouts and duplicate downloads (send-receive) | 7 | 14 | ▲ +7 | 4.1 (12) | 21% (below 50%) | 14% |

- Why it matters: POP3 stalls doubled to 14 questions and resolve at 21 percent, so most of these users leave without a fix.
- What to look at: Engineering should consider looking at POP3 timeout handling and at the message-ID tracking that normally prevents the same mail downloading twice.
- Example questions: [1616323](https://support.mozilla.org/questions/1616323 "Kan geen mail dturen/ontvangen, programma zegt ``herinitialiseren`` (ook de pop ") [1616770](https://support.mozilla.org/questions/1616770 "PCのSSDを新たに変更し、ThunderbirdをDL、インストールしたが、「サーバーの認証エラー」でメールができない") [1618748](https://support.mozilla.org/questions/1618748 "Juno email - can send but cannot receive emails") [1618913](https://support.mozilla.org/questions/1618913 "Certain emails cause pop download to fail. (bug2080830)") [1619635](https://support.mozilla.org/questions/1619635 "Connection at my thunderbird mail box") +1

### 6. Messages missing from folders / folder view empty {#issue-6}

| Cluster | October 2026 | November 2026 | Change | Sev (≥4) | Resolved | Unanswered |
|:--|--:|--:|:--|:--|:--|--:|
| Messages missing from folders / folder view empty (search-folders) | 11 | 18 | ▲ +7 (+64%) | 3.7 (10) | 44% (below 50%) | 33% |

- Why it matters: Eighteen users report mail missing from folders, and a third of them get no reply.
- What to look at: Engineering should consider looking at folder index corruption and at whether an update step rebuilds those indexes incorrectly.
- Example questions: [1615480](https://support.mozilla.org/questions/1615480 "where are my incoming mails from tiscali?") [1619170](https://support.mozilla.org/questions/1619170 "Emails missing in display but can be found on search") [1616097](https://support.mozilla.org/questions/1616097 "Thunderbird ha perso le mie cartelle di posta elettronica") [1616112](https://support.mozilla.org/questions/1616112 "missing local foolders") [1617841](https://support.mozilla.org/questions/1617841 "Emails have disappeared!") +1

### 7. Forgotten account/master password recovery {#issue-7}

| Cluster | October 2026 | November 2026 | Change | Sev (≥4) | Resolved | Unanswered |
|:--|--:|--:|:--|:--|:--|--:|
| Forgotten account/master password recovery (account-login) | 13 | 24 | ▲ +11 (+85%) | 2.7 (6) | 79% | 8% |

- Why it matters: Password recovery requests grew from 13 to 24, although 79 percent get resolved and severity is low at 2.7.
- What to look at: Engineering should consider looking at whether a recent change to the master password prompt pushes more users into this state.
- Example questions: [1615408](https://support.mozilla.org/questions/1615408 "I need a Mozilla Thunderbird password") [1620783](https://support.mozilla.org/questions/1620783 "lost my thunderbird and password does not work") [1620178](https://support.mozilla.org/questions/1620178 "Urgent – Thunderbird keeps requesting Primary Password") [1615945](https://support.mozilla.org/questions/1615945 "mot de passe non reconnu") [1619873](https://support.mozilla.org/questions/1619873 "Thunderbird works at home, but not at work.") +1

### 8. Profile not loaded / new empty profile after update, accounts and mail missing {#issue-8}

| Cluster | October 2026 | November 2026 | Change | Sev (≥4) | Resolved | Unanswered |
|:--|--:|--:|:--|:--|:--|--:|
| Profile not loaded / new empty profile after update, accounts and mail missing (migration-import) | 9 | 15 | ▲ +6 | 4.6 (15) | 73% | 7% |

- Why it matters: Fifteen users lose every account and all mail after an update because Thunderbird starts a fresh empty profile, at severity 4.6.
- What to look at: Engineering should consider looking at profile path detection after upgrades, especially on packaged installs such as Snap and Flatpak.
- Example questions: [1615841](https://support.mozilla.org/questions/1615841 "Thunderbird resets and redownloads all my emails everytime I open the program") [1616090](https://support.mozilla.org/questions/1616090 "se me ha perdido el perfil de thunderbird") [1617705](https://support.mozilla.org/questions/1617705 "Na de update van Thunderbird vandaag zijn al mijn gegevens verdwenen") [1618996](https://support.mozilla.org/questions/1618996 "Closed the computer last night and all was well, this morning everything is gone") [1619044](https://support.mozilla.org/questions/1619044 "Downgraded from Thunderbird 160 (64-bit) release to 153.7.0esr (64-bit). Backed ") +1

<a id="p1-proto-smtp"></a>

### 9. SMTP sending authentication/relay rejection {#issue-9}

| Cluster | October 2026 | November 2026 | Change | Sev (≥4) | Resolved | Unanswered |
|:--|--:|--:|:--|:--|:--|--:|
| SMTP sending authentication/relay rejection (send-receive) | 21 | 22 | ▲ +1 (+5%) | 4.0 (18) | 68% | 5% |

- SUMO Spike Detector signal: `v153 × proto:smtp`, daily spike on 2026-11-15: 4 questions, 7.1 times the expected 0.6. 7 of this issue's 22 questions carry the tag. [explore ↗](../../../PROJECT1/REPORTS/desktop/explorer.html#grain=daily&version=153&cause=proto:smtp&period=2026-11-15)
- Why it matters: SMTP sending rejections hold steady at 22 questions with severity 4.0, so users can read mail but not send it.
- What to look at: Engineering should consider looking at how Thunderbird surfaces the server rejection text, since a clear reason speeds up every one of these cases.
- Example questions: [1615428](https://support.mozilla.org/questions/1615428 "Kan geen email verzenden, wel ontvangen") [1616331](https://support.mozilla.org/questions/1616331 "Cannot send outgoing mail, cannot connect to outgoing server.") [1619491](https://support.mozilla.org/questions/1619491 "waarom kan ik geen mails meer versturen") [1615751](https://support.mozilla.org/questions/1615751 "non riesco più ad inviare ne ricevere posta, non è un problema di linea") [1617945](https://support.mozilla.org/questions/1617945 "OTENET (Greece) POP3 account receives mail fine, but outgoing smtp.otenet.gr fai") +1

### 10. Thunderbird will not launch / 'already running' lingering process {#issue-10}

| Cluster | October 2026 | November 2026 | Change | Sev (≥4) | Resolved | Unanswered |
|:--|--:|--:|:--|:--|:--|--:|
| Thunderbird will not launch / 'already running' lingering process (performance-crash) | 5 | 13 | ▲ +8 | 4.4 (13) | 77% | 23% |

- Why it matters: Launch failures tripled to 13 at severity 4.4, and 23 percent of those users get no answer.
- What to look at: Engineering should consider looking at profile lock cleanup when Thunderbird exits badly, which is the usual cause of the already running message.
- Example questions: [1615338](https://support.mozilla.org/questions/1615338 "Mozilla thunderbird reageert niet bij opstarten") [1617573](https://support.mozilla.org/questions/1617573 "Cannot reinstall Thunderbird") [1617600](https://support.mozilla.org/questions/1617600 "I had an update on my pc how getmessage: : couldn't load XPCOM.＂ WORKS ON MY MOB") [1618519](https://support.mozilla.org/questions/1618519 "When I click on the Thunderbird icon on my computer, a notice comes up that says") [1619057](https://support.mozilla.org/questions/1619057 "How can I fix ＂race condition detected＂?") +1

### 11. Global search / Search Messages dialog broken (TB160 add-on conflict) {#issue-11}

| Cluster | October 2026 | November 2026 | Change | Sev (≥4) | Resolved | Unanswered |
|:--|--:|--:|:--|:--|:--|--:|
| Global search / Search Messages dialog broken (TB160 add-on conflict) (search-folders) | 4 | 13 | ▲ +9 | 3.1 (5) | 54% | 0% |

- Known status: Fixed for Thunderbird 162 (Bugzilla [2093282](https://bugzilla.mozilla.org/show_bug.cgi?id=2093282)), in beta 162.0b3 on 2026-12-01 but in no release yet. It is expected in Thunderbird 162.0 on about 2026-12-08, the release date of Firefox 162. Thunderbird 160 and 161 are affected, and ESR 153 is not. The Search Messages dialog breaks when an add-on adds a column to the message list, for example Show InOut, CardBook or QNote. The bug cites [1617896](https://support.mozilla.org/questions/1617896).
- Why it matters: Search breakage tied to a Thunderbird 160 add-on conflict grew from 4 to 13 questions.
- What to look at: Engineering should consider looking at which add-on APIs changed in that release and whether a broken add-on can disable search for the whole application.
- Example questions: [1617427](https://support.mozilla.org/questions/1617427 "filtro non funzionante, mail mancanti e blocchi") [1617896](https://support.mozilla.org/questions/1617896 "Search Messages function seems to be broken on TB 160.0 (Meadow)") [1619548](https://support.mozilla.org/questions/1619548 "After update I am facing issue with search. it malfunctioning and not working.") [1620419](https://support.mozilla.org/questions/1620419 "Find message no longer works properly") [1620562](https://support.mozilla.org/questions/1620562 "TB will no longer search messages") +1

<a id="p1-feat-import-export"></a>

### 12. Profile/mail migration to a new computer {#issue-12}

| Cluster | October 2026 | November 2026 | Change | Sev (≥4) | Resolved | Unanswered |
|:--|--:|--:|:--|:--|:--|--:|
| Profile/mail migration to a new computer (migration-import) | 21 | 26 | ▲ +5 (+24%) | 3.0 (7) | 88% | 0% |

- SUMO Spike Detector signal: `v159 × feat:import_export`, weekly spike in the week of 2026-11-09: 4 questions, 3.3 times the expected 1.2. 7 of this issue's 26 questions carry the tag. [explore ↗](../../../PROJECT1/REPORTS/desktop/explorer.html#grain=weekly&version=159&cause=feat:import_export&period=2026-11-09)
- Why it matters: Moving a profile to a new computer generates 26 questions but resolves at 88 percent with none unanswered, so the load is handled well.
- What to look at: Engineering should consider looking at a guided export and import flow later, since documentation currently carries this volume without engineering effort.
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
| attachments | 190 | 12 | ▼ -178 (-94%) |
| encryption-security | 31 | 12 | ▼ -19 (-61%) |

---

This is a prototype. Claude claude-opus-5 wrote the labels for each question, and this run reused the cached LLM output and cost $0.00 (the full cost is in `LLM_INSIGHTS/COSTS.md`). The page covers November 2026 against October 2026. Facts the corpus cannot know, such as a shipped fix, come from `LLM_INSIGHTS/known-status.csv` and appear as Known status.

Last updated: 2026-12-03 04:40 UTC
