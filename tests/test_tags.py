"""Tests for regexes/tags.toml and its JSON copy (issue #112).

Run: uv run python -m unittest discover tests
"""
import json
import re
import shutil
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import build_tags_json  # noqa: E402
import project1_regexes as r  # noqa: E402

DIMS = ("mail_provider", "protocol", "av", "feature")

# Texts where Python and JavaScript word boundaries differ for accented letters.
SAMPLES = [
    "Thunderbird attığım bir maile cevap yazılmadı",   # not m:att
    "Notificações de emails",                          # not feat:notifications
    "Gmail won't connect over IMAP",
    "Printing is blank since the update",
    "fingerprint reader",
    "Bitdefender blocks my mail",
    "Spectrum SMTP certificate error",
    "突然yahooメールが受信できなくなりました",
]


class TomlTests(unittest.TestCase):
    def test_all_dimensions_present(self):
        _, dims, _ = r.load_tag_patterns()
        for d in DIMS:
            self.assertTrue(dims[d], d)

    def test_tags_are_unique_and_prefixed(self):
        _, dims, _ = r.load_tag_patterns()
        prefixes = {"mail_provider": "m:", "protocol": "proto:", "av": "av:", "feature": "feat:"}
        seen = set()
        for d in DIMS:
            for tag, _ in dims[d]:
                self.assertTrue(tag.startswith(prefixes[d]), tag)
                self.assertNotIn(tag, seen)
                seen.add(tag)

    def test_every_pattern_compiles(self):
        _, dims, _ = r.load_tag_patterns()
        for d in DIMS:
            for tag, pattern in dims[d]:
                re.compile(pattern, re.IGNORECASE)

    def test_only_feature_is_title_only(self):
        self.assertEqual(r.TITLE_ONLY_DIMENSIONS, {"feature"})

    def test_python_module_dimensions(self):
        self.assertEqual(set(r.DIMENSIONS), set(DIMS) | {"macos_release"})


class JsonTests(unittest.TestCase):
    def test_json_matches_toml(self):
        out, text = build_tags_json.build()
        self.assertTrue(out.exists(), "run: uv run scripts/build_tags_json.py")
        self.assertEqual(out.read_text(encoding="utf-8"), text,
                         "regexes JSON is stale. Run: uv run scripts/build_tags_json.py")

    def test_no_python_only_syntax(self):
        _, dims, _ = r.load_tag_patterns()
        for d in DIMS:
            for tag, pattern in dims[d]:
                self.assertIsNone(build_tags_json.PYTHON_ONLY.search(pattern), tag)

    def test_js_pattern_has_no_plain_word_boundary(self):
        doc = json.loads((ROOT / "regexes" / "1" / "tags.json").read_text(encoding="utf-8"))
        for d in DIMS:
            for p in doc["dimensions"][d]["patterns"]:
                self.assertNotRegex(p["pattern_js"], r"(?<!\\)\\b")


@unittest.skipUnless(shutil.which("node"), "node is not installed")
class JavaScriptParityTests(unittest.TestCase):
    def test_javascript_tags_equal_python_tags(self):
        js = """
        const doc = JSON.parse(require('fs').readFileSync(process.argv[1], 'utf8'));
        const texts = JSON.parse(process.argv[2]);
        const comp = [];
        for (const d of ['mail_provider','protocol','av','feature'])
          for (const p of doc.dimensions[d].patterns) comp.push([p.tag, new RegExp(p.pattern_js, doc.js_flags)]);
        console.log(JSON.stringify(texts.map(t => comp.filter(([, re]) => re.test(t)).map(([g]) => g).sort())));
        """
        out = subprocess.run(
            ["node", "-e", js, str(ROOT / "regexes" / "1" / "tags.json"), json.dumps(SAMPLES)],
            capture_output=True, text=True, check=True).stdout
        js_tags = json.loads(out)
        for text, got in zip(SAMPLES, js_tags):
            want = sorted(tag for d in DIMS for tag, pat in r.DIMENSIONS[d]
                          if re.search(pat, text, re.IGNORECASE))
            self.assertEqual(got, want, text)
        self.assertNotIn("m:att", js_tags[0])
        self.assertNotIn("feat:notifications", js_tags[1])


if __name__ == "__main__":
    unittest.main()
