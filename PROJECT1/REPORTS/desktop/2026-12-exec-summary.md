---
layout: base
title: "2026-12 exec summary: Thunderbird Desktop support spikes"
---

# December 2026: Thunderbird Desktop support spikes

Executive summary for 2026-12. It covers 202 Thunderbird Desktop support questions. The tool wrote this page on 2026-12-09 05:35 UTC. No AI read the questions. The tool uses regular expressions and standard statistics only.

<details markdown="1">
<summary>Glossary</summary>

| Term | Meaning |
|:--|:--|
| question | One post by a user on the Thunderbird support site. |
| cause tag | What a question is about. `m:spectrum` is the mail host Spectrum. `proto:pop` is the mail protocol POP. `av:avast` is the antivirus product Avast. `feat:printing` is the printing feature of Thunderbird. |
| spike | A period with many more questions of one kind than normal. |
| baseline | The normal count for that kind of question. The tool takes the middle value of earlier periods. |
| rise | The measured count divided by the baseline. A rise of 3.0× means three times as many questions as normal. |
| lift | The same idea for one version and one cause together. The tool divides the count by the count it expects from the number of questions about that version and the normal rate of that cause. A lift above 1 means the cause hits that version harder than the rest. |
| grain | The length of the period that the tool measured: one day, one week, or one month. |
| served | How many of the questions got an answer from somebody other than the person who asked, and the time to the first answer. Below 60% is marked. |
| novelty | Whether the tool saw the pair before. `new` is the first time. `spreading` is a known cause on a new version. `recurring` is a pair that fires again. |
| version×cause spike | A rise tied to one Thunderbird version and one cause. It points to a problem that a Thunderbird release caused. |
| cause-level spike | A rise that ignores the version. It points to a problem at a mail host, in a protocol, in an antivirus product, or in one Thunderbird feature. |
| release-adoption spike | A rise in the bare count of one version or one operating system. Users move to a new release, so the count rises. This is not an incident. |

</details>

## December 2026: 3 spikes to investigate

All 3 tie to a Thunderbird version. None of them are cause-level. Every row is in the collapsed blocks below.

December 2026 is still in progress. The counts will grow.

In short: IMAP and Microsoft mail. Both are in [What stands out](#what-stands-out), with 1 smaller cluster.

| Detector | daily | weekly | monthly |
|:--|--:|--:|--:|
| version×cause (a release caused the problem) | 2 | 1 | 0 |
| cause-level (mail host, protocol, antivirus, feature) | 0 | 0 | 0 |

Three more numbers for context:

- Volume: 202 questions. 97 of them (48%) carry a cause tag. The count per day was `▇▆█▆▅▃▆▆▁`, one block per day from December 1 to December 9.
- Answers: 157 of the 202 questions (78%) got an answer from somebody other than the person who asked. The middle time to the first answer was 2.2 hours.
- Release-adoption version spikes: 8. Users move to a new release, so the bare counts rise. These are not incidents.

Every spike row, with its example questions, is in [All December 2026 detail](#all-december-2026-detail) below.

## What stands out {#what-stands-out}

1. IMAP ([`proto:imap`](explorer.html#grain=monthly&cause=proto:imap&period=2026-12), 1 spike): 16 questions in December, under the monthly bar. It peaked on 2026-12-08 at 5.0 times expected, on Thunderbird 161.
2. Microsoft mail ([`m:microsoftemail`](explorer.html#grain=monthly&cause=m:microsoftemail&period=2026-12), 1 spike): 19 questions in December, under the monthly bar. It peaked on 2026-12-04 at 4.1 times expected, on Thunderbird 161.
3. Import and export ([`feat:import_export`](explorer.html#grain=monthly&cause=feat:import_export&period=2026-12), 1 spike): 11 questions in December, under the monthly bar. It peaked in the week of 2026-11-30 at 3.1 times expected, on Thunderbird 153.

## Two limits of these dates

Read the date of a spike as the day users came to the support site, not as the day the problem started. Users retry and wait before they post, so a spike usually dates days after the start of a problem, often close to the fix. Use this page to find clusters of pain, not to detect a live incident.

A closed month can also change its verdict later. The tool measures each rise against the rate of that cause across all history. Questions that arrive later therefore move the expected count for a past month. Rows can cross the threshold in both directions, and the answered percentage rises as late answers land. This page regenerates every day, and each day's version is committed, so `git log -p` on this file shows how the verdict moved.

<details markdown="1">
<summary>Near misses (within about 25% of the threshold), 4 rows</summary>

The tool runs the same detectors a second time at 0.75 times the thresholds. The rows below came out of that second run and did not clear the real thresholds. They are not incidents. They are context, so that a quiet month is not read as a clean month.

Version and cause together:

| Grain | Lift | When | Version × Cause | Questions | Served | Example questions |
|:--|--:|:--|:--|--:|:--|:--|
| weekly | 2.8× | 2026-12-07 | v161 × proto:imap | 4 | 75% answered, 2.4h | [1622268](https://support.mozilla.org/questions/1622268 "Maybe maybe not when sending gmail") [1622298](https://support.mozilla.org/questions/1622298 "What email to use when creating a Thunderbird Account") [1622376](https://support.mozilla.org/questions/1622376 "Recovery of address books after PC crash, Windows reinstallation, and Tbird rein") [1622393](https://support.mozilla.org/questions/1622393 "Thunderbird installation problem on new computer") |
| weekly | 2.7× | 2026-12-07 | v153 × m:gmail | 4 | 25% answered (below 60%), 0.7h | [1622180](https://support.mozilla.org/questions/1622180 "I am done with Thunderbird - what are the alternatives?") [1622193](https://support.mozilla.org/questions/1622193 "With IMAP, emails in my inbox disappear before I know it, even when I haven't do") [1622235](https://support.mozilla.org/questions/1622235 "Unable to send emails (SMTP Fail) since recent Mozilla update - various hosts") [1622351](https://support.mozilla.org/questions/1622351 "A ...@thunderbirdmail...  is trying to take over my new computer Thunderbird Ins") |
| weekly | 2.4× | 2026-11-30 | v153 × proto:smtp | 6 | 100% answered, 1.1h | [1620934](https://support.mozilla.org/questions/1620934 "Outgoing email is slow and doesn't always work.") [1621209](https://support.mozilla.org/questions/1621209 "Today - trouble between thunderbird andearthlink.net") [1621423](https://support.mozilla.org/questions/1621423 "My ISP is Optus. My outgoing mail works okay. Change to ISP Starlink. My outgoin") [1621791](https://support.mozilla.org/questions/1621791 "I am trying to learn thunderbird having used outlook most often recently.") [1621951](https://support.mozilla.org/questions/1621951 "Unable to send any messages") [1622027](https://support.mozilla.org/questions/1622027 "Laatste versie van Thunderbird gedownload maar ik kom niet verder fan het introd") |
| monthly | 2.3× | 2026-12 | v153 × proto:smtp | 7 | 86% answered, 1.1h | [1620934](https://support.mozilla.org/questions/1620934 "Outgoing email is slow and doesn't always work.") [1621209](https://support.mozilla.org/questions/1621209 "Today - trouble between thunderbird andearthlink.net") [1621423](https://support.mozilla.org/questions/1621423 "My ISP is Optus. My outgoing mail works okay. Change to ISP Starlink. My outgoin") [1621791](https://support.mozilla.org/questions/1621791 "I am trying to learn thunderbird having used outlook most often recently.") [1621951](https://support.mozilla.org/questions/1621951 "Unable to send any messages") [1622027](https://support.mozilla.org/questions/1622027 "Laatste versie van Thunderbird gedownload maar ik kom niet verder fan het introd") +1 |


</details>

---

## All December 2026 detail {#all-december-2026-detail}

<details markdown="1">
<summary>Version × cause spikes, 3 rows</summary>

| Grain | Lift | When | Version × Cause | Questions | Served | Novelty | Example questions |
|:--|--:|:--|:--|--:|:--|:--|:--|
| daily | 5.0× | 2026-12-08 | v161 × proto:imap | 4 | 75% answered, 2.4h | spreading | [1622268](https://support.mozilla.org/questions/1622268 "Maybe maybe not when sending gmail") [1622298](https://support.mozilla.org/questions/1622298 "What email to use when creating a Thunderbird Account") [1622376](https://support.mozilla.org/questions/1622376 "Recovery of address books after PC crash, Windows reinstallation, and Tbird rein") [1622393](https://support.mozilla.org/questions/1622393 "Thunderbird installation problem on new computer") |
| daily | 4.1× | 2026-12-04 | v161 × m:microsoftemail | 4 | 75% answered, 7.7h | spreading | [1621661](https://support.mozilla.org/questions/1621661 "Not recieving emails from one of my hotmail addresses.") [1621695](https://support.mozilla.org/questions/1621695 "Outlook emails  when downloaded to the inbox is blank when opening (takes a very") [1621711](https://support.mozilla.org/questions/1621711 "configurazione posta in uscita thunderbird con outlook") [1621780](https://support.mozilla.org/questions/1621780 "Why does tabbing between time fields not immediately enter the field?") |
| weekly | 3.1× | 2026-11-30 | v153 × feat:import_export | 4 | 100% answered, 1.4h | spreading | [1621120](https://support.mozilla.org/questions/1621120 "come posso importare delle cartelle locali di posta da un pc ad un altro") [1621368](https://support.mozilla.org/questions/1621368 "Can  I backup Local Folders before compacting") [1621421](https://support.mozilla.org/questions/1621421 "After creating a THUNDERBIRD BACKUP with a WD My Passport HD then how do I acces") [1622036](https://support.mozilla.org/questions/1622036 "I get the message ＂ Nothing can be imported from the selected source＂ when I try") |

</details>

<details markdown="1">
<summary>Cause-level spikes (mail host, protocol, antivirus, feature), 0 rows</summary>

None.

</details>

<details markdown="1">
<summary>Release-adoption version and operating-system spikes (not incidents), 8 rows</summary>

Version and operating system are filters, not causes. A rise in the bare count of one version is release adoption, not a regression. The rows are here for manual checking only.

| Grain | Rise | When | Dimension | Value | Questions | Baseline |
|:--|--:|:--|:--|:--|:--|--:|
| daily | new | 2026-12-01 | tb_version_major | 161 | 9 [1621003](https://support.mozilla.org/questions/1621003 "When I try to delete email attachments the email and attachements get duplicated") [1621009](https://support.mozilla.org/questions/1621009 "Red wavy lines still shown although spellcheck disabled") | 0.0 |
| daily | new | 2026-12-03 | tb_version_major | 161 | 15 [1621500](https://support.mozilla.org/questions/1621500 "How to switch from VirginMedia to Outlook.com?") [1621530](https://support.mozilla.org/questions/1621530 "After launching an e-mail, and then I go somewhere else, that e- is gone and not") | 0.0 |
| daily | new | 2026-12-04 | tb_version_major | 161 | 13 [1621635](https://support.mozilla.org/questions/1621635 "Cannot download new messages") [1621658](https://support.mozilla.org/questions/1621658 "Re: mobile Thunderbird, long time user's request") | 0.0 |
| daily | 9.0× | 2026-12-08 | tb_version_major | 161 | 9 [1622268](https://support.mozilla.org/questions/1622268 "Maybe maybe not when sending gmail") [1622273](https://support.mozilla.org/questions/1622273 "Temporarily disable calendar sync when in area where google is blocked") | 1.0 |
| monthly | new | 2026-12 | tb_version_major | 161 | 68 [1621003](https://support.mozilla.org/questions/1621003 "When I try to delete email attachments the email and attachements get duplicated") [1621009](https://support.mozilla.org/questions/1621009 "Red wavy lines still shown although spellcheck disabled") | 0.0 |
| weekly | new | 2026-11-30 | tb_version_major | 161 | 63 [1620723](https://support.mozilla.org/questions/1620723 "Single spacing setting?") [1620734](https://support.mozilla.org/questions/1620734 "Unable to authenticate AOL account in Thunderbird 161.0") | 0.0 |
| weekly | 9.0× | 2026-11-30 | tb_version_major | 160 | 9 [1620810](https://support.mozilla.org/questions/1620810 "Thunderbird and Windows Sleep") [1620817](https://support.mozilla.org/questions/1620817 "When will you enable an Auto Responder?") | 1.0 |
| weekly | 32.0× | 2026-12-07 | tb_version_major | 161 | 16 [1622084](https://support.mozilla.org/questions/1622084 "Recovering information from a Firefox profile will not work in Thunderbird becau") [1622093](https://support.mozilla.org/questions/1622093 "emails from 2005") | 0.5 |

</details>

<details markdown="1">
<summary>December 2026 trends, 7 rows</summary>

The Thunderbird versions named most often were:

| Value | Questions | Count per day |
|:--|--:|:--|
| v161 | 68 | `▅▃█▇▄▃▄▅▁` |
| v153 | 60 | `█▅▆▃▅▃▆▄▂` |
| v140 | 8 | `▁▃▁▃▃▁█▃▁` |
| v160 | 7 | `▁▅▅▅██▁▁▁` |
| v150 | 5 | `█▁▅▁▁▁█▁▁` |
| v115 | 5 | `▁██▁▁███▁` |

The mail hosts named most often were:

| Value | Questions | Count per day |
|:--|--:|:--|
| m:microsoftemail | 19 | `▂▅▇█▂▂▄▂▂` |
| m:gmail | 15 | `▆▅▁▅▃▁▆█▁` |
| m:yahooemail | 9 | `▁▁███▁█▅▁` |
| m:spectrum | 3 | `█▁██▁▁▁▁▁` |
| m:tonline | 3 | `█▁▁█▁▁▁█▁` |
| m:zoho | 3 | `▁▁▁▁▅▁█▁▁` |

The Thunderbird features named most often were:

| Value | Questions | Count per day |
|:--|--:|:--|
| feat:import_export | 11 | `▆█▃▃▁▆▆▁▁` |
| feat:junk | 6 | `▅██▁▁▁▅▁▁` |
| feat:attachments | 5 | `█▁▃▁▁▁▃▁▁` |
| feat:filters | 3 | `▁▁▁▁▁███▁` |
| feat:calendar | 3 | `▁▁▁▁▁▁█▅▁` |
| feat:spellcheck | 2 | `█▁▁▁▁▁▁█▁` |

The protocols named most often were:

| Value | Questions | Count per day |
|:--|--:|:--|
| proto:imap | 16 | `▃▁▆▃▆▁██▁` |
| proto:pop | 12 | `▃█▁█▃▁▆▆▁` |
| proto:smtp | 11 | `▃▆▁▃▆▃▃█▁` |
| proto:oauth | 5 | `▁▁▅▁█▁▁▅▅` |

The antivirus products named most often were:

| Value | Questions | Count per day |
|:--|--:|:--|
| av:avast | 1 | `▁▁▁▁█▁▁▁▁` |
| av:mcafee | 1 | `▁▁▁▁▁▁▁█▁` |

The operating systems named most often were:

| Value | Questions | Count per day |
|:--|--:|:--|
| os:windows | 169 | `▇▇█▅▄▄▇▇▁` |
| os:linux | 20 | `▂▃█▆▇▁▃▁▁` |
| os:macos | 9 | `█▁▃█▃▁▃▁▁` |
| os:other | 1 | `▁▁▁▁▁▁█▁▁` |

The macOS releases named most often were:

| Value | Questions | Count per day |
|:--|--:|:--|
| macos:monterey | 1 | `█▁▁▁▁▁▁▁▁` |


</details>

---

The tool ran its detectors at daily, weekly and monthly grain. A weekly period counts toward December 2026 when its week overlaps the month. Version×cause needs a known Thunderbird version, which the data carries only from 2026-02 onward. Cause-level uses all history. The full spike tables are in `PROJECT1/desktop-{daily,weekly,monthly}-{single,version-cause}-spikes.csv`.
