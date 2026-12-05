#!/usr/bin/env python3
"""
Report Thunderbird desktop questions not answered by non-creators in 72+ hours.

Usage (no args = use current UTC time):
    uv run scripts/sumo-tb-desktop-questions-not-answered-report.py

Usage with explicit date/time:
    uv run scripts/sumo-tb-desktop-questions-not-answered-report.py YEAR MONTH DAY HOUR
    e.g. uv run scripts/sumo-tb-desktop-questions-not-answered-report.py 2026 4 2 22
"""
import sys
import os
import csv
import re
import html
import json
from urllib.parse import quote
from datetime import datetime, timezone, timedelta
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from assignments import load_assignments, ASSIGN_JS, SORT_JS, FILTER_JS, HTML_CSS, assignee_for, ASSIGNEES

csv.field_size_limit(sys.maxsize)

DATA_DIR = 'aaq-data'
MARKDOWN_DIR = 'UNANSWERED_QUESTIONS/MARKDOWN_REPORTS'
CSV_DIR = 'UNANSWERED_QUESTIONS/CSV_REPORTS'
HTML_DIR = 'UNANSWERED_QUESTIONS/HTML_REPORTS'
WINDOW_HOURS = 72
WINDOW_DAYS = 14
# Per-day CSVs from the aaq-scraper (checked out into aaq-data/<year>/):
#   questions-thunderbird-desktop-YYYY-MM-DD.csv
#   answers-thunderbird-desktop-YYYY-MM-DD.csv
Q_PREFIX = 'questions-thunderbird-desktop'
A_PREFIX = 'answers-thunderbird-desktop'
ASSIGNMENTS_REL = 'UNANSWERED_QUESTIONS/desktop-assignments.csv'
ASSIGNMENTS_PATH = ASSIGNMENTS_REL
REPO = 'thunderbird/thunderbird-metrics-and-reports'
BRANCH = 'main'


def parse_args():
    if len(sys.argv) == 5:
        return int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    now = datetime.now(timezone.utc)
    return now.year, now.month, now.day, now.hour


def daily_files_in_range(start_dt, end_dt, prefix):
    files = []
    current = start_dt.replace(hour=0, minute=0, second=0, microsecond=0)
    end = end_dt.replace(hour=0, minute=0, second=0, microsecond=0)
    while current <= end:
        y, m, d = current.year, current.month, current.day
        path = os.path.join(DATA_DIR, str(y),
            f'{prefix}-{y}-{m:02d}-{d:02d}.csv')
        if os.path.exists(path):
            files.append(path)
        current += timedelta(days=1)
    return files


def load_dataframes(files):
    if not files:
        return pd.DataFrame()
    dfs = []
    for f in files:
        try:
            dfs.append(pd.read_csv(f, low_memory=False))
        except Exception as e:
            print(f'Warning: could not read {f}: {e}', file=sys.stderr)
    return pd.concat(dfs, ignore_index=True) if dfs else pd.DataFrame()


def strip_html(text):
    if not text or (isinstance(text, float) and pd.isna(text)):
        return ''
    text = re.sub(r'<[^>]+>', '', str(text))
    return html.unescape(text)


def no_html(text):
    """Map < and > to their fullwidth forms. The markdown report is published
    by Jekyll, and kramdown copies inline HTML into the page as-is, so a SUMO
    title carrying a tag would run as script on the same origin as the
    Claim/Release token (Codex audit 2026-12-04, finding 1)."""
    return str(text).replace('<', '＜').replace('>', '＞')


def escape_for_tooltip(text):
    text = strip_html(text)  # unescapes entities, so &lt; comes back as <
    text = text.replace('"', '＂')
    text = text.replace('|', '¦')
    return no_html(text)


def parse_metadata(meta):
    if meta is None or (isinstance(meta, float) and pd.isna(meta)) or not str(meta).strip():
        return '', ''
    s = str(meta)
    version = ''
    os_str = ''
    m = re.search(r'tb_version:([^;]+)', s)
    if m:
        version = m.group(1).strip()
    m = re.search(r'(?:^|;)os:([^;]+)', s)
    if m:
        os_str = m.group(1).strip()
    return version, os_str


def _clean(val):
    """Normalize a cell to a stripped string ('' for missing/NaN)."""
    if val is None or (isinstance(val, float) and pd.isna(val)):
        return ''
    s = str(val).strip()
    return '' if s.lower() == 'nan' else s


def version_os(q):
    """Prefer the scraper's native thunderbird_version / operating_system columns,
    falling back to parsing the legacy metadata column only when a native value
    is missing."""
    version = _clean(q.get('thunderbird_version'))
    os_str = _clean(q.get('operating_system'))
    if not version or not os_str:
        meta_version, meta_os = parse_metadata(q.get('metadata'))
        version = version or meta_version
        os_str = os_str or meta_os
    return version, os_str


def insert_linebreaks(text, col=64):
    """Insert one <br /> after the first word whose start position exceeds `col`."""
    words = text.split(' ')
    result = ''
    pos = 0
    for i, word in enumerate(words):
        if i > 0:
            result += ' '
            pos += 1
        word_start = pos
        result += word
        pos += len(word)
        if word_start > col:
            result += '<br />'
            result += ' '.join(words[i + 1:])
            break
    return result


def to_utc_str(ts):
    if pd.isna(ts):
        return ''
    return ts.tz_convert('UTC').strftime('%Y-%m-%d %H:%M')


def format_elapsed(created_utc, report_time):
    """Return (display_str, total_hours) for elapsed time since creation."""
    delta = pd.Timestamp(report_time) - created_utc
    total_hours = int(delta.total_seconds()) // 3600
    days, hours = divmod(total_hours, 24)
    display = f'{days}d {hours}h' if days > 0 else f'{hours}h'
    return display, total_hours


def write_markdown(df, path, report_time, window_start, window_end, assignments):
    lines = [
        '# Thunderbird Desktop - Unanswered Questions',
        '',
        f'Report generated: {report_time.strftime("%Y-%m-%d %H:%M")} UTC',
        '',
        (f'Questions created between {window_start.strftime("%Y-%m-%d %H:%M")} UTC and '
         f'{window_end.strftime("%Y-%m-%d %H:%M")} UTC with no non-creator answers'),
        '',
        f'Total: {len(df)} unanswered questions',
        '',
        '| Date Created (UTC) | Elapsed | Creator | Version | OS | Question | Assignee |',
        '|---|---|---|---|---|---|---|',
    ]

    for _, q in df.iterrows():
        date_str = to_utc_str(q['created_utc'])
        elapsed, _ = format_elapsed(q['created_utc'], report_time)
        creator = str(q['creator']) if pd.notna(q.get('creator')) else ''
        creator_link = (f'<a href="https://support.mozilla.org/en-US/user/{quote(creator, safe="")}/">'
                        f'{html.escape(creator)}</a>')

        version, os_str = version_os(q)
        version = no_html(version)
        os_display = no_html(os_str[:20])

        qid = q['id']
        title = str(q['title']) if pd.notna(q.get('title')) else ''
        content = strip_html(q.get('content'))

        tooltip = escape_for_tooltip(content[:255])
        link_text_raw = no_html(f'{qid}: {title[:80]}'.replace('|', '¦'))
        link_text = insert_linebreaks(link_text_raw, 65)
        url = f'https://support.mozilla.org/questions/{qid}'
        q_cell = f'<a href="{url}" title="{tooltip}">{link_text}</a>'

        assignee = assignee_for(assignments, qid)
        assignee_cell = (f'<a href="https://github.com/{assignee}">@{assignee}</a>'
                         if assignee else '')

        lines.append(f'| {date_str} | {elapsed} | {creator_link} | {version} | {os_display} | {q_cell} | {assignee_cell} |')

    with open(path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')


def write_csv(df, path, report_time, assignments):
    fieldnames = [
        'date_created_utc', 'elapsed', 'creator', 'creator_url', 'version', 'os',
        'question_id', 'question_url', 'question_title', 'question_content',
        'assignee', 'assignee_url',
    ]
    with open(path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for _, q in df.iterrows():
            version, os_str = version_os(q)
            creator = str(q['creator']) if pd.notna(q.get('creator')) else ''
            qid = q['id']
            title = str(q['title']) if pd.notna(q.get('title')) else ''
            content = strip_html(q.get('content'))
            assignee = assignee_for(assignments, qid)
            writer.writerow({
                'date_created_utc': to_utc_str(q['created_utc']),
                'elapsed': format_elapsed(q['created_utc'], report_time)[0],
                'creator': creator,
                'creator_url': f'https://support.mozilla.org/en-US/user/{creator}/',
                'version': version,
                'os': os_str,
                'question_id': qid,
                'question_url': f'https://support.mozilla.org/questions/{qid}',
                'question_title': title,
                'question_content': content,
                'assignee': assignee,
                'assignee_url': f'https://github.com/{assignee}' if assignee else '',
            })


def write_html(df, path, report_time, window_start, window_end, title, assignments):
    rows = []
    for _, q in df.iterrows():
        date_str = to_utc_str(q['created_utc'])
        elapsed_str, elapsed_hours = format_elapsed(q['created_utc'], report_time)

        creator = str(q['creator']) if pd.notna(q.get('creator')) else ''
        creator_cell = (f'<a href="https://support.mozilla.org/en-US/user/{quote(creator, safe="")}/">'
                        f'{html.escape(creator)}</a>')

        version, os_str = version_os(q)
        os_display = html.escape(os_str[:20])

        qid = q['id']
        q_title = str(q['title']) if pd.notna(q.get('title')) else ''
        content = strip_html(q.get('content'))
        tooltip = html.escape(content[:255])
        link_text = html.escape(f'{qid}: {q_title[:80]}')
        link_text = insert_linebreaks(link_text, 65)
        url = f'https://support.mozilla.org/questions/{qid}'
        q_cell = f'<a href="{url}" title="{tooltip}">{link_text}</a>'

        assignee = html.escape(assignee_for(assignments, qid))
        assignee_link = (f'<a href="https://github.com/{assignee}">@{assignee}</a>'
                         if assignee else '')
        btn_label = 'Claimed' if assignee else 'Claim'
        assign_cell = (
            f'<span class="assignee">{assignee_link}</span> '
            f'<button class="assign-btn" data-qid="{qid}" data-assignee="{assignee}" '
            f'disabled>{btn_label}</button>'
        )

        rows.append(f'''    <tr>
      <td>{date_str}</td>
      <td data-sort="{elapsed_hours}">{elapsed_str}</td>
      <td>{creator_cell}</td>
      <td>{html.escape(version)}</td>
      <td>{os_display}</td>
      <td>{q_cell}</td>
      <td class="assign-cell" data-sort="{assignee}">{assign_cell}</td>
    </tr>''')

    rows_html = '\n'.join(rows)
    edit_url = f'https://github.com/{REPO}/edit/{BRANCH}/{ASSIGNMENTS_REL}'
    assignees_json = json.dumps(ASSIGNEES)
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta http-equiv="Content-Security-Policy" content="default-src 'self'; connect-src 'self' https://api.github.com; img-src 'self' data:; style-src 'self' 'unsafe-inline'; script-src 'self' 'unsafe-inline'; form-action 'none'; base-uri 'none'">
  <title>{html.escape(title)} {report_time.strftime("%Y-%m-%d %H:%M")} UTC</title>
  <!-- standalone page: carries its own favicon (see _includes/custom-head.html) -->
  <link rel="icon" type="image/svg+xml" href="../../favicon.svg">
  <link rel="alternate icon" type="image/x-icon" href="../../favicon.ico">
  <style>{HTML_CSS}</style>
</head>
<body>
  <h1>{html.escape(title)}</h1>
  <p>Report generated: {report_time.strftime("%Y-%m-%d %H:%M")} UTC</p>
  <p>Questions created between {window_start.strftime("%Y-%m-%d %H:%M")} UTC
     and {window_end.strftime("%Y-%m-%d %H:%M")} UTC with no non-creator answers</p>
  <p>Total: {len(df)} unanswered questions</p>
  <div class="assign-bar">
    <span id="auth-status">Not signed in</span>
    <button id="set-token">Set GitHub token</button>
    <button id="clear-token" style="display:none">Sign out</button>
    <a href="{edit_url}">Claim manually (edit CSV)</a>
    <span id="assign-msg" class="assign-msg"></span>
  </div>
  <div class="filter-bar">
    <input id="tbq-filter" type="search" placeholder="Filter questions (creator, version, OS, title)..." autocomplete="off">
    <span id="tbq-filter-count"></span>
  </div>
  <table>
    <thead>
      <tr>
        <th>Date Created (UTC)</th>
        <th>Elapsed</th>
        <th>Creator</th>
        <th>Version</th>
        <th>OS</th>
        <th>Question</th>
        <th>Assignee</th>
      </tr>
    </thead>
    <tbody>
{rows_html}
    </tbody>
  </table>
  <script>window.TBQ={{repo:"{REPO}",path:"{ASSIGNMENTS_REL}",branch:"{BRANCH}",assignees:{assignees_json}}};</script>
  <script>{SORT_JS}</script>
  <script>{FILTER_JS}</script>
  <script>{ASSIGN_JS}</script>
</body>
</html>
"""
    with open(path, 'w', encoding='utf-8') as f:
        f.write(page)


def write_latest_redirect(redirect_path, target_fname, title):
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta http-equiv="refresh" content="0; url={target_fname}">
  <title>{html.escape(title)}</title>
</head>
<body>
  <p>Redirecting to <a href="{target_fname}">{target_fname}</a>...</p>
</body>
</html>
"""
    with open(redirect_path, 'w', encoding='utf-8') as f:
        f.write(page)
    print(f'Written: {redirect_path}')


def write_index():
    index_path = os.path.join('UNANSWERED_QUESTIONS', 'index.html')
    html_files = sorted(
        [f for f in os.listdir(HTML_DIR) if f.endswith('.html') and '-latest-' not in f],
        reverse=True,
    )

    rows = []
    for fname in html_files:
        parts = fname.replace('-unanswered-questions.html', '').rsplit('-', 1)
        platform = parts[-1].capitalize() if len(parts) == 2 else ''
        date = parts[0] if len(parts) == 2 else fname
        rows.append(
            f'  <tr><td>{date}</td><td>{platform}</td>'
            f'<td><a href="HTML_REPORTS/{fname}">{fname}</a></td></tr>'
        )

    rows_html = '\n'.join(rows)
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Unanswered Questions Reports</title>
  <link rel="icon" type="image/svg+xml" href="../favicon.svg">
  <link rel="alternate icon" type="image/x-icon" href="../favicon.ico">
  <style>
    body {{ font-family: sans-serif; font-size: 13px; margin: 1em; }}
    h1 {{ font-size: 1.2em; }}
    table {{ border-collapse: collapse; }}
    th, td {{ border: 1px solid #ccc; padding: 4px 8px; text-align: left; }}
    th {{ background: #f0f0f0; }}
    tr:nth-child(even) {{ background: #f9f9f9; }}
    a {{ color: #0060df; }}
  </style>
</head>
<body>
  <h1>Unanswered Questions Reports</h1>
  <p>Thunderbird Desktop and Android questions with no non-creator answers,
     created between {WINDOW_HOURS} hours and {WINDOW_DAYS} days ago. Updated twice daily.</p>
  <h2 style="font-size:1.1em">Latest Reports</h2>
  <ul>
    <li><a href="HTML_REPORTS/desktop-latest-unanswered-questions.html">Latest Desktop Report</a></li>
    <li><a href="HTML_REPORTS/android-latest-unanswered-questions.html">Latest Android Report</a></li>
  </ul>
  <h2 style="font-size:1.1em">All Reports</h2>
  <table>
    <thead>
      <tr><th>Date</th><th>Platform</th><th>Report</th></tr>
    </thead>
    <tbody>
{rows_html}
    </tbody>
  </table>
</body>
</html>
"""
    with open(index_path, 'w', encoding='utf-8') as f:
        f.write(page)
    print(f'Written: {index_path}')


def main():
    year, month, day, hour = parse_args()
    report_time = datetime(year, month, day, hour, 0, 0, tzinfo=timezone.utc)
    window_end = report_time - timedelta(hours=WINDOW_HOURS)
    window_start = report_time - timedelta(days=WINDOW_DAYS)

    print(f'Report time: {report_time.strftime("%Y-%m-%d %H:%M")} UTC')
    print(f'Window: {window_start.strftime("%Y-%m-%d %H:%M")} UTC '
          f'to {window_end.strftime("%Y-%m-%d %H:%M")} UTC')

    # Question files: window_start to window_end (extra day buffer each side)
    q_files = daily_files_in_range(
        window_start - timedelta(days=1),
        window_end + timedelta(days=1),
        Q_PREFIX,
    )
    # Answer files: window_start to report_time (catch all answers received)
    a_files = daily_files_in_range(
        window_start - timedelta(days=1),
        report_time,
        A_PREFIX,
    )

    print(f'Loading {len(q_files)} question files, {len(a_files)} answer files')

    q_df = load_dataframes(q_files)
    a_df = load_dataframes(a_files)

    if q_df.empty:
        print('No question data found.', file=sys.stderr)
        return

    q_df['created_utc'] = pd.to_datetime(q_df['created'], utc=True)
    q_df = q_df[q_df['is_spam'].astype(str).str.lower() != 'true']
    q_df = q_df.sort_values('created_utc').drop_duplicates(subset='id', keep='last')

    window_start_ts = pd.Timestamp(window_start)
    window_end_ts = pd.Timestamp(window_end)
    q_df = q_df[
        (q_df['created_utc'] > window_start_ts) &
        (q_df['created_utc'] <= window_end_ts)
    ]

    print(f'Questions in window: {len(q_df)}')

    answer_creators: dict[int, set] = {}
    if not a_df.empty:
        if 'is_spam' in a_df.columns:
            a_df = a_df[a_df['is_spam'].astype(str).str.lower() != 'true']
        a_df = a_df.drop_duplicates(subset='id', keep='last')
        a_df = a_df[a_df['question_id'].isin(set(q_df['id']))]
        answer_creators = (
            a_df.assign(creator=a_df['creator'].fillna('').astype(str))
            .groupby('question_id')['creator']
            .agg(set)
            .to_dict()
        )

    def has_non_creator_answer(row):
        q_creator = str(row['creator']) if pd.notna(row.get('creator')) else ''
        return bool(answer_creators.get(row['id'], set()) - {q_creator})

    unanswered_df = q_df[~q_df.apply(has_non_creator_answer, axis=1)].sort_values('created_utc')

    print(f'Unanswered questions: {len(unanswered_df)}')

    assignments = load_assignments(ASSIGNMENTS_PATH)
    print(f'Loaded {len(assignments)} assignments')

    os.makedirs(MARKDOWN_DIR, exist_ok=True)
    os.makedirs(CSV_DIR, exist_ok=True)
    os.makedirs(HTML_DIR, exist_ok=True)

    ts = f'{year}-{month:02d}-{day:02d}'
    md_path = os.path.join(MARKDOWN_DIR, f'{ts}-desktop-unanswered-questions.md')
    csv_path = os.path.join(CSV_DIR, f'{ts}-desktop-unanswered-questions.csv')
    html_path = os.path.join(HTML_DIR, f'{ts}-desktop-unanswered-questions.html')

    write_markdown(unanswered_df, md_path, report_time, window_start, window_end, assignments)
    write_csv(unanswered_df, csv_path, report_time, assignments)
    write_html(unanswered_df, html_path, report_time, window_start, window_end,
               'Thunderbird Desktop - Unanswered Questions', assignments)
    latest_path = os.path.join(HTML_DIR, 'desktop-latest-unanswered-questions.html')
    write_latest_redirect(latest_path, f'{ts}-desktop-unanswered-questions.html',
                          'Thunderbird Desktop - Latest Unanswered Questions')
    write_index()
    print(f'Written: {md_path}')
    print(f'Written: {csv_path}')
    print(f'Written: {html_path}')


if __name__ == '__main__':
    main()
