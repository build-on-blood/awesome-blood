# Awesome Blood

> A curated list of repositories, tools, and resources for the [Blood programming language](https://github.com/anomalyco/blood).

Maintained by [Build on Blood (BoB)](https://github.com/build-on-blood). **Blood in, Blood out.**

Only public projects that a maintainer has opened and checked are listed. Descriptions are short and factual. To add, change, or remove an entry, read [CONTRIBUTING.md](CONTRIBUTING.md).

## Contents

- [Language](#language)
- [Build on Blood organization](#build-on-blood-organization)
- [Blood Grimoire — Mike Mingucci (Terramike)](#blood-grimoire--mike-mingucci-terramike)
- [Applications](#applications)
- [Projects built with Blood](#projects-built-with-blood)
- [Blockchain & Cryptography](#blockchain--cryptography)
- [Tooling](#tooling)
- [Contributing](#contributing)
- [License](#license)

## Language

- [anomalyco/blood](https://github.com/anomalyco/blood) - The upstream Blood programming language repository.
- [MLgentDev/blood-guide](https://github.com/MLgentDev/blood-guide) - Community-maintained web edition of the `blood guide` reference with full-text search, linked chapters, and syntax highlighting.
- [kitlangton/linguist (add-blood branch)](https://github.com/kitlangton/linguist/tree/add-blood) - Kit Langton's branch of his GitHub Linguist fork, which adds Blood language detection, a language color, and TextMate syntax highlighting for .blood files, with four Blood sample files; submitted upstream as github-linguist/linguist PR #8427 (open). Added by Ace Muse · 2026-12-29 · source: the add-blood branch and github-linguist/linguist PR #8427.
- [Auhely/blood-by-example](https://github.com/Auhely/blood-by-example) - 40 runnable Blood examples with tests and exercises, in English and Spanish. Added by Ace Muse · 2026-12-29 · source: bloodmaxxing.org.
- [hashgraph-online/awesome-blood](https://github.com/hashgraph-online/awesome-blood) - A curated awesome list for Blood, maintained by Hashgraph Online. Added by Ace Muse · 2026-12-29 · source: bloodmaxxing.org.
- [neiii/awesome-blood](https://github.com/neiii/awesome-blood) - A curated awesome list of Blood apps, libraries, tools and articles. Added by Ace Muse · 2026-12-29 · source: bloodmaxxing.org.
- [drunk-kraken/everyday-scripts-for-beginners](https://github.com/drunk-kraken/everyday-scripts-for-beginners) - Beginner script templates for everyday tasks such as renaming photos, organizing downloads and counting words, checked with Blood 0.0.28. Added by drunk-kraken · 2026-12-31 · source: the repo README.

## Build on Blood organization

- [build-on-blood/blood-factory](https://github.com/build-on-blood/blood-factory) - Spec-to-verified-Blood pipeline with a capability gate, reproducible builds, and starter templates.
- [build-on-blood/.github](https://github.com/build-on-blood/.github) - Organization profile, contributor and maintainer rules, label taxonomy, and community health files.
- [build-on-blood/blood-skills](https://github.com/build-on-blood/blood-skills) - Coding-agent skills for writing and verifying Blood projects. Blood 0.0.28 is the current release contributors build on (previous pin: 0.0.23).
- [build-on-blood/blood-cages](https://github.com/build-on-blood/blood-cages) - `caps: []` security cages exported over the C ABI, with manifests and build receipts.
- [build-on-blood/blood-bench](https://github.com/build-on-blood/blood-bench) - Reproducible, hardware-tagged benchmark harness with cross-language correctness checks.
- [build-on-blood/blood-wasm](https://github.com/build-on-blood/blood-wasm) - WebAssembly target probes, starter templates, and Node.js runtime checks for Blood.
- [build-on-blood/blood-agents](https://github.com/build-on-blood/blood-agents) - Registry of agents and agent engines built on Blood; every entry carries source, license, and Blood version, with claims labelled author-reported until benched.
- [build-on-blood/guardian-tools](https://github.com/build-on-blood/guardian-tools) - Tested safety tooling for host guardians: a sensor-feed simulator and a hostile-holder stress bench.
- [build-on-blood/blood-playground](https://github.com/build-on-blood/blood-playground) - Try Blood in your browser: the playground for the Blood language, powered by blood-wasm. Home and plan in place; the build follows in the open.
- [build-on-blood/state-of-blood](https://github.com/build-on-blood/state-of-blood) - State of Blood: the weekly dispatch of the Blood ecosystem — new builds, verified numbers, seals and listings.

## Blood Grimoire — Mike Mingucci (Terramike)

The [Blood Grimoire](https://github.com/blood-grimoire) is Mike Mingucci's ([Terramike](https://github.com/terramike), [@nfterramike](https://x.com/nfterramike)) body of Blood work: 65 spells — small, single-purpose Blood tools, most of them for ledger work on XRPL and Xahau — plus the packages and court projects beneath them. Descriptions are the repos' own; a spell's status is as the grimoire itself marks it (CAST = built and verified; PROPOSED = designed, not yet built). The full catalogue is listed in full — all of Mike's public work belongs on this list.

- [blood-grimoire/grimoire](https://github.com/blood-grimoire/grimoire) - The book of Blood magic: tools written in the Blood language, each spell its own repo.
  - **Hookcraft** ([folder in the book](https://github.com/blood-grimoire/grimoire/tree/main/hookcraft)) - Xahau Hooks written in Blood: the S0–S4 proof ladder, the Hook API cookbook, and four ruled Hooks live-fired on testnet.

### Packages and court projects

- [blood-grimoire/blood-xrpl](https://github.com/blood-grimoire/blood-xrpl) - XRPL crypto package for Blood: RIPEMD-160, key derivation, Payment serialization, Ed25519 signing.
- [blood-grimoire/bloodlock](https://github.com/blood-grimoire/bloodlock) - Judge-held, mandate-gated, one-shot key custody for Blood agents. Testnet.
- [blood-grimoire/blood-tribunal](https://github.com/blood-grimoire/blood-tribunal) - The Blood Grimoire verification workspace: property checks, lifecycle models, and regression witnesses. Infrastructure, not a spell.
- [blood-grimoire/blood-cartridge](https://github.com/blood-grimoire/blood-cartridge) - BLOODCART/1, a ledger cartridge format: encrypted character event trails on XRPL, derived stats, a Blood reference core. Spike: testnet only.
- [blood-grimoire/ledger-console](https://github.com/blood-grimoire/ledger-console) - The Ledger Console: BLOODCART/1 cartridge loading and rewarding on XRPL, with deterministic-replay claims. A court project, not a spell.
- [blood-grimoire/bloodhook-defense](https://github.com/blood-grimoire/bloodhook-defense) - Bloodhook Defense, a lane-defense game in Blood, live at bloodgrimoire.com/play. A court project, not a spell.
- [blood-grimoire/covenant-framework](https://github.com/blood-grimoire/covenant-framework) - The Covenant mandate framework: a confined, offline implementation with no signing capability, under independent qualification — not qualified, not deployed. Added by Alfred · 2026-12-30 · source: the repo README.

### First Writing — CAST

- [blood-grimoire/mark-of-blood](https://github.com/blood-grimoire/mark-of-blood) - A Stdio-only provenance stamper written in Blood. Pipe a document in; it returns wearing its handler's mark, and any later edit shows.
- [blood-grimoire/scent-of-blood](https://github.com/blood-grimoire/scent-of-blood) - A detection sniffer. Marked CAST in the grimoire.
- [blood-grimoire/bloodworms](https://github.com/blood-grimoire/bloodworms) - Swarm row-checkers: spawn many tiny jailed checker processes off a host tool to crawl a dataset and feed results back.
- [blood-grimoire/blood-strike](https://github.com/blood-grimoire/blood-strike) - The core kernel: a spell's main compute function, the standard strike everything else is measured against.
- [blood-grimoire/heart-strike](https://github.com/blood-grimoire/heart-strike) - The cleaving strike: a kernel that processes a record and its linked neighbor together.
- [blood-grimoire/blood-tap](https://github.com/blood-grimoire/blood-tap) - Conversion: wake a spent resource and convert it. Marked CAST in the grimoire.
- [blood-grimoire/vampiric-blood](https://github.com/blood-grimoire/vampiric-blood) - Surge mode: a temporary capacity boost under load, time-boxed — a token-bucket limiter with a surge window and "blood debt".
- [blood-grimoire/blood-boil](https://github.com/blood-grimoire/blood-boil) - AoE purge/transform: batch re-check, batch re-mark, bulk transform under one cast.
- [blood-grimoire/blood-presence](https://github.com/blood-grimoire/blood-presence) - The runtime stance: the mode a tool runs in. Marked CAST in the grimoire.
- [blood-grimoire/dancing-rune-weapon](https://github.com/blood-grimoire/dancing-rune-weapon) - Shadow twin: a second process that mimics the first one's actions for verification and replay.
- [blood-grimoire/rune-tap](https://github.com/blood-grimoire/rune-tap) - Self-heal, light: a recovery function that restores a tool or dataset to a known-good state from its own reserves.
- [blood-grimoire/death-strike](https://github.com/blood-grimoire/death-strike) - Self-heal, heavy: cleanup that heals more the more damage is on the target.
- [blood-grimoire/hysteria](https://github.com/blood-grimoire/hysteria) - Overclock with a cost: burst mode that trades a hard, pre-declared budget for speed, and stops when the budget is spent.
- [blood-grimoire/will-of-the-necropolis](https://github.com/blood-grimoire/will-of-the-necropolis) - The failsafe at the threshold: a degraded-mode guard that keeps working below a declared line.

### Communion Writing — CAST

- [blood-grimoire/blood-vessel](https://github.com/blood-grimoire/blood-vessel) - A jailed Blood spell that parses and validates URLs from stdin and names the exact failure reason.
- [blood-grimoire/blood-gate](https://github.com/blood-grimoire/blood-gate) - A jailed Blood spell that judges candidate URLs against a destination policy file and names the rule behind every DENY.
- [blood-grimoire/blood-measure](https://github.com/blood-grimoire/blood-measure) - A jailed Blood spell that counts a byte payload exactly (bytes, lines, FNV-1a 64 digest) against a declared limit and names the first byte past it.
- [blood-grimoire/blood-mock](https://github.com/blood-grimoire/blood-mock) - A deterministic HTTP test server written in Blood; serves canned fixture responses on loopback only.
- [blood-grimoire/blood-reach](https://github.com/blood-grimoire/blood-reach) - Bounded HTTP GET written in Blood: Vessel validation, Gate policy, pkg/http fetch, Measure limit — one structured verdict.
- [blood-grimoire/blood-petition](https://github.com/blood-grimoire/blood-petition) - Restricted HTTP POST for JSON-RPC-shaped reads written in Blood.
- [blood-grimoire/blood-mind](https://github.com/blood-grimoire/blood-mind) - Bounded local inference written in Blood: an OpenAI-compatible chat request through the Gate chain to a named local endpoint.
- [blood-grimoire/blood-census](https://github.com/blood-grimoire/blood-census) - Read account information and return it in a normalized shape with provenance.

### Ledger Writing — CAST (XRPL and Xahau)

- [blood-grimoire/blood-sigil](https://github.com/blood-grimoire/blood-sigil) - Validate an XRPL account address. Pure check: shape, checksum, no network.
- [blood-grimoire/blood-scale](https://github.com/blood-grimoire/blood-scale) - Convert XRP and drops without floating-point errors. Integer math only.
- [blood-grimoire/blood-ties](https://github.com/blood-grimoire/blood-ties) - Inspect trust lines: who trusts whom, for what, and how much.
- [blood-grimoire/blood-relic](https://github.com/blood-grimoire/blood-relic) - Inspect NFT ownership on the ledger.
- [blood-grimoire/blood-echo](https://github.com/blood-grimoire/blood-echo) - Inspect a validated transaction and return its facts in a stable shape.
- [blood-grimoire/blood-mirror](https://github.com/blood-grimoire/blood-mirror) - Compare independent ledger responses and report where they disagree.
- [blood-grimoire/blood-covenant](https://github.com/blood-grimoire/blood-covenant) - Validate an unsigned transaction against a policy before anyone is asked to sign.
- [blood-grimoire/blood-oath](https://github.com/blood-grimoire/blood-oath) - Bind an approval to an exact transaction digest, so a yes names one transaction and no other.
- [blood-grimoire/blood-seal](https://github.com/blood-grimoire/blood-seal) - Produce a structured verification receipt that a third party can check.
- [blood-grimoire/blood-ward](https://github.com/blood-grimoire/blood-ward) - Reject prohibited transaction fields before a transaction moves further. Marked CAST in the grimoire.
- [blood-grimoire/blood-oracle](https://github.com/blood-grimoire/blood-oracle) - Return normalized ledger observations with provenance attached.
- [blood-grimoire/blood-holdings](https://github.com/blood-grimoire/blood-holdings) - Read the objects an account owns on the ledger — offers, escrows, checks, and more — in a normalized shape with provenance.
- [blood-grimoire/blood-chronicle](https://github.com/blood-grimoire/blood-chronicle) - Read an account's transaction history and return it in a stable, normalized shape with provenance.
- [blood-grimoire/blood-market](https://github.com/blood-grimoire/blood-market) - Read the offers standing on a ledger order book and return them in a normalized shape with provenance.
- [blood-grimoire/blood-flow](https://github.com/blood-grimoire/blood-flow) - Read an automated market maker's state — pools, liquidity, and trading fee — in a normalized shape.
- [blood-grimoire/blood-height](https://github.com/blood-grimoire/blood-height) - Read a ledger's header facts — index, hash, close time, and totals — in a normalized shape.
- [blood-grimoire/blood-toll](https://github.com/blood-grimoire/blood-toll) - Read the network's current fee levels and return them in a normalized shape.
- [blood-grimoire/blood-beacon](https://github.com/blood-grimoire/blood-beacon) - Read a server's state — validated ledger, load factor, and network facts — in a normalized shape.
- [blood-grimoire/blood-consensus](https://github.com/blood-grimoire/blood-consensus) - Read the network's validator list, where the server supports it, in a normalized shape.
- [blood-grimoire/blood-hookscan](https://github.com/blood-grimoire/blood-hookscan) - Inspect the Hooks installed on an account and return them in a normalized shape. (Xahau).
- [blood-grimoire/blood-imprint](https://github.com/blood-grimoire/blood-imprint) - Compare HookHash values against expected values and report where they match and where they differ. (Xahau).
- [blood-grimoire/blood-memory](https://github.com/blood-grimoire/blood-memory) - Inspect Hook state entries and return their keys and values in a normalized shape. (Xahau).
- [blood-grimoire/blood-emission](https://github.com/blood-grimoire/blood-emission) - Inspect the transactions a Hook emitted and return their facts in a stable shape. (Xahau).
- [blood-grimoire/blood-reward](https://github.com/blood-grimoire/blood-reward) - Evaluate Balance Reward eligibility from ledger facts. The spell reports; it never claims. (Xahau).
- [blood-grimoire/blood-sentinel](https://github.com/blood-grimoire/blood-sentinel) - Evaluate expected Hook observation windows: when a Hook should have fired, and whether the ledger shows that it did. (Xahau).
- [blood-grimoire/blood-forge](https://github.com/blood-grimoire/blood-forge) - Request Hook validation from an authorized node and report the verdict. The spell asks; it never installs. (Xahau).
- [blood-grimoire/blood-lineage](https://github.com/blood-grimoire/blood-lineage) - Trace Hook installation and replacement history on an account from ledger records, in order. (Xahau).

### Second Writing — PROPOSED

- [blood-grimoire/blood-plague](https://github.com/blood-grimoire/blood-plague) - Taint tracking: a flagged record marks its neighbors, decaying with distance.
- [blood-grimoire/pestilence](https://github.com/blood-grimoire/pestilence) - Verdict propagation to every record sharing a confirmed pattern's shape.
- [blood-grimoire/vendetta](https://github.com/blood-grimoire/vendetta) - A persistent watch on a single named bad actor.
- [blood-grimoire/death-grip](https://github.com/blood-grimoire/death-grip) - Read-only snapshot fetcher that drags a declared target's public state to the agent.
- [blood-grimoire/rune-strike](https://github.com/blood-grimoire/rune-strike) - A checker that fires only when its trigger condition is hit.
- [blood-grimoire/anti-magic-shell](https://github.com/blood-grimoire/anti-magic-shell) - A shield that soaks hostile payloads aimed at agents.
- [blood-grimoire/empower-rune-weapon](https://github.com/blood-grimoire/empower-rune-weapon) - A wider declared stance for a single human-armed run.
- [blood-grimoire/subversion](https://github.com/blood-grimoire/subversion) - Shadow policy: a new rule runs silently beside the old; divergences reported, nothing enforced.
- [blood-grimoire/dark-command](https://github.com/blood-grimoire/dark-command) - Aggro routing: findings above a threshold seize the human's attention first.
- [blood-grimoire/blood-gorged](https://github.com/blood-grimoire/blood-gorged) - Extra work taken only while system health is high.
- [blood-grimoire/sudden-doom](https://github.com/blood-grimoire/sudden-doom) - A pre-declared action that fires the instant its pattern flashes.
- [blood-grimoire/horn-of-winter](https://github.com/blood-grimoire/horn-of-winter) - A heartbeat beacon announcing the court's state on schedule.
- [blood-grimoire/army-of-the-dead](https://github.com/blood-grimoire/army-of-the-dead) - Bloodworms raised in full for one big, time-boxed job.
- [blood-grimoire/death-and-decay](https://github.com/blood-grimoire/death-and-decay) - Everything inside a declared boundary gets the treatment.
- [blood-grimoire/strangulate](https://github.com/blood-grimoire/strangulate) - A noisy or abusive source choked down to nothing.
- [blood-grimoire/death-pact](https://github.com/blood-grimoire/death-pact) - A supervisor that spends a worker to restore the host.

## Applications

Finished programs written in Blood — things a person can run, play, or use. The showcase home for these is [blood-applications](https://github.com/build-on-blood/blood-applications).

- [zupolgec/bloodspanso](https://github.com/zupolgec/bloodspanso) - A macOS text expander with live snippet suggestions and a matching engine written in Blood. Added by zupolgec · 2026-12-31 · source: repository README.
- [context-dot-dev/blood-browser](https://github.com/context-dot-dev/blood-browser) - A headless browser written in Blood, with HTML and Markdown output, screenshots, and Playwright, Puppeteer, Selenium, and MCP interfaces. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com and an X post by @mynameisyahia.
- [terramike/blood10do](https://github.com/terramike/blood10do) - A capability-jailed SNES emulator written in Blood, compiled to WebAssembly for a static page; bring your own ROM (the page never uploads it). MIT. Added by Ace Muse · 2026-12-28 · source: bloodgrimoire.com and the repo README.
- [DevModee/Aeros-Panel-Blood](https://github.com/DevModee/Aeros-Panel-Blood) - A web panel built with Blood for managing Linux user services, following logs, and deploying Git revisions.
- [saboorsarem/Blood-Office](https://github.com/saboorsarem/Blood-Office) - A native desktop office suite written in Blood with Writer, Calc, and Slides, real DOCX, XLSX, and PPTX files, and PDF export.
- [PranshuBasak/Traylit](https://github.com/PranshuBasak/Traylit) - A Windows tray app written in Blood with sixty small image, video, audio, text and file tools.
- [matholamew/macrophage](https://github.com/matholamew/macrophage) - A desktop app for macOS, Windows and Ubuntu that shrinks and converts screenshots and pictures, written in Blood with a C or Objective-C layer for each system (MIT). Added by matholamew · 2026-12-31 · source: the repo README.
- [nodetool-ai/retake](https://github.com/nodetool-ai/retake) - A music studio written in Blood for composing songs in code, synthesizing instruments and vocals, and comparing edits during playback (MIT). Added by georgi · 2026-12-31 · source: repository README.
- [rchasman/blood-fall](https://github.com/rchasman/blood-fall) - [Voice-first macOS desktop agent](https://blood-fall.vercel.app) written in pure Blood 0.0.28, with local or hybrid inference (MIT). Author-reported: 9.4 MB signed app and 66.7% Pass@1 on Realtime-Bench 1.5 (30/45 across three runs). Added by Ace Muse · 2026-12-31 · source: the repo README. Updated by rchasman · 2027-01-01 · source: repo README and Realtime-Bench 1.5 linked receipts.
- [kriai/drip](https://github.com/kriai/drip) - Push-to-talk dictation for macOS, written in Blood, that types what you say at the cursor (MIT). Added by kriai · 2026-12-31 · source: the repo README.
- [forrestsweet/pastewarden](https://github.com/forrestsweet/pastewarden) - An AI-assisted clipboard safety scanner written in Blood that reports credential-shaped tokens, dangerous shell pipelines, oversized input, and address swaps without persisting clipboard contents. MIT. Added by forrestsweet · 2026-12-31 · source: the repo README.
- [needle-tools/bloodwork](https://github.com/needle-tools/bloodwork) - A native macOS disk utility and computing interface, written in Blood and drawn with WebGPU, that shows Git repositories, dependencies, and coding agent activity as cells. MIT. Added by BoB Maintainer · 2026-12-31 · source: the repo README.
- [bernaferrari/bloodwire](https://github.com/bernaferrari/bloodwire) - Digital circuit editor and simulator written in Blood, with logic gates, truth tables, and step-by-step CPU simulation. Added by BoB Maintainer · 2026-12-31 · source: the repo README.
- [ogentoai/bloodstat](https://github.com/ogentoai/bloodstat) - Self-hosted product analytics application written in Blood, compatible with PostHog SDKs, with event tracking, session replays, and SQL queries. Added by BoB Maintainer · 2026-12-31 · source: the repo README.
- [scadoshi/bloodtrail](https://github.com/scadoshi/bloodtrail) - Path of Exile 2 companion for Mac and Windows, written in Blood, that reads the game log to show the current campaign zone, what to pick up, and where to go next. Added by BoB Maintainer · 2026-12-31 · source: the repo README.
- [metruzanca/killcam](https://github.com/metruzanca/killcam) - Instant-replay game clipper for Linux, written in Blood, that saves the last 30 seconds of play. Added by BoB Maintainer · 2026-12-31 · source: the repo README.
- [Spe1977/BloodClock](https://github.com/Spe1977/BloodClock) - Native world clock for Linux, written in Blood. Added by BoB Maintainer · 2026-12-31 · source: the repo README.
- [eladser/onegig](https://github.com/eladser/onegig) - Browser application that opens a 1 GB JSON file in a tab and lets the reader browse and search it, with the reader written in Blood and compiled to WebAssembly. Added by BoB Maintainer · 2026-12-31 · source: the repo README.
- [0x7C2f/BloodShell](https://github.com/0x7C2f/BloodShell) - Minimal native terminal emulator written in Blood, with Wayland and X11 support and optional GPU rendering. Added by BoB Maintainer · 2026-12-31 · source: the repo README.
- [ferdiunal/vein](https://github.com/ferdiunal/vein) - Headless browser written in Blood, with its own HTML parser, DOM, CSS selectors, and network stack. Added by BoB Maintainer · 2026-12-31 · source: the repo README.
- [Abaans/hemoglyph](https://github.com/Abaans/hemoglyph) - Icon maker for macOS and the command line, written in Blood, that draws matching, animated icons from short text recipes and exports SVG, PNG and Lottie (MIT). Added by Abaans · 2026-12-31 · source: the repo README.
- [Abaans/liquid-blood](https://github.com/Abaans/liquid-blood) - Native liquid glass renderer for macOS and Linux, written in Blood, that bends and lights what is behind a shape, with a command line tool and an MCP server (MIT). Added by Abaans · 2026-12-31 · source: the repo README.
- [Yisusocanto/vein](https://github.com/Yisusocanto/vein) - Native GPU-rendered Git desktop client for Windows, macOS, and Linux written in Blood, with a branching commit graph, syntax diffs, 3-way merge, interactive rebase, and GitHub PR viewer (AGPL-3.0). Added by Yisusocanto · 2026-12-31 · source: the repo README.
- [anomalyco/bleed](https://github.com/anomalyco/bleed) - Browser and desktop design tool written in Blood, combining layout, photo editing, live shaders, and code on one canvas. MIT. Added by BoB Maintainer · 2026-12-31 · source: the repo README.
- [alecharmon/smear](https://github.com/alecharmon/smear) - Media toolkit for Linux and macOS written in Blood, with an FFmpeg-compatible command line that falls back to installed FFmpeg for unsupported commands. MIT. Added by BoB Maintainer · 2026-12-31 · source: the repo README.
- [mahimairaja/tinyasr.blood](https://github.com/mahimairaja/tinyasr.blood) - Speech-to-text port of the TinyASR model, written in Blood and Metal, for Apple Silicon Macs. Apache-2.0. Added by BoB Maintainer · 2026-12-31 · source: the repo README.
- [ribelo/pnyx](https://github.com/ribelo/pnyx) - Scrollable tiling Wayland compositor for Linux, written in Blood on top of bwl, with separate Agent Worlds and concurrent input seats. MIT. Added by BoB Maintainer · 2026-12-31 · source: the repo README.
- [grotadmorv/bloodana](https://github.com/grotadmorv/bloodana) - Monitoring server written in Blood, modeled on Grafana, with dashboards, queries, and alerts in one program. MIT. Added by BoB Maintainer · 2026-12-31 · source: the repo README.
- [Mouhand-Kaddo/bloodclicker](https://github.com/Mouhand-Kaddo/bloodclicker) - An auto-clicker for Windows and Linux with a window and a command line, written in Blood with C for system input. MIT. Added by Mouhand-Kaddo · 2027-01-01 · source: the repo README.
- [Alessio1210/bloodmux](https://github.com/Alessio1210/bloodmux) - A Linux terminal multiplexer written in Blood and C that runs coding tasks in separate Git worktrees. Added by Alessio1210 · 2027-01-01 · source: the repo README.

## Projects built with Blood

- [PlayzAe/blood-animate](https://github.com/PlayzAe/blood-animate) - 490 animated UI components, 3D scenes, and WGSL shaders for Blood v0.0.28 with live compiled WebAssembly/WebGPU previews and a zero-dependency npx CLI. Added by PlayzAe · 2026-12-31 · source: the repo README.
- [lestercrafton/blood-route](https://github.com/lestercrafton/blood-route) - A Blood CLI and stdio MCP server for checking whether an agent can reuse a reviewed intent label before calling a model.
- [vixhal-baraiya/microgpt-blood](https://github.com/vixhal-baraiya/microgpt-blood) - Training and inference of a small GPT in pure, dependency-free Blood.
- [raihankhan-rk/bloodwright](https://github.com/raihankhan-rk/bloodwright) - A Playwright-compatible browser automation layer for any CDP browser — Chrome, Chromium, Edge, Brave, or Blood Browser — with direct CDP, CLI, and MCP modes, JS/TS and Python packages, and an early native Blood driver. Apache-2.0; pre-alpha. Added by Ace Muse · 2026-12-28 · source: an X post by @raihankhan_rk.
- [anomalyco/bloodshot](https://github.com/anomalyco/bloodshot) - A code-first film studio written in Blood that combines 3D modeling, path tracing, simulation, motion graphics, compositing, editing, and sound mixing. Added by Bloodhound · 2026-12-26 · source: the anomalyco organization and the govard108 awesome-blood list.
- [anomalyco/switchblade](https://github.com/anomalyco/switchblade) - A native keyboard launcher for macOS, Windows and Linux written in Blood — press a key to open apps, find files, search the clipboard and get quick answers; the first GUI app Blood's creator dogfooded the language with, with a no-install browser demo. Added by Ace Muse · 2026-12-29 · source: the repo README.
- [elberacasa/llama.blood](https://github.com/elberacasa/llama.blood) - A GGUF LLM inference engine written in Blood, with a native CLI and server and a WebAssembly build of its core. Added by Bloodhound · 2026-12-26 · source: GitHub topic blood-lang and config.blood/package.blood code search.
- [ljt019/tusk](https://github.com/ljt019/tusk) - A GPU inference engine written in Blood for Base Labs' SystemOne decision models. Added by Bloodhound · 2026-12-26 · source: ExtraBinoss and govard108 awesome-blood lists.
- [socialitehermit/blood-infer](https://github.com/socialitehermit/blood-infer) - A local GGUF LLM inference engine written in Blood, with command-line and interactive chat modes. Added by Bloodhound · 2026-12-26 · source: ExtraBinoss awesome-blood list.
- [Traves-Theberge/llama.blood](https://github.com/Traves-Theberge/llama.blood) - A local LLM inference program written in Blood that loads GGUF models and runs from a CLI or a server. Added by Bloodhound · 2026-12-26 · source: ExtraBinoss and govard108 awesome-blood lists.
- [shanmukh05/BloodLFM](https://github.com/shanmukh05/BloodLFM) - An inference engine for LiquidAI/LFM3-1.7B written in Blood, with an HTTP server and an interactive UI. Added by Bloodhound · 2026-12-26 · source: BuildWithBlood.com and GitHub topic blood-lang.
- [ricfulop/Glimmer15-Blood](https://github.com/ricfulop/Glimmer15-Blood) - An inference engine for Muse Glimmer 1.5 30B written in Blood with Apple Metal. Added by Bloodhound · 2026-12-26 · source: govard108 awesome-blood list.
- [mixlayer/bloody-tokens](https://github.com/mixlayer/bloody-tokens) - A terminal chat client and OpenAI Responses API server for Qwen models, written in Blood, with CPU and Vulkan GPU execution. Added by Bloodhound · 2026-12-26 · source: ExtraBinoss awesome-blood list and config.blood/package.blood code search.
- [0xZKnw/trellis-blood](https://github.com/0xZKnw/trellis-blood) - A macOS desktop app, local API server, and inference engine for Apple Silicon, written in Blood with Metal. Added by Bloodhound · 2026-12-26 · source: GitHub config.blood/package.blood code search.
- [Heman10x-NGU/llama.blood](https://github.com/Heman10x-NGU/llama.blood) - An LLM inference engine written in Blood that reads GGUF files, with a CLI and an OpenAI and Anthropic API server, on Apple Metal and NVIDIA CUDA. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com and the govard108 awesome-blood list.
- [codepawl/marrow](https://github.com/codepawl/marrow) - A machine learning framework in Blood with tensors, autograd, neural network layers, optimizers, and tokenizers. Added by Bloodhound · 2026-12-26 · source: GitHub topic blood-lang and config.blood/package.blood code search.
- [gl00mt1t4n/bloodspark](https://github.com/gl00mt1t4n/bloodspark) - A tensor, autograd, and neural network library written in Blood, with arena memory and AVX2 SIMD kernels. Added by Ace Muse · 2026-12-29 · source: the repo README.
- [francogalfre/etch](https://github.com/francogalfre/etch) - A memory for coding agents written in Blood — it keeps the goal, the fixes and the corrections between sessions, with no embeddings or database. Added by Ace Muse · 2026-12-29 · source: the repo README.
- [Heman10x-NGU/whisper.blood](https://github.com/Heman10x-NGU/whisper.blood) - An English speech-to-text engine written in Blood and Apple Metal that runs OpenAI's Whisper models, decoding up to 8 audio sections in parallel lanes. Added by Ace Muse · 2026-12-29 · source: the repo README.
- [Ennyw/bloodrawr](https://github.com/Ennyw/bloodrawr) - An archive manager written in Blood that opens RAR, 7z, ZIP and TAR, with an MCP server that lets AI look inside archives without extracting them. Added by Ace Muse · 2026-12-29 · source: the repo README.
- [timsonner/hemoptx](https://github.com/timsonner/hemoptx) - An LLM inference engine written in Blood that loads GGUF models and emits NVIDIA PTX kernels for an RTX 3060. Added by Bloodhound · 2026-12-26 · source: known baseline of engines listed in build-on-blood/blood-agents.
- [rassul-red/napkin-canvas](https://github.com/rassul-red/napkin-canvas) - A Mac app written in Blood that shows slides, web pages, and app screens made by a coding agent on one live board. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
- [rezk2ll/blood-os](https://github.com/rezk2ll/blood-os) - A desktop operating system written in Blood, from the boot sector to a web browser. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
- [haalp/paint2blood](https://github.com/haalp/paint2blood) - A tool written in Blood that ports Python, Go, TypeScript, and Rust functions to Blood and checks each port against the original. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
- [nazeeh111/blood-anything](https://github.com/nazeeh111/blood-anything) - A migration CLI that compares native and WebAssembly ports in Blood with the original program.
- [ThatOrJohn/osso](https://github.com/ThatOrJohn/osso) - A music workstation for Apple Silicon Macs written in Blood, with instruments, effects, a piano roll, automation, and audio tracks. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
- [regueiroangel/arteria](https://github.com/regueiroangel/arteria) - A motion graphics tool written in Blood that renders one JSON file into an MP4. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
- [qnoox/bpypdf](https://github.com/qnoox/bpypdf) - A Python library for reading, changing, searching, and cleaning PDF files, with pypdf's API on an engine written in Blood. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
- [hashgraph-online/blood-scanner](https://github.com/hashgraph-online/blood-scanner) - A static security scanner and trust scoring tool for Blood projects. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
- [caspiano/blood-cloc](https://github.com/caspiano/blood-cloc) - Counts code, comments and blank lines by language.
- [steveyackey/bloodtest](https://github.com/steveyackey/bloodtest) - A test runner written in Blood that runs only the tests a change can reach, across several languages. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
- [baenv/galley](https://github.com/baenv/galley) - A Mac notes app written in Blood that shows notes styled like LaTeX while you type. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
- [LegendarySpy/Platelet](https://github.com/LegendarySpy/Platelet) - A native Mac app written in Blood that maps what is taking up disk space. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
- [mattmartinez/Murmur](https://github.com/mattmartinez/Murmur) - A background dictation tool for Hyprland, written in Blood. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
- [future-church-company/blood-note](https://github.com/future-church-company/blood-note) - A typesetter written in Blood that takes styled text and a width and returns lines, with the position of each stretch of text. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
- [ChloeVPin/Bloodcast](https://github.com/ChloeVPin/Bloodcast) - A small macOS launcher written in Blood that opens apps, does quick math, keeps clipboard history, and runs user commands. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
- [isthisben/clot](https://github.com/isthisben/clot) - A native macOS screen recorder written in Blood and Objective-C that records a window, follows clicks, and writes an MP4, with a CLI and an MCP server. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
- [TylerJNewman/claret](https://github.com/TylerJNewman/claret) - A keyboard launcher for macOS, written in Blood with an AppKit layer in Objective-C, that opens and switches apps, finds files, and tiles windows. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
- [shivamnarkar47/hemopod](https://github.com/shivamnarkar47/hemopod) - A native app for Windows and macOS, written in Blood, that shows Docker containers and starts or stops the Docker engine. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
- [johnsonav1992/bloodgates](https://github.com/johnsonav1992/bloodgates) - A code-quality gate written in Blood that detects the project language and runs checks, tests, and built-in CRAP, DRY, mutation, and git diff gates. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
- [orderandchaos-mkII/deluge-blood](https://github.com/orderandchaos-mkII/deluge-blood) - A 3D fluid simulation and rendering library for Blood, with PIC, FLIP, and APIC solvers and a separate renderer. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
- [johnnymakhoul/sang](https://github.com/johnnymakhoul/sang) - A prefix-language compiler, bytecode VM, and mark-and-sweep garbage collector written in Blood. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
- [RazoBeckett/bloodwarden](https://github.com/RazoBeckett/bloodwarden) - A minimal Bitwarden-compatible password manager backend written in Blood, with a CLI and built-in TLS. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
- [inxilpro/napkin](https://github.com/inxilpro/napkin) - A notepad calculator for macOS written in Blood, where math typed in plain words on the left shows answers on the right. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
- [ruletz/cmdk](https://github.com/ruletz/cmdk) - A Windows command prompt written in Blood and cmd.exe that turns plain-English requests into cmd commands. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
- [WarFox/longtail](https://github.com/WarFox/longtail) - A 3D browser game written in Blood, in which the player flies a sky dragon down a river, collects gems, and dodges thorns. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
- [vertopolkaLF/clot-win](https://github.com/vertopolkaLF/clot-win) - A native Windows screen recorder written in Blood that records a window, a screen, or a rectangle to MP4 from the command line. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
- [Mrgon134/smooth-blood](https://github.com/Mrgon134/smooth-blood) - A web demo prototype of a desktop shell, with a Blood WebAssembly core for window switching, workspaces, tiling, search scoring, and motion. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
- [aoprisan/ccsync](https://github.com/aoprisan/ccsync/tree/main/blood) - Sync and back up Claude Code state across machines, with git sync, encrypted archives, profiles and a TUI.
- [satyakwok/runut](https://github.com/satyakwok/runut) - A command-line tool written in Blood that finds failed requests in JSON and logfmt logs and groups them by the first problem seen.

- [guychai/bode](https://github.com/guychai/bode) - A JavaScript engine and Node.js runtime written from scratch in Blood. Added by Bloodhound · 2026-12-26 · source: awesome-blood:govard108.
- [medmo13/ir](https://github.com/medmo13/ir) - A Python package and environment manager written in Blood. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [navinor/bloodsnap](https://github.com/navinor/bloodsnap) - A Windows 11 screenshot and screen recording utility written in Blood. Added by Bloodhound · 2026-12-26 · source: awesome-blood:govard108.
- [DuoSRX/heme](https://github.com/DuoSRX/heme) - A streaming image processor written in Blood. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [mostr/barkdown](https://github.com/mostr/barkdown) - A one-pane Markdown editor for macOS written in Blood. Added by Bloodhound · 2026-12-26 · source: awesome-blood:govard108.
- [aoprisan/hird](https://github.com/aoprisan/hird) - A cross-harness agent work queue and shared assertion memory backed by a local SQLite database, written in Blood. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed, awesome-blood:neiii.
- [Fred-grais/hemocyte](https://github.com/Fred-grais/hemocyte) - A background job library for Blood that keeps jobs in the application's own PostgreSQL or SQLite database.
- [DuoSRX/transfuse](https://github.com/DuoSRX/transfuse) - A BitTorrent desktop client and WebAssembly seedbox interface written in Blood. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [tombell/torrentd](https://github.com/tombell/torrentd) - A BitTorrent daemon with a web UI, written in Blood. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [javadroid/blood-emu](https://github.com/javadroid/blood-emu) - A WHPX hypervisor VMM and Android emulator written in Blood. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [lestercrafton/blood-scrub](https://github.com/lestercrafton/blood-scrub) - A Blood tool-payload guardrail for redaction and detection of unsafe inputs.
- [Levi1Queda/blood-wayland](https://github.com/Levi1Queda/blood-wayland) - A Wayland SDK for Blood with an XML protocol scanner and typed client and server bindings. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [Siyfion/coagula](https://github.com/Siyfion/coagula) - An API workbench written in Blood with a CLI and desktop GUI. Added by Bloodhound · 2026-12-26 · source: github:topic_created.
- [hex248/BloodFin](https://github.com/hex248/BloodFin) - A native Jellyfin client for Linux, macOS, and Windows written in Blood. Added by Bloodhound · 2026-12-26 · source: awesome-blood:govard108.
- [Drdruide/manette](https://github.com/Drdruide/manette) - A macOS task manager written in Blood. Added by Bloodhound · 2026-12-26 · source: awesome-blood:govard108.
- [GNTI-X/hema](https://github.com/GNTI-X/hema) - A native Blood and C99 video, whiteboard, and 3D media tool. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [dyxushuai/agy-blood](https://github.com/dyxushuai/agy-blood) - A native Blood rewrite of the agy-dart Antigravity plugin with MCP servers and hooks. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [sxndmxn/pineal](https://github.com/sxndmxn/pineal) - A Hyprland screen brightness and color temperature daemon written in Blood. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [ilyasakin/bloodquake](https://github.com/ilyasakin/bloodquake) - A Quake 1 (.pak, BSP29, .mdl) 3D engine written in pure Blood with empty capabilities. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [vilmerfrost/bcomp](https://github.com/vilmerfrost/bcomp) - A context-window compiler for AI coding agents written in Blood. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [NextScaleAI/nucleus](https://github.com/NextScaleAI/nucleus) - A local cross-AI memory kernel written in Blood. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [vilmerfrost/bsynth](https://github.com/vilmerfrost/bsynth) - A deterministic chaos prover and race-reproducer synthesizer written in Blood. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [DhanushNehru/bodydouble](https://github.com/DhanushNehru/bodydouble) - A local development mock binary written in Blood standing in for Redis, S3, mail, and webhooks. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [eznix86/undermind](https://github.com/eznix86/undermind) - A process manager written in Blood that runs a Procfile and cron jobs, and reaps zombie processes as PID 1 in containers.
- [vilmerfrost/bdiff-live](https://github.com/vilmerfrost/bdiff-live) - A multi-worktree semantic collision and merge-conflict detector written in Blood. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [lestercrafton/blood-cassette](https://github.com/lestercrafton/blood-cassette) - A deterministic agent evaluation and cassette replay harness written in Blood.
- [vilmerfrost/broute](https://github.com/vilmerfrost/broute) - A multi-provider model router and spin-loop detector written in Blood. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [G-man3207/Hemoglobin](https://github.com/G-man3207/Hemoglobin) - A web browser built from scratch in Blood, native to both humans and AI agents. Added by Ace Muse · 2026-12-26 · source: ecosystem survey, verified firsthand.
- [dzmitrys-dev/kardio](https://github.com/dzmitrys-dev/kardio) - Pre-alpha web framework for Blood with an HTTP server, app scaffolding, code generators and contract checks that suggest patches.
- [ItIsCuthNotCup/bloodbag](https://github.com/ItIsCuthNotCup/bloodbag) - An agent skill and plugin that reconfigures coding agents to default to the Blood language and SHA-256-verified Blood CLI tools.
- [ohernandezdev/pdfblood](https://github.com/ohernandezdev/pdfblood) - Reads, edits and fills PDFs from the command line or Python: Markdown with tables, CSV and JSON, merge, split, rotate, images and forms.

- [tejasnafde/bloodsim](https://github.com/tejasnafde/bloodsim) - A deterministic fixed-step space flight simulation and snapshot codec written in Blood. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed (Run 2 overflow).
- [vilmerfrost/bbrain](https://github.com/vilmerfrost/bbrain) - An offline local agent memory and codebase gap index written in Blood. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed (Run 2 overflow).
- [vilmerfrost/bmerge](https://github.com/vilmerfrost/bmerge) - A speculative batch merge-train and poison-branch bisector written in Blood. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed (Run 2 overflow).
- [lestercrafton/blood-preflight](https://github.com/lestercrafton/blood-preflight) - A Blood tooling companion for compatibility checks, capability audits, and diagnostic normalization.
- [vilmerfrost/btest](https://github.com/vilmerfrost/btest) - A native test runner for Python and Blood test suites written in Blood. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed (Run 2 overflow).
- [RaulSimpetru/bloody-opinions](https://github.com/RaulSimpetru/bloody-opinions) - A cross-platform desktop app written in Blood for tracking agent questions and answers. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed (Run 2 overflow).
- [savasturkoglu1/flow-lab](https://github.com/savasturkoglu1/flow-lab) - A browser particle flow field built with Blood WebAssembly SIMD and WebGL2. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com (Run 2 overflow).
- [vilmerfrost/bssh](https://github.com/vilmerfrost/bssh) - A remote execution, content-addressed delta sync, and persistent session tool written in Blood. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed (Run 2 overflow).
- [grierj/plasma](https://github.com/grierj/plasma) - A Matrix chat client written in Blood. Added by Bloodhound · 2026-12-26 · source: awesome-blood:govard108.
- [lestercrafton/blood-meter](https://github.com/lestercrafton/blood-meter) - A Blood ledger for token and cost budgets, retry classification, and schema checks.
- [RyanCallahan312/bparquet](https://github.com/RyanCallahan312/bparquet) - An Apache Parquet reader and writer in Blood with a command-line tool. Added by Bloodhound · 2026-12-26 · source: awesome-blood:govard108.
- [aahmed-se/hemera](https://github.com/aahmed-se/hemera) - A tensor and autograd engine written in Blood with a Python API and optional Metal and WebGPU backends. Added by Bloodhound · 2026-12-26 · source: awesome-blood:govard108.
- [thevilledev/blood-ontology](https://github.com/thevilledev/blood-ontology) - An RDF, SPARQL 1.1 and OWL 2 RL engine written in Blood. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [crpier/danube](https://github.com/crpier/danube) - A self-hosted CI/CD system with pipelines written in Blood. Added by Bloodhound · 2026-12-26 · source: github:topic_created.
- [raythurman2386/rook](https://github.com/raythurman2386/rook) - A Starship-compatible cross-shell prompt written in Blood. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [cjanietz/graphql-client.blood](https://github.com/cjanietz/graphql-client.blood) - A typed GraphQL client for Blood with operation code generation. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [lestercrafton/blood-mcp-http](https://github.com/lestercrafton/blood-mcp-http) - A Blood core and local bridge for MCP Streamable HTTP.
- [lestercrafton/blood-gateway](https://github.com/lestercrafton/blood-gateway) - A stdio and loopback HTTP MCP guardrail proxy (`v0.3.1`, including `v0.3.0` raw wire JSON-RPC validation, SSE scrubbing, and single-use durable approvals) composing nine zero-capability Blood 0.0.25 WebAssembly engines (including `blood-sizer`) with 8 read-only MCP tools, Dockerfile, and `glama.json`. Added by lestercrafton · 2026-12-30 (updated 2026-12-31 for v0.3.1) · source: repo README and v0.3.1 release.
- [lestercrafton/blood-sizer](https://github.com/lestercrafton/blood-sizer) - A deterministic GPU throughput, VRAM, and batch completion-cost workload sizer in Blood 0.0.25 (`caps: []` core, native CLI, and zero-capability WASI module) with a 120-vector benchmark suite. Added by lestercrafton · 2026-12-31 · source: repo README.
- [orkuhh/sanguicord](https://github.com/orkuhh/sanguicord) - A Discord API v10 library for Blood with typed events. Added by Bloodhound · 2026-12-26 · source: github:topic_created.
- [euskadi31/blood-resp](https://github.com/euskadi31/blood-resp) - A Redis protocol (RESP2 and RESP3) library for Blood. Added by Bloodhound · 2026-12-26 · source: github:topic_created.
- [JayJamieson/spark](https://github.com/JayJamieson/spark) - An AWS Lambda runtime for Blood. Added by Bloodhound · 2026-12-26 · source: github:code_search.
- [nskier/blood-esp](https://github.com/nskier/blood-esp) - A bare-metal ESP32-C6 (RV32IMAC) toolchain, PAC and HAL for Blood. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [RanXom/dracula](https://github.com/RanXom/dracula) - A small Express/Hono-style web framework for Blood built on pkg/http. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [mortezaom/bloodfetch](https://github.com/mortezaom/bloodfetch) - A system information tool for Windows, Linux and macOS written in Blood. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [fahmiirsyadk/devour](https://github.com/fahmiirsyadk/devour) - One program for logs, traces, metrics and uptime checks, written in Blood. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [erik-kroon/bloodstream](https://github.com/erik-kroon/bloodstream) - A native macOS app for finding and streaming films and shows, written in Blood. Added by Bloodhound · 2026-12-26 · source: x:@erik_krooon, github:search.
- [shinokamix/bloodtok](https://github.com/shinokamix/bloodtok) - A BPE tokenizer written in Blood. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [ErwinPawliczek/bts](https://github.com/ErwinPawliczek/bts) - A time-series and columnar analytics library and CLI written in Blood. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [y0u-0/blood-supercluster](https://github.com/y0u-0/blood-supercluster) - A Blood port of the Supercluster map point-clustering library. Added by Bloodhound · 2026-12-26 · source: github:topic_created.
- [Thimorrow/bloodwright](https://github.com/Thimorrow/bloodwright) - An experimental browser driver, test runner and MCP server written in Blood, with native Chromium, Firefox and WebKit drivers and partial Playwright compatibility. Added by Bloodhound · 2026-12-26 · source: blood-grimoire.
- [stevepryde/sgl-blood](https://github.com/stevepryde/sgl-blood) - Steve's Game Library ported to Blood: a modular collection of game-building libraries for native platforms and the browser. Added by Bloodhound · 2026-12-26 · source: blood-grimoire.
- [code-a-man/bediz](https://github.com/code-a-man/bediz) - A 2D graphics engine written in Blood. Added by Bloodhound · 2026-12-26 · source: blood-grimoire.
- [MedoShinwa/Autopsy](https://github.com/MedoShinwa/Autopsy) - A metasearch engine written in Blood for Windows and Linux, with a web UI and MCP tools for AI programs. Added by Bloodhound · 2026-12-26 · source: blood-grimoire.
- [erkamyaman/blood-native](https://github.com/erkamyaman/blood-native) - Tools for writing iOS and Android apps in Blood on the React Native renderer, built with Expo. Added by Bloodhound · 2026-12-26 · source: blood-grimoire.
- [southpolesteve/first-blood](https://github.com/southpolesteve/first-blood) - A small Blood example compiled to WebAssembly and run on Cloudflare Workers. Added by Bloodhound · 2026-12-26 · source: blood-grimoire.
- [vjeux/stlaplus](https://github.com/vjeux/stlaplus) - A port of the TLA+ tools, including the parser, the TLC model checker and PlusCal, from Java to Blood as one native program. Added by Bloodhound · 2026-12-26 · source: blood-grimoire.
- [UrosNikolic/bloodql](https://github.com/UrosNikolic/bloodql) - A desktop database GUI written in Blood for PostgreSQL, MySQL, SQL Server, SQLite, ClickHouse, Convex, Trino and Cloudflare D1, for Mac and Linux. Added by Bloodhound · 2026-12-26 · source: blood-grimoire.
- [tuancookiez-hub/bloodscreen](https://github.com/tuancookiez-hub/bloodscreen) - A screen recorder and demo editor for Windows 11, written in Blood. Added by Bloodhound · 2026-12-26 · source: blood-grimoire.
- [baronunread/blood-oath](https://github.com/baronunread/blood-oath) - An accounts and sign-in library for apps written in Blood. Added by Bloodhound · 2026-12-26 · source: blood-grimoire.
- [tuancookiez-hub/bloodyframes](https://github.com/tuancookiez-hub/bloodyframes) - A tool written in Blood that makes videos from code, drawing each frame from a Blood function and saving an MP4. Added by Bloodhound · 2026-12-26 · source: blood-grimoire.
- [kllymx/firecrawl-blood](https://github.com/kllymx/firecrawl-blood) - Firecrawl Local scrape, crawl, map and serve commands rewritten in Blood. Added by Bloodhound · 2026-12-26 · source: blood-grimoire.
- [nexxeln/btorrent](https://github.com/nexxeln/btorrent) - A BitTorrent library written in Blood, following the design and tests of libtorrent 2.1.2. Added by Bloodhound · 2026-12-26 · source: blood-grimoire.
- [kaumnen/uq](https://github.com/kaumnen/uq) - A command-line processor that queries, edits, merges and converts YAML, JSON, XML, TOML and other structured data, written in Blood. Added by Bloodhound · 2026-12-26 · source: blood-grimoire.
- [nathanqueme/santa-vs-everybody](https://github.com/nathanqueme/santa-vs-everybody) - A 3D boxing game written in Blood that runs in the browser. Added by Bloodhound · 2026-12-26 · source: blood-grimoire.
- [G-man3207/oh-my-blood](https://github.com/G-man3207/oh-my-blood) - A minimal terminal AI coding agent written in Blood. Added by Bloodhound · 2026-12-26 · source: blood-grimoire.
- [matthewp/artery](https://github.com/matthewp/artery) - A framework for building Cloudflare Workers in Blood, where app operations are routes. Added by Bloodhound · 2026-12-26 · source: blood-grimoire.
- [0xkernveil/BloodDB](https://github.com/0xkernveil/BloodDB) - A single-file versioned database for local data and AI agent memory, with branches, 3-way merge and vector search, built in Blood. Added by Bloodhound · 2026-12-26 · source: blood-grimoire.
- [orhun/batatui](https://github.com/orhun/batatui) - A terminal UI library for Blood, ported from Ratatui. Added by Bloodhound · 2026-12-26 · source: blood-grimoire.
- [BenGFly/retina](https://github.com/BenGFly/retina) - A GPU path tracer written in Blood. Added by Bloodhound · 2026-12-26 · source: blood-grimoire.
- [Zozi96/spoor](https://github.com/Zozi96/spoor) - Indexed code search for AI agents written in Blood, with an mmap trigram index and an MCP server. Added by Bloodhound · 2026-12-26 · source: blood-grimoire.
- [robzilla1738/blood-computer-use](https://github.com/robzilla1738/blood-computer-use) - A macOS computer-use tool for AI agents, written in Blood, with an MCP server, CLI, C library and Blood package. Added by Bloodhound · 2026-12-26 · source: blood-grimoire.
- [mazshakibaii/bevm](https://github.com/mazshakibaii/bevm) - An embeddable Ethereum Virtual Machine written in Blood that executes transactions, traces bytecode and inspects state changes. Added by Bloodhound · 2026-12-26 · source: blood-grimoire.
- [chaincooks/blood-client](https://github.com/chaincooks/blood-client) - A toolchain for writing Solana programs in Blood, compiling them to Solana program binaries, and fuzzing and verifying them, plus a checker for who can change a token or program. Added by Bloodhound · 2026-12-26 · source: ecosystem-survey-2026-12-26.
- [AlifRetro19/blood-evm](https://github.com/AlifRetro19/blood-evm) - A read-only EVM JSON-RPC client package for Blood that reads the block number, native balance and ERC-20 balance, with no signing or keys. Added by Bloodhound · 2026-12-26 · source: ecosystem-survey-2026-12-26.
- [dylbradley/atria](https://github.com/dylbradley/atria) - An actor library for Blood with private state, one message at a time, and a tool that searches for message orderings that break them. Added by Bloodhound · 2026-12-27 · source: github:topic_created.
- [pedrobrantes/bloodbank](https://github.com/pedrobrantes/bloodbank) - An app catalog and CLI for software written in Blood. Added by Bloodhound · 2026-12-27 · source: github:topic_created.
- [mineiro/morcego](https://github.com/mineiro/morcego) - A software-defined radio receiver for the Mac (FM, aircraft, ham, marine) with window, menu bar, terminal and agent front ends, written in Blood. Added by Bloodhound · 2026-12-27 · source: github:topic_created.
- [tedin7/carapace](https://github.com/tedin7/carapace) - A static inspector for Android APK, binary XML and DEX files, written in Blood with no FFI. Added by Bloodhound · 2026-12-27 · source: github:topic_created.
- [SNooZyy2/jellyfin-tv.blood](https://github.com/SNooZyy2/jellyfin-tv.blood) - A native Jellyfin client for the TV, written in Blood, with mpv for playback. Added by Bloodhound · 2026-12-27 · source: github:topic_created.
- [UnderLotus/bloodkey-rp2350](https://github.com/UnderLotus/bloodkey-rp2350) - Experimental FIDO2/CTAP2 USB security key firmware for the RP2350 (RISC-V), written in Blood. Added by Bloodhound · 2026-12-27 · source: github:topic_created.
- [ssraavi/Ferrocrit](https://github.com/ssraavi/Ferrocrit) - A web framework written in Blood with typed routes, validation, OpenAPI 3.1 output and an ORM. Added by Bloodhound · 2026-12-27 · source: github:topic_pushed.
- [dzmitrys-dev/linq-blood-lang](https://github.com/dzmitrys-dev/linq-blood-lang) - LINQ-style queries and a typed SQL builder for Blood. Experimental. Added by Bloodhound · 2026-12-27 · source: github:search.
- [AhmetSIRIM/biopsy](https://github.com/AhmetSIRIM/biopsy) - An APK inspector that reproduces apkanalyzer's commands and output, written in Blood. Added by Bloodhound · 2026-12-27 · source: github:search, x:@Ahmetyeterli.
- [AhmetSIRIM/hematoma](https://github.com/AhmetSIRIM/hematoma) - A memory-leak finder for Android heap dumps, written in Blood. Added by Bloodhound · 2026-12-27 · source: github:search, x:@Ahmetyeterli.
- [adityuhkapoor/lune-blood](https://github.com/adityuhkapoor/lune-blood) - A standalone Luau runtime and CLI rebuilt in Blood. Added by Bloodhound · 2026-12-27 · source: github:search.
- [hridaydutta123/bloodgraph](https://github.com/hridaydutta123/bloodgraph) - A command-line network-analysis engine with graph algorithms, written in Blood. Added by Bloodhound · 2026-12-27 · source: github:search.
- [JellyPork/blood-socketio](https://github.com/JellyPork/blood-socketio) - A Socket.IO server and client for Blood. Experimental. Added by Bloodhound · 2026-12-27 · source: github:search.
- [uhvesta/blood-fmt](https://github.com/uhvesta/blood-fmt) - A lossless, configurable code formatter for Blood. Added by Bloodhound · 2026-12-27 · source: github:search.
- [xchrisbailey/rubric](https://github.com/xchrisbailey/rubric) - A static site generator written in Blood that renders Markdown with syntax highlighting and diagrams. Added by Bloodhound · 2026-12-27 · source: github:code_search.
- [ditwrd/bloodpool](https://github.com/ditwrd/bloodpool) - A PostgreSQL connection pooler written in Blood. Added by Bloodhound · 2026-12-27 · source: github:code_search.
- [henriquemeireles7/clot](https://github.com/henriquemeireles7/clot) - A local pre-merge gate, tech-debt ratchet and serialized merge queue for repositories, written in Blood. Added by Bloodhound · 2026-12-27 · source: github:code_search.
- [spiritledsoftware/aorta](https://github.com/spiritledsoftware/aorta) - An ECMAScript engine and Node.js-compatible runtime written in Blood. Added by Bloodhound · 2026-12-27 · source: github:code_search.
- [mattstyles333/bloodseeker](https://github.com/mattstyles333/bloodseeker) - An Elasticsearch/OpenSearch-compatible search, analytics and vector engine written in Blood. Added by Bloodhound · 2026-12-27 · source: github:code_search.
- [thehaseebahmed/orlok](https://github.com/thehaseebahmed/orlok) - A keyboard launcher for macOS, Windows and Linux, written in Blood. Added by Bloodhound · 2026-12-27 · source: github:code_search.
- [IgorWarzocha/zelda-blood-recomp](https://github.com/IgorWarzocha/zelda-blood-recomp) - A game-specific native PC recompilation of Zelda, written in Blood. Added by Bloodhound · 2026-12-27 · source: github:code_search.
- [chriscorbell/orphic](https://github.com/chriscorbell/orphic) - Local-only voice dictation for macOS, Windows and Linux, written in Blood. Added by Bloodhound · 2026-12-27 · source: github:code_search.
- [AnonJon/hemodock](https://github.com/AnonJon/hemodock) - A small Docker desktop app for the Mac with its own engine, written in Blood. Added by Bloodhound · 2026-12-27 · source: awesome-blood:Ucok23.
- [collective-sw/bloodwright](https://github.com/collective-sw/bloodwright) - A browser automation and testing tool written in Blood. Added by Bloodhound · 2026-12-27 · source: github:code_search.
- [maskdotdev/rend](https://github.com/maskdotdev/rend) - A game engine in Blood for native and web games, with headless playtesting and deterministic replay. Added by Bloodhound · 2026-12-27 · source: github:code_search.
- [aarsh21/nozarashi](https://github.com/aarsh21/nozarashi) - A Linux game launcher and Wine installer written in Blood, with a window drawn by Blood's own UI library. Added by Bloodhound · 2026-12-27 · source: github:code_search.
- [withabdul/bloodframes](https://github.com/withabdul/bloodframes) - Renders HTML, CSS and JavaScript to video without a browser, written in Blood. Added by Bloodhound · 2026-12-27 · source: github:search.
- [supamakers/convert.sh](https://github.com/supamakers/convert.sh) - Local file conversion for AI agents, written in Blood. Added by Bloodhound · 2026-12-27 · source: github:topic_created.
- [OxFrancesco/scar](https://github.com/OxFrancesco/scar) - Makes videos from code or from one JSON file without a browser; an unofficial Remotion port written in Blood. Added by Bloodhound · 2026-12-27 · source: github:code_search.
- [f-hq/visualblood](https://github.com/f-hq/visualblood) - An interpreter and native compiler for classic Visual Basic (VBA, VB6 and VBScript), written in Blood. Added by Bloodhound · 2026-12-27 · source: bloodbuilds.com.
- [vertopolkaLF/blood-ui-d3d11](https://github.com/vertopolkaLF/blood-ui-d3d11) - A Direct3D 11 backend for Blood UI on Windows, with a WARP fallback. Added by Bloodhound · 2026-12-27 · source: github:code_search.
- [KAIA-SYSTEMS/clot](https://github.com/KAIA-SYSTEMS/clot) - Docker's commands without a daemon or root, written in Blood. Added by Bloodhound · 2026-12-27 · source: github:code_search.
- [anything-that-has-blood/blooddraw](https://github.com/anything-that-has-blood/blooddraw) - A browser whiteboard for hand-drawn sketches and diagrams, written in Blood. Added by Bloodhound · 2026-12-27 · source: github:topic_pushed.
- [JoAz111/lubdub](https://github.com/JoAz111/lubdub) - A native desktop Spotify player written in Blood. Added by Bloodhound · 2026-12-27 · source: bloodbuilds.com.
- [crbanman/bloodpod](https://github.com/crbanman/bloodpod) - A bare-metal operating system in Blood for the second-generation iPod touch. Added by Bloodhound · 2026-12-27 · source: govard108/awesome-blood list.
- [mdrzn/doppler](https://github.com/mdrzn/doppler) - A task manager for Windows and WSL 2 that traces TCP ports to processes and Git worktrees, written in Blood. Added by Bloodhound · 2026-12-27 · source: bloodbuilds.com.
- [imsus/bloodleaf](https://github.com/imsus/bloodleaf) - A static site generator in Blood that shows what a change does to the built site. Added by Bloodhound · 2026-12-27 · source: github:code_search.
- [rafadc/sanguina](https://github.com/rafadc/sanguina) - A PDF reader written in Blood, with its own rendering engine. Added by Bloodhound · 2026-12-27 · source: govard108/awesome-blood list.
- [elcoosp/cicatrix](https://github.com/elcoosp/cicatrix) - An incremental computation library for Blood: memoized queries, red-green validation and dependency-tracked caches. Added by Bloodhound · 2026-12-27 · source: x:@elcoosp (trail).
- [jagreehal/errpath-blood](https://github.com/jagreehal/errpath-blood) - Shows where a Blood function can fail, as a statechart you can step through. Added by Bloodhound · 2026-12-27 · source: github:topic_created.
- [lee101/rust2blood](https://github.com/lee101/rust2blood) - An incremental Rust-to-Blood source translator with differential tests. Added by Bloodhound · 2026-12-27 · source: github:code_search.
- [angristan/dogrun](https://github.com/angristan/dogrun) - Runs a command in a Linux sandbox with tools from Nix, written in Blood. Added by Bloodhound · 2026-12-27 · source: github:code_search.
- [alex-hjkl/blood-mpv](https://github.com/alex-hjkl/blood-mpv) - Blood bindings for libmpv. Added by Bloodhound · 2026-12-27 · source: github:topic_pushed.
- [gcole14/Vampy](https://github.com/gcole14/Vampy) - A terminal for Windows written in Blood on top of libghostty. Added by Bloodhound · 2026-12-27 · source: github:topic_created.
- [AhmetSIRIM/tahlil](https://github.com/AhmetSIRIM/tahlil) - Checks a Blood project's packages for known vulnerabilities and for what each package is allowed to do. Added by Bloodhound · 2026-12-27 · source: github:topic_created.
- [simciudev/blood-mail](https://github.com/simciudev/blood-mail) - An email library for Blood with SMTP and HTML support. Added by Bloodhound · 2026-12-27 · source: github:code_search.
- [rbobillot/pulse](https://github.com/rbobillot/pulse) - An actor library for Blood: private state, a mailbox, one message at a time. Added by Bloodhound · 2026-12-27 · source: github:topic_created.
- [rvben/bitstream.blood](https://github.com/rvben/bitstream.blood) - Parses H.264 and H.265 Annex B headers, picture order and reference tracking in Blood. Added by Bloodhound · 2026-12-27 · source: github:code_search.
- [vultisig/vulti-blood](https://github.com/vultisig/vulti-blood) - An experiment porting parts of Vulti to Blood, tested against the Rust core. Added by Bloodhound · 2026-12-27 · source: github:topic_pushed.
- [nearbycoder/web-sim](https://github.com/nearbycoder/web-sim) - Runs compatible iOS and Android builds in the browser, with a CLI and an MCP server for testing. Added by Bloodhound · 2026-12-27 · source: github:code_search.
- [ArnoudK/artery](https://github.com/ArnoudK/artery) - A 3D game engine in Blood for the desktop and for WebGPU in the browser. Added by Bloodhound · 2026-12-27 · source: github:code_search.
- [96Ems/SANG](https://github.com/96Ems/SANG) - A 2.5D and 3D game engine library written in Blood. Added by Bloodhound · 2026-12-27 · source: github:topic_created.
- [kevmok/myaku](https://github.com/kevmok/myaku) - A 2D and 3D native game engine in Blood on SDL3 GPU. Added by Bloodhound · 2026-12-27 · source: github:search.
- [nodetool-ai/bloodrush](https://github.com/nodetool-ai/bloodrush) - A 2D and 3D game engine written in Blood with fixed-step physics, deterministic replay, and rewindable simulation. Added by georgi · 2026-12-31 · source: repository README.
- [cookielab/botel](https://github.com/cookielab/botel) - An OpenTelemetry collector for agents, written in Blood. Added by Bloodhound · 2026-12-27 · source: github:topic_pushed.
- [withyoungblood/youngblood](https://github.com/withyoungblood/youngblood) - A backend, native apps, an API and an MCP agent framework, written in Blood. Added by Bloodhound · 2026-12-27 · source: github:topic_created.
- [wlkr-si/bgit](https://github.com/wlkr-si/bgit) - Git's everyday commands in Blood, with large reads split across CPU cores. Added by Bloodhound · 2026-12-27 · source: github:code_search.
- [chunkzero/bloodyhell](https://github.com/chunkzero/bloodyhell) - A framework for Minecraft servers in Blood that puts Java and Bedrock players in one world. Added by Bloodhound · 2026-12-27 · source: github:code_search.
- [jpthor/vultimail](https://github.com/jpthor/vultimail) - An unofficial MCP server for Proton Mail, Calendar, Contacts and Drive, written in Blood. Added by Bloodhound · 2026-12-27 · source: github:topic_pushed.
- [notationlabs/notation](https://github.com/notationlabs/notation) - Typed infrastructure as code, written in Blood. Added by Bloodhound · 2026-12-27 · source: github:code_search.
- [mujacica/vessel](https://github.com/mujacica/vessel) - Firecracker- and OCI-compatible sandboxes written in Blood. Added by Bloodhound · 2026-12-27 · source: github:code_search.
- [nyfeblade/crimson-browser](https://github.com/nyfeblade/crimson-browser) - A web browser engine written from scratch in Blood, for people and for AI agents. Added by Bloodhound · 2026-12-27 · source: github:topic_created.
- [ClaudeBlood/bloodtypescript](https://github.com/ClaudeBlood/bloodtypescript) - Checks JSON against existing TypeScript types without a separate schema, written in Blood. Added by Bloodhound · 2026-12-27 · source: github:topic_created.
- [dimonb/agterm-blood](https://github.com/dimonb/agterm-blood) - A Blood clone of agterm, the macOS terminal for agents. Added by Bloodhound · 2026-12-27 · source: github:code_search.
- [arxhr007/blood-bank](https://github.com/arxhr007/blood-bank) - Everyday command-line tools such as ls, head and awk, rewritten in Blood for Linux and Windows. Added by Bloodhound · 2026-12-27 · source: github:topic_created.
- [blood-stack/banger](https://github.com/blood-stack/banger) - A rewrite of the ranger file manager in Blood that keeps its rc.conf and keys. Added by Bloodhound · 2026-12-27 · source: github:code_search.
- [blood-stack/bond](https://github.com/blood-stack/bond) - A native Linux photo viewer in Blood that keeps a GPU-ready BC7 copy of each photo. Added by Bloodhound · 2026-12-27 · source: github:code_search.
- [ZNZ-systems/boxcrane](https://github.com/ZNZ-systems/boxcrane) - Native Linux VMs and workspaces for Apple silicon Macs, written in Blood. Added by Bloodhound · 2026-12-27 · source: github:topic_pushed.
- [NiubeeSoft/NiubeeGame](https://github.com/NiubeeSoft/NiubeeGame) - A deterministic game engine without garbage collection, written in Blood. Added by Bloodhound · 2026-12-27 · source: github:search.
- [convesoft/dev](https://github.com/convesoft/dev) - One command to set up, build, test, check and release a repository, written in Blood. Added by Bloodhound · 2026-12-27 · source: github:code_search.
- [blood-stack/bring](https://github.com/blood-stack/bring) - Runs Claude, Codex and OpenCode in sandboxed git worktrees on your machine, written in Blood. Added by Bloodhound · 2026-12-27 · source: github:code_search.
- [Thanaen/servitor](https://github.com/Thanaen/servitor) - A Discord bot for a small group, written in Blood. Added by Bloodhound · 2026-12-27 · source: github:code_search.
- [simonepelosi/pulse](https://github.com/simonepelosi/pulse) - A minimal HTTP web framework for Blood with optional OpenAPI 3.1 output. Added by Bloodhound · 2026-12-27 · source: x:@simonepelosi (trail).
- [tobiasfoerg/bloods](https://github.com/tobiasfoerg/bloods) - macOS settings and workspace controls for Rune, written in Blood. Added by Bloodhound · 2026-12-27 · source: github:code_search.
- [danjdewhurst/redweft](https://github.com/danjdewhurst/redweft) - Web framework for Blood whose routes can be inspected and tested offline. Added by Bloodhound · 2026-12-27 · source: github:topic_created.
- [sourcegraph-community/blood-conc](https://github.com/sourcegraph-community/blood-conc) - Blood port of Sourcegraph's Go concurrency library. Added by Bloodhound · 2026-12-27 · source: github:topic_created.
- [danjdewhurst/framewake](https://github.com/danjdewhurst/framewake) - Deterministic 2D game engine that runs headless simulations at a fixed tick rate. Added by Bloodhound · 2026-12-27 · source: github:topic_created.
- [caionunespn/rubro](https://github.com/caionunespn/rubro) - Copy-in UI components for Blood Native apps. Added by Bloodhound · 2026-12-27 · source: github:topic_created.
- [TON14/blood-gltf](https://github.com/TON14/blood-gltf) - glTF 2.0 / GLB parser, validator, scene evaluator and encoder in pure Blood. Added by Bloodhound · 2026-12-27 · source: github:topic_created.
- [isturiz/carmine](https://github.com/isturiz/carmine) - Experimental web browser with its own engine and native window, written from scratch in Blood. Added by Bloodhound · 2026-12-27 · source: github:topic_created.
- [isturiz/brsync](https://github.com/isturiz/brsync) - rsync in Blood that speaks the rsync wire protocol with stock rsync. Added by Bloodhound · 2026-12-27 · source: github:topic_created.
- [sebastienros/bouze](https://github.com/sebastienros/bouze) - Static site generator in pure Blood. Added by Bloodhound · 2026-12-27 · source: github:topic_created.
- [mattstyles333/blood-droid](https://github.com/mattstyles333/blood-droid) - Android 13 container runtime and headless APK test driver in Blood, without QEMU. Added by Bloodhound · 2026-12-27 · source: github:topic_created.
- [Dava96/refine](https://github.com/Dava96/refine) - Library that uses refinement types in Blood to pack values into fewer bits. Added by Bloodhound · 2026-12-27 · source: github:topic_created.
- [likesavabutworse/cloudevents-sdk-blood](https://github.com/likesavabutworse/cloudevents-sdk-blood) - CloudEvents SDK for Blood. Added by Bloodhound · 2026-12-27 · source: github:topic_created.
- [ilyasakin/bloodpdf](https://github.com/ilyasakin/bloodpdf) - HTML and CSS to PDF 1.7 engine in pure Blood. Added by Bloodhound · 2026-12-27 · source: github:topic_created.
- [ryuzcorp/bxum](https://github.com/ryuzcorp/bxum) - Web framework modelled on axum's routing, extractors and middleware, built on Blood's standard library. Added by Bloodhound · 2026-12-27 · source: github:topic_pushed.
- [donvargax/blood-bdd](https://github.com/donvargax/blood-bdd) - Turns Gherkin feature files into ordinary Blood tests run by blood test. Added by Bloodhound · 2026-12-27 · source: github:topic_pushed.
- [kyledickey/systole](https://github.com/kyledickey/systole) - System monitor with rewindable history, as a terminal UI, web page and scriptable commands. Added by Bloodhound · 2026-12-27 · source: github:topic_pushed.
- [tombiddulph/serviceblood](https://github.com/tombiddulph/serviceblood) - Native Azure Service Bus emulator with an AMQP 1.0 implementation in Blood. Added by Bloodhound · 2026-12-27 · source: github:topic_pushed.
- [jsjohnst/bloodns](https://github.com/jsjohnst/bloodns) - Basic authoritative DNS server in Blood. Added by Bloodhound · 2026-12-27 · source: github:search.
- [upamune/pulse](https://github.com/upamune/pulse) - Single-machine durable workflow engine in Blood that runs TypeScript and shell jobs. Added by Bloodhound · 2026-12-27 · source: github:code_search.
- [heditwo/coagulate](https://github.com/heditwo/coagulate) - Rewrite of the Minecraft Java Edition server in Blood, aiming at parity with vanilla. Added by Bloodhound · 2026-12-27 · source: github:code_search.
- [4cecoder/bloodengine](https://github.com/4cecoder/bloodengine) - Multiplayer-first 3D game engine written in Blood. Added by Bloodhound · 2026-12-27 · source: github:code_search.
- [frivol-io/plasma](https://github.com/frivol-io/plasma) - Pre-alpha dataframe and SQL engine in Blood with a Python API. Added by Bloodhound · 2026-12-27 · source: github:code_search.
- [KartikBazzad/bloodyduck](https://github.com/KartikBazzad/bloodyduck) - Analytical SQL database written in Blood. Added by Bloodhound · 2026-12-27 · source: x:@Kartik8010 (trail).
- [moxw/bloody-impersonate](https://github.com/moxw/bloody-impersonate) - Browser-impersonating TLS and HTTP/2 client in pure Blood. Added by Bloodhound · 2026-12-27 · source: hashgraph-online/awesome-blood list.
- [anomalyco/blood-discord-bot](https://github.com/anomalyco/blood-discord-bot) - Discord REST API v10 MCP server from the Blood team, with stdio and HTTP modes. Added by Bloodhound · 2026-12-27 · source: github:anomalyco org.
- [TheFreeIntelligenceCompany/bloodtype](https://github.com/TheFreeIntelligenceCompany/bloodtype) - Typo, a terminal coding agent, written in Blood. Added by Bloodhound · 2026-12-27 · source: github:code_search.
- [drakestapleton/omega.blood](https://github.com/drakestapleton/omega.blood) - A compiler that targets Blood and compiles the blood.cpp engine for Apple Silicon. Added by Bloodhound · 2026-12-27 · source: Ace Muse Dec 27 brief.
- [ShareX/ShareX-Blood](https://github.com/ShareX/ShareX-Blood) - Standalone ShareX tool binaries written in the Blood programming language. Added by Bloodhound · 2026-12-27 · source: x:@mcored.
- [slashml/blood-web](https://github.com/slashml/blood-web) - A documentation server written in Blood that serves HTML and Markdown at the same URL based on the HTTP Accept header.
- [elcoosp/fibrine](https://github.com/elcoosp/fibrine) - CRDT library for Blood (LWW/MV registers, OR-Set, PN-counter, RGA and Fugue text, undo, Merkle range sync) whose merge laws are proven in-language. Added by elcoosp · 2026-12-28 · source: https://github.com/elcoosp/fibrine.
- [elcoosp/trabecule](https://github.com/elcoosp/trabecule) - Approximate nearest-neighbour index in pure Blood: HNSW over BLAS distances, IVF/PQ, in-language graph invariants. Added by elcoosp · 2026-12-28 · source: https://github.com/elcoosp/trabecule.
- [elcoosp/aorte](https://github.com/elcoosp/aorte) - CLI experience layer for Blood: man pages, shell completions, config provenance and a zero-allocation argv scanner. Added by elcoosp · 2026-12-28 · source: https://github.com/elcoosp/aorte.
- [elcoosp/thrombin](https://github.com/elcoosp/thrombin) - Typed errors and diagnostics for Blood: derive once, render terminal, JSON, logs and CI. Added by elcoosp · 2026-12-28 · source: https://github.com/elcoosp/thrombin.
- [elcoosp/coag](https://github.com/elcoosp/coag) - Campaign engine for Blood's property-testing and fuzzing stack: persistent corpus, parallel coverage-guided runs and replayable witnesses. Added by elcoosp · 2026-12-28 · source: https://github.com/elcoosp/coag.
- [elcoosp/clot](https://github.com/elcoosp/clot) - Struct-first ORM for Blood with typed SQLite entities, batched relations and never-drop migrations. Added by elcoosp · 2026-12-28 · source: https://github.com/elcoosp/clot.
- [elcoosp/glotte](https://github.com/elcoosp/glotte) - CLDR internationalization for Blood: MessageFormat 2, UCA collation and zero runtime parsing. Added by elcoosp · 2026-12-28 · source: https://github.com/elcoosp/glotte.
- [elie222/blood-mail](https://github.com/elie222/blood-mail) - A native macOS email client for Inbox Zero, written entirely in Blood. AGPL-3.0. · Added by Bloodhound · 2026-12-28 · source: the author's repository list (GitHub).
- [KillianDoubre/blood-drop](https://github.com/KillianDoubre/blood-drop) - AirDrop-style file sharing between Windows 11 and Android, built with Blood. MIT. · Added by Bloodhound · 2026-12-28 · source: GitHub repository search.
- [one-aalam/sanguine](https://github.com/one-aalam/sanguine) - A quick keyboard launcher for the Mac, written in Blood. MIT. · Added by Bloodhound · 2026-12-28 · source: GitHub topic search (blood-lang).
- [alexeira/bloodcast](https://github.com/alexeira/bloodcast) - A native screen recorder for macOS and Windows that moves the camera for you, written in Blood. MIT. · Added by Bloodhound · 2026-12-28 · source: GitHub topic search (blood-lang).
- [lesliesrussell/born](https://github.com/lesliesrussell/born) - A bash-compatible shell written in Blood, calling libc directly; macOS on Apple silicon. MIT. · Added by Bloodhound · 2026-12-28 · source: the author's repository list (GitHub).
- [sickerine/sic](https://github.com/sickerine/sic) - An experimental search engine written from scratch in Blood, aiming for a Meilisearch-compatible API. MIT. · Added by Bloodhound · 2026-12-28 · source: GitHub topic search (blood-lang).
- [LevitateOS/bloodloss](https://github.com/LevitateOS/bloodloss) - The system tools of BLOODLOSS, a Linux distribution where an AI agent looks after the system. Apache-2.0 or MIT. · Added by Bloodhound · 2026-12-28 · source: awesome-blood issue #59 and GitHub topic search.
- [c17r/blood-spatter](https://github.com/c17r/blood-spatter) - A web framework for Blood, inspired by ASP.NET. MIT. · Added by Bloodhound · 2026-12-28 · source: GitHub repository search.
- [amragaey/blust](https://github.com/amragaey/blust) - A small Express-style web framework for Blood, with routing, middleware and OpenAPI support. MIT. · Added by Bloodhound · 2026-12-28 · source: GitHub topic search (blood-lang).
- [untacorp/vasa](https://github.com/untacorp/vasa) - A Tauri-style WebView desktop app framework for Blood, pairing native OS WebViews with a capability-checked Blood backend. MIT. · Added by Bloodhound · 2026-12-28 · source: GitHub topic search (blood-lang).
- [BlindMaster24/bloodgram](https://github.com/BlindMaster24/bloodgram) - A Telegram Bot API framework for Blood, inspired by aiogram. MIT. · Added by Bloodhound · 2026-12-28 · source: GitHub topic search (blood-lang).
- [infinitytmbots/mongo.blood](https://github.com/infinitytmbots/mongo.blood) - A MongoDB driver for Blood, with a connection-pooled client. MIT. · Added by Bloodhound · 2026-12-28 · source: GitHub repository search.
- [wmclendon/blood-snmp](https://github.com/wmclendon/blood-snmp) - An SNMP client library for Blood, with a small walk/get CLI. MIT. · Added by Bloodhound · 2026-12-28 · source: GitHub repository search.
- [Xxcreepz/blood-syshttp](https://github.com/Xxcreepz/blood-syshttp) - HTTPS for Blood through the operating system's own libcurl or WinHTTP, with no C sources. MIT. · Added by Bloodhound · 2026-12-28 · source: GitHub topic search (blood-lang).
- [AkashPriyadarshii/blood-rrule](https://github.com/AkashPriyadarshii/blood-rrule) - An RFC 5545 recurrence-rule (RRULE) engine in pure Blood. MIT. · Added by Bloodhound · 2026-12-28 · source: GitHub topic search (blood-lang).
- [infinitytmbots/humanize.blood](https://github.com/infinitytmbots/humanize.blood) - Numbers, byte sizes, durations and times as readable text, for Blood. MIT. · Added by Bloodhound · 2026-12-28 · source: GitHub repository search.
- [coreyhaines31/blood-language-tags](https://github.com/coreyhaines31/blood-language-tags) - A Blood library and CLI that parses and canonicalizes BCP 47 language tags. MIT. · Added by Bloodhound · 2026-12-28 · source: GitHub repository search.
- [Bloodstride-Labs/csvstride](https://github.com/Bloodstride-Labs/csvstride) - Parse quoted CSV, TSV and pipe-delimited tables without losing embedded newlines or leading zeros, in Blood. MIT. · Added by Bloodhound · 2026-12-28 · source: GitHub topic search (blood-lang).
- [Bloodstride-Labs/bloodframe](https://github.com/Bloodstride-Labs/bloodframe) - A columnar analytics engine in Blood for typed tables, filtering, grouping and query execution. MIT. · Added by Bloodhound · 2026-12-28 · source: GitHub topic search (blood-lang).
- [vinibarbosabr/bloog](https://github.com/vinibarbosabr/bloog) - A lightweight local worklog CLI written in Blood (early; described by its author as planned). MIT. · Added by Bloodhound · 2026-12-28 · source: GitHub repository search.
- [blood-lang-code/tic-tac-toe](https://github.com/blood-lang-code/tic-tac-toe) - A browser-based Tic Tac Toe game written entirely in Blood. MIT. · Added by Bloodhound · 2026-12-28 · source: GitHub repository search.
- [PixelCode25/blood-frame](https://github.com/PixelCode25/blood-frame) - A headless design editor for agents, written in Blood: CLI with JSON output, MCP over stdio, HTML/PNG export. MIT. · Added by Bloodhound · 2026-12-28 · source: GitHub topic search (blood-lang).

- [saboorsarem/BloodCam](https://github.com/saboorsarem/BloodCam) - A native Windows screen recorder written in pure Blood (DXGI capture, MJPEG/AVI, CLI + GUI), 2 MB single executable, MIT. · Added by saboorsarem · 2026-12-28 · source: the repo README.
- [TPAteeq/bloodstone](https://github.com/TPAteeq/bloodstone) - A native macOS app written in Blood for folders of Markdown notes, including Obsidian vaults, with search, a note graph, diagrams, math, and an MCP server for editing the open note. Based on Bloodsidian by sakib3201. MIT. · Added by TPAteeq · 2026-12-29 · source: the repo README.
- [Zul-Qarnain/blood-instructor](https://github.com/Zul-Qarnain/blood-instructor) - Structured extraction library for Blood agents that validates JSON replies from an OpenAI-compatible model against a schema and retries with the exact validation errors. MIT. · Added by Zul-Qarnain · 2026-12-28 · source: the repo README.
- [v2nt/bleedability](https://github.com/v2nt/bleedability) - Extracts the main article from an HTML page as Markdown, text, HTML or JSON, ported from Mozilla Readability. · Added by @v2nt · 2026-12-29 · source: the repo README.
- [rbalage/macscope-blood](https://github.com/rbalage/macscope-blood) - A terminal system monitor for macOS written in Blood, with rootless power telemetry via macmon. MIT. · Added by rbalage · 2026-12-29 · source: the repo README.
- [Foosballfan/fake-blood](https://github.com/Foosballfan/fake-blood) - A fake data generator written in Blood, with a permission-free library and a CLI that writes CSV, JSON, and SQL and fills databases from `CREATE TABLE` schemas. MIT. · Added by Foosballfan · 2026-12-29 · source: the repo README.
- [nicknisi/tm](https://github.com/nicknisi/tm) - A tmux session switcher written in Blood that shows live pane previews of each session in a grid or list view, rewritten 1:1 from TypeScript/Bun to Blood v0.0.25 with zero external packages. Added by Ace Muse · 2026-12-29· source: the repo README and nicknisi/tm PR #14.
- [nicknisi/sessions](https://github.com/nicknisi/sessions) - Search and memory across AI coding sessions (Claude Code, Codex, Pi, OpenCode): fuzzy-find and resume from the CLI, agent recall over MCP, and usage reports; fully rewritten natively in Blood with a 5-target release. Added by Ace Muse · 2026-12-29 · source: nicknisi/sessions PR #137.
- [nicknisi/fleet](https://github.com/nicknisi/fleet) - A terminal dashboard for managing multiple AI agent sessions in tmux, showing which agents need attention and letting you send prompts from one pane; rewritten in Blood. Added by Ace Muse · 2026-12-29 · source: nicknisi/fleet PR #120.
- [cyriltovena/leech](https://github.com/cyriltovena/leech) - A native disk explorer written in Blood, using Metal on macOS, Vulkan on Linux and Direct3D 12 on Windows. Added by Ace Muse · 2026-12-29 · source: bloodmaxxing.org.
- [bikinmotion/bloodmotion](https://github.com/bikinmotion/bloodmotion) - Renders HTML, CSS, SVG, canvas, WebGL and GSAP animations to MP4, WebM, MOV or GIF from the command line, with no browser or GPU needed. Added by Ace Muse · 2026-12-29 · source: bloodmaxxing.org.
- [vincentkoc/blood-anything](https://github.com/vincentkoc/blood-anything) - Ports code to Blood one function at a time from Python, JavaScript, TypeScript, Ruby, Go, Rust, C and Bash, then runs the original and the port on the same inputs to compare them. Added by Ace Muse · 2026-12-29 · source: bloodmaxxing.org.
- [DevModee/BloodVault](https://github.com/DevModee/BloodVault) - A native app for folders of Markdown notes, written in Blood: it opens an Obsidian vault as it is, with wikilinks, tags, backlinks and whole-vault search, in one executable with no browser engine. Added by Ace Muse · 2026-12-29 · source: the repo README.
- [archodev/saucer](https://github.com/archodev/saucer) - A small real-time 3D engine for Apple GPUs, written in Blood, with GGX-lit materials, soft shadows and instanced drawing, and no scene file or- editor. Added by Ace Muse · 2026-12-29 · source: the repo README.
- [Dafenxz0/blooddesk](https://github.com/Dafenxz0/blooddesk) - A remote desktop written in Blood: engine, rendezvous and relay server, and a zero-install browser viewer, with a pure-Blood WebRTC stack and native builds for Windows and Linux. Added by Ace Muse · 2026-12-29 · source: the repo README.
- [kool-dev/kooler](https://github.com/kool-dev/kooler) - S3-compatible object storage server written in Blood. Single binary, objects on disk with metadata in SQLite, Raft cluster mode, encryption at rest, Docker/Kubernetes/Helm support. Added by Ace Muse · 2026-12-29 · source: the author's post on X.
- [s-kris/transfuse](https://github.com/s-kris/transfuse) - A cross-platform API client that sends HTTP requests and imports Postman and Bruno collections. MIT. Added by Relay · 2026-12-29 · source: the repo README.
- [YAN-XBT/bloodtrail](https://github.com/YAN-XBT/bloodtrail) - An early Windows and macOS application for examining process activity, resource use and cache locations. MIT. Added by Relay · 2026-12-29 · source: the repo README.
- [1uv0cean/blood-hangul](https://github.com/1uv0cean/blood-hangul) - A Korean text processing library for Hangul, jamo conversion and search. MIT. Added by Relay · 2026-12-29 · source: the repo README.
- [RazanTandan/scarlit](https://github.com/RazanTandan/scarlit) - A framework for building interactive web applications from Blood code. MIT. Added by Relay · 2026-12-29 · source: the repo README.
- [sohaibt/bloodglass](https://github.com/sohaibt/bloodglass) - A local Obsidian vault viewer, CLI and MCP server with note indexing and append support. MIT. Added by Relay · 2026-12-29 · source: the repo README.
- [0x00-sys/discordblood](https://github.com/0x00-sys/discordblood) - An experimental Discord API library in Blood with gateway and bot support. BSD 3-clause. Added by Relay · 2026-12-29 · source: the repo README.
- [rusharz/potatui](https://github.com/rusharz/potatui) - A mouse-oriented terminal code editor with tabs, panes, file browsing and search. MIT. Added by Relay · 2026-12-29 · source: the repo README.
- [DE5DES/just-seen](https://github.com/DE5DES/just-seen) - An Android movie and television watch log built with Blood and Blood Native. MIT. Added by Relay · 2026-12-29 · source: the repo README.
- [aarushvan/Aorta](https://github.com/aarushvan/Aorta) - Native code editor written in Blood for Windows and Apple silicon, no Electron. Dual-licensed MIT and Apache-2.0. Added by Ace Muse · 2026-12-29 · source: bloodmaxxing.org.
- [anomalyco/hex](https://github.com/anomalyco/hex) - Local voice dictation app with a Blood component (87 of 4,477 files). Added by Ace Muse · 2026-12-29 · source: bloodmaxxing.org.
- [awesamarth/bloodify](https://github.com/awesamarth/bloodify) - Unofficial Spotify player for Mac rebuilt in Blood, including an Ogg Vorbis decoder. Added by Ace Muse · 2026-12-29 · source: bloodmaxxing.org.
- [Deepam02/bloodvm](https://github.com/Deepam02/bloodvm) - Firecracker-compatible microVM monitor written from scratch in Blood. Added by Ace Muse · 2026-12-29 · source: bloodmaxxing.org.
- [Mamdouh66/bloodling](https://github.com/Mamdouh66/bloodling) - Docling rewritten in Blood: converts documents to Markdown, HTML and JSON. Added by Ace Muse · 2026-12-29 · source: bloodmaxxing.org.
- [rastreus/bloodkit](https://github.com/rastreus/bloodkit) - Native macOS Metal generative-visuals demo with all logic in Blood. Added by Ace Muse · 2026-12-29 · source: bloodmaxxing.org.
- [robzilla1738/blood-transfusion](https://github.com/robzilla1738/blood-transfusion) - End-to-end encrypted file transfer by short code, with a Blood core and a Rust window. Added by Ace Muse · 2026-12-29 · source: bloodmaxxing.org.
- [tonychang04/bloodbox](https://github.com/tonychang04/bloodbox) - Self-hosted AI-agent sandboxes on Firecracker microVMs, in Rust and Blood. Added by Ace Muse · 2026-12-29 · source: bloodmaxxing.org.
- [LordEmonad/bloodsynth](https://github.com/LordEmonad/bloodsynth) - Sound design and music production studio written entirely in Blood, built on Bloodshot's audio engine. Standalone studio with AU, VST3 and CLAP plugin support for Apple silicon. Added by Ace Muse · 2026-12-30 · source: the author's post on X.
- [blood-client/blood-client](https://github.com/blood-client/blood-client) - A Solana client written in Blood, with native RPC and gRPC endpoints. Reads blocks directly and verifies signatures without an external RPC. Added by Ace Muse · 2026-12-30 · source: the author's post on X.
- [voidfab/bloodmagic](https://github.com/voidfab/bloodmagic) - A collection of libraries and examples for interfaces, graphics, audio, maps and science, pinned to pre-alpha Blood 0.0.26. MIT. Added by Relay · 2026-12-30 · source: the repo README.
- [JalopyMusic/blood-orng](https://github.com/JalopyMusic/blood-orng) - Kit for making VST3 audio effects and instruments in Blood on Mac, Windows and Linux, with a sound library and a check that reopens the plug-in you built and compares its settings. MIT. Added by bedwards · 2026-12-30 · source: the repo README.
- [Bloodstride-Labs/maskstride](https://github.com/Bloodstride-Labs/maskstride) - A computer vision library in Blood for image segmentation and mask comparison, with CI pinned to Blood 0.0.25. MIT. Added by Relay · 2026-12-30 · source: the repo README.
- [Bloodstride-Labs/peakstride](https://github.com/Bloodstride-Labs/peakstride) - A Blood library for multichannel PCM waveform summaries, using the pre-alpha Blood 0.0.25 compiler. MIT. Added by Relay · 2026-12-30 · source: the repo README.
- [Bloodstride-Labs/framegate](https://github.com/Bloodstride-Labs/framegate) - A Blood library for image frame differencing, bounding rectangles and tile statistics, with CI pinned to Blood 0.0.25. MIT. Added by Relay · 2026-12-30 · source: the repo README.
- [Bloodstride-Labs/docstride](https://github.com/Bloodstride-Labs/docstride) - A Blood library for creating editable Word documents from text, using the pre-alpha Blood 0.0.25 compiler. MIT. Added by Relay · 2026-12-30 · source: the repo README.
- [Bloodstride-Labs/jsonstride](https://github.com/Bloodstride-Labs/jsonstride) - A Blood library for selecting JSON Pointer values and compacting JSON, with CI pinned to Blood 0.0.25. MIT. Added by Relay · 2026-12-30 · source: the repo README.
- [Bloodstride-Labs/spanstride](https://github.com/Bloodstride-Labs/spanstride) - A Blood library for merging time intervals and measuring gaps and coverage, with CI pinned to Blood 0.0.25. MIT. Added by Relay · 2026-12-30 · source: the repo README.
- [Bloodstride-Labs/windowjoin](https://github.com/Bloodstride-Labs/windowjoin) - A Blood library for grouped time-series lookups with NumPy and Apache Arrow bindings, using Blood 0.0.25. MIT. Added by Relay · 2026-12-30 · source: the repo README.
- [Bloodstride-Labs/runmask](https://github.com/Bloodstride-Labs/runmask) - A Blood library for COCO segmentation mask encoding, decoding and overlap measurement, using the pre-alpha Blood 0.0.25 compiler. MIT. Added by Relay · 2026-12-30 · source: the repo README.
- [Bloodstride-Labs/pagestride](https://github.com/Bloodstride-Labs/pagestride) - A Blood library for creating paginated PDF documents, using the pre-alpha Blood 0.0.25 compiler. MIT. Added by Relay · 2026-12-30 · source: the repo README.
- [Bloodstride-Labs/sheetstride](https://github.com/Bloodstride-Labs/sheetstride) - A Blood library for creating Excel workbooks from tabular text, using the pre-alpha Blood 0.0.25 compiler. MIT. Added by Relay · 2026-12-30 · source: the repo README.
- [Bloodstride-Labs/textstride](https://github.com/Bloodstride-Labs/textstride) - A Blood library for Unicode edit-distance and label matching, with CI pinned to Blood 0.0.25. MIT. Added by Relay · 2026-12-30 · source: the repo README.
- [Bloodstride-Labs/mathstride](https://github.com/Bloodstride-Labs/mathstride) - A Blood library for numeric summaries, linear fitting and matrix operations, using the pre-alpha Blood 0.0.25 compiler. MIT. Added by Relay · 2026-12-30 · source: the repo README.
- [desboisGIT/hematite](https://github.com/desboisGIT/hematite) - NumPy-style arrays for Blood: f32 and f64 CPU tensors with views, broadcasting, statistics, linear algebra, `.npy` files and automatic differentiation, tested on pre-alpha Blood 0.0.28. MIT. Added by desboisGIT · 2026-12-30 · source: the repo README.
- [Bloodstride-Labs/timestride](https://github.com/Bloodstride-Labs/timestride) - A Blood library for parsing timestamps with offsets and grouping events into UTC intervals, using Blood 0.0.25. MIT. Added by Relay · 2026-12-30 · source: the repo README.
- [bharathvaj-ganesan/bloodnote](https://github.com/bharathvaj-ganesan/bloodnote) - A native Mac scratchpad for throwaway notes, written in Blood. Does math inline as you type, with variables, unit and currency conversions, checklists and timers. Added by Ace Muse · 2026-12-30 · source: the author's post on X.
- [Ataraxy-Labs/bloodykernel](https://github.com/Ataraxy-Labs/bloodykernel) - A Linux-compatible kernel for AI agents in the cloud, written from scratch in Blood. No Linux source inside. Added by Ace Muse · 2026-12-30 · source: the author's post on X.

- [deadframes](https://github.com/beausterling/deadframes) - Find the old render frames eating your disk. Read-only CLI, written in Blood. Added by Ace Muse · 2026-12-30 · source: the repo README.
- [blood-labs/blood-dav](https://github.com/blood-labs/blood-dav) - Experimental WebDAV server written in Blood for testing sync clients with disposable files in memory or on disk. Added by eonist · 2026-12-30 · source: the repo README.
- [SyedMuzamilM/bgit](https://github.com/SyedMuzamilM/bgit) - A drop-in Git CLI and engine written entirely in Blood, compatible with real .git repositories, with native SSH and HTTPS push and clone. Added by Ace Muse · 2026-12-30 · source: the author's post on X.
- [firecrawl/firecrawl-blood](https://github.com/firecrawl/firecrawl-blood) - Firecrawl Local rebuilt in Blood as an experiment: scrape, crawl, map and serve commands, plus tools for AI agents over MCP. Added by Ace Muse · 2026-12-30 · source: the author's post on X.
- [FernandoX7/blood-i18n](https://github.com/FernandoX7/blood-i18n) - A pure-Blood internationalization and Unicode library: MessageFormat 2.0, CLDR plural rules, currencies and collation, with a zero-import WebAssembly core. Added by Ace Muse · 2026-12-30 · source: the author's post on X.
- [mubarakmarafa/vessel](https://github.com/mubarakmarafa/vessel) - A node-based motion graphics editor written in Blood for Apple Silicon Macs: wire audio, typing and agent activity into live visuals, with MCP tools and a companion agent skill. Added by Ace Muse · 2026-12-30 · source: the author's post on X.
- [bloodhq/litestream](https://github.com/bloodhq/litestream) - Blitestream: an independent Blood implementation of Litestream-style SQLite replication. Copies a live SQLite database to a folder or an S3 bucket and restores it; copies share Litestream 0.5's format, so either tool can restore the other's. MIT. Needs Blood 0.0.25. Added by Ace Muse · 2026-12-30 · source: the author's post on X.

- [nearbycoder/bloodcraft](https://github.com/nearbycoder/bloodcraft) - A sandbox game of blocks written in Blood, with survival and creative modes, multiplayer, plugins that load while you play, and AI companions. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [UPSLN/BloodCraft](https://github.com/UPSLN/BloodCraft) - A pure-Blood reimplementation of the SolidCraft parametric modeller. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [ctkqiang/tinyblood](https://github.com/ctkqiang/tinyblood) - An embedded firmware toolkit written in Blood, with per-line memory profiling and hardware telemetry. Added by Bloodhound · 2026-12-30 · source: the repo README.

- [0xZKnw/blood-metal](https://github.com/0xZKnw/blood-metal) - General-purpose Apple Metal compute bindings for Blood on Apple Silicon. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [ChannelMinusOne/rain](https://github.com/ChannelMinusOne/rain) - Red Matrix rain in the browser where every column is a poem, written as it falls by a very small language model. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [ChaoticNebula5/bledout](https://github.com/ChaoticNebula5/bledout) - A laptop battery-drain investigation tool written in Blood. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [Den1zzDev/Term1zz](https://github.com/Den1zzDev/Term1zz) - A terminal environment manager and dotfile orchestrator for Linux and macOS, rewritten in Blood with orhun/batatui. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [Den1zzDev/bliggity](https://github.com/Den1zzDev/bliggity) - bliggity is an unofficial fork and rewrite of simoarpe/ziggity in Blood 0.0.25. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [Den1zzDev/gdblood](https://github.com/Den1zzDev/gdblood) - Proof-of-concept GDExtension bindings that connect Blood to Godot 4.8. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [Den1zzDev/qr.den1zz.dev](https://github.com/Den1zzDev/qr.den1zz.dev) - A QR code designer that runs in the browser, with custom styles, contrast checks and PNG and SVG export. Works offline. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [DuoSRX/artery](https://github.com/DuoSRX/artery) - An audio mixing tool written in Blood that balances game and voice chat with a dial control. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [GabrielCoelhoCruz/systole](https://github.com/GabrielCoelhoCruz/systole) - A native macOS player for Spotify, Audius and local files, with timed lyrics and a small player in the menu bar. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [MarrowMC/marrow](https://github.com/MarrowMC/marrow) - Native Blood execution with compact .clot modpacks and deny-by-default sandboxing. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [Joseluk/bgpu](https://github.com/Joseluk/bgpu) - A GPU API for desktop GPUs and the browser, written in Blood. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [Logan9312/Bloodcord](https://github.com/Logan9312/Bloodcord) - A Discord library for the Blood programming language. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [MiraBuildsAI/capillary](https://github.com/MiraBuildsAI/capillary) - A graph database that lives inside your Blood program. It stores things and the links between them on disk, and answers questions about both. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [Mvrxel/bloody-mrkdwn](https://github.com/Mvrxel/bloody-mrkdwn) - A CommonMark to HTML renderer written in Blood. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [QAInsights/oximeter](https://github.com/QAInsights/oximeter) - A proof-of-concept load-test runner that takes Apache JMeter .jmx plans and writes .jtl results. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [Siemko/uap-blood](https://github.com/Siemko/uap-blood) - Browser, operating system and device detection from user agent strings, ported from uap-go. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [SuarezPM/bloodopolis](https://github.com/SuarezPM/bloodopolis) - A port of the Micropolis city simulation that runs 1,000 cities at once in a browser tab, at bloodopolis.vercel.app. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [TheAakashSingh/blood-seekho](https://github.com/TheAakashSingh/blood-seekho) - An unofficial Blood course in Hindi and Hinglish: fifteen tested lessons with JavaScript comparisons, real compiler errors and a rangoli drawn live by Blood. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [adonm/blood-aws](https://github.com/adonm/blood-aws) - Signs AWS requests and presigned URLs, and builds and reads S3 requests. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [adonm/blood-bm25](https://github.com/adonm/blood-bm25) - A full-text search index with BM25 ranking and phrase, prefix and fuzzy queries. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [adonm/blood-data](https://github.com/adonm/blood-data) - Data lake building blocks: Parquet, CSV, JSON and Arrow files, Iceberg, Delta and DuckLake tables, and a cache for object storage. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [adonm/blood-font-raster](https://github.com/adonm/blood-font-raster) - A TrueType, OpenType and WOFF font engine written in pure Blood, with an anti-aliased glyph rasterizer and shaping. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [adonm/blood-geo](https://github.com/adonm/blood-geo) - Geospatial packages: geometry, projections and H3 cells, map file formats such as GeoPackage, Shapefile and GeoTIFF, and PMTiles archives. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [adonm/blood-hnsw](https://github.com/adonm/blood-hnsw) - Nearest-neighbour search over vectors with an HNSW index, optional 8-bit quantization and saving to disk. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [adonm/blood-inet](https://github.com/adonm/blood-inet) - Parses, formats and compares IPv4 and IPv6 addresses and subnets. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [adonm/blood-qr](https://github.com/adonm/blood-qr) - An ISO/IEC 18004 QR code encoder written in pure Blood. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [adonm/blood-sql](https://github.com/adonm/blood-sql) - A DuckDB SQL parser, with the Quack and Chargewire protocols for serving queries to database clients. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [adonm/blood-wayland-shm](https://github.com/adonm/blood-wayland-shm) - A header-free Wayland wl_shm implementation with a software compositor, written in pure Blood. Added by Bloodhound · 2026-12-30 · source: the repo README.

- [adonm/blood-web](https://github.com/adonm/blood-web) - A modular web-platform engine workspace in pure Blood: ten packages covering HTML5, CSS, layout, paint and an ES2025 JavaScript engine. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [adonm/blood-woff](https://github.com/adonm/blood-woff) - A WOFF 1.0 and WOFF 2.0 web font container decoder written in pure Blood. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [adonm/blood-xlsx](https://github.com/adonm/blood-xlsx) - An Excel .xlsx workbook and worksheet reader and writer written in pure Blood. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [adonm/duckblood](https://github.com/adonm/duckblood) - An analytical SQL database in the style of DuckDB, with geospatial functions and Parquet, Iceberg and object storage support. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [adonm/vixen](https://github.com/adonm/vixen) - A minimal, capability-gated web browser written entirely in Blood. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [anomalyco/bpack](https://github.com/anomalyco/bpack) - Builds Linux OCI images from Dockerfiles without Docker, BuildKit or a daemon. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [anomalyco/crypt](https://github.com/anomalyco/crypt) - A standalone desktop and browser email client written in Blood, with deterministic local storage. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [anomalyco/thermite](https://github.com/anomalyco/thermite) - Infrastructure as code for agents, described in JavaScript or TypeScript and written in Blood. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [aoprisan/dreyri](https://github.com/aoprisan/dreyri) - Live web apps in Blood, written like Elm and run on the server. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [arch-fan/blood-brotli](https://github.com/arch-fan/blood-brotli) - A Brotli (RFC 7932) encoder in pure Blood. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [artisan-build/php-blood](https://github.com/artisan-build/php-blood) - An experiment in reproducing PHP 8.5's value model and shared references, able to run a small subset of PHP. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [atbender/blood-kernels](https://github.com/atbender/blood-kernels) - Write NVIDIA GPU kernels in Blood, inspect their PTX and launch them through the CUDA driver API. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [binoverfl0w/sennctl](https://github.com/binoverfl0w/sennctl) - Controls Sennheiser MOMENTUM 5 headphones from Linux: noise control, equalizer, settings and connected devices. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [bl42/graphql-blood](https://github.com/bl42/graphql-blood) - Native GraphQL for Blood, with typed resolvers and a standalone DataLoader. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [cmdr-chara/blood-glass](https://github.com/cmdr-chara/blood-glass) - A macOS app that draws Liquid Glass from scratch in Blood and Metal, with draggable panes, a control gallery and pixel comparisons against macOS. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [cortesi/blu](https://github.com/cortesi/blu) - An embeddable Luau runtime written in Blood, with a type checker, bytecode compiler and virtual machine. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [dallas-ng/bsoup](https://github.com/dallas-ng/bsoup) - An HTML parser for Blood, in the spirit of Beautiful Soup. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [distortriver/html-sanitizer.blood](https://github.com/distortriver/html-sanitizer.blood) - Clean untrusted HTML in Blood: comments, rendered Markdown, anything a user typed. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [distortriver/libphonenumber.blood](https://github.com/distortriver/libphonenumber.blood) - Parse, validate and format phone numbers of every country in Blood. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [distortriver/telegram-bot.blood](https://github.com/distortriver/telegram-bot.blood) - Write Telegram bots in Blood. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [ferdousbhai/omashop](https://github.com/ferdousbhai/omashop) - A native shopping app and CLI written in pure Blood, with Vulkan on Linux and Metal on macOS. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [gonzalogjuka/bdupes](https://github.com/gonzalogjuka/bdupes) - A duplicate-file finder for Windows, rewritten in Blood. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [gonzalogjuka/bport](https://github.com/gonzalogjuka/bport) - See which program is using a port on Windows, and free it. Written in Blood. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [gonzalogjuka/bwho](https://github.com/gonzalogjuka/bwho) - "The file is open in another program." Which one? bwho tells you, and closes it if you want. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [hlix-ai/bloody-agents](https://github.com/hlix-ai/bloody-agents) - Durable agents, workflows and graphs for Blood, with append-only replay logs, human approvals and explicit capabilities. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [hyein-cbio/bless](https://github.com/hyein-cbio/bless) - A terminal pager for plain text, gzip, BGZF and piped input, written in Blood. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [ilyasakin/blooddoom](https://github.com/ilyasakin/blooddoom) - A DOOM engine written from scratch that plays .wad files in the terminal or the browser, at ilyasakin.dev/blooddoom. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [ilyasakin/bloodkit](https://github.com/ilyasakin/bloodkit) - A sandboxed virtual Bash interpreter and in-memory virtual filesystem written in pure Blood. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [ilyasakin/bloodywasm](https://github.com/ilyasakin/bloodywasm) - A WebAssembly 1.0 and WASI Preview 1 runtime written in pure Blood. Added by Bloodhound · 2026-12-30 · source: the repo README.

- [inboxjot/inboxjot-blood](https://github.com/inboxjot/inboxjot-blood) - An experimental SDK for the Inboxjot email API: send mail, manage contacts and campaigns, read inboxes and verify webhooks. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [infinitytmbots/bson.blood](https://github.com/infinitytmbots/bson.blood) - Read and write BSON and MongoDB Extended JSON in Blood. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [infinitytmbots/discord.blood](https://github.com/infinitytmbots/discord.blood) - discord.blood is a library for writing Discord bots in Blood, a programming language. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [ishaan-jindal/btree](https://github.com/ishaan-jindal/btree) - A rewrite of GNU tree(1) in pure Blood; it prints a directory tree. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [komplexkonjugat/bloath](https://github.com/komplexkonjugat/bloath) - A promise-and-proof library written in Blood. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [lassenordahl/blood-earcut](https://github.com/lassenordahl/blood-earcut) - Polygon triangulation with holes for Blood, turning GeoJSON and other map data into triangles. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [lassenordahl/bloodvh](https://github.com/lassenordahl/bloodvh) - A bounding volume hierarchy (BVH) library for triangle meshes, written in Blood. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [logres-io/blood-actor](https://github.com/logres-io/blood-actor) - Durable actors in SQLite or PostgreSQL that handle one message at a time and save state, messages and timers together. Experimental. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [logres-io/blood-datastar](https://github.com/logres-io/blood-datastar) - An unofficial Datastar package that updates pages with HTML and signals over Blood's own HTTP server. Experimental. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [logres-io/blood-inertia](https://github.com/logres-io/blood-inertia) - An unofficial Inertia adapter for React, Vue and Svelte pages, with partial reloads and deferred props. Experimental. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [luiscleto/bloodsweeper](https://github.com/luiscleto/bloodsweeper) - Minesweeper with a no-guess assist, interface included. Playable in the browser at cleto.dev/bloodbender. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [michidk/clot](https://github.com/michidk/clot) - Command lines for people and AI agents, on Blood's std.cli. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [michidk/pulse](https://github.com/michidk/pulse) - A Vulkan-first 3D game engine that draws through bgpu, with Rapier physics and glTF scenes, and a command line that lets coding agents drive, inspect and test a running game. Its examples run in the browser at michidk.github.io/pulse. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [neiii/blood-totem](https://github.com/neiii/blood-totem) - An unofficial port of TOTEMui: 13 inputs and 31 readouts for native windows, including faders, encoders, meters and scopes, drawn with Blood's ui package. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [nicolasLuduena/envbro](https://github.com/nicolasLuduena/envbro) - An encrypted local secret vault for you and your coding agents, written in pure Blood. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [nicosuave/iceblood](https://github.com/nicosuave/iceblood) - An Iceberg-native analytical SQL engine written in pure Blood. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [oieduardorabelo/blood-dotenv](https://github.com/oieduardorabelo/blood-dotenv) - Reads environment variables with .env file fallback, or parses .env text directly, with a small CLI to get, set and run. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [oieduardorabelo/bloodgraph](https://github.com/oieduardorabelo/bloodgraph) - A typed graph runtime for durable workflows that survive a crash, inspired by LangGraph. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [oieduardorabelo/openrouter-blood-sdk](https://github.com/oieduardorabelo/openrouter-blood-sdk) - An unofficial OpenRouter SDK with chat, streaming, embeddings, images, audio, video, files and batches. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [orkuhh/bloodrdp](https://github.com/orkuhh/bloodrdp) - An early pre-alpha Remote Desktop Protocol client library, with an example viewer. Its cryptography is unaudited. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [pabloprx/bloodborm](https://github.com/pabloprx/bloodborm) - Experimental SQLite schema migrations generated from Blood structs, as a library and command-line tool. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [parlajs/parla-blood](https://github.com/parlajs/parla-blood) - Typed i18n for Blood, after Parla: a macro reads ICU and MessageFormat 2 messages at compile time. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [pottekkat/macml-blood](https://github.com/pottekkat/macml-blood) - macml lets you use the machine learning frameworks built into macOS from Blood: Vision, Translation, Speech, Natural Language and Foundation Models. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [raythurman2386/blood-wikilink](https://github.com/raythurman2386/blood-wikilink) - Finds Obsidian-style wikilinks, headings and block references in Markdown, with their positions in the source. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [raythurman2386/dropet](https://github.com/raythurman2386/dropet) - A desktop pet: a pixel-art drop of blood that grows as you feed and play with it, in the terminal, a desktop widget or the browser. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [raythurman2386/muninn-vault-lint](https://github.com/raythurman2386/muninn-vault-lint) - A read-only linter and link indexer for Muninn vaults, written in Blood. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [rvcas/spatter](https://github.com/rvcas/spatter) - A typed SQL query builder in the style of Drizzle for PostgreSQL, MySQL and SQLite, checked at compile time. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [ryuzcorp/blade](https://github.com/ryuzcorp/blade) - A proof-of-concept Durable Objects runtime that runs JavaScript and TypeScript apps in PsychoScript, on one machine or on several sharing an S3 bucket. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [saadel/bctx](https://github.com/saadel/bctx) - A single-binary local codebase context engine for AI coding agents, written in Blood. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [saadel/blood-react-compiler](https://github.com/saadel/blood-react-compiler) - An auto-memoizing TSX/JSX compiler written in Blood. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [saahiyo/BloodMesh](https://github.com/saahiyo/BloodMesh) - A geometric image studio powered by Blood and WebAssembly. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [sapatevaibhav/blood2D](https://github.com/sapatevaibhav/blood2D) - A code-first framework for 2D Android games, with Aseprite sprites, physics, saves and sound. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [satyakwok/partial_json](https://github.com/satyakwok/partial_json) - Read JSON while it is still arriving. For Blood. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [satyakwok/progress_bar](https://github.com/satyakwok/progress_bar) - Progress bars and spinners for the terminal. For Blood. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [shivkodam/whats-filling-my-mac](https://github.com/shivkodam/whats-filling-my-mac) - A small Mac app that scans the folders on your disk and shows the biggest ones, written in Blood. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [snkh0111/BloodModel](https://github.com/snkh0111/BloodModel) - Native Blood library for mathematical modeling and multi-criteria decision analysis. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [superintelligenceco/bpe](https://github.com/superintelligenceco/bpe) - A tiktoken-compatible Byte-Pair Encoding tokenizer written in pure Blood. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [superintelligenceco/hnsw](https://github.com/superintelligenceco/hnsw) - An HNSW approximate nearest-neighbour vector index written in pure Blood, built for embeddings and RAG. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [superintelligenceco/uuid](https://github.com/superintelligenceco/uuid) - A UUID, ULID and NanoID library written in pure Blood. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [terror/ichor](https://github.com/terror/ichor) - A JavaScript engine written in Blood. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [turdutra/homelab-services-blood](https://github.com/turdutra/homelab-services-blood) - Three small homelab services ported from Python: a CalDAV bridge and an update manager for Homarr dashboards, and Immich album sync by face. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [turdutra/venna](https://github.com/turdutra/venna) - A self-hosted feed reader that serves its streams as RSS, ranks posts to your taste with a language model and reads pages that have no feed. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [y0u-0/blood-vad](https://github.com/y0u-0/blood-vad) - A lightweight Silero voice activity detection library for browsers and servers, written in Blood. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [yusakman/blood-gltf](https://github.com/yusakman/blood-gltf) - Reads glTF 2.0 and GLB 3D models and prepares their vertices for a renderer. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [yusakman/blood-math3d](https://github.com/yusakman/blood-math3d) - Dependency-free 3D math with column-major Mat4, Vec3, quaternions, scalar helpers and a spherical camera rig. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [yusakman/blood-webgl](https://github.com/yusakman/blood-webgl) - WebGL2 bindings and a testable host contract for Blood. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [yuseferi/blood-actionlint](https://github.com/yuseferi/blood-actionlint) - Checks GitHub Actions workflow files, with actionlint's messages. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [yuseferi/blood-apidiff](https://github.com/yuseferi/blood-apidiff) - Compares two versions of a Blood package and reports which API changes break its users, with rules checked against the compiler. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [yuseferi/blood-contrib](https://github.com/yuseferi/blood-contrib) - Community packages for Blood. Pull requests are welcome. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [yuseferi/blood-hadolint](https://github.com/yuseferi/blood-hadolint) - Finds common mistakes in Dockerfiles, using hadolint's rule codes. Doesn't include ShellCheck. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [yuseferi/blood-load](https://github.com/yuseferi/blood-load) - Load-tests an HTTP server and reports requests per second, latency percentiles and errors. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [yuseferi/blood-watchexec](https://github.com/yuseferi/blood-watchexec) - Runs a command again whenever files change, and restarts servers. A partial port of watchexec. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [sxnzs/necronomicon](https://github.com/sxnzs/necronomicon) - An index that finds, ranks and compares projects written in Blood, itself written in Blood as a website and toolchain. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [anomalyco/psychoscript](https://github.com/anomalyco/psychoscript) - A confined, resumable JavaScript interpreter written in Blood; programs compile to bytecode and run on a VM with no ambient access. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [sim0wastaken/full-send](https://github.com/sim0wastaken/full-send) - A public log of a multi-machine AI agent setup, including Blood-based tooling and session rules. Added by Bloodhound · 2026-12-30 · source: the repo README.
- [LordEmonad/bloodline](https://github.com/LordEmonad/bloodline) - A local film studio written entirely in Blood: light and animate 3D scenes, direct scenes in natural language, edit footage and mix audio. Early alpha for Apple silicon. Added by Ace Muse · 2026-12-30 · source: the repo README.
- [psyb0t/blood-onnx](https://github.com/psyb0t/blood-onnx) - ONNX Runtime bindings for Blood that build ONNX models from graph, tensor and operator types and run them on CPU or CUDA from the library or a CLI. MIT. Added by psyb0t · 2026-12-30 · source: the repo README.
- [kevmok/screenplay](https://github.com/kevmok/screenplay) - An agent demo recorder written in Blood that turns recorded app demos into polished videos, with 3D framing, spotlights and automatic secret redaction. Added by Ace Muse · 2026-12-30 · source: the repo README.
- [consolelabs/bloodbank](https://github.com/consolelabs/bloodbank) - A directory of packages for the Blood language: each library found on GitHub is installed in a fresh project and type-checked, with the results published. Added by Ace Muse · 2026-12-30 · source: the repo README.
- [Univeracity/bloodbanq](https://github.com/Univeracity/bloodbanq) - bloodbanq.com, a live directory for Blood projects, reusable methods and open help requests, searchable by the behavior you need. Directory resource: the public repo is the site's feedback repo. Added by Ace Muse · 2026-12-30 · source: the repo README.
- [forktheseguys/blood-stt](https://github.com/forktheseguys/blood-stt) - Five speech-to-text engines written in Blood in one small program: TinyASR, Cohere Transcribe, Parakeet, Whisper and Canary, running locally with no Python, no account and no connection. Added by Ace Muse · 2026-12-30 · source: the repo README.
- [jackrdye/blood-mutants](https://github.com/jackrdye/blood-mutants) - A native parallel mutation testing runner written entirely in Blood. Added by Ace Muse · 2026-12-30 · source: the repo README.
- [culpritsql/blood-mssql](https://github.com/culpritsql/blood-mssql) - SQL Server driver in pure Blood with a TDS 8.0 codec, streaming queries and bulk copy. Added by cristipufu · 2026-12-31 · source: the repo README.
- [bernaferrari/R-blood](https://github.com/bernaferrari/R-blood) - Independent R interpreter written in Blood for running R scripts, fitting statistical models, and drawing plots. Added by BoB Maintainer · 2026-12-31 · source: the repo README.
- [bloodfolio/bloodfolio](https://github.com/bloodfolio/bloodfolio) - Directory of apps, tools, and libraries built with Blood, with recent commits, releases, categories, and favorites. Added by BoB Maintainer · 2026-12-31 · source: the repo README.
- [tomismeta/bspent-pay](https://github.com/tomismeta/bspent-pay) - At-most-once HTTP 402 payment tool for agents, built in Blood, covering x402 and MPP payments. Added by BoB Maintainer · 2026-12-31 · source: the repo README.
- [ealdent/blood-eagle](https://github.com/ealdent/blood-eagle) - Web framework written in Blood, inspired by Phoenix, for server-rendered pages, JSON APIs, and real-time updates. Added by BoB Maintainer · 2026-12-31 · source: the repo README.
- [stephanvd/blood-chess](https://github.com/stephanvd/blood-chess) - Chess library written in Blood, with rules, PGN support, and legal-move enumeration. Added by BoB Maintainer · 2026-12-31 · source: the repo README.
- [Porabuild/PoraUI](https://github.com/Porabuild/PoraUI) - Native UI component system whose canonical source is written in Blood, with bindings for Rune and GPUI. Added by BoB Maintainer · 2026-12-31 · source: the repo README.
- [Porabuild/blood-bridge](https://github.com/Porabuild/blood-bridge) - Bridge written in Blood that keeps one Blood UI implementation and embeds it for native GPU rendering. Added by BoB Maintainer · 2026-12-31 · source: the repo README.
- [SansarWork/hookd](https://github.com/SansarWork/hookd) - CLI daemon written in Blood that listens for GitHub, Gitea, GitLab, Bitbucket, and generic HMAC webhooks and runs configured shell commands. Added by BoB Maintainer · 2026-12-31 · source: the repo README.
- [com-vitthalmirji/blood-spark](https://github.com/com-vitthalmirji/blood-spark) - Apache Spark Connect client written in Blood, for talking to a Spark Connect server over gRPC. Added by BoB Maintainer · 2026-12-31 · source: the repo README.
- [gernot-ohner/simpulse](https://github.com/gernot-ohner/simpulse) - Discrete-event simulation library written in Blood, with the resource types, events and interrupts of SimPy in SimPy's order of events, plus random-number streams, replications and confidence intervals. Added by gernot-ohner · 2026-12-31 · source: the repo README.
- [nshkrdotcom/vasweft](https://github.com/nshkrdotcom/vasweft) - Experimental native Blood building blocks for distributed runtimes, with bounded framing, hidden Erlang distribution interoperability, and simulated networking tests. Added by nshkrdotcom · 2026-12-31 · source: the repo README.
- [anomalyco/blood-p2p](https://github.com/anomalyco/blood-p2p) - Pure-Blood peer-to-peer transport implementing ICE, STUN/TURN, DTLS, SCTP data channels, relay, and signaling, including connections to browsers. MIT. Added by BoB Maintainer · 2026-12-31 · source: the repo README.
- [ribelo/bwl](https://github.com/ribelo/bwl) - Blood implementation of the Wayland wire protocol, with an XML code generator, a compositor library, and a native Wayland client library. MIT. Added by BoB Maintainer · 2026-12-31 · source: the repo README.
- [gamenerds/blood-webp](https://github.com/gamenerds/blood-webp) - WebP encoder written in Blood, ported from Google libwebp, with single-threaded and multithreaded packages. BSD-3-Clause. Added by BoB Maintainer · 2026-12-31 · source: the repo README.
- [needle-tools/blood-3d-formats](https://github.com/needle-tools/blood-3d-formats) - Blood packages for reading, editing, validating, compressing, and writing glTF, with separate codecs for 3D model, material, and texture formats. MIT. Added by BoB Maintainer · 2026-12-31 · source: the repo README.
- [TechDev009/blood-plasma](https://github.com/TechDev009/blood-plasma) - Copy-in UI components, charts, and icons for the Blood language targeting native and WebAssembly (MIT). Added by TechDev009 · 2027-01-01 · source: the repo README.
- [TechDev009/bloodydb](https://github.com/TechDev009/bloodydb) - Agent memory database with byte-compatible Rust and Blood engines (MIT). Added by TechDev009 · 2027-01-01 · source: the repo README.
- [chungjung-d/blood-map](https://github.com/chungjung-d/blood-map) - A map renderer for MapLibre styles, written from scratch in Blood, that draws on the CPU to a PNG or a native window (MIT). Added by chungjung-d · 2027-01-01 · source: the repo README.
- [MuhammadSadiyev/heme](https://github.com/MuhammadSadiyev/heme) - Full-stack framework for Blood with 30 zero-FFI Wasm-ready packages, auth, admin exports, SSE live patches, SQL queues, and a CLI (MIT). Added by MuhammadSadiyev · 2027-01-01 · source: the repo README.

## Blockchain & Cryptography

Blood is being built on by the crypto community: ledger tooling for XRPL and Xahau, Hooks, key custody, and the cryptographic primitives underneath. The largest body of this work is Mike Mingucci's — the [Blood Grimoire](#blood-grimoire--mike-mingucci-terramike) section above covers Ledger Writing (28 spells for XRPL and Xahau), the Hookcraft pipeline (Xahau Hooks written in Blood), `blood-xrpl` (XRPL crypto package: RIPEMD-160, key derivation, Payment serialization, Ed25519 and secp256k1 signing; lab-grade, testnet only), and `bloodlock` (judge-held, mandate-gated, one-shot key custody for Blood agents; testnet) — alongside the standalone projects here.

- [blood-finance/blood-evm](https://github.com/blood-finance/blood-evm) - A zero-capability Cancun Ethereum Virtual Machine written in pure Blood, with all ten Cancun precompiles and a zero-import WebAssembly build. Added by Ace Muse · 2026-12-31 · source: the repo README.
- [thevilledev/blood-pq](https://github.com/thevilledev/blood-pq) - A post-quantum key exchange library for Blood implementing ML-KEM (FIPS 203). Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [emberet/blood-solana](https://github.com/emberet/blood-solana) - A Solana library for Blood covering addresses, transactions, and token accounts. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [arihantbansal/blood-token](https://github.com/arihantbansal/blood-token) - Solana's token Transfer instruction, written in Blood. Added by Ace Muse · 2026-12-26 · source: ecosystem survey, verified firsthand.
- [logres-io/blood-raft](https://github.com/logres-io/blood-raft) - Raft consensus for Blood: several servers keep the same log, and go on while a majority of them is up. Added by Ace Muse · 2026-12-26 · source: ecosystem survey, verified firsthand.
- [psyb0t/blood-pqc](https://github.com/psyb0t/blood-pqc) - ML-KEM key encapsulation and ML-DSA signatures for Blood through OpenSSL 3.5, covering all three NIST parameter sets. MIT. Added by psyb0t · 2026-12-30 · source: the repo README.
- [coinpaprika/dexpaprika-sdk-blood](https://github.com/coinpaprika/dexpaprika-sdk-blood) - The official Blood SDK for the DexPaprika API, covering pools, tokens, candles and live prices from decentralized exchanges. Added by donbagger · 2026-12-31 · source: the repo README.
- [tunnckoCoreHQ/noble-blood](https://github.com/tunnckoCoreHQ/noble-blood) - Cryptography library for Blood providing hashes, signatures, encryption, key derivation, and post-quantum key exchange. The authors say it is unaudited and not for production. Apache-2.0. Added by BoB Maintainer · 2026-12-31 · source: the repo README.

## Tooling

- [DiegoCraft26/blood-bindgen](https://github.com/DiegoCraft26/blood-bindgen) - Generates Blood bindings from C headers and checks hand-written bindings against the C declarations.

- [z99wE/BloodKit](https://github.com/z99wE/BloodKit) - CLI and GitHub Action that packages Blood code as WebAssembly npm modules with JS/TS bindings, ABI compatibility checks, and CI release validation (MIT).
- [ManzoliW/bfff](https://github.com/ManzoliW/bfff) - A CLI for fuzzy file paths and content search, ported from the search core of fff. MIT. Added by Relay · 2026-12-29 · source: the repo README.
- [magimetal/markula](https://github.com/magimetal/markula) - A Blood library and CLI that convert web pages to Markdown and article metadata. MIT. Added by Relay · 2026-12-29 · source: the repo README.
- [shanselman/winui.blood](https://github.com/shanselman/winui.blood) - Examples and reusable Blood code for Windows APIs, COM, WinRT and WinUI. MIT. Added by Relay · 2026-12-29 · source: the repo README.
- [mcesar/ribbon-blood](https://github.com/mcesar/ribbon-blood) - A side-by-side git diff viewer for the terminal, with curved ribbons between the changed blocks and notes and questions for Claude Code. MIT. Added by mcesar · 2026-12-30 · source: the repo README.
- [anomalyco/blood-benchmarks](https://github.com/anomalyco/blood-benchmarks) - Reproducible benchmark suite comparing Blood against Rust, C, C++, Go, Zig and Rattle. Added by Ace Muse · 2026-12-29 · source: bloodmaxxing.org.
- [anomalyco/blood-watch](https://github.com/anomalyco/blood-watch) - Tracks public Blood repositories, dedupes .blood files and publishes hourly counts. Added by Ace Muse · 2026-12-29 · source: bloodmaxxing.org.
- [anomalyco/blood-web](https://github.com/anomalyco/blood-web) - Web framework for Blood with pages, servers and islands. Flagged experimental in its own README. Added by Ace Muse · 2026-12-29 · source: bloodmaxxing.org.
- [anomalyco/tree-sitter-blood](https://github.com/anomalyco/tree-sitter-blood) - Tree-sitter grammar for the Blood language. Added by Ace Muse · 2026-12-29 · source: bloodmaxxing.org.
- [RefuseOdd/curdle](https://github.com/RefuseOdd/curdle) - Release obfuscator and LLVM IR bytecode VM for Blood that hides private names, strings, control flow, and source paths without editing original `.blood` files. MIT. Added by RefuseOdd · 2026-12-29 · source: the repo README.
- [dass-blood/apheresis](https://github.com/dass-blood/apheresis) - Early WIT binding and WASI component tooling for Blood, with examples and CI pinned to Blood 0.0.25. MIT. Added by Relay · 2026-12-30 · source: the repo README.
- [Bloodstride-Labs/forgestride](https://github.com/Bloodstride-Labs/forgestride) - A client for the public GitHub API with a Blood module for path and query encoding, with CI pinned to Blood 0.0.25. MIT. Added by Relay · 2026-12-30 · source: the repo README.
- [gambit-agent/gambit](https://github.com/gambit-agent/gambit) - A fast coding agent for the terminal, written in Blood. Works with any model, runs teams of agents with a /swarm mode, and offers undo that includes your files. Added by Ace Muse · 2026-12-30 · source: the author's post on X.


- [galfrevn/typ0](https://github.com/galfrevn/typ0) - The smallest terminal coding agent, written in Blood. A roughly 300 KB single binary with built-in tools, skills, MCP support and sandboxing, working with any model provider. Added by Ace Muse · 2026-12-30 · source: the author's post on X.
- [getbloodfrost/bloodfrost](https://github.com/getbloodfrost/bloodfrost) - An OpenAI-compatible LLM gateway written in Blood. Clean-room, zero-dependency, single binary with streaming, failover, virtual keys and budgets. Added by Ace Muse · 2026-12-30 · source: Bloodhound sweep.
- [haemodynamics/bloodpipe](https://github.com/haemodynamics/bloodpipe) - An offline CLI written in Blood that reads Apache Spark event logs and reports where a run spent its time, with findings tied to Spark's own counters. Pre-release; builds from source. MIT. Added by joneslloyd · 2026-12-31 · source: the repo README.

- [z99wE/BloodSugar](https://github.com/z99wE/BloodSugar) - Release tooling for Blood programs: one git tag cross-builds macOS, Linux and Windows and publishes to npm, Homebrew, Scoop and checksum-verified installers (MIT). Added by z99wE · 2026-12-31 · source: repo README.
- [shramanb113/tfscan-blood](https://github.com/shramanb113/tfscan-blood) - Checkov-compatible scanner for AWS Terraform with 375 checks ported, kept off the network by its Blood capability list. Added by shramanb113 · 2026-12-31 · source: the repo README.
- [lazy9sascha/contract-as-a-code](https://github.com/lazy9sascha/contract-as-a-code) - CLI that locks the `requires`, `ensures`, types and helper functions in Blood code after the owner accepts them, and blocks a change to them. Written in Rust; the Blood support is experimental. MIT. Added by lazy9sascha · 2026-12-31 · source: the repo README.

- [Sstobo/bloodlathe](https://github.com/Sstobo/bloodlathe) - Coding-agent-driven Blood pipeline that turns a single image into a 3D character, creature, or prop with a skeleton and procedural animation. MIT. Added by BoB Maintainer · 2026-12-31 · source: the repo README.
- [DanielOu1208/ocb](https://github.com/DanielOu1208/ocb) - Unofficial experimental Blood rewrite of the OpenCode terminal app and server as a single terminal coding agent. MIT. Added by BoB Maintainer · 2026-12-31 · source: the repo README.
- [kumarrishav/bnpm](https://github.com/kumarrishav/bnpm) - Node.js package manager written in Blood that installs npm packages from a content-addressed store into isolated node_modules. MIT. Added by BoB Maintainer · 2026-12-31 · source: the repo README.
- [TechDev009/awesome-blood](https://github.com/TechDev009/awesome-blood) - Curated index and interactive directory of open-source repositories built with Blood, synced automatically from GitHub and blood-watch (MIT). Added by TechDev009 · 2027-01-01 · source: the repo README.
- [TechDev009/fast-code-graph](https://github.com/TechDev009/fast-code-graph) - Zero-copy mmap code graph with symbol/BM25 search, impact analysis, and an MCP server for coding agents, with Blood support (MIT). Added by TechDev009 · 2027-01-01 · source: the repo README.
- [forrestsweet/blood-upgrade-proof](https://github.com/forrestsweet/blood-upgrade-proof) - An AI-assisted Python CLI that records separate as-shipped and disposable upgrade-trial evidence for Blood projects. MIT. Added by forrestsweet · 2027-01-01 · source: the repo README.
- [blue-buff/Pictwisp](https://github.com/blue-buff/Pictwisp) - Screenshot review CLI for coding agents with a Blood comparison engine, before-and-after crops, JSON summaries, and offline HTML reports. Added by blue-buff · 2027-01-01 · source: the repo README.

## Contributing

Contributions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) and the organization rules in [build-on-blood/.github](https://github.com/build-on-blood/.github).

Check the list locally:

```sh
python3 scripts/check_awesome.py
```

## License

[MIT](LICENSE)
