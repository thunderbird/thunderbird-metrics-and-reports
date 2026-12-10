# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Build the JSON copy of regexes/tags.toml (issue #112).

Other repos, such as the support blog, fetch the JSON from GitHub Pages:
https://thunderbird.github.io/thunderbird-metrics-and-reports/regexes/1/tags.json
The folder name is the major version of the file.

Run `uv run scripts/build_tags_json.py` to write the file.
Run `uv run scripts/build_tags_json.py --check` to make sure that the committed
JSON matches the TOML. The check exits 1 if it does not.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from project1_regexes import TAGS_TOML, load_tag_patterns  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent

# Syntax that Python accepts and JavaScript does not.
PYTHON_ONLY = re.compile(r"\(\?[aiLmsux]+[:)]|\(\?P[<=>]|\\[AZ]\b|\(\?#|\(\?[+*]")


# Python's \b counts accented letters as word characters. JavaScript's \b does
# not, so "attığım" would match the pattern \batt\b in JavaScript only. This is
# the same boundary, written with Unicode classes. It needs the JavaScript "u" flag.
_W = r"[\p{L}\p{N}_]"
JS_BOUNDARY = rf"(?:(?<={_W})(?!{_W})|(?<!{_W})(?={_W}))"
JS_FLAGS = "iu"


def js_pattern(pattern):
    """The same pattern, for `new RegExp(pattern_js, "iu")` in a browser."""
    return re.sub(r"(?<!\\)\\b", lambda m: JS_BOUNDARY, pattern)


def build():
    version, dims, title_only = load_tag_patterns(TAGS_TOML)
    problems = []
    seen = set()
    for name, pats in dims.items():
        for tag, pattern in pats:
            if tag in seen:
                problems.append(f"duplicate tag {tag}")
            seen.add(tag)
            if PYTHON_ONLY.search(pattern):
                problems.append(f"{tag}: Python-only syntax in {pattern!r}")
            try:
                re.compile(pattern, re.IGNORECASE)
            except re.error as e:
                problems.append(f"{tag}: does not compile: {e}")
    if problems:
        raise SystemExit("\n".join(problems))
    doc = {
        "version": version,
        "case_insensitive": True,
        "js_flags": JS_FLAGS,
        "dimensions": {
            name: {
                "title_only": name in title_only,
                "patterns": [{"tag": t, "pattern": p, "pattern_js": js_pattern(p)}
                             for t, p in pats],
            }
            for name, pats in dims.items()
        },
    }
    out = ROOT / "regexes" / str(version) / "tags.json"
    return out, json.dumps(doc, ensure_ascii=False, indent=1) + "\n"


def main():
    out, text = build()
    if "--check" in sys.argv:
        if not out.exists() or out.read_text(encoding="utf-8") != text:
            print(f"{out.relative_to(ROOT)} is out of date. "
                  "Run: uv run scripts/build_tags_json.py")
            return 1
        print(f"{out.relative_to(ROOT)} is up to date")
        return 0
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {out.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
