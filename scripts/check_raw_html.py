# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""Block raw HTML from SUMO or LLM text in the published markdown pages.

Kramdown (GitHub Pages) copies inline HTML from markdown into the page as-is.
A SUMO question title such as `<img src=x onerror=...>`, or an LLM label that
echoes one, would therefore run as script on the site. That matters more than
on most sites: the unanswered-questions Claim/Release buttons keep a
write-capable GitHub token in localStorage, and every page of the origin can
read it (Codex audit, 2026-12-04, finding 1).

The generators escape `<` and `>` in untrusted text (md_safe() and friends map
them to the fullwidth forms). This script is the gate behind them: it scans the
generated pages and fails on any HTML tag the generators do not emit
themselves. Allowed: <a>, <br>, <details>, <summary> and their closing tags,
with only href / title / id / markdown attributes, and hrefs that are https,
relative or a #fragment.

  uv run scripts/check_raw_html.py            # the default generated dirs
  uv run scripts/check_raw_html.py PATH...    # files or globs
Exit status is 1 if any page fails, so it can gate the website deploy.
"""
import glob
import re
import sys

DEFAULT_GLOBS = [
    "PROJECT1/REPORTS/**/*.md",
    "LLM_INSIGHTS/REPORTS/**/*.md",
    "UNANSWERED_QUESTIONS/MARKDOWN_REPORTS/*.md",
    "html_reports/**/*.md",
    "REPORTS/**/*.md",
]
ALLOWED_TAGS = {"a", "br", "details", "summary"}
ALLOWED_ATTRS = {"href", "title", "id", "markdown"}
# A tag starts with "<" and a letter, or "</" and a letter. Autolinks
# (<https://...>) are markdown, not HTML, and are skipped below.
TAG_RE = re.compile(r"""<(/?)([A-Za-z][A-Za-z0-9-]*)((?:"[^"]*"|'[^']*'|[^'">])*)>?""")
ATTR_RE = re.compile(r"""([^\s=/"']+)\s*(?:=\s*("[^"]*"|'[^']*'|[^\s>]+))?""")
CODE_FENCE_RE = re.compile(r"^(```|~~~)")
CODE_SPAN_RE = re.compile(r"`[^`\n]*`")
SAFE_HREF_RE = re.compile(r"^(https://|#|[A-Za-z0-9_./-]+$)")


def problems_in_tag(closing, name, rest):
    name_l = name.lower()
    if name_l not in ALLOWED_TAGS:
        return [f"tag <{closing}{name}> is not one the generators emit"]
    if closing:
        return []
    out = []
    for attr, value in ATTR_RE.findall(rest.rstrip("/")):
        a = attr.lower()
        if a not in ALLOWED_ATTRS:
            out.append(f"attribute {attr!r} on <{name}>")
        elif a == "href":
            v = value.strip("\"'")
            if not SAFE_HREF_RE.match(v):
                out.append(f"href {v[:60]!r} on <{name}>")
    return out


def check(path):
    problems = []
    in_fence = False
    for n, line in enumerate(open(path, encoding="utf-8"), 1):
        if CODE_FENCE_RE.match(line.lstrip()):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        text = CODE_SPAN_RE.sub("", line)
        for m in TAG_RE.finditer(text):
            closing, name, rest = m.groups()
            if not closing and re.match(r"(https?|mailto):", name + rest):
                continue  # markdown autolink
            for p in problems_in_tag(closing, name, rest):
                problems.append(f"line {n}: {p}: {m.group(0)[:80]!r}")
    return problems


def main():
    args = sys.argv[1:] or DEFAULT_GLOBS
    paths = sorted({p for a in args for p in glob.glob(a, recursive=True)})
    if not paths:
        sys.exit("no markdown files matched")
    failed = 0
    for p in paths:
        problems = check(p)
        if problems:
            failed += 1
            print(f"FAIL {p}")
            for msg in problems[:10]:
                print(f"       {msg}")
            if len(problems) > 10:
                print(f"       ... and {len(problems) - 10} more")
    if failed:
        sys.exit(f"{failed} of {len(paths)} page(s) carry raw HTML that the "
                 f"generators do not emit. Route SUMO and LLM text through "
                 f"md_safe() (or the generator's escape helper).")
    print(f"all {len(paths)} page(s) carry only generator HTML")


if __name__ == "__main__":
    main()
