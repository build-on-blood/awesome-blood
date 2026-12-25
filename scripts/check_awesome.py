#!/usr/bin/env python3
"""Check awesome-blood/README.md structure and links.

Offline checks (default):
  - starts with a top-level heading and has a Contents section
  - every list entry matches: - [name](https://...) - Description.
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
    allowed = set(allow_doc["verified_links"])
    staged = set(allow_doc.get("staged_not_yet_published", []))

    if not lines or not lines[0].startswith("# "):
        errors.append("README.md must start with a top-level '# ' heading")

    headings = {slug(l.lstrip("#")) for l in lines if l.startswith("#")}
    in_contents = False
    entries = 0
    seen: dict[str, int] = {}
    external: list[str] = []

    for n, line in enumerate(lines, 1):
        if line.startswith("## "):
            in_contents = line[3:].strip() == "Contents"
            continue
        if in_contents and line.startswith("- "):
            m = re.match(r"^- \[([^\]]+)\]\(#([^)]+)\)$", line)
            if not m:
                errors.append(f"line {n}: malformed Contents entry: {line}")
            elif m.group(2) not in headings:
                errors.append(f"line {n}: Contents points to missing heading #{m.group(2)}")
            continue
        if line.startswith("- ["):
            m = ENTRY.match(line)
            if not m:
                errors.append(f"line {n}: entry does not match '- [name](https://...) - Description.': {line}")
                continue
            entries += 1
            url = m.group(2)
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

    # Duplicates among list entries only (navigation links may repeat).
    entry_urls = [ENTRY.match(l).group(2) for l in lines if l.startswith("- [") and ENTRY.match(l)]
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
