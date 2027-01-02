"""Offline regression tests for the pinned catalogue checker.

Temporary synthetic catalogues; no online option, clone, network, or packages.
"""
from pathlib import Path
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

CHECKER = Path(__file__).resolve().parents[1] / "scripts/check_awesome.py"
URL = "https://example.org/first"
OTHER = "https://example.org/other"
HEADER = "# Catalogue\n\n## Contents\n\n- [Projects](#projects)\n\n## Projects\n\n"
ROW = f"- [first]({URL}) - Description.\n"
TAIL = "\n## Contributing\n\nSee [guide](CONTRIBUTING.md).\n\n## License\n\n[MIT](LICENSE)\n"

class CheckerTests(unittest.TestCase):
    def check(self, text=HEADER+ROW+TAIL, links=(URL,), result=0, cue=None,
              entries=1, distinct=None, unique=None):
        with tempfile.TemporaryDirectory(prefix="catalogue-check-") as d:
            root = Path(d)
            (root/"scripts").mkdir()
            shutil.copyfile(CHECKER, root/"scripts"/"check_awesome.py")
            (root/"README.md").write_text(text, encoding="utf-8")
            (root/"links.json").write_text(json.dumps({
                "verified_links": links,
                "staged_not_yet_published": [],
            }), encoding="utf-8")
            (root/"CONTRIBUTING.md").write_text("# Guide\n")
            (root/"LICENSE").write_text("Fictional fixture, no real licence claims.\n")
            run = subprocess.run([sys.executable, "-I", "-B",
                                  str(root/"scripts"/"check_awesome.py")],
                                 cwd=root, capture_output=True, text=True, timeout=10)
        self.assertEqual(run.returncode, result, run.stdout+run.stderr)
        self.assertIn("PASS" if result==0 else "FAIL", run.stdout)
        if entries is not None:
            self.assertRegex(run.stdout, rf"(?m)^entries: {entries}$")
        if distinct is not None:
            self.assertRegex(run.stdout, rf"(?m)^distinct links: {distinct}$")
        if unique is not None:
            self.assertRegex(run.stdout,rf"(?m)^unique verified links: {unique}$")
        if cue is not None:
            self.assertIn(cue, run.stdout)
        return run.stdout

    def test_clean_flat(self):
        self.check(distinct=1, unique=1)
    def test_double_bullet(self):
        self.check(text=HEADER+"- "+ROW+TAIL,result=1,entries=0,
                   cue="malformed catalogue bullet", distinct=1)
    def test_indented_entry(self):
        self.check(text=HEADER+"  "+ROW+TAIL,result=1,entries=0,
                   cue="malformed catalogue bullet")
    def test_tab_indented_entry(self):
        self.check(text=HEADER+"\t"+ROW+TAIL,result=1,entries=0,
                   cue="malformed catalogue bullet")
    def test_double_prefix_spaces(self):
        self.check(text=HEADER+"-  "+ROW[2:]+TAIL,result=1,entries=0,
                   cue="malformed catalogue bullet")
    def test_alternate_bullet(self):
        for marker in ("* ","+ ","1. "):
            with self.subTest(marker=marker):
                self.check(text=HEADER+marker+ROW[2:]+TAIL,result=1,entries=0,
                           cue="malformed catalogue bullet")
    def test_net_count_masked_by_added_row(self):
        self.check(text=HEADER+"  "+ROW+f"- [other]({OTHER}) - Another.\n"+TAIL,
                   links=(URL,OTHER),result=1,entries=1,distinct=2,
                   cue="malformed catalogue bullet")
    def test_nested_descriptive_note(self):
        self.check(text=HEADER+ROW+f"  - **Details** ([guide]({OTHER})) - Context.\n"+TAIL,
                   links=(URL,OTHER),distinct=2,unique=2)
    def test_prose_inline_link(self):
        self.check(text=HEADER+ROW+f"Context with [guide]({OTHER}).\n"+TAIL,
                   links=(URL,OTHER),distinct=2,unique=2)
    def test_literal_in_non_list_section(self):
        self.check(text=HEADER+ROW+"\n## Contributing\n\n~~~markdown\n"
                   f"- - [sample]({OTHER}) - Example.\n~~~\n\n## License\n\n[MIT](LICENSE)\n",
                   links=(URL,OTHER),distinct=2,unique=2)
    def test_ambiguous_literal_in_catalogue_not_exempt(self):
        self.check(text=HEADER+"~~~markdown\n- "+ROW+"~~~\n"+TAIL,
                   result=1,entries=0,cue="ambiguous catalogue bullet")
    def test_valid_looking_row_in_catalogue_fence(self):
        self.check(text=HEADER+"~~~markdown\n"+ROW+"~~~\n"+TAIL,
                   result=1,entries=0,cue="ambiguous catalogue bullet")
    def test_fence_header_spoof_does_not_change_section(self):
        self.check(text=HEADER+"~~~markdown\n## Contributing\n"+ROW+"~~~\n"+TAIL,
                   result=1,entries=0,cue="ambiguous catalogue bullet")
    def test_unclosed_non_list_fence(self):
        self.check(text=HEADER+ROW+"\n## Contributing\n\n~~~markdown\n",
                   result=1,cue="unclosed fenced block")
    def test_literal_preserves_allowlist(self):
        self.check(text=HEADER+ROW+"\n## Contributing\n\n~~~markdown\n"
                   f"- [sample]({OTHER}) - Example.\n~~~\n",
                   result=1,cue="link not in verified allowlist")
    def test_malformed_contents(self):
        self.check(text=HEADER.replace("- [Projects]","  - [Projects]")+ROW+TAIL,
                   result=1,cue="malformed Contents bullet")
    def test_real_contents_target_after_fence(self):
        text=HEADER.replace("- [Projects](#projects)", "- [Projects](#projects)\n- [Real](#real)")
        self.check(text=text+ROW+"\n## Contributing\n\n~~~~markdown\n~~~\n## Ghost\n~~~~\n\n## Real\n")
    def test_fenced_heading_cannot_satisfy_contents(self):
        text=HEADER.replace("- [Projects](#projects)", "- [Ghost](#ghost)")
        self.check(text=text+ROW+"\n## Contributing\n\n~~~markdown\n## Ghost\n~~~\n",
                   result=1,cue="Contents points to missing heading #ghost")
    def test_long_fence_nested_short_or_other_marker_cannot_spoof_heading(self):
        text=HEADER.replace("- [Projects](#projects)", "- [Ghost](#ghost)")
        for inner in ("~~~", "```", "~~~~ trailing"):
            with self.subTest(inner=inner):
                self.check(text=text+ROW+"\n## Contributing\n\n~~~~markdown\n"+inner+"\n## Ghost\n~~~~\n",
                           result=1,cue="Contents points to missing heading #ghost")
    def test_quoted_catalogue_row_is_ambiguous(self):
        for prefix in ("> ", "> > ", "  > ", ">"):
            with self.subTest(prefix=prefix):
                self.check(text=HEADER+ROW+prefix+f"- [other]({OTHER}) - Description.\n"+TAIL,
                           links=(URL,OTHER),result=1,entries=1,distinct=2,
                           cue="ambiguous quoted catalogue bullet")
    def test_quoted_duplicate_or_alternate_bullet_is_ambiguous(self):
        self.check(text=HEADER+ROW+"> - - "+ROW[2:]+TAIL,result=1,
                   cue="ambiguous quoted catalogue bullet")
        self.check(text=HEADER+ROW+"> * "+ROW[2:]+TAIL,result=1,
                   cue="ambiguous quoted catalogue bullet")
    def test_descriptive_blockquote_is_not_entry(self):
        self.check(text=HEADER+ROW+f"> Context: [guide]({OTHER}).\n"+TAIL,
                   links=(URL,OTHER),distinct=2)
    def test_non_list_illustrative_quote(self):
        self.check(text=HEADER+ROW+"\n## Contributing\n\n"
                   f"> - [sample]({OTHER}) - Example.\n"+TAIL,
                   links=(URL,OTHER),distinct=2)
    def test_quoted_example_does_not_relax_allowlist(self):
        self.check(text=HEADER+ROW+"\n## Contributing\n\n"
                   f"> - [sample]({OTHER}) - Example.\n",
                   result=1,cue="link not in verified allowlist")
    def test_duplicate_flat_rows(self):
        self.check(text=HEADER+ROW+ROW+TAIL,result=1,entries=2,
                   cue="duplicate entry link")
    def test_duplicate_verified_links(self):
        self.check(links=(URL,URL),result=1,cue="duplicate exact URL",
                   distinct=1,unique=1)
    def test_verified_links_wrong_type(self):
        self.check(links="not-an-array",result=1,entries=None,
                   cue="verified_links must be an array")
    def test_missing_allowlist(self):
        self.check(links=(),result=1,cue="link not in verified allowlist")
    def test_bad_period(self):
        self.check(text=HEADER+ROW.replace(".\n","\n")+TAIL,result=1,
                   cue="description must end with a period")
    def test_http_and_tracking_and_shortener_controls(self):
        for url, cue in [("http://example.org/first","link is not https"),
                         ("https://example.org/first?utm_x=y","tracking parameters"),
                         ("https://bit.ly/example","URL shortener not allowed")]:
            with self.subTest(url=url):
                self.check(text=HEADER+ROW.replace(URL,url)+TAIL,
                           links=(url,),result=1,cue=cue)
    def test_missing_relative_target(self):
        self.check(text=HEADER+ROW+TAIL.replace("LICENSE)","MISSING)"),result=1,
                   cue="relative link target does not exist")
    def test_privacy_pattern_retained(self):
        # Fictional prefix only; never actual secret bytes.
        fake=bytes.fromhex("6768705f").decode("ascii")+"fixture"
        self.check(text=HEADER+ROW+fake+"\n"+TAIL,
                   result=1,cue="banned or private pattern found")

if __name__ == "__main__":
    unittest.main()
