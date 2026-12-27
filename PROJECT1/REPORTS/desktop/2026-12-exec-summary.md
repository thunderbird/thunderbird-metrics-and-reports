---
layout: base
title: "2026-12 exec summary: Thunderbird Desktop support spikes"
---

# December 2026: Thunderbird Desktop support spikes

Executive summary for 2026-12. It covers 606 Thunderbird Desktop support questions. The tool wrote this page on 2026-12-27 05:31 UTC. No AI read the questions. The tool uses regular expressions and standard statistics only.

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

## December 2026: 13 spikes to investigate

10 of them tie to a Thunderbird version. 3 of them are cause-level. Every row is in the collapsed blocks below.

December 2026 is still in progress. The counts will grow.

In short: Mail.com and IMAP. Both are in [What stands out](#what-stands-out), with 3 smaller clusters.

| Detector | daily | weekly | monthly |
|:--|--:|--:|--:|
| version×cause (a release caused the problem) | 3 | 5 | 2 |
| cause-level (mail host, protocol, antivirus, feature) | 0 | 2 | 1 |

Three more numbers for context:

- Volume: 606 questions. 267 of them (44%) carry a cause tag. The count per day was `▇▆█▆▅▃▆▆▆▇▆▄▅▇▅█▆▅▇▄▆▅▅▄▃▄▁`, one block per day from December 1 to December 27.
- Answers: 493 of the 606 questions (81%) got an answer from somebody other than the person who asked. The middle time to the first answer was 2.2 hours.
- Release-adoption version spikes: 23. Users move to a new release, so the bare counts rise. These are not incidents.

Every spike row, with its example questions, is in [All December 2026 detail](#all-december-2026-detail) below.

## What stands out {#what-stands-out}

1. Mail.com ([`m:mailcom`](explorer.html#grain=monthly&cause=m:mailcom&period=2026-12), 7 spikes): 15 questions in December, 15.0 times the baseline of 1.0. It peaked in the week of 2026-12-21 with 6 questions, where earlier periods had none.
2. IMAP ([`proto:imap`](explorer.html#grain=monthly&cause=proto:imap&period=2026-12), 3 spikes): 48 questions in December, under the monthly bar. It peaked on 2026-12-08 at 5.0 times expected, on Thunderbird 161.
3. Microsoft mail ([`m:microsoftemail`](explorer.html#grain=monthly&cause=m:microsoftemail&period=2026-12), 1 spike): 50 questions in December, under the monthly bar. It peaked on 2026-12-04 at 4.0 times expected, on Thunderbird 161.
4. Import and export ([`feat:import_export`](explorer.html#grain=monthly&cause=feat:import_export&period=2026-12), 1 spike): 16 questions in December, under the monthly bar. It peaked in the week of 2026-11-30 at 3.2 times expected, on Thunderbird 153.
5. OAuth ([`proto:oauth`](explorer.html#grain=monthly&cause=proto:oauth&period=2026-12), 1 spike): 15 questions in December, under the monthly bar. It peaked in the week of 2026-12-14 at 3.2 times expected, on Thunderbird 153.

## Two limits of these dates

Read the date of a spike as the day users came to the support site, not as the day the problem started. Users retry and wait before they post, so a spike usually dates days after the start of a problem, often close to the fix. Use this page to find clusters of pain, not to detect a live incident.

A closed month can also change its verdict later. The tool measures each rise against the rate of that cause across all history. Questions that arrive later therefore move the expected count for a past month. Rows can cross the threshold in both directions, and the answered percentage rises as late answers land. This page regenerates every day, and each day's version is committed, so `git log -p` on this file shows how the verdict moved.

<details markdown="1">
<summary>Near misses (within about 25% of the threshold), 5 rows</summary>

The tool runs the same detectors a second time at 0.75 times the thresholds. The rows below came out of that second run and did not clear the real thresholds. They are not incidents. They are context, so that a quiet month is not read as a clean month.

Version and cause together:

| Grain | Lift | When | Version × Cause | Questions | Served | Example questions |
|:--|--:|:--|:--|--:|:--|:--|
| weekly | 2.4× | 2026-11-30 | v153 × proto:smtp | 6 | 100% answered, 1.1h | [1620934](https://support.mozilla.org/questions/1620934 "Outgoing email is slow and doesn't always work.") [1621209](https://support.mozilla.org/questions/1621209 "Today - trouble between thunderbird andearthlink.net") [1621423](https://support.mozilla.org/questions/1621423 "My ISP is Optus. My outgoing mail works okay. Change to ISP Starlink. My outgoin") [1621791](https://support.mozilla.org/questions/1621791 "I am trying to learn thunderbird having used outlook most often recently.") [1621951](https://support.mozilla.org/questions/1621951 "Unable to send any messages") [1622027](https://support.mozilla.org/questions/1622027 "Laatste versie van Thunderbird gedownload maar ik kom niet verder fan het introd") |
| weekly | 2.3× | 2026-12-07 | v161 × proto:imap | 5 | 60% answered, 2.4h | [1622268](https://support.mozilla.org/questions/1622268 "Maybe maybe not when sending gmail") [1622298](https://support.mozilla.org/questions/1622298 "What email to use when creating a Thunderbird Account") [1622376](https://support.mozilla.org/questions/1622376 "Recovery of address books after PC crash, Windows reinstallation, and Tbird rein") [1622393](https://support.mozilla.org/questions/1622393 "Thunderbird installation problem on new computer") [1622444](https://support.mozilla.org/questions/1622444 "FORBIDDEN error on send.tb.pro/ftue (Thunderbird Send setup)") |
| weekly | 2.3× | 2026-12-21 | v162 × proto:smtp | 7 | 86% answered, 6.0h | [1624480](https://support.mozilla.org/questions/1624480 "I cannot send or reply to emails and have received the attached error message.") [1624562](https://support.mozilla.org/questions/1624562 "How can I fix gmail smtp settings which are not allowing outgoing messages") [1624606](https://support.mozilla.org/questions/1624606 "I can't send emails. Thunderbird reports my mailbox is 100% full and it's not.") [1624607](https://support.mozilla.org/questions/1624607 "I am adding to my request for support with a SMTP Screenshot") [1624714](https://support.mozilla.org/questions/1624714 "Lost ability to send or forward emails") [1624874](https://support.mozilla.org/questions/1624874 "Two accounts at Yahoo but Thunderbird only ＂Get Messages＂ from one") +1 |
| weekly | 2.3× | 2026-12-07 | v153 × proto:smtp | 5 | 60% answered, 4.6h | [1622235](https://support.mozilla.org/questions/1622235 "Unable to send emails (SMTP Fail) since recent Mozilla update - various hosts") [1622586](https://support.mozilla.org/questions/1622586 "Thunderbird is not sending email via the preferred outgoing server") [1622700](https://support.mozilla.org/questions/1622700 "Does Thunderbird have an error log file to examine") [1623038](https://support.mozilla.org/questions/1623038 "Je ne peux plus envoyer de messages aux adresses gmail.com") [1623260](https://support.mozilla.org/questions/1623260 "Send Message Error - connection to Outgoing Server smtp.gmail.com timed out") |
| weekly | 2.3× | 2026-11-30 | v153 × proto:pop | 6 | 100% answered, 5.2h | [1620932](https://support.mozilla.org/questions/1620932 "Tags on emails not remaining attached") [1621209](https://support.mozilla.org/questions/1621209 "Today - trouble between thunderbird andearthlink.net") [1621352](https://support.mozilla.org/questions/1621352 "what do I do about an error message that says: Sending of username did not succe") [1621766](https://support.mozilla.org/questions/1621766 "Mails cannot be retrieved (POP) from Yahoo although authentification works fine.") [1621791](https://support.mozilla.org/questions/1621791 "I am trying to learn thunderbird having used outlook most often recently.") [1621853](https://support.mozilla.org/questions/1621853 "Cannot login to Yahoo accounts") |


</details>

---

## All December 2026 detail {#all-december-2026-detail}

<details markdown="1">
<summary>Version × cause spikes, 10 rows</summary>

| Grain | Lift | When | Version × Cause | Questions | Served | Novelty | Example questions |
|:--|--:|:--|:--|--:|:--|:--|:--|
| weekly | 33.4× | 2026-12-14 | v153 × m:mailcom | 4 | 100% answered, 1.2h | new | [1624161](https://support.mozilla.org/questions/1624161 "Login to server imap.mail.com with username datatek@email.com failed.") [1624194](https://support.mozilla.org/questions/1624194 "can sign in to mail.com but you reject the same password") [1624289](https://support.mozilla.org/questions/1624289 "Why can't get any service with Thunderbird from mail.com as my provider ?") [1624316](https://support.mozilla.org/questions/1624316 "Cannot access 2 No existing mail.com accounts but can access our outlook account") |
| weekly | 17.3× | 2026-12-14 | v162 × m:mailcom | 4 | 100% answered, 1.6h | new | [1624145](https://support.mozilla.org/questions/1624145 "Sign in problem with mail.com") [1624146](https://support.mozilla.org/questions/1624146 "my thunderbird is being deluged with failed login attempts") [1624191](https://support.mozilla.org/questions/1624191 "In all my accounts that i have in thunderbird the @mail.com stopped working. ove") [1624291](https://support.mozilla.org/questions/1624291 "I contributed lately and since then I can not access my email, keeps asking for ") |
| monthly | 14.5× | 2026-12 | v153 × m:mailcom | 6 | 100% answered, 1.2h | new | [1624161](https://support.mozilla.org/questions/1624161 "Login to server imap.mail.com with username datatek@email.com failed.") [1624194](https://support.mozilla.org/questions/1624194 "can sign in to mail.com but you reject the same password") [1624289](https://support.mozilla.org/questions/1624289 "Why can't get any service with Thunderbird from mail.com as my provider ?") [1624316](https://support.mozilla.org/questions/1624316 "Cannot access 2 No existing mail.com accounts but can access our outlook account") [1624500](https://support.mozilla.org/questions/1624500 "continua a non accettare la password") [1624538](https://support.mozilla.org/questions/1624538 "connection to mailserver (imap.mail.com) fails") |
| monthly | 13.7× | 2026-12 | v162 × m:mailcom | 7 | 100% answered, 1.1h | new | [1624145](https://support.mozilla.org/questions/1624145 "Sign in problem with mail.com") [1624146](https://support.mozilla.org/questions/1624146 "my thunderbird is being deluged with failed login attempts") [1624191](https://support.mozilla.org/questions/1624191 "In all my accounts that i have in thunderbird the @mail.com stopped working. ove") [1624291](https://support.mozilla.org/questions/1624291 "I contributed lately and since then I can not access my email, keeps asking for ") [1624550](https://support.mozilla.org/questions/1624550 "Cannot access my email messages since update to 162.0") [1624751](https://support.mozilla.org/questions/1624751 "Authentications Error with Mail.com") +1 |
| daily | 5.0× | 2026-12-08 | v161 × proto:imap | 4 | 75% answered, 2.4h | spreading | [1622268](https://support.mozilla.org/questions/1622268 "Maybe maybe not when sending gmail") [1622298](https://support.mozilla.org/questions/1622298 "What email to use when creating a Thunderbird Account") [1622376](https://support.mozilla.org/questions/1622376 "Recovery of address books after PC crash, Windows reinstallation, and Tbird rein") [1622393](https://support.mozilla.org/questions/1622393 "Thunderbird installation problem on new computer") |
| daily | 4.0× | 2026-12-04 | v161 × m:microsoftemail | 4 | 75% answered, 7.7h | spreading | [1621661](https://support.mozilla.org/questions/1621661 "Not recieving emails from one of my hotmail addresses.") [1621695](https://support.mozilla.org/questions/1621695 "Outlook emails  when downloaded to the inbox is blank when opening (takes a very") [1621711](https://support.mozilla.org/questions/1621711 "configurazione posta in uscita thunderbird con outlook") [1621780](https://support.mozilla.org/questions/1621780 "Why does tabbing between time fields not immediately enter the field?") |
| weekly | 3.3× | 2026-12-21 | v153 × proto:imap | 5 | 80% answered, 1.2h | new | [1624538](https://support.mozilla.org/questions/1624538 "connection to mailserver (imap.mail.com) fails") [1624555](https://support.mozilla.org/questions/1624555 "how to extract email addresses from received emails (sender)?") [1624893](https://support.mozilla.org/questions/1624893 "When using Shift-Delete to permananently delete and email; the email is not dele") [1624960](https://support.mozilla.org/questions/1624960 "Accesso a imap.tim.it non avviene") [1625288](https://support.mozilla.org/questions/1625288 "How to duplicate an account") |
| daily | 3.2× | 2026-12-23 | v162 × proto:imap | 4 | 100% answered, 2.5h | spreading | [1624751](https://support.mozilla.org/questions/1624751 "Authentications Error with Mail.com") [1624825](https://support.mozilla.org/questions/1624825 "Not receiving messages") [1624838](https://support.mozilla.org/questions/1624838 "Microsoft Graph Authentication Issues") [1624877](https://support.mozilla.org/questions/1624877 "Thunderbird 162.0 and Yahoo Mail: Intermittent SMTP Authentication During Mail M") |
| weekly | 3.2× | 2026-12-14 | v153 × proto:oauth | 4 | 75% answered, 12.1h | recurring | [1623879](https://support.mozilla.org/questions/1623879 "my outlook account don't work anymore on thunderbird") [1623899](https://support.mozilla.org/questions/1623899 "＂Something went wrong＂ error while trying to access Yahoo from Thunderbird 153.6") [1623927](https://support.mozilla.org/questions/1623927 "Errore autenticazione OAuth2 Yahoo Mail con Thunderbird – Impossibile configurar") [1624316](https://support.mozilla.org/questions/1624316 "Cannot access 2 No existing mail.com accounts but can access our outlook account") |
| weekly | 3.2× | 2026-11-30 | v153 × feat:import_export | 4 | 100% answered, 1.4h | spreading | [1621120](https://support.mozilla.org/questions/1621120 "come posso importare delle cartelle locali di posta da un pc ad un altro") [1621368](https://support.mozilla.org/questions/1621368 "Can  I backup Local Folders before compacting") [1621421](https://support.mozilla.org/questions/1621421 "After creating a THUNDERBIRD BACKUP with a WD My Passport HD then how do I acces") [1622036](https://support.mozilla.org/questions/1622036 "I get the message ＂ Nothing can be imported from the selected source＂ when I try") |

</details>

<details markdown="1">
<summary>Cause-level spikes (mail host, protocol, antivirus, feature), 3 rows</summary>

| Grain | Rise | When | Cause | Questions | Served | Baseline | Example questions |
|:--|--:|:--|:--|--:|:--|--:|:--|
| weekly | new | 2026-12-14 | m:mailcom | 9 | 100% answered, 1.1h | 0.0 | [1624145](https://support.mozilla.org/questions/1624145 "Sign in problem with mail.com") [1624146](https://support.mozilla.org/questions/1624146 "my thunderbird is being deluged with failed login attempts") [1624161](https://support.mozilla.org/questions/1624161 "Login to server imap.mail.com with username datatek@email.com failed.") [1624191](https://support.mozilla.org/questions/1624191 "In all my accounts that i have in thunderbird the @mail.com stopped working. ove") [1624194](https://support.mozilla.org/questions/1624194 "can sign in to mail.com but you reject the same password") [1624289](https://support.mozilla.org/questions/1624289 "Why can't get any service with Thunderbird from mail.com as my provider ?") +3 |
| weekly | new | 2026-12-21 | m:mailcom | 6 | 100% answered, 0.6h | 0.0 | [1624500](https://support.mozilla.org/questions/1624500 "continua a non accettare la password") [1624538](https://support.mozilla.org/questions/1624538 "connection to mailserver (imap.mail.com) fails") [1624550](https://support.mozilla.org/questions/1624550 "Cannot access my email messages since update to 162.0") [1624691](https://support.mozilla.org/questions/1624691 "thunderbird asking for password and then saying not valid while using password s") [1624751](https://support.mozilla.org/questions/1624751 "Authentications Error with Mail.com") [1624838](https://support.mozilla.org/questions/1624838 "Microsoft Graph Authentication Issues") |
| monthly | 15.0× | 2026-12 | m:mailcom | 15 | 100% answered, 1.0h | 1.0 | [1624145](https://support.mozilla.org/questions/1624145 "Sign in problem with mail.com") [1624146](https://support.mozilla.org/questions/1624146 "my thunderbird is being deluged with failed login attempts") [1624161](https://support.mozilla.org/questions/1624161 "Login to server imap.mail.com with username datatek@email.com failed.") [1624191](https://support.mozilla.org/questions/1624191 "In all my accounts that i have in thunderbird the @mail.com stopped working. ove") [1624194](https://support.mozilla.org/questions/1624194 "can sign in to mail.com but you reject the same password") [1624289](https://support.mozilla.org/questions/1624289 "Why can't get any service with Thunderbird from mail.com as my provider ?") +9 |

</details>

<details markdown="1">
<summary>Release-adoption version and operating-system spikes (not incidents), 23 rows</summary>

Version and operating system are filters, not causes. A rise in the bare count of one version is release adoption, not a regression. The rows are here for manual checking only.

| Grain | Rise | When | Dimension | Value | Questions | Baseline |
|:--|--:|:--|:--|:--|:--|--:|
| daily | new | 2026-12-01 | tb_version_major | 161 | 9 [1621003](https://support.mozilla.org/questions/1621003 "When I try to delete email attachments the email and attachements get duplicated") [1621009](https://support.mozilla.org/questions/1621009 "Red wavy lines still shown although spellcheck disabled") | 0.0 |
| daily | new | 2026-12-03 | tb_version_major | 161 | 15 [1621500](https://support.mozilla.org/questions/1621500 "How to switch from VirginMedia to Outlook.com?") [1621530](https://support.mozilla.org/questions/1621530 "After launching an e-mail, and then I go somewhere else, that e- is gone and not") | 0.0 |
| daily | new | 2026-12-04 | tb_version_major | 161 | 13 [1621635](https://support.mozilla.org/questions/1621635 "Cannot download new messages") [1621658](https://support.mozilla.org/questions/1621658 "Re: mobile Thunderbird, long time user's request") | 0.0 |
| daily | 9.0× | 2026-12-08 | tb_version_major | 161 | 9 [1622268](https://support.mozilla.org/questions/1622268 "Maybe maybe not when sending gmail") [1622273](https://support.mozilla.org/questions/1622273 "Temporarily disable calendar sync when in area where google is blocked") | 1.0 |
| daily | new | 2026-12-10 | tb_version_major | 162 | 13 [1622623](https://support.mozilla.org/questions/1622623 "Event Reminders for Shared Calendars not popping up in Windows") [1622635](https://support.mozilla.org/questions/1622635 "Thunderbird cannot send emails from my Outlook.com account using OAuth2 SMTP aut") | 0.0 |
| daily | new | 2026-12-11 | tb_version_major | 162 | 10 [1622819](https://support.mozilla.org/questions/1622819 "How do I reset my primary password?") [1622879](https://support.mozilla.org/questions/1622879 "Thunderbird stopped downloading new eMails") | 0.0 |
| daily | new | 2026-12-14 | tb_version_major | 162 | 13 [1623294](https://support.mozilla.org/questions/1623294 "how do I change my password in an existing Thunderbird account") [1623295](https://support.mozilla.org/questions/1623295 "On a specific PC, parts of the message bodies in certain folders within Thunderb") | 0.0 |
| daily | new | 2026-12-15 | tb_version_major | 162 | 10 [1623489](https://support.mozilla.org/questions/1623489 "I am moving everyone from my old laptop to my new one and its not working! Help!") [1623494](https://support.mozilla.org/questions/1623494 "How Do I  Disable 'Donate' ads by Mozilla?") | 0.0 |
| daily | new | 2026-12-16 | tb_version_major | 162 | 18 [1623650](https://support.mozilla.org/questions/1623650 "Mensagem de erro ao baixar os mails de uma conta") [1623693](https://support.mozilla.org/questions/1623693 "messaggi eliminati  e archivio") | 0.0 |
| daily | new | 2026-12-17 | tb_version_major | 162 | 11 [1623838](https://support.mozilla.org/questions/1623838 "big crash ifo lost (locked duplicate)") [1623840](https://support.mozilla.org/questions/1623840 "big crash ifo lost") | 0.0 |
| daily | new | 2026-12-19 | tb_version_major | 162 | 15 [1624191](https://support.mozilla.org/questions/1624191 "In all my accounts that i have in thunderbird the @mail.com stopped working. ove") [1624193](https://support.mozilla.org/questions/1624193 "Win11 presentation of Tbird email inbox and mails is distasteful") | 0.0 |
| daily | 14.0× | 2026-12-21 | tb_version_major | 162 | 14 [1624471](https://support.mozilla.org/questions/1624471 "Show name only - not email address") [1624476](https://support.mozilla.org/questions/1624476 "Spellcheck results suddenly have a numeric annotation") | 1.0 |
| daily | 10.0× | 2026-12-22 | tb_version_major | 162 | 10 [1624606](https://support.mozilla.org/questions/1624606 "I can't send emails. Thunderbird reports my mailbox is 100% full and it's not.") [1624607](https://support.mozilla.org/questions/1624607 "I am adding to my request for support with a SMTP Screenshot") | 1.0 |
| daily | 7.0× | 2026-12-23 | tb_version_major | 162 | 14 [1624744](https://support.mozilla.org/questions/1624744 "Search does not find terms asked for") [1624749](https://support.mozilla.org/questions/1624749 "import calendar") | 2.0 |
| monthly | new | 2026-12 | tb_version_major | 160 | 13 [1621399](https://support.mozilla.org/questions/1621399 "Waarom krijg ik niet al mijn mails binnen?") [1621511](https://support.mozilla.org/questions/1621511 "Report Scam False Positive") | 0.0 |
| monthly | new | 2026-12 | tb_version_major | 161 | 82 [1621003](https://support.mozilla.org/questions/1621003 "When I try to delete email attachments the email and attachements get duplicated") [1621009](https://support.mozilla.org/questions/1621009 "Red wavy lines still shown although spellcheck disabled") | 0.0 |
| monthly | new | 2026-12 | tb_version_major | 162 | 179 [1621534](https://support.mozilla.org/questions/1621534 "I'm running 162 beta 4, it was open in behind a browser window, I could see the ") [1622411](https://support.mozilla.org/questions/1622411 "comcast.net email will not download to Thunderbird email") | 0.0 |
| weekly | new | 2026-11-30 | tb_version_major | 161 | 63 [1620723](https://support.mozilla.org/questions/1620723 "Single spacing setting?") [1620734](https://support.mozilla.org/questions/1620734 "Unable to authenticate AOL account in Thunderbird 161.0") | 0.0 |
| weekly | 9.0× | 2026-11-30 | tb_version_major | 160 | 9 [1620810](https://support.mozilla.org/questions/1620810 "Thunderbird and Windows Sleep") [1620817](https://support.mozilla.org/questions/1620817 "When will you enable an Auto Responder?") | 1.0 |
| weekly | new | 2026-12-07 | tb_version_major | 162 | 40 [1622411](https://support.mozilla.org/questions/1622411 "comcast.net email will not download to Thunderbird email") [1622481](https://support.mozilla.org/questions/1622481 "forgotten password") | 0.0 |
| weekly | 50.0× | 2026-12-07 | tb_version_major | 161 | 25 [1622084](https://support.mozilla.org/questions/1622084 "Recovering information from a Firefox profile will not work in Thunderbird becau") [1622093](https://support.mozilla.org/questions/1622093 "emails from 2005") | 0.5 |
| weekly | new | 2026-12-14 | tb_version_major | 162 | 81 [1623294](https://support.mozilla.org/questions/1623294 "how do I change my password in an existing Thunderbird account") [1623295](https://support.mozilla.org/questions/1623295 "On a specific PC, parts of the message bodies in certain folders within Thunderb") | 0.0 |
| weekly | new | 2026-12-21 | tb_version_major | 162 | 57 [1624471](https://support.mozilla.org/questions/1624471 "Show name only - not email address") [1624476](https://support.mozilla.org/questions/1624476 "Spellcheck results suddenly have a numeric annotation") | 0.0 |

</details>

<details markdown="1">
<summary>December 2026 trends, 7 rows</summary>

The Thunderbird versions named most often were:

| Value | Questions | Count per day |
|:--|--:|:--|
| v162 | 179 | `▁▁▁▁▁▁▁▁▂▆▅▄▃▆▅█▅▄▇▄▆▅▆▃▃▅▁` |
| v153 | 145 | `█▅▆▃▅▃▆▄▆▄▄▂▄▅▄▄▆▃▅▃▅▃▂▃▂▂▁` |
| v161 | 82 | `▅▃█▇▄▃▄▅▃▂▁▁▁▁▂▁▁▁▁▁▁▁▁▁▁▁▁` |
| v140 | 23 | `▁▃▁▃▃▁█▃▁▃▃▁▁▆▃▁▃▃▅▃▁▃▁▁▃▅▁` |
| v115 | 14 | `▁▃▃▁▁▃▃▃▁█▃▁▃▁▁▁▁▁▅▃▁▁▁▁▁▁▁` |
| v160 | 13 | `▁▅▅▅██▁▁▁▁▁█▅▅▁▁▁▁▅▁▁▁▁▅▁▁▁` |

The mail hosts named most often were:

| Value | Questions | Count per day |
|:--|--:|:--|
| m:gmail | 50 | `▅▄▁▄▂▁▅▇▄▂▅▅█▅▁▂▇▄▂▂▄▅▂▂▄▁▁` |
| m:microsoftemail | 50 | `▂▅▇█▂▂▄▂▄█▂▂▂▇▁▅▅▂▂▄▇▂▄▂▁▁▁` |
| m:yahooemail | 30 | `▁▁▅▅▅▁▅▃▅▆▅▁▃▃▃▃█▁▃▁▁▃▅▁▃▃▁` |
| m:mailcom | 15 | `▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▅█▂▅▂▄▁▁▁▁` |
| m:thundermail | 8 | `▁▁▅▁▁▁▅▁▅▅▁▁▁█▁▁▅▁▁▁▅▁▁▁▁▁▁` |
| m:spectrum | 7 | `▅▁▅▅▁▁▁▁▁▁▁▁▁▁▁▁▁▅▅▁▁▁█▁▁▁▁` |

The Thunderbird features named most often were:

| Value | Questions | Count per day |
|:--|--:|:--|
| feat:import_export | 16 | `▆█▃▃▁▆▆▁▁▁▁▃▁▃▁▁▃▁▃▁▁▁▃▁▁▁▁` |
| feat:attachments | 11 | `█▁▃▁▁▁▃▁▁▃▁▁▃▁▁▁▁▁▁▃▃▃▁▃▁▁▁` |
| feat:junk | 9 | `▅██▁▁▁▅▁▁▁▅▁▁▁▁▁▁▁▁▁▁█▁▁▁▁▁` |
| feat:calendar | 9 | `▁▁▁▁▁▁█▅▁▅▁▁▅█▁▁▅▁▁▁▁▁▅▁▁▁▁` |
| feat:addressbook | 8 | `▁█▁▁▁▁▁█▁█▁▁▁█▁▁▁█▁▁█▁▁██▁▁` |
| feat:spellcheck | 6 | `▅▁▁▁▁▁▁▅▁▁▁▁█▁▁▁▁▁▁▅▅▁▁▁▁▁▁` |

The protocols named most often were:

| Value | Questions | Count per day |
|:--|--:|:--|
| proto:imap | 48 | `▂▁▅▂▅▁▇▇▂█▂▄▁▂▁▂▅▅▁▂▅▂▇▇▁▄▁` |
| proto:smtp | 36 | `▃▅▁▃▅▃▃▆▅▆▁▃▃▅▃▃█▁▁▁▆▆▅▁▁▅▁` |
| proto:pop | 29 | `▃▆▁▆▃▁▅▅█▁▁▁▃▁▃▁▅▁▃▅▃▁█▃▁▁▁` |
| proto:oauth | 15 | `▁▁▃▁▅▁▁▃▃▃▁▁▁▁▁▅█▁▃▁▁▁▅▁▁▁▁` |
| proto:caldav | 1 | `▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁█▁▁▁▁▁▁▁▁▁▁` |
| proto:ews | 1 | `▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁█▁▁▁▁▁▁▁▁▁▁` |

The antivirus products named most often were:

| Value | Questions | Count per day |
|:--|--:|:--|
| av:mcafee | 4 | `▁▁▁▁▁▁▁▅▁▅▁▁▁▁▁█▁▁▁▁▁▁▁▁▁▁▁` |
| av:defender | 2 | `▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁█▁▁▁▁▁█▁▁▁▁▁` |
| av:bitdefender | 2 | `▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁█▁█▁▁▁▁▁▁` |
| av:avast | 1 | `▁▁▁▁█▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁` |
| av:norton | 1 | `▁▁▁▁▁▁▁▁▁▁▁▁▁▁█▁▁▁▁▁▁▁▁▁▁▁▁` |
| av:zonealarm | 1 | `▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁█▁▁▁▁▁▁▁▁▁▁` |

The operating systems named most often were:

| Value | Questions | Count per day |
|:--|--:|:--|
| os:windows | 486 | `▇▇█▅▄▄▇▇▅▆▅▄▄█▆█▇▄█▄▆▅▅▄▃▄▁` |
| os:linux | 63 | `▂▃█▆▇▁▃▁▆▇▆▃▇▅▁█▂▆▂▁▃▂▂▂▂▃▁` |
| os:macos | 35 | `█▁▃█▃▁▃▁██▆▁▃▃▃▃▆▆▆█▆▁▁▃▁▆▁` |
| os:android | 6 | `▁▁▁▁▁▁▁▁▁▁▁▁▁▁█▁█▁▁▁▁▁████▁` |
| os:other | 4 | `▁▁▁▁▁▁█▁▁█▁▁▁█▁▁▁▁▁▁▁▁▁▁▁█▁` |

The macOS releases named most often were:

| Value | Questions | Count per day |
|:--|--:|:--|
| macos:golden_gate | 2 | `▁▁▁▁▁▁▁▁▁█▁▁▁▁▁▁█▁▁▁▁▁▁▁▁▁▁` |
| macos:tahoe | 2 | `▁▁▁▁▁▁▁▁▁▁█▁▁█▁▁▁▁▁▁▁▁▁▁▁▁▁` |
| macos:monterey | 1 | `█▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁` |
| macos:sierra | 1 | `▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁█▁▁▁▁▁▁▁▁▁` |
| macos:ventura | 1 | `▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁█▁▁▁▁▁▁▁` |


</details>

---

The tool ran its detectors at daily, weekly and monthly grain. A weekly period counts toward December 2026 when its week overlaps the month. Version×cause needs a known Thunderbird version, which the data carries only from 2026-02 onward. Cause-level uses all history. The full spike tables are in `PROJECT1/desktop-{daily,weekly,monthly}-{single,version-cause}-spikes.csv`.
