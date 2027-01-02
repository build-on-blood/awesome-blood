# Contributing to Awesome Blood

## Entry rules

1. The link must be a public `https://` URL that resolves without signing in.
2. The project must be about Blood or built with Blood.
3. Use the format `- [owner/repo](https://github.com/owner/repo) - Short factual description.` ending with a period.
4. End the entry with the attribution stamp: `Added by <your GitHub username> · YYYY-MM-DD · source: <where you verified it, usually the repo README>.` Every entry carries one — a maintainer will ask for it if it's missing.
5. Descriptions are neutral. No marketing superlatives, rankings, or unverified performance claims.
6. No duplicate links, no tracking parameters, no URL shorteners.
7. No personal email addresses, personal paths, or secrets.
8. Place the entry in the most specific section. Propose a new section if none fits.

## Workflow

1. Fork, branch (`docs/<short-name>`), and edit `README.md`. Add the same link to `links.json` — the checker requires every link in the README to appear there too, and a missing line is the most common reason a listing PR fails its checks.
2. Run `python3 scripts/check_awesome.py` and include the output in your pull request.
3. Open a pull request against `main`. A maintainer opens each new link before merging.
4. If the checker fails, its message names the file and the line — fix it and push again. Stuck? Ask in the pull request comments; a maintainer will help.

Organization-wide rules: [ORG-RULES.md](https://github.com/build-on-blood/.github/blob/main/ORG-RULES.md).
