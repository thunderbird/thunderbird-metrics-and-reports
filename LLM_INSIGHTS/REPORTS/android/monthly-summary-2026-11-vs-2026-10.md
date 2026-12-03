---
layout: base
title: Android LLM Insights — November 2026
---

# Thunderbird Android — LLM Insights (Engineering)

## November 2026 against October 2026

Disclaimer: the SUMO forum gets too few Thunderbird for Android questions to give much useful signal. November 2026 has 44 questions, and October 2026 has 56.

## TL;DR: the five issues to look at first {#tldr}

| # | Issue | October 2026 | November 2026 | Severity | Resolved | Known status |
|--:|:--|--:|--:|--:|--:|:--|
| [1](#issue-1) | [HTML message body not rendered or blank on Android](#issue-1), new this month | 0 | 3 | 3.0 | 33% (below 50%) | — |
| [2](#issue-2) | [Outlook.com SMTP client authentication disabled blocks sending](#issue-2), new this month | 0 | 2 | 5.0 | 50% | Reviewer: Android should consider supporting Microsoft Graph soon, as Desktop does, for fewer Microsoft email questions. |
| [3](#issue-3) | [IMAP/SMTP certificate validation error on Android account](#issue-3), new this month | 0 | 2 | 4.5 | 50% | — |
| [4](#issue-4) | [Users lack credentials/primary password reset confusion](#issue-4), new this month | 0 | 2 | 2.0 | 100% | — |

Each number links to the same issue in [Issues to investigate](#issues-to-investigate) below, which carries the reason, what to look at, and the example questions.

Read this page as a list of the month's problems, not as a trend. November 2026 holds 44 questions in 34 clusters, so most clusters hold one or two questions. A change of one question is noise, and "new this month" often means only that nobody worded the problem that way last month. The severity and the resolved figures carry the signal here.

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
| Support questions (load) | 56 | 44 | ▼ -12 (-21%) |
| Distinct issue clusters | 40 | 34 | ▼ -6 |
| New issue clusters this month | — | 4 | |

Four new issue clusters appear in November, and blank HTML message bodies on Android go mostly unanswered

Support volume fell from 56 questions in October to 44 in November. But every one of the four top issues is new this month. A cluster here means a group of support questions about the same problem. Three of the four new clusters sit in Android or account sign-in.

The worst-served pain is blank or unrendered HTML message bodies in Thunderbird for Android. Three users reported it. Two of the three got no answer at all, an unanswered rate of 67 percent. Only 33 percent reached a resolution. Mean severity is 3 out of 5. Nobody on support seems to have a fix to offer.

Account sign-in problems carry the highest severity. Outlook.com SMTP authentication failures scored a mean severity of 5 out of 5. SMTP is the protocol Thunderbird uses to send mail. Certificate validation errors on Android scored 4.5. Both clusters block sending or receiving outright. The account-login category grew from 7 questions to 8, while ui-ux fell from 12 to 9 and send-receive fell from 9 to 5.

This signal comes from a language model reading free-text support questions. Treat it as a triage pointer, not as proof of a defect.

## Issues to investigate {#issues-to-investigate}

The order comes from a Python score. It weights new clusters, badly served clusters, severity and volume, in that order. Resolved means the question has an accepted solution, or a trusted contributor gave the last answer. A resolved figure under 50% is marked.

### 1. HTML message body not rendered or blank on Android, new this month {#issue-1}

| Cluster | October 2026 | November 2026 | Change | Sev (≥4) | Resolved | Unanswered |
|:--|--:|--:|:--|:--|:--|--:|
| HTML message body not rendered or blank on Android (ui-ux) | 0 | 3 | ▲ +3 | 3.0 (0) | 33% (below 50%) | 67% |

- Why it matters: Two of three users who reported blank HTML message bodies on Android received no answer, the worst support outcome in the set.
- What to look at: Engineering should consider looking at the Android message view rendering path, including remote content blocking, dark mode style injection, and WebView behaviour on recent Android versions.
- Example questions: [1618095](https://support.mozilla.org/questions/1618095 "Why Thunderbird Android doesn't show some HTML emails") [1619288](https://support.mozilla.org/questions/1619288 "Text on text") [1620845](https://support.mozilla.org/questions/1620845 "Emails not opening.")

### 2. Outlook.com SMTP client authentication disabled blocks sending, new this month {#issue-2}

| Cluster | October 2026 | November 2026 | Change | Sev (≥4) | Resolved | Unanswered |
|:--|--:|--:|:--|:--|:--|--:|
| Outlook.com SMTP client authentication disabled blocks sending (account-login) | 0 | 2 | ▲ +2 | 5.0 (2) | 50% | 0% |

- Reviewer note: Roland Tanglao: Thunderbird for Android should consider supporting Microsoft Graph, Microsoft's interface for mail, calendar and contacts, as soon as possible. Thunderbird Desktop already supports Graph. In the long run, Graph support in both products can mean fewer support questions about Microsoft email, on Desktop and on Android.
- Why it matters: Microsoft is turning off basic password authentication for Outlook.com, and affected users cannot send mail at all, giving this cluster a top severity score of 5.
- What to look at: Engineering should consider checking that the Outlook.com account setup path forces OAuth2 for SMTP and that existing accounts get a clear prompt to re-authenticate instead of a generic send failure.
- Example questions: [1617928](https://support.mozilla.org/questions/1617928 "A few weeks ago I started not being able to send email from the Thunderbird app ") [1618469](https://support.mozilla.org/questions/1618469 "outlook.com e-mail address smtp server error in Thunderbird on Android")

### 3. IMAP/SMTP certificate validation error on Android account, new this month {#issue-3}

| Cluster | October 2026 | November 2026 | Change | Sev (≥4) | Resolved | Unanswered |
|:--|--:|--:|:--|:--|:--|--:|
| IMAP/SMTP certificate validation error on Android account (account-login) | 0 | 2 | ▲ +2 | 4.5 (2) | 50% | 50% |

- Why it matters: Certificate validation errors stop Android accounts from connecting, half the reports went unanswered, and mean severity is 4.5.
- What to look at: Engineering should consider reviewing how the Android client handles incomplete certificate chains and self-signed server certificates, and whether the error message names the actual cause.
- Example questions: [1616266](https://support.mozilla.org/questions/1616266 "check server setting") [1616686](https://support.mozilla.org/questions/1616686 "On android devices I'm getting ＂Certificate Error - Check your server settings＂ ")

### 4. Users lack credentials/primary password reset confusion, new this month {#issue-4}

| Cluster | October 2026 | November 2026 | Change | Sev (≥4) | Resolved | Unanswered |
|:--|--:|--:|:--|:--|:--|--:|
| Users lack credentials/primary password reset confusion (account-login) | 0 | 2 | ▲ +2 | 2.0 (0) | 100% | 0% |

- Why it matters: Users confuse the primary password that protects stored credentials with their mail account password, though support resolved all of these cases.
- What to look at: Engineering should consider rewording the primary password prompt and reset flow so it states which password it wants.
- Example questions: [1616725](https://support.mozilla.org/questions/1616725 "don't know thunderbird email address to sign in on phone") [1619129](https://support.mozilla.org/questions/1619129 "How do I reset my password")

## Seen by one side only {#seen-by-one-side-only}

The SUMO Spike Detector is a separate tool with no AI. It flags a spike when a mail host, antivirus, protocol or feature tag rises well above its usual level. Where a spike and an issue on this page share questions, the issue carries a SUMO Spike Detector signal line. The [SUMO Spike Detector executive summary for November 2026](../../../PROJECT1/REPORTS/android/2026-11-exec-summary.html) has the numbers.

No SUMO Spike Detector spike cleared its threshold in November 2026.

Issues with 3 or more questions and no SUMO Spike Detector spike. No spiking tag covers a quarter of their questions, so the SUMO Spike Detector does not flag them:

- [Issue 1](#issue-1), HTML message body not rendered or blank on Android, 3 questions

## Category mix, month over month

| Category | October 2026 | November 2026 | Change |
|:--|--:|--:|:--|
| ui-ux | 12 | 9 | ▼ -3 (-25%) |
| account-login | 7 | 8 | ▲ +1 |
| settings-config | 6 | 5 | ▼ -1 |
| send-receive | 9 | 5 | ▼ -4 |
| sync-oauth | 4 | 4 | ▬ 0 |
| encryption-security | 1 | 3 | ▲ +2 |
| other | 5 | 3 | ▼ -2 |
| spam-filters | 2 | 2 | ▬ 0 |
| addons-extensions | 0 | 2 | ▲ +2 |
| search-folders | 3 | 2 | ▼ -1 |
| migration-import | 3 | 1 | ▼ -2 |
| performance-crash | 1 | 0 | ▼ -1 |
| attachments | 3 | 0 | ▼ -3 |

---

This is a prototype. Claude claude-opus-5 wrote the labels for each question, and this run reused the cached LLM output and cost $0.00 (the full cost is in `LLM_INSIGHTS/COSTS.md`). The page covers November 2026 against October 2026. Facts the corpus cannot know, such as a shipped fix, come from `LLM_INSIGHTS/known-status.csv` and appear as Known status.

Last updated: 2026-12-03 05:18 UTC
