#!/usr/bin/env python3
"""Check awesome-blood/README.md structure and links.

Offline checks (default):
  - starts with a top-level heading and has a Contents section
  - every list entry matches: - [name](https://...) - Description.
  - malformed or quoted entry-like bullets cannot escape row validation
  - Contents anchors must point to real headings outside fenced examples
  - verified-link array contains unique exact URL strings
  - every link uses https and has no duplicates, tracking parameters, or shorteners
  - every link is in the verified allowlist (links.json), so unverified links fail closed
  - every Contents entry points to an existing heading
  - no banned private strings or secret patterns

Online check (--online): requests every link and requires HTTP 200.

Exit code 0 = PASS, 1 = FAIL.
"""
from __future__ import annotations

import json
from pathlib import Path
import re
import sys
import urllib.error
import urllib.request

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
ALLOWLIST = ROOT / "links.json"

ENTRY = re.compile(r"^- \[([^\]]+)\]\(([^)]+)\) - (.+)$")
LINK = re.compile(r"\]\(([^)]+)\)")
# Recognize the start of an apparent Markdown list entry even when the
# required flat "- [" prefix was damaged. A nested descriptive note such as
# "  - **Label** (link)" is not a catalogue row. Do not normalize it into one.
ENTRY_LIKE = re.compile(r"^[ \t]*(?:(?:[-+*]|\d+[.)])[ \t]*)+\[")
FENCE = re.compile(r"^[ ]{0,3}(`{3,}|~{3,})(.*)$")
NON_LIST_SECTIONS = {"Contributing", "License"}
# Bounded Markdown grammar: direct entry-shaped lists inside quotes are
# ambiguous in catalogue sections. Descriptive quotes and literal examples
# in the documented non-list sections are not catalogue entries.
QUOTED_ENTRY_LIKE = re.compile(r"^[ \t]*(?:>[ \t]*)+(?:(?:[-+*]|\d+[.)])[ \t]*)+\[")
ATX_HEADING = re.compile(r"^#{1,6}[ \t]+(.+)$")
# Privacy patterns are stored hex-encoded so this checker does not itself contain the strings it screens for.
BANNED = [bytes.fromhex(h).decode("utf-8") for h in [
    "5c627a65655c62",
    "7a62697473",
    "636865657a",
    "636173696e6f",
    "736f6369657479",
    "5c6278616f5c62",
    "6d65726d616964",
    "657665726e6f6465",
    "686f6f6b666f726765",
    "5c6267726f6b5c62",
    "2f686f6d652f626f78",
    "633a5c5c7573657273",
    "6768705f",
    "6769746875625f7061745f",
    "5c62736b2d",
    "40676d61696c",
    "406d61696c5c2e",
]]


def slug(heading: str) -> str:
    s = heading.strip().lower()
    s = re.sub(r"[^\w\- ]", "", s)
    return s.replace(" ", "-")


def main() -> int:
    online = "--online" in sys.argv[1:]
    errors: list[str] = []
    text = README.read_text(encoding="utf-8")
    lines = text.splitlines()
    allow_doc = json.loads(ALLOWLIST.read_text(encoding="utf-8"))
    verified_links = allow_doc["verified_links"]
    if not isinstance(verified_links, list) or not all(
        isinstance(url, str) for url in verified_links
    ):
        print("ERROR: verified_links must be an array of URL strings")
        print("FAIL (1 errors)")
        return 1
    allowed = set(verified_links)
    if len(verified_links) != len(allowed):
        errors.append("duplicate exact URL in verified_links")
    staged = set(allow_doc.get("staged_not_yet_published", []))

    if not lines or not lines[0].startswith("# "):
        errors.append("README.md must start with a top-level '# ' heading")

    headings: set[str] = set()
    contents_targets: list[tuple[int, str]] = []
    in_contents = False
    section = ""
    # Track every fenced block, without treating its headings as section
    # changes. Only documented non-list contexts can contain entry-shaped
    # examples; elsewhere that shape is ambiguous and fails closed.
    # Link and privacy checks still apply inside examples.
    literal_fence: tuple[str, int, bool] | None = None
    entry_urls: list[str] = []
    entries = 0
    seen: dict[str, int] = {}
    external: list[str] = []

    for n, line in enumerate(lines, 1):
        literal = literal_fence is not None
        f = FENCE.match(line)
        if literal_fence is not None:
            marker, length, examples_allowed = literal_fence
            if (f and f.group(1)[0] == marker and len(f.group(1)) >= length
                    and not f.group(2).strip()):
                literal_fence = None
            elif not examples_allowed and (ENTRY_LIKE.match(line) or QUOTED_ENTRY_LIKE.match(line)):
                errors.append(f"line {n}: ambiguous catalogue bullet inside fenced block")
        elif f:
            literal_fence = (f.group(1)[0], len(f.group(1)), section in NON_LIST_SECTIONS)
            literal = True
        else:
            heading = ATX_HEADING.match(line)
            if heading:
                headings.add(slug(heading.group(1)))
            if line.startswith("## "):
                section = line[3:].strip()
                in_contents = section == "Contents"
                continue

        if (not literal and QUOTED_ENTRY_LIKE.match(line)
                and section not in NON_LIST_SECTIONS):
            errors.append(f"line {n}: ambiguous quoted catalogue bullet; expected a flat unquoted entry")
        if not literal and in_contents and ENTRY_LIKE.match(line) and not line.startswith("- "):
            errors.append(f"line {n}: malformed Contents bullet; expected a flat '- [label](#heading)'")
        if not literal and in_contents and line.startswith("- "):
            m = re.match(r"^- \[([^\]]+)\]\(#([^)]+)\)$", line)
            if not m:
                errors.append(f"line {n}: malformed Contents entry: {line}")
            else:
                contents_targets.append((n, m.group(2)))
            continue
        if not literal and ENTRY_LIKE.match(line) and not line.startswith("- ["):
            errors.append(f"line {n}: malformed catalogue bullet; expected a flat '- [name](https://...) - Description.'")
        if not literal and line.startswith("- ["):
            m = ENTRY.match(line)
            if not m:
                errors.append(f"line {n}: entry does not match '- [name](https://...) - Description.': {line}")
                continue
            entries += 1
            url = m.group(2)
            entry_urls.append(url)
            desc = m.group(3)
            if not desc.endswith("."):
                errors.append(f"line {n}: description must end with a period")
        for url in LINK.findall(line):
            if url.startswith("#"):
                continue
            if "://" not in url and not url.startswith("mailto:"):
                if not (ROOT / url.split("#")[0]).exists():
                    errors.append(f"line {n}: relative link target does not exist: {url}")
                continue
            if not url.startswith("https://"):
                errors.append(f"line {n}: link is not https: {url}")
            if "utm_" in url or "?" in url:
                errors.append(f"line {n}: link has query or tracking parameters: {url}")
            if re.match(r"https://(bit\.ly|tinyurl\.com|t\.co)/", url):
                errors.append(f"line {n}: URL shortener not allowed: {url}")
            if url not in seen:
                external.append(url)
            seen[url] = seen.get(url, 0) + 1

    if literal_fence is not None:
        errors.append("unclosed fenced block")
    # Targets may occur after Contents. Collect only real ATX headings
    # from outside fenced blocks, then check the full list once.
    for n, target in contents_targets:
        if target not in headings:
            errors.append(f"line {n}: Contents points to missing heading #{target}")

    # Count and compare the exact rows recognized above, not a second
    # context-free regex pass that can disagree with the entry count.
    # Navigation, nested descriptive notes and literal examples are not rows.
    for url in sorted(set(entry_urls)):
        if entry_urls.count(url) > 1:
            errors.append(f"duplicate entry link: {url}")

    for url in external:
        if url not in allowed:
            errors.append(f"link not in verified allowlist links.json: {url}")

    low = text.lower()
    for pat in BANNED:
        if re.search(pat, low):
            errors.append(f"banned or private pattern found: {pat}")

    online_results = []
    if online:
        for url in external:
            req = urllib.request.Request(url, headers={"User-Agent": "awesome-blood-checker"}, method="GET")
            try:
                with urllib.request.urlopen(req, timeout=20) as resp:
                    status = resp.status
            except urllib.error.HTTPError as e:
                status = e.code
            except Exception as e:  # network failure
                status = f"error: {type(e).__name__}"
            online_results.append((url, status))
            if status != 200:
                if url in staged and status == 404:
                    print(f"  NOTE staged repository not published yet: {url}")
                else:
                    errors.append(f"online check: {url} -> {status}")

    print(f"entries: {entries}")
    print(f"distinct links: {len(external)}")
    print(f"verified links: {len(verified_links)}")
    print(f"unique verified links: {len(allowed)}")
    for url in external:
        print(f"  {'allowlisted' if url in allowed else 'NOT ALLOWLISTED'}  {url}")
    for url, status in online_results:
        print(f"  online {status}  {url}")
    for e in errors:
        print(f"ERROR: {e}")
    print("PASS" if not errors else f"FAIL ({len(errors)} errors)")
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
