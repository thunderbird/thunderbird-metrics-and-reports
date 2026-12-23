---
layout: base
title: "2026-11 exec summary: Thunderbird Desktop support spikes"
---

# November 2026: Thunderbird Desktop support spikes

Executive summary for 2026-11. It covers 802 Thunderbird Desktop support questions. The tool wrote this page on 2026-12-23 05:31 UTC. No AI read the questions. The tool uses regular expressions and standard statistics only.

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

## November 2026: 20 spikes to investigate

14 of them tie to a Thunderbird version. 6 of them are cause-level. Every row is in the collapsed blocks below.

In short: Calendar and OAuth. Both are in [What stands out](#what-stands-out), with 7 smaller clusters.

| Detector | daily | weekly | monthly |
|:--|--:|--:|--:|
| version×cause (a release caused the problem) | 6 | 8 | 0 |
| cause-level (mail host, protocol, antivirus, feature) | 1 | 4 | 1 |

Three more numbers for context:

- Volume: 802 questions. 387 of them (48%) carry a cause tag. The count per day was `▆▇▇▆▆▆▅▅▇▇█▇▇▅▆█▇▆▇▅▄▄▇█▅█▅▃▃▆`, one block per day from November 1 to November 30.
- Answers: 640 of the 802 questions (80%) got an answer from somebody other than the person who asked. The middle time to the first answer was 2.0 hours.
- Release-adoption version spikes: 36. Users move to a new release, so the bare counts rise. These are not incidents.

Every spike row, with its example questions, is in [All November 2026 detail](#all-november-2026-detail) below.

## What stands out {#what-stands-out}

1. Calendar ([`feat:calendar`](explorer.html#grain=monthly&cause=feat:calendar&period=2026-11), 3 spikes): 24 questions in November, under the monthly bar. It peaked on 2026-11-01 at 9.3 times expected, on Thunderbird 159.
2. OAuth ([`proto:oauth`](explorer.html#grain=monthly&cause=proto:oauth&period=2026-11), 2 spikes): 18 questions in November, under the monthly bar. It peaked in the week of 2026-10-26 at 7.1 times expected, on Thunderbird 158.
3. SMTP ([`proto:smtp`](explorer.html#grain=monthly&cause=proto:smtp&period=2026-11), 2 spikes): 51 questions in November, under the monthly bar. It peaked on 2026-11-15 at 6.9 times expected, on Thunderbird 153. On the LLM page: [issue 9](../../../LLM_INSIGHTS/REPORTS/desktop/monthly-summary-2026-11-vs-2026-10.html#p1-proto-smtp).
4. IMAP ([`proto:imap`](explorer.html#grain=monthly&cause=proto:imap&period=2026-11), 2 spikes): 82 questions in November, under the monthly bar. It peaked on 2026-11-21 at 6.5 times expected, on Thunderbird 160.
5. Gmail ([`m:gmail`](explorer.html#grain=monthly&cause=m:gmail&period=2026-11), 3 spikes): 85 questions in November, under the monthly bar. It peaked on 2026-11-10 at 6.0 times expected, on Thunderbird 153. On the LLM page: [issue 4](../../../LLM_INSIGHTS/REPORTS/desktop/monthly-summary-2026-11-vs-2026-10.html#p1-m-gmail).

4 more clusters fired: [`m:spectrum`](explorer.html#grain=monthly&cause=m:spectrum&period=2026-11) (LLM [issue 3](../../../LLM_INSIGHTS/REPORTS/desktop/monthly-summary-2026-11-vs-2026-10.html#p1-m-spectrum)), [`m:comcast`](explorer.html#grain=monthly&cause=m:comcast&period=2026-11), [`feat:import_export`](explorer.html#grain=monthly&cause=feat:import_export&period=2026-11) (LLM [issue 12](../../../LLM_INSIGHTS/REPORTS/desktop/monthly-summary-2026-11-vs-2026-10.html#p1-feat-import-export)), [`m:thundermail`](explorer.html#grain=monthly&cause=m:thundermail&period=2026-11). They are in the detail below.

In 4 clusters, fewer than 60% of the questions got an answer: `v159 × feat:calendar` on 2026-11-01 (25% answered), `v153 × m:gmail` on 2026-11-10 (40% answered), `v158 × proto:oauth` in the week of 2026-10-26 (0% answered), `v153 × proto:oauth` in the week of 2026-10-26 (50% answered).

## Seen by one side only {#seen-by-one-side-only}

The [LLM Insights page for November 2026](../../../LLM_INSIGHTS/REPORTS/desktop/monthly-summary-2026-11-vs-2026-10.html) groups the same questions into named problems with Claude. It ran on the spike files of its own day, so a spike that fired later is missing there.

Spikes with no issue on the LLM page: `feat:calendar`, `m:comcast`, `m:thundermail`, `proto:imap`, `proto:oauth`. Their questions are too few, or they spread over several problems.

Issues on the LLM page that no spike points to. No spiking tag covers a quarter of their questions, so this page cannot show them:

- [Cannot receive mail / no new messages arriving (generic)](../../../LLM_INSIGHTS/REPORTS/desktop/monthly-summary-2026-11-vs-2026-10.html#issue-1), 35 questions
- [Account setup wizard/Account Hub failures with correct credentials](../../../LLM_INSIGHTS/REPORTS/desktop/monthly-summary-2026-11-vs-2026-10.html#issue-2), 34 questions
- [POP3 download stalls/timeouts and duplicate downloads](../../../LLM_INSIGHTS/REPORTS/desktop/monthly-summary-2026-11-vs-2026-10.html#issue-5), 14 questions
- [Messages missing from folders / folder view empty](../../../LLM_INSIGHTS/REPORTS/desktop/monthly-summary-2026-11-vs-2026-10.html#issue-6), 18 questions
- [Forgotten account/master password recovery](../../../LLM_INSIGHTS/REPORTS/desktop/monthly-summary-2026-11-vs-2026-10.html#issue-7), 24 questions
- [Profile not loaded / new empty profile after update, accounts and mail missing](../../../LLM_INSIGHTS/REPORTS/desktop/monthly-summary-2026-11-vs-2026-10.html#issue-8), 15 questions
- [Thunderbird will not launch / 'already running' lingering process](../../../LLM_INSIGHTS/REPORTS/desktop/monthly-summary-2026-11-vs-2026-10.html#issue-10), 13 questions
- [Global search / Search Messages dialog broken (TB160 add-on conflict)](../../../LLM_INSIGHTS/REPORTS/desktop/monthly-summary-2026-11-vs-2026-10.html#issue-11), 13 questions

## Two limits of these dates

Read the date of a spike as the day users came to the support site, not as the day the problem started. Users retry and wait before they post, so a spike usually dates days after the start of a problem, often close to the fix. Use this page to find clusters of pain, not to detect a live incident.

A closed month can also change its verdict later. The tool measures each rise against the rate of that cause across all history. Questions that arrive later therefore move the expected count for a past month. Rows can cross the threshold in both directions, and the answered percentage rises as late answers land. This page regenerates every day, and each day's version is committed, so `git log -p` on this file shows how the verdict moved.

<details markdown="1">
<summary>Near misses (within about 25% of the threshold), 8 rows</summary>

The tool runs the same detectors a second time at 0.75 times the thresholds. The rows below came out of that second run and did not clear the real thresholds. They are not incidents. They are context, so that a quiet month is not read as a clean month.

Version and cause together:

| Grain | Lift | When | Version × Cause | Questions | Served | Example questions |
|:--|--:|:--|:--|--:|:--|:--|
| weekly | 2.7× | 2026-10-26 | v153 × feat:attachments | 4 | 75% answered, 2.4h | [1614267](https://support.mozilla.org/questions/1614267 "Problema invio allegati") [1614411](https://support.mozilla.org/questions/1614411 "Why are Symbolic links in thunderbird attachments replaced with target?") [1614932](https://support.mozilla.org/questions/1614932 "Ifound an email using search but the contents are empty How can I see contents/a") [1614975](https://support.mozilla.org/questions/1614975 "Adding attachments") |
| monthly | 2.6× | 2026-11 | v153 × m:spectrum | 10 | 100% answered, 0.7h | [1616162](https://support.mozilla.org/questions/1616162 "How do I change email servers?") [1616527](https://support.mozilla.org/questions/1616527 "Issues with spectrum email") [1616852](https://support.mozilla.org/questions/1616852 "Can't send emails due to an error for the outgoing server") [1617262](https://support.mozilla.org/questions/1617262 "Why is it so difficult to send emails the past couple of months?") [1617296](https://support.mozilla.org/questions/1617296 "Getting this message below when sending emails, but other times it works fine.") [1618113](https://support.mozilla.org/questions/1618113 "Using Gmail as Pop account login / folder issues") +4 |
| weekly | 2.5× | 2026-11-09 | v160 × proto:smtp | 6 | 100% answered, 1.7h | [1617328](https://support.mozilla.org/questions/1617328 "Hotmail account: OAuth2 sign-in succeeds but IMAP/POP always fails with ＂Authent") [1617851](https://support.mozilla.org/questions/1617851 "I cannot get my username@msn.com to work on Thunderbirds") [1617891](https://support.mozilla.org/questions/1617891 "Impossibile configurare email Aruba su Thunderbird - errore IMAP") [1617945](https://support.mozilla.org/questions/1617945 "OTENET (Greece) POP3 account receives mail fine, but outgoing smtp.otenet.gr fai") [1618004](https://support.mozilla.org/questions/1618004 "Cant add time warner/ spectrum mail.twc.com account to thunderbird.") [1618112](https://support.mozilla.org/questions/1618112 "Can't send emails since about Nov 1") |
| weekly | 2.4× | 2026-11-02 | v159 × feat:junk | 5 | 60% answered, 2.5h | [1615531](https://support.mozilla.org/questions/1615531 "Thunderbird does not download SPAM until I open the spam folder") [1615533](https://support.mozilla.org/questions/1615533 "Thunderbird has changed!  I now have 2 spam folders and my normal senders are go") [1615795](https://support.mozilla.org/questions/1615795 "Spam Folder") [1615828](https://support.mozilla.org/questions/1615828 "Spam folder shows there are messages but when I open it nothing is there.") [1616310](https://support.mozilla.org/questions/1616310 "De map Prullenbak (eerst Trash) wordt na een bepaalde tijd ongewenst automatisch") |
| weekly | 2.4× | 2026-11-30 | v153 × proto:smtp | 6 | 100% answered, 1.1h | [1620934](https://support.mozilla.org/questions/1620934 "Outgoing email is slow and doesn't always work.") [1621209](https://support.mozilla.org/questions/1621209 "Today - trouble between thunderbird andearthlink.net") [1621423](https://support.mozilla.org/questions/1621423 "My ISP is Optus. My outgoing mail works okay. Change to ISP Starlink. My outgoin") [1621791](https://support.mozilla.org/questions/1621791 "I am trying to learn thunderbird having used outlook most often recently.") [1621951](https://support.mozilla.org/questions/1621951 "Unable to send any messages") [1622027](https://support.mozilla.org/questions/1622027 "Laatste versie van Thunderbird gedownload maar ik kom niet verder fan het introd") |
| weekly | 2.3× | 2026-11-30 | v153 × proto:pop | 6 | 100% answered, 5.2h | [1620932](https://support.mozilla.org/questions/1620932 "Tags on emails not remaining attached") [1621209](https://support.mozilla.org/questions/1621209 "Today - trouble between thunderbird andearthlink.net") [1621352](https://support.mozilla.org/questions/1621352 "what do I do about an error message that says: Sending of username did not succe") [1621766](https://support.mozilla.org/questions/1621766 "Mails cannot be retrieved (POP) from Yahoo although authentification works fine.") [1621791](https://support.mozilla.org/questions/1621791 "I am trying to learn thunderbird having used outlook most often recently.") [1621853](https://support.mozilla.org/questions/1621853 "Cannot login to Yahoo accounts") |

Cause alone:

| Grain | Rise | When | Cause | Questions | Served | Baseline | Example questions |
|:--|--:|:--|:--|--:|:--|--:|:--|
| weekly | 2.6× | 2026-11-09 | feat:import_export | 9 | 78% answered, 1.3h | 3.5 | [1616855](https://support.mozilla.org/questions/1616855 "HOW TO MIGRATE TASKS FROM OUTLOOK TO THUNDERBIRD V153.6.0ESR") [1616880](https://support.mozilla.org/questions/1616880 "Migrating from Outlook for Mac to Thunderbird") [1616937](https://support.mozilla.org/questions/1616937 "how do I import my addressbook to new email account") [1617478](https://support.mozilla.org/questions/1617478 "Thunderbird 159.0 manual backup throwing filename too long messages") [1617503](https://support.mozilla.org/questions/1617503 "how to export messages to text in bulk") [1617675](https://support.mozilla.org/questions/1617675 "Import from Outlook") +3 |
| weekly | 2.3× | 2026-11-02 | feat:addressbook | 7 | 100% answered, 1.2h | 3.0 | [1615608](https://support.mozilla.org/questions/1615608 "Need to download address book but cannot find MAB file, only abook.sqlite files") [1615725](https://support.mozilla.org/questions/1615725 "Why can't I edit my contacts in yahoo.co.uk") [1615821](https://support.mozilla.org/questions/1615821 "How to move entries between address books and import") [1616089](https://support.mozilla.org/questions/1616089 "I just transferred Thunderbird to new laptop. emails are still there but not con") [1616151](https://support.mozilla.org/questions/1616151 "Address Book Every Entry Is Duplicated") [1616334](https://support.mozilla.org/questions/1616334 "The functionality of the addressbook is frustrating") +1 |


</details>

---

## All November 2026 detail {#all-november-2026-detail}

<details markdown="1">
<summary>Version × cause spikes, 14 rows</summary>

| Grain | Lift | When | Version × Cause | Questions | Served | Novelty | Example questions |
|:--|--:|:--|:--|--:|:--|:--|:--|
| daily | 9.3× | 2026-11-01 | v159 × feat:calendar | 4 | 25% answered (below 60%), 0.5h | spreading | [1615309](https://support.mozilla.org/questions/1615309 "When I create an event in the Thunderbird calendar and enter text in the “Detail") [1615363](https://support.mozilla.org/questions/1615363 "TB 159 - Graph Calendar not automatically detected on account setup") [1615397](https://support.mozilla.org/questions/1615397 "Make Calendar Notification Window AlwaysOnTop") [1615399](https://support.mozilla.org/questions/1615399 "＂Thunderbird＂ access to Calendar functions are NOT FUNCTIONING at all. Thanks fo") |
| weekly | 7.1× | 2026-10-26 | v158 × proto:oauth | 5 | 0% answered (below 60%) | spreading | [1614222](https://support.mozilla.org/questions/1614222 "Outlook.de receives mail but cannot send with OAuth2: “SmtpClientAuthentication ") [1614358](https://support.mozilla.org/questions/1614358 "Thunderbird has stopped downloading emails from Yahoo") [1614376](https://support.mozilla.org/questions/1614376 "Outlook email account can receive mail but loses authentication and stop sending") [1614513](https://support.mozilla.org/questions/1614513 "Thunderbird 158.1 receives emails from my new Outlook.com account but cannot sen") [1614656](https://support.mozilla.org/questions/1614656 "Authentication Failure (outlook)") |
| daily | 6.9× | 2026-11-15 | v153 × proto:smtp | 4 | 75% answered, 1.9h | spreading | [1618157](https://support.mozilla.org/questions/1618157 "I can receive Thunderbird message but I cannot send.") [1618242](https://support.mozilla.org/questions/1618242 "Email body is not showing in Thundirbird, but is visible in Apple Mail") [1618251](https://support.mozilla.org/questions/1618251 "Ogni volta che apro Thunderbird con più finestre aperte, si blocca con il menu v") [1618325](https://support.mozilla.org/questions/1618325 "New Outlook.com account – SMTP OAuth2 fails with “SmtpClientAuthentication is di") |
| daily | 6.5× | 2026-11-21 | v160 × proto:imap | 4 | 75% answered, 23.1h | spreading | [1619242](https://support.mozilla.org/questions/1619242 "Incoming emails are duplicated") [1619318](https://support.mozilla.org/questions/1619318 "problem with deleted items") [1619329](https://support.mozilla.org/questions/1619329 "Cannot setup Cogeco email in Thunderbird....error ＂cannot find server＂ all setti") [1619368](https://support.mozilla.org/questions/1619368 "Deletes and moves of e-mail messages from IMAP-inbox not synced to server") |
| daily | 6.0× | 2026-11-10 | v153 × m:gmail | 5 | 40% answered (below 60%), 2.0h | spreading | [1617146](https://support.mozilla.org/questions/1617146 "I have one email that will not allow other emails to forward to it (inbox doesn'") [1617152](https://support.mozilla.org/questions/1617152 "Thunderbird cannot send emails from multiple accounts – SMTP timeouts and OAuth2") [1617168](https://support.mozilla.org/questions/1617168 "email scomparse") [1617219](https://support.mozilla.org/questions/1617219 "missing emails") [1617255](https://support.mozilla.org/questions/1617255 "su un PC non scarico più la posta di una casella Aruba e di una casella Gmail") |
| weekly | 5.4× | 2026-10-26 | v159 × feat:calendar | 10 | 70% answered, 17.5h | spreading | [1614718](https://support.mozilla.org/questions/1614718 "How do I turn off the sound for event notifications in the calendar?") [1614764](https://support.mozilla.org/questions/1614764 "My calendar stopped working (will not load my calendars), cannot change day , mo") [1614798](https://support.mozilla.org/questions/1614798 "Das Update killt den Kalender") [1614819](https://support.mozilla.org/questions/1614819 "il calendario non funziona") [1614962](https://support.mozilla.org/questions/1614962 "159.0 - Calendar is blanked post-update, & my Advanced Settings screens don't ma") [1615035](https://support.mozilla.org/questions/1615035 "How do I connect to a Microsoft 365 calendar with the new 159 version of Thunder") +4 |
| weekly | 4.2× | 2026-11-09 | v153 × m:spectrum | 5 | 100% answered, 0.2h | recurring | [1616852](https://support.mozilla.org/questions/1616852 "Can't send emails due to an error for the outgoing server") [1617262](https://support.mozilla.org/questions/1617262 "Why is it so difficult to send emails the past couple of months?") [1617296](https://support.mozilla.org/questions/1617296 "Getting this message below when sending emails, but other times it works fine.") [1618113](https://support.mozilla.org/questions/1618113 "Using Gmail as Pop account login / folder issues") [1618157](https://support.mozilla.org/questions/1618157 "I can receive Thunderbird message but I cannot send.") |
| daily | 4.2× | 2026-11-15 | v153 × proto:imap | 4 | 100% answered, 1.2h | spreading | [1618159](https://support.mozilla.org/questions/1618159 "Error on login to server") [1618251](https://support.mozilla.org/questions/1618251 "Ogni volta che apro Thunderbird con più finestre aperte, si blocca con il menu v") [1618320](https://support.mozilla.org/questions/1618320 "Reordering accounts in left pane; non-GUI method feasible?") [1618325](https://support.mozilla.org/questions/1618325 "New Outlook.com account – SMTP OAuth2 fails with “SmtpClientAuthentication is di") |
| weekly | 3.7× | 2026-11-16 | v160 × m:comcast | 4 | 100% answered, 3.0h | spreading | [1618507](https://support.mozilla.org/questions/1618507 "There's no message preview in 3 row cards view") [1619426](https://support.mozilla.org/questions/1619426 "Is it possible to  get Thunderbird  email bon my phone and pc atvthe same  eithb") [1619429](https://support.mozilla.org/questions/1619429 "Sync emails  with  pc and Samsung  phone (locked duplicate)") [1619430](https://support.mozilla.org/questions/1619430 "Thunderbird    oin  pc and  Samsung phone") |
| weekly | 3.3× | 2026-11-09 | v159 × feat:import_export | 4 | 75% answered, 1.9h | spreading | [1616880](https://support.mozilla.org/questions/1616880 "Migrating from Outlook for Mac to Thunderbird") [1616937](https://support.mozilla.org/questions/1616937 "how do I import my addressbook to new email account") [1617478](https://support.mozilla.org/questions/1617478 "Thunderbird 159.0 manual backup throwing filename too long messages") [1617675](https://support.mozilla.org/questions/1617675 "Import from Outlook") |
| weekly | 3.2× | 2026-11-09 | v153 × proto:smtp | 10 | 70% answered, 0.8h | spreading | [1616745](https://support.mozilla.org/questions/1616745 "Cannot send mail, SMTP server password lost") [1616852](https://support.mozilla.org/questions/1616852 "Can't send emails due to an error for the outgoing server") [1617152](https://support.mozilla.org/questions/1617152 "Thunderbird cannot send emails from multiple accounts – SMTP timeouts and OAuth2") [1617296](https://support.mozilla.org/questions/1617296 "Getting this message below when sending emails, but other times it works fine.") [1618090](https://support.mozilla.org/questions/1618090 "Receiving a can't connect to server error trying to send email also not receivin") [1618113](https://support.mozilla.org/questions/1618113 "Using Gmail as Pop account login / folder issues") +4 |
| weekly | 3.2× | 2026-11-30 | v153 × feat:import_export | 4 | 100% answered, 1.4h | spreading | [1621120](https://support.mozilla.org/questions/1621120 "come posso importare delle cartelle locali di posta da un pc ad un altro") [1621368](https://support.mozilla.org/questions/1621368 "Can  I backup Local Folders before compacting") [1621421](https://support.mozilla.org/questions/1621421 "After creating a THUNDERBIRD BACKUP with a WD My Passport HD then how do I acces") [1622036](https://support.mozilla.org/questions/1622036 "I get the message ＂ Nothing can be imported from the selected source＂ when I try") |
| daily | 3.1× | 2026-11-05 | v159 × m:gmail | 4 | 75% answered, 8.4h | spreading | [1616042](https://support.mozilla.org/questions/1616042 "How do I unsync my old email account that no longer exists from Thunderbird?") [1616054](https://support.mozilla.org/questions/1616054 "About the Gmail Data Transfer to Thunderbird") [1616142](https://support.mozilla.org/questions/1616142 "Google Caldav: Microsoft meeting notices stored locally but not on Google calend") [1616165](https://support.mozilla.org/questions/1616165 "One email account will not open.") |
| weekly | 3.0× | 2026-10-26 | v153 × proto:oauth | 4 | 50% answered (below 60%), 2.9h | spreading | [1614258](https://support.mozilla.org/questions/1614258 "Yahoo-Mail lässt sich in Thunderbird 153.5 unter macOS nicht anmelden – „Es ist ") [1614417](https://support.mozilla.org/questions/1614417 "Thunderbird Hotmail Problem") [1614449](https://support.mozilla.org/questions/1614449 "I am receiving regular Thunderbird notifications of errors for a Yahoo mail acco") [1615236](https://support.mozilla.org/questions/1615236 "Outlook.com SMTP OAuth2 authentication fails with error 535 despite successful s") |

</details>

<details markdown="1">
<summary>Cause-level spikes (mail host, protocol, antivirus, feature), 6 rows</summary>

| Grain | Rise | When | Cause | Questions | Served | Baseline | Example questions |
|:--|--:|:--|:--|--:|:--|--:|:--|
| weekly | 5.5× | 2026-11-16 | m:spectrum | 11 | 91% answered, 0.6h | 2.0 | [1618347](https://support.mozilla.org/questions/1618347 "Spectrum RoadRunner outgoing email no longer working with thunderbird?") [1618349](https://support.mozilla.org/questions/1618349 "I have major issues connecting my Spectrum twc email account up with Thunderbird") [1618355](https://support.mozilla.org/questions/1618355 "CONNECTION TO SERVER MAIL.twc.COM TIMED OUT.") [1618459](https://support.mozilla.org/questions/1618459 "Thunderbird timeing out") [1618677](https://support.mozilla.org/questions/1618677 "My Thunderbird account has three emails, the two gmails work fine but the Spectr") [1618703](https://support.mozilla.org/questions/1618703 "＂An error occurred with POP3 mail server mail.twc.com..cannot connect ...error 1") +5 |
| weekly | 5.0× | 2026-11-09 | m:spectrum | 10 | 100% answered, 1.1h | 2.0 | [1616852](https://support.mozilla.org/questions/1616852 "Can't send emails due to an error for the outgoing server") [1616944](https://support.mozilla.org/questions/1616944 "connectivity issues with mail.twc.com") [1617262](https://support.mozilla.org/questions/1617262 "Why is it so difficult to send emails the past couple of months?") [1617296](https://support.mozilla.org/questions/1617296 "Getting this message below when sending emails, but other times it works fine.") [1617962](https://support.mozilla.org/questions/1617962 "Cannot send email from T-bird; get an outgoing server port error. This is a rece") [1618004](https://support.mozilla.org/questions/1618004 "Cant add time warner/ spectrum mail.twc.com account to thunderbird.") +4 |
| weekly | 4.0× | 2026-10-26 | feat:calendar | 16 | 62% answered, 14.1h | 4.0 | [1614162](https://support.mozilla.org/questions/1614162 "Subscribed (internet) calendars disappear") [1614410](https://support.mozilla.org/questions/1614410 "Calendar sidebar - missing data for series") [1614493](https://support.mozilla.org/questions/1614493 "Calendar Event Automatically Created from Email") [1614652](https://support.mozilla.org/questions/1614652 "How do I stop notifications from one calendar?") [1614718](https://support.mozilla.org/questions/1614718 "How do I turn off the sound for event notifications in the calendar?") [1614764](https://support.mozilla.org/questions/1614764 "My calendar stopped working (will not load my calendars), cannot change day , mo") +10 |
| daily | 3.6× | 2026-11-10 | m:gmail | 9 | 67% answered, 3.6h | 2.5 | [1617048](https://support.mozilla.org/questions/1617048 "How can I change to new email provider but keep all my folders?") [1617070](https://support.mozilla.org/questions/1617070 "Outlook.com IMAP OAuth2 fails with ＂User is authenticated but not connected＂") [1617146](https://support.mozilla.org/questions/1617146 "I have one email that will not allow other emails to forward to it (inbox doesn'") [1617152](https://support.mozilla.org/questions/1617152 "Thunderbird cannot send emails from multiple accounts – SMTP timeouts and OAuth2") [1617168](https://support.mozilla.org/questions/1617168 "email scomparse") [1617219](https://support.mozilla.org/questions/1617219 "missing emails") +3 |
| weekly | 3.5× | 2026-11-02 | m:spectrum | 7 | 86% answered, 2.4h | 2.0 | [1616136](https://support.mozilla.org/questions/1616136 "Intermittent server refusals on Spectrum") [1616162](https://support.mozilla.org/questions/1616162 "How do I change email servers?") [1616242](https://support.mozilla.org/questions/1616242 "Issue is with spectrum server mail.twc.com   error message sending and rec e mai") [1616383](https://support.mozilla.org/questions/1616383 "Not able to send mail") [1616508](https://support.mozilla.org/questions/1616508 "Keeps asking for passwords") [1616527](https://support.mozilla.org/questions/1616527 "Issues with spectrum email") +1 |
| monthly | 3.2× | 2026-11 | m:thundermail | 8 | 75% answered, 8.9h | 2.5 | [1615316](https://support.mozilla.org/questions/1615316 "Folders disappear (bug2087454)") [1616030](https://support.mozilla.org/questions/1616030 "How to add an additional e-dress to my Thundermail account.") [1616772](https://support.mozilla.org/questions/1616772 "Thunderbird / Thundermail") [1618251](https://support.mozilla.org/questions/1618251 "Ogni volta che apro Thunderbird con più finestre aperte, si blocca con il menu v") [1618778](https://support.mozilla.org/questions/1618778 "I installed Thunderbird without Thundermail account. Now I'm locked out of my em") [1620206](https://support.mozilla.org/questions/1620206 "Cannot add new Thundermail account to established Thunderbird installation") +2 |

</details>

<details markdown="1">
<summary>Release-adoption version and operating-system spikes (not incidents), 36 rows</summary>

Version and operating system are filters, not causes. A rise in the bare count of one version is release adoption, not a regression. The rows are here for manual checking only.

| Grain | Rise | When | Dimension | Value | Questions | Baseline |
|:--|--:|:--|:--|:--|:--|--:|
| daily | new | 2026-11-01 | tb_version_major | 159 | 14 [1615309](https://support.mozilla.org/questions/1615309 "When I create an event in the Thunderbird calendar and enter text in the “Detail") [1615314](https://support.mozilla.org/questions/1615314 "I got a mail from Roundcube Webmail who asks me to upgrade. Shoul I upgrade?") | 0.0 |
| daily | new | 2026-11-02 | tb_version_major | 159 | 20 [1615502](https://support.mozilla.org/questions/1615502 "Unable to create a new email Folder") [1615510](https://support.mozilla.org/questions/1615510 "Wie kann die Schriftfarbe in Thunderbird/Terminkalender/Neuer Termin/Beschreibun") | 0.0 |
| daily | new | 2026-11-03 | tb_version_major | 159 | 15 [1615642](https://support.mozilla.org/questions/1615642 "I can't get Thunderbird to go due to password problems") [1615655](https://support.mozilla.org/questions/1615655 "Deleted emails Not showing in trash folder") | 0.0 |
| daily | new | 2026-11-05 | tb_version_major | 159 | 14 [1616042](https://support.mozilla.org/questions/1616042 "How do I unsync my old email account that no longer exists from Thunderbird?") [1616054](https://support.mozilla.org/questions/1616054 "About the Gmail Data Transfer to Thunderbird") | 0.0 |
| daily | new | 2026-11-06 | tb_version_major | 159 | 13 [1616228](https://support.mozilla.org/questions/1616228 "thunderbird keeps asking for a password before sending email") [1616236](https://support.mozilla.org/questions/1616236 "cannot download my email, connection times out right away") | 0.0 |
| daily | new | 2026-11-07 | tb_version_major | 159 | 8 [1616454](https://support.mozilla.org/questions/1616454 "Stop double spacing in composition editor") [1616485](https://support.mozilla.org/questions/1616485 "email transferred from internode to messenger co") | 0.0 |
| daily | new | 2026-11-08 | tb_version_major | 159 | 11 [1616602](https://support.mozilla.org/questions/1616602 "Exactly how to export my Thunderbird Calendar to an .ics file?") [1616639](https://support.mozilla.org/questions/1616639 "How do I change the page zoom so the emails stay at ＂110＂ or ＂125＂ like in a bro") | 0.0 |
| daily | new | 2026-11-09 | tb_version_major | 159 | 18 [1616747](https://support.mozilla.org/questions/1616747 "Why is my email blocked?") [1616749](https://support.mozilla.org/questions/1616749 "159.0 (64-bit) update zapped my email account (gmail)") | 0.0 |
| daily | 26.0× | 2026-11-10 | tb_version_major | 159 | 13 [1617020](https://support.mozilla.org/questions/1617020 "How do I set rules to send emails from a certain email address into a folder/acc") [1617048](https://support.mozilla.org/questions/1617048 "How can I change to new email provider but keep all my folders?") | 0.5 |
| daily | new | 2026-11-13 | tb_version_major | 160 | 15 [1617794](https://support.mozilla.org/questions/1617794 "Problem with synk between Samsung S23 and Thunderbird version 160") [1617825](https://support.mozilla.org/questions/1617825 "Autocomplete an email on MACOS") | 0.0 |
| daily | new | 2026-11-16 | tb_version_major | 160 | 23 [1618341](https://support.mozilla.org/questions/1618341 "Some emails I send are not appearing in my sent folder") [1618349](https://support.mozilla.org/questions/1618349 "I have major issues connecting my Spectrum twc email account up with Thunderbird") | 0.0 |
| daily | new | 2026-11-17 | tb_version_major | 160 | 13 [1618535](https://support.mozilla.org/questions/1618535 "The email account list on the left side will not order all emails under Unified") [1618541](https://support.mozilla.org/questions/1618541 "How do I add two Exchange Onprem accounts to Thunderbird?") | 0.0 |
| daily | new | 2026-11-19 | tb_version_major | 160 | 10 [1618916](https://support.mozilla.org/questions/1618916 "I don't want a reading pane.") [1618918](https://support.mozilla.org/questions/1618918 "Cannot switch from POP to IMAP account") | 0.0 |
| daily | new | 2026-11-22 | tb_version_major | 160 | 9 [1619391](https://support.mozilla.org/questions/1619391 "Thunderbird very slow to sync with gmail") [1619397](https://support.mozilla.org/questions/1619397 "looking for profile after botched computer upgrade") | 0.0 |
| daily | 26.0× | 2026-11-23 | tb_version_major | 160 | 13 [1619535](https://support.mozilla.org/questions/1619535 "Unread count discrepancy") [1619545](https://support.mozilla.org/questions/1619545 "all mails deleted") | 0.5 |
| daily | 10.7× | 2026-11-24 | tb_version_major | 160 | 16 [1619713](https://support.mozilla.org/questions/1619713 "is there a limit to number of sub-folders allowed in thunderbird") [1619724](https://support.mozilla.org/questions/1619724 "Thunderbirdで、2026年11月4日以降、Yahoo!メールは送受信できず、ぷららメールも受信はできるものの送信できない状態が、2台のPCで続いていま") | 1.5 |
| daily | new | 2026-11-26 | tb_version_major | 161 | 12 [1620085](https://support.mozilla.org/questions/1620085 "color labels") [1620091](https://support.mozilla.org/questions/1620091 "On 11/18/26 Bluebird locked me out - what happened?") | 0.0 |
| daily | new | 2026-11-27 | tb_version_major | 161 | 11 [1620283](https://support.mozilla.org/questions/1620283 "When I delete an e-mail, it opens the next e-mail, how to stop") [1620311](https://support.mozilla.org/questions/1620311 "PDF attachments from Thunderbird fail DKIM at Microsoft; the same PDFs pass from") | 0.0 |
| daily | new | 2026-11-30 | tb_version_major | 161 | 11 [1620723](https://support.mozilla.org/questions/1620723 "Single spacing setting?") [1620734](https://support.mozilla.org/questions/1620734 "Unable to authenticate AOL account in Thunderbird 161.0") | 0.0 |
| monthly | new | 2026-11 | tb_version_major | 158 | 16 [1615305](https://support.mozilla.org/questions/1615305 "Alert from added account: failure due to backend error") [1615599](https://support.mozilla.org/questions/1615599 "Persistent Microsoft 365 / GoDaddy SMTP authentication failure in Thunderbird de") | 0.0 |
| monthly | new | 2026-11 | tb_version_major | 159 | 158 [1615309](https://support.mozilla.org/questions/1615309 "When I create an event in the Thunderbird calendar and enter text in the “Detail") [1615314](https://support.mozilla.org/questions/1615314 "I got a mail from Roundcube Webmail who asks me to upgrade. Shoul I upgrade?") | 0.0 |
| monthly | new | 2026-11 | tb_version_major | 160 | 158 [1617328](https://support.mozilla.org/questions/1617328 "Hotmail account: OAuth2 sign-in succeeds but IMAP/POP always fails with ＂Authent") [1617336](https://support.mozilla.org/questions/1617336 "Retention policy ＂delete all but the most recent x messages＂ deletes messages on") | 0.0 |
| monthly | new | 2026-11 | tb_version_major | 161 | 53 [1617525](https://support.mozilla.org/questions/1617525 "What do I put in for the host name when getting a new email address") [1619136](https://support.mozilla.org/questions/1619136 "I get an timeout message when trying to send emails.") | 0.0 |
| weekly | new | 2026-10-26 | tb_version_major | 158 | 24 [1614162](https://support.mozilla.org/questions/1614162 "Subscribed (internet) calendars disappear") [1614179](https://support.mozilla.org/questions/1614179 "[URGENT] Request to Force Stop Email Loop & Clear Server Queue - [redacted]@lead") | 0.0 |
| weekly | new | 2026-10-26 | tb_version_major | 159 | 60 [1614545](https://support.mozilla.org/questions/1614545 "Address book hangs when I click on any entry in it") [1614661](https://support.mozilla.org/questions/1614661 "Warum ＂keine Nachrichten＂ bevor die E-Mails aufklappen?") | 0.0 |
| weekly | new | 2026-11-02 | tb_version_major | 159 | 88 [1615502](https://support.mozilla.org/questions/1615502 "Unable to create a new email Folder") [1615510](https://support.mozilla.org/questions/1615510 "Wie kann die Schriftfarbe in Thunderbird/Terminkalender/Neuer Termin/Beschreibun") | 0.0 |
| weekly | 12.0× | 2026-11-02 | tb_version_major | 158 | 6 [1615599](https://support.mozilla.org/questions/1615599 "Persistent Microsoft 365 / GoDaddy SMTP authentication failure in Thunderbird de") [1615737](https://support.mozilla.org/questions/1615737 "Unread emails appear red") | 0.5 |
| weekly | new | 2026-11-09 | tb_version_major | 160 | 45 [1617328](https://support.mozilla.org/questions/1617328 "Hotmail account: OAuth2 sign-in succeeds but IMAP/POP always fails with ＂Authent") [1617336](https://support.mozilla.org/questions/1617336 "Retention policy ＂delete all but the most recent x messages＂ deletes messages on") | 0.0 |
| weekly | 94.0× | 2026-11-09 | tb_version_major | 159 | 47 [1616747](https://support.mozilla.org/questions/1616747 "Why is my email blocked?") [1616749](https://support.mozilla.org/questions/1616749 "159.0 (64-bit) update zapped my email account (gmail)") | 0.5 |
| weekly | new | 2026-11-16 | tb_version_major | 160 | 76 [1618341](https://support.mozilla.org/questions/1618341 "Some emails I send are not appearing in my sent folder") [1618349](https://support.mozilla.org/questions/1618349 "I have major issues connecting my Spectrum twc email account up with Thunderbird") | 0.0 |
| weekly | 8.0× | 2026-11-16 | tb_version_major | 159 | 8 [1618447](https://support.mozilla.org/questions/1618447 "I am migrating emails from professional work account to personal gmail account a") [1618730](https://support.mozilla.org/questions/1618730 "I don't have the automatically download my email button clicked but it downloead") | 1.0 |
| weekly | 4.7× | 2026-11-16 | tb_version_major | 149 | 7 [1618601](https://support.mozilla.org/questions/1618601 "No emails received or sent") [1618652](https://support.mozilla.org/questions/1618652 "ho un account mail che usavo con outlook, ora voglio inserirlo in thunderbird ma") | 1.5 |
| weekly | new | 2026-11-23 | tb_version_major | 161 | 40 [1619886](https://support.mozilla.org/questions/1619886 "Keep having to sign into gmail accounts since OAuth started last week. Passwords") [1619978](https://support.mozilla.org/questions/1619978 "Wir erhalten laufend : Wed, 25 Nov 2026 13:09:56 +0100 Mail Delivery System ＜mai") | 0.0 |
| weekly | 70.0× | 2026-11-23 | tb_version_major | 160 | 35 [1619535](https://support.mozilla.org/questions/1619535 "Unread count discrepancy") [1619545](https://support.mozilla.org/questions/1619545 "all mails deleted") | 0.5 |
| weekly | new | 2026-11-30 | tb_version_major | 161 | 63 [1620723](https://support.mozilla.org/questions/1620723 "Single spacing setting?") [1620734](https://support.mozilla.org/questions/1620734 "Unable to authenticate AOL account in Thunderbird 161.0") | 0.0 |
| weekly | 9.0× | 2026-11-30 | tb_version_major | 160 | 9 [1620810](https://support.mozilla.org/questions/1620810 "Thunderbird and Windows Sleep") [1620817](https://support.mozilla.org/questions/1620817 "When will you enable an Auto Responder?") | 1.0 |

</details>

<details markdown="1">
<summary>November 2026 trends, 7 rows</summary>

The Thunderbird versions named most often were:

| Value | Questions | Count per day |
|:--|--:|:--|
| v153 | 190 | `▂▃▃▄▄▄▄▄▅▆▇▅▄▅▇▅▅▆█▃▂▂▆▇▄▅▂▃▄▃` |
| v159 | 158 | `▆█▆▃▆▆▄▅▇▆▃▂▂▁▂▁▁▃▁▁▁▁▁▁▁▁▁▁▁▁` |
| v160 | 158 | `▁▁▁▁▁▁▁▁▁▂▃▃▆▃▃█▅▃▄▃▃▄▅▆▁▂▂▁▁▂` |
| v161 | 53 | `▁▁▁▁▁▁▁▁▁▁▂▁▁▁▁▁▁▁▁▂▁▁▁▂▄█▇▅▃▇` |
| v140 | 34 | `▂▅▂▂▁▂▁▁▂▄▇█▄▁▁▁▂▁▁▂▁▂▇▂▂▂▁▂▂▂` |
| v115 | 19 | `▃▃▁▁▆▃▁▁▃▁▁▁▃▃▁▁▃▃▁▃▃▁▆▆█▁▁▁▁▁` |

The mail hosts named most often were:

| Value | Questions | Count per day |
|:--|--:|:--|
| m:gmail | 85 | `▃▃▃▃▆▃▁▁▃█▅▆▄▂▃▆▃▃▃▃▃▃▃▄▃▂▃▁▂▁` |
| m:microsoftemail | 53 | `▃▃▃▁▃▂▂▁▃▆▂▃▃▃▃▅▃▂█▃▂▁▆▂▁▁▆▂▂▃` |
| m:spectrum | 29 | `▁▁▁▁▅▅▆▁▅▅▁▁▃█▃█▅▃▃▅▃▁▁▁▁▁▃▁▁▁` |
| m:yahooemail | 28 | `▁▃▃▁▃▁▁█▃▃▃▃▅▃▁▃▅▃▁▃▃▁▅▃▁▁▃▅▃▃` |
| m:thundermail | 8 | `█▁▁█▁▁▁▁█▁▁▁▁▁█▁▁█▁▁▁▁▁▁▁██▁▁█` |
| m:comcast | 8 | `▃▁▁▁▁▃▁▁▁▁▁▁▁▁▁▃▁▁▁▁▁█▃▃▁▁▁▁▁▁` |

The Thunderbird features named most often were:

| Value | Questions | Count per day |
|:--|--:|:--|
| feat:calendar | 24 | `█▅▄▁▂▁▂▂▁▁▂▂▂▁▁▁▁▁▄▂▁▁▂▁▂▁▄▁▂▁` |
| feat:import_export | 21 | `▁▃▃▁▁▁▁▃█▁▆▆▃▁▃▃▁▃▃▆▁▁▁▃▃▃▁▁▃▁` |
| feat:junk | 15 | `▁██▁█▅▁▁█▁▁▁█▁▁▅▁▁▁▁▁▁▅▁▁▅▁▁▁▅` |
| feat:search | 12 | `█▁█▁▁▁▁▁▁▁▁██▁▁██▁▁██▁█▁▁▁▁███` |
| feat:addressbook | 11 | `▁▅█▁█▅▅▁▅▁▅▁▁▁▁▁▁▅▁▁▁▁▁▁▁▅▁▁▁▁` |
| feat:attachments | 11 | `▁▁▁▁▁▅▁▁▁▁▁▁▁▁▅▁▅▁▁█▁▅▅▅▅▁█▁▁▁` |

The protocols named most often were:

| Value | Questions | Count per day |
|:--|--:|:--|
| proto:imap | 82 | `▂▃▆▄▄█▂▁▃▅▄▆▄▅▆▆▄▁▃▄▅▂▄▄▄▃▃▂▁▃` |
| proto:smtp | 51 | `▆▅▃▃▃█▁▁▆█▃▁▆██▅▁▅▆▃▃▁▃▃▁▆█▁▁▅` |
| proto:pop | 41 | `▁▃█▆▁█▃▃▁█▃█▆█▆▁▆▆▆▃▆▁▆▃▁▁█▃▁▁` |
| proto:oauth | 18 | `▃▃▁▁▆▃▁▃▁█▃▁▃▃▃▁▃▃▃▁▁▁▁▃▁▁▁▁▁▃` |
| proto:caldav | 4 | `▁▁▁▁█▁▁▁▁▁▁▁▁▁█▁▁▁▁█▁▁█▁▁▁▁▁▁▁` |
| proto:ews | 2 | `█▁█▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁` |

The antivirus products named most often were:

| Value | Questions | Count per day |
|:--|--:|:--|
| av:defender | 6 | `█▁▁▁▁▁▁▁▁▁▁▁▁█▁▁▁█▁▁▁▁▁▁█▁▁▁██` |
| av:bitdefender | 5 | `▁▁▁▁▁▁▁▁▁▁▁▁▁▁▅▁█▁▁▁▁▁▁▁▅▅▁▁▁▁` |
| av:mcafee | 2 | `▁▁▁▁▁█▁▁▁▁▁▁▁▁█▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁` |
| av:eset | 2 | `▁▁▁▁▁▁▁▁▁▁█▁▁▁▁▁▁▁▁▁▁▁█▁▁▁▁▁▁▁` |
| av:norton | 2 | `▁▁▁▁▁▁▁▁▁▁▁▁▁█▁▁▁█▁▁▁▁▁▁▁▁▁▁▁▁` |
| av:comodo | 1 | `▁█▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁` |

The operating systems named most often were:

| Value | Questions | Count per day |
|:--|--:|:--|
| os:windows | 646 | `▅█▇▆▆▆▅▄▇▇▇▆▇▅▆█▆▆▆▅▃▃▇▇▅▇▅▃▃▆` |
| os:linux | 68 | `▄▂▄▅█▄▄█▇▁▇▅▅▂▄▂▇▅▇▁▂▁▄▅▂█▁▂▂▅` |
| os:macos | 64 | `█▁▁▅▁▃▁▃██▆▅█▅███▆█▅▃▁█▅▃▆▁▃▆▃` |
| os:android | 9 | `▁▁▁▁▁▁▁▁▁█▁▅▁▅▅▁▅▁▁▁▁▅▁▁▅▁▁▁▅▁` |
| os:other | 3 | `▁▁▁▁▁▁▁▁▁▁▁█▁▁▁▁▁▁▁▁▁█▁█▁▁▁▁▁▁` |

The macOS releases named most often were:

| Value | Questions | Count per day |
|:--|--:|:--|
| macos:tahoe | 6 | `▁▁▁▁▁▁▁▁█▅▁▁▁▁▅▁▅▁▁▁▁▁▁▁▁▅▁▁▁▁` |
| macos:ventura | 3 | `▁▁▁▁▁▁▁▁▁█▁▁▁▁▁█▁▁▁▁▁▁▁▁▁▁▁▁█▁` |
| macos:catalina | 3 | `▁▁▁▁▁▁▁▁▁▁▁█▁▁██▁▁▁▁▁▁▁▁▁▁▁▁▁▁` |
| macos:golden_gate | 3 | `▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁█▁█▁▁▁▁▁▁▁▁▁█▁` |
| macos:sequoia | 2 | `▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁█▁▁█▁▁▁▁▁▁▁▁▁▁` |
| macos:high_sierra | 1 | `█▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁▁` |


</details>

---

The tool ran its detectors at daily, weekly and monthly grain. A weekly period counts toward November 2026 when its week overlaps the month. Version×cause needs a known Thunderbird version, which the data carries only from 2026-02 onward. Cause-level uses all history. The full spike tables are in `PROJECT1/desktop-{daily,weekly,monthly}-{single,version-cause}-spikes.csv`.
