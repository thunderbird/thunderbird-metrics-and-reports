"""Project 1 detection dictionaries (no AI — pure regex/keyword matching).

Ported from thunderbird/github-action-thunderbird-aaq/regexes.rb (the existing
emoji-tagging regexes), preserving the `os:` / `av:` / `m:` tag-name convention,
plus net-new PROTOCOL and ISP dimensions and regional providers (GMX, Telus)
that the Ruby file did not cover.

DESIGN NOTE (issue #70 decision — mail_provider only, no isp dimension):
  ISP-provided email (Comcast, BT, Free, Telstra…) IS a mail provider — a
  "@comcast.net" question is about Comcast *mail*, not Comcast *connectivity*.
  Many brands are BOTH an ISP and an email host; tagging them in two cause
  dimensions would double-report the same spike (v151×m:comcast AND
  v151×isp:comcast). So the separate `isp:` cause dimension was RETIRED and every
  email host — webmail and ISP-mail alike — lives in `mail_provider`, one tag per
  brand. The old Ruby hosting-folds (roadrunner→microsoft, att→yahoo) were
  stripped out into their own brand tags (m:spectrum, m:att) so brand identity
  survives (e.g. the validated v151 × spectrum cert spike).

The mail provider, antivirus, protocol and feature patterns now live in
regexes/tags.toml (issue #112). This module loads them and still holds the
macOS release patterns and the OS fallback patterns.

All matching is case-insensitive (handled by the consumer with re.IGNORECASE).
Each dimension is a list of (tag_name, pattern) tuples; a question is tagged
with every tag whose pattern matches its title+content.
"""

# --- TAG PATTERNS — moved to regexes/tags.toml (issue #112).
# The mail provider, antivirus, protocol and feature patterns, and every comment
# that explains them (false positives, why feature is title-only), now live in
# that TOML file so that other repos, such as the support blog, read the same
# list. Edit the TOML, not this file, then run `uv run scripts/build_tags_json.py`
# to rebuild the JSON copy at regexes/1/tags.json.
import tomllib
from pathlib import Path

TAGS_TOML = Path(__file__).resolve().parent.parent / "regexes" / "tags.toml"


def load_tag_patterns(path=TAGS_TOML):
    """Read the TOML file. Returns (version, {dimension: [(tag, pattern), ...]},
    title_only_dimensions). Order is the file order, which is the tag order."""
    with open(path, "rb") as f:
        data = tomllib.load(f)
    version = data["version"]
    dims, title_only = {}, set()
    for name, body in data.items():
        if name == "version":
            continue
        dims[name] = [(p["tag"], p["pattern"]) for p in body["patterns"]]
        if body.get("title_only"):
            title_only.add(name)
    return version, dims, title_only


TAGS_VERSION, _TOML_DIMS, _TOML_TITLE_ONLY = load_tag_patterns()
PROVIDER_PATTERNS = _TOML_DIMS["mail_provider"]
PROTOCOL_PATTERNS = _TOML_DIMS["protocol"]
ANTIVIRUS_PATTERNS = _TOML_DIMS["av"]
FEATURE_AREA_PATTERNS = _TOML_DIMS["feature"]

# --- macOS RELEASES — NET-NEW per-release dimension (refines the os:macos
# FILTER; NOT a cause, so it does not feed the version×cause joint detector).
# Names + version numbers from the Wikipedia "Timeline of releases" table
# (10.0 Cheetah .. 27 Golden Gate). Newest first. In the Thunderbird support
# corpus a bare "Sonoma"/"Ventura"/"Sequoia" is almost always macOS, so
# word-boundaried name matching is safe enough; the ambiguous common-word ancient
# names (Cheetah/Puma/Tiger/Lion) are anchored to a "mac os x <name>" form or the
# 10.x number to avoid false positives. Lookbehinds keep "high sierra"/"snow
# leopard"/"mountain lion" from also matching the shorter Sierra/Leopard/Lion tags.
# Every 10.x number is anchored to a "mac os"/"os x" prefix — a BARE 10.N is a
# false-positive magnet (private IPs 10.0.0.0/8, unrelated version strings), as
# testing on the corpus confirmed. Modern 11-27 likewise require the "mac os"
# prefix (a bare "15" is meaningless). Distinctive marketing names match on their
# own; ambiguous common-word ancient names (Cheetah/Puma/Tiger/Lion) only match
# in an explicit "mac os x <name>" form.
MACOS_RELEASE_PATTERNS = [
    ("macos:golden_gate",   r"golden ?-?gate|mac ?os ?27\b"),
    ("macos:tahoe",         r"\btahoe\b|mac ?os ?26\b"),
    ("macos:sequoia",       r"\bsequoia\b|mac ?os ?(x ?)?15\b"),
    ("macos:sonoma",        r"\bsonoma\b|mac ?os ?(x ?)?14\b"),
    ("macos:ventura",       r"\bventura\b|mac ?os ?(x ?)?13\b"),
    ("macos:monterey",      r"\bmonterey\b|mac ?os ?(x ?)?12\b"),
    ("macos:big_sur",       r"big ?-?sur|mac ?os ?(x ?)?11\b"),
    ("macos:catalina",      r"\bcatalina\b|mac ?os ?x? ?10\.15\b"),
    ("macos:mojave",        r"\bmojave\b|mac ?os ?x? ?10\.14\b"),
    ("macos:high_sierra",   r"high ?-?sierra|mac ?os ?x? ?10\.13\b"),
    ("macos:sierra",        r"(?<!high[ -])\bsierra\b|mac ?os ?x? ?10\.12\b"),
    ("macos:el_capitan",    r"el ?-?capitan|mac ?os ?x? ?10\.11\b"),
    ("macos:yosemite",      r"\byosemite\b|mac ?os ?x? ?10\.10\b"),
    ("macos:mavericks",     r"\bmavericks\b|mac ?os ?x? ?10\.9\b"),
    ("macos:mountain_lion", r"mountain ?-?lion|mac ?os ?x? ?10\.8\b"),
    ("macos:lion",          r"mac ?os ?x ?lion|mac ?os ?x? ?10\.7\b"),
    ("macos:snow_leopard",  r"snow ?-?leopard|mac ?os ?x? ?10\.6\b"),
    ("macos:leopard",       r"(?<!snow[ -])\bleopard\b|mac ?os ?x? ?10\.5\b"),
    ("macos:tiger",         r"mac ?os ?x ?tiger|mac ?os ?x? ?10\.4\b"),
    ("macos:panther",       r"\bpanther\b|mac ?os ?x? ?10\.3\b"),
    ("macos:jaguar",        r"\bjaguar\b|mac ?os ?x? ?10\.2\b"),
    ("macos:puma",          r"mac ?os ?x ?puma|mac ?os ?x? ?10\.1\b"),
    ("macos:cheetah",       r"mac ?os ?x ?cheetah|mac ?os ?x? ?10\.0\b"),
]

# OS native-column -> tag normalization (regex fallback used only when the
# scraper's native operating_system value is blank).
OS_FALLBACK_PATTERNS = [
    ("os:macos",
     r"ventura|panther|snow ?-?leopard|leopard|jaguar|monterey|mavericks|"
     r"sonoma|high ?-?sierra|sierra|el ?-?capitan|mojave|catalina|big ?-?sur|"
     r"yosemite|sequoia|tahoe|golden ?-?gate|mountain ?-?lion|"
     r"mac ?-?os ?-?x?|osx|os-x"),
    ("os:linux", r"linux|ubuntu|redhat|debian|bsd"),
    ("os:windows",
     r"windows ?-?1[01]|windows ?-?[78]|win ?-?1[01]|win ?-?[78]|"
     r"windows1[01]|windows[78]|win1[01]|win[78]"),
]

DIMENSIONS = {
    "mail_provider": PROVIDER_PATTERNS,
    "protocol": PROTOCOL_PATTERNS,
    "av": ANTIVIRUS_PATTERNS,
    "feature": FEATURE_AREA_PATTERNS,
    "macos_release": MACOS_RELEASE_PATTERNS,
}

# Dimensions matched against the TITLE ALONE, not title+content. The TOML file
# sets `title_only = true` on them and explains why (feature words are ambient
# vocabulary in question bodies, and Thunderbird's pasted Troubleshooting
# Information contains a "Printing" section). Consumers
# (project1_extract_features.build_features) must honour this.
TITLE_ONLY_DIMENSIONS = _TOML_TITLE_ONLY


def normalize_os(native_value):
    """Map the scraper's native operating_system string to an os: tag.
    Returns a tag string or '' if unrecognized/blank."""
    v = (native_value or "").strip().lower()
    if not v:
        return ""
    if "android" in v:
        return "os:android"
    if v.startswith("win") or "windows" in v:
        return "os:windows"
    if "mac" in v or "osx" in v or "os x" in v:
        return "os:macos"
    if any(k in v for k in ("linux", "ubuntu", "debian", "fedora", "bsd")):
        return "os:linux"
    return "os:other"
