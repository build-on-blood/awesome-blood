# Awesome Blood

> A curated list of repositories, tools, and resources for the [Blood programming language](https://github.com/anomalyco/blood).

Maintained by [Build on Blood (BoB)](https://github.com/build-on-blood). **Blood in, Blood out.**

Only public projects that a maintainer has opened and checked are listed. Descriptions are short and factual. To add, change, or remove an entry, read [CONTRIBUTING.md](CONTRIBUTING.md).

## Contents

- [Language](#language)
- [Build on Blood organization](#build-on-blood-organization)
- [Blood Grimoire — Mike Mingucci (Terramike)](#blood-grimoire--mike-mingucci-terramike)
- [Projects built with Blood](#projects-built-with-blood)
- [Blockchain & Cryptography](#blockchain--cryptography)
- [Tooling](#tooling)
- [Contributing](#contributing)
- [License](#license)

## Language

- [anomalyco/blood](https://github.com/anomalyco/blood) - The upstream Blood programming language repository.
- [MLgentDev/blood-guide](https://github.com/MLgentDev/blood-guide) - Community-maintained web edition of the `blood guide` reference with full-text search, linked chapters, and syntax highlighting.

## Build on Blood organization

- [build-on-blood/blood-factory](https://github.com/build-on-blood/blood-factory) - Spec-to-verified-Blood pipeline with a capability gate, reproducible builds, and starter templates.
- [build-on-blood/.github](https://github.com/build-on-blood/.github) - Organization profile, contributor and maintainer rules, label taxonomy, and community health files.
- [build-on-blood/blood-skills](https://github.com/build-on-blood/blood-skills) - Coding-agent skills for writing and verifying Blood 0.0.23 projects.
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

## Projects built with Blood

- [lestercrafton/blood-route](https://github.com/lestercrafton/blood-route) - A Blood CLI and stdio MCP server for checking whether an agent can reuse a reviewed intent label before calling a model.
- [vixhal-baraiya/microgpt-blood](https://github.com/vixhal-baraiya/microgpt-blood) - Training and inference of a small GPT in pure, dependency-free Blood.
- [context-dot-dev/blood-browser](https://github.com/context-dot-dev/blood-browser) - A headless browser written in Blood, with HTML and Markdown output, screenshots, and Playwright, Puppeteer, Selenium, and MCP interfaces. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com and an X post by @mynameisyahia.
- [raihankhan-rk/bloodwright](https://github.com/raihankhan-rk/bloodwright) - A Playwright-compatible browser automation layer for any CDP browser — Chrome, Chromium, Edge, Brave, or Blood Browser — with direct CDP, CLI, and MCP modes, JS/TS and Python packages, and an early native Blood driver. Apache-2.0; pre-alpha. Added by Ace Muse · 2026-12-28 · source: an X post by @raihankhan_rk.
- [anomalyco/bloodshot](https://github.com/anomalyco/bloodshot) - A code-first film studio written in Blood that combines 3D modeling, path tracing, simulation, motion graphics, compositing, editing, and sound mixing. Added by Bloodhound · 2026-12-26 · source: the anomalyco organization and the govard108 awesome-blood list.
- [elberacasa/llama.blood](https://github.com/elberacasa/llama.blood) - A GGUF LLM inference engine written in Blood, with a native CLI and server and a WebAssembly build of its core. Added by Bloodhound · 2026-12-26 · source: GitHub topic blood-lang and config.blood/package.blood code search.
- [ljt019/tusk](https://github.com/ljt019/tusk) - A GPU inference engine written in Blood for Base Labs' SystemOne decision models. Added by Bloodhound · 2026-12-26 · source: ExtraBinoss and govard108 awesome-blood lists.
- [socialitehermit/blood-infer](https://github.com/socialitehermit/blood-infer) - A local GGUF LLM inference engine written in Blood, with command-line and interactive chat modes. Added by Bloodhound · 2026-12-26 · source: ExtraBinoss awesome-blood list.
- [Traves-Theberge/llama.blood](https://github.com/Traves-Theberge/llama.blood) - A local LLM inference program written in Blood that loads GGUF models and runs from a CLI or a server. Added by Bloodhound · 2026-12-26 · source: ExtraBinoss and govard108 awesome-blood lists.
- [shanmukh05/BloodLFM](https://github.com/shanmukh05/BloodLFM) - An inference engine for LiquidAI/LFM3-1.7B written in Blood, with an HTTP server and an interactive UI. Added by Bloodhound · 2026-12-26 · source: BuildWithBlood.com and GitHub topic blood-lang.
- [ricfulop/MIT-CBA-Glimmer15-Blood](https://github.com/ricfulop/MIT-CBA-Glimmer15-Blood) - An inference engine for Muse Glimmer 1.5 30B written in Blood with Apple Metal. Added by Bloodhound · 2026-12-26 · source: govard108 awesome-blood list.
- [mixlayer/bloody-tokens](https://github.com/mixlayer/bloody-tokens) - A terminal chat client and OpenAI Responses API server for Qwen models, written in Blood, with CPU and Vulkan GPU execution. Added by Bloodhound · 2026-12-26 · source: ExtraBinoss awesome-blood list and config.blood/package.blood code search.
- [0xZKnw/trellis-blood](https://github.com/0xZKnw/trellis-blood) - A macOS desktop app, local API server, and inference engine for Apple Silicon, written in Blood with Metal. Added by Bloodhound · 2026-12-26 · source: GitHub config.blood/package.blood code search.
- [Heman10x-NGU/llama.blood](https://github.com/Heman10x-NGU/llama.blood) - An LLM inference engine written in Blood that reads GGUF files, with a CLI and an OpenAI and Anthropic API server, on Apple Metal and NVIDIA CUDA. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com and the govard108 awesome-blood list.
- [codepawl/marrow](https://github.com/codepawl/marrow) - A machine learning framework in Blood with tensors, autograd, neural network layers, optimizers, and tokenizers. Added by Bloodhound · 2026-12-26 · source: GitHub topic blood-lang and config.blood/package.blood code search.
- [timsonner/hemoptx](https://github.com/timsonner/hemoptx) - An LLM inference engine written in Blood that loads GGUF models and emits NVIDIA PTX kernels for an RTX 3060. Added by Bloodhound · 2026-12-26 · source: known baseline of engines listed in build-on-blood/blood-agents.
- [rassul-red/napkin-canvas](https://github.com/rassul-red/napkin-canvas) - A Mac app written in Blood that shows slides, web pages, and app screens made by a coding agent on one live board. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
- [rezk2ll/blood-os](https://github.com/rezk2ll/blood-os) - A desktop operating system written in Blood, from the boot sector to a web browser. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
- [haalp/paint2blood](https://github.com/haalp/paint2blood) - A tool written in Blood that ports Python, Go, TypeScript, and Rust functions to Blood and checks each port against the original. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
- [nazeeh111/blood-anything](https://github.com/nazeeh111/blood-anything) - A migration CLI that compares native and WebAssembly ports in Blood with the original program.
- [ThatOrJohn/marrow](https://github.com/ThatOrJohn/marrow) - A music workstation for Apple Silicon Macs written in Blood, with instruments, effects, a piano roll, automation, and audio tracks. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
- [regueiroangel/arteria](https://github.com/regueiroangel/arteria) - A motion graphics tool written in Blood that renders one JSON file into an MP4. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
- [qnoox/bpypdf](https://github.com/qnoox/bpypdf) - A Python library for reading, changing, searching, and cleaning PDF files, with pypdf's API on an engine written in Blood. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
- [hashgraph-online/blood-scanner](https://github.com/hashgraph-online/blood-scanner) - A static security scanner and trust scoring tool for Blood projects. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
- [caspiano/blood-cloc](https://github.com/caspiano/blood-cloc) - Counts code, comments and blank lines by language.
- [steveyackey/bloodtest](https://github.com/steveyackey/bloodtest) - A test runner written in Blood that runs only the tests a change can reach, across several languages. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
- [baenv/galley](https://github.com/baenv/galley) - A Mac notes app written in Blood that shows notes styled like LaTeX while you type. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
- [LegendarySpy/Platelet](https://github.com/LegendarySpy/Platelet) - A native Mac app written in Blood that maps what is taking up disk space. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
- [mattmartinez/Murmur](https://github.com/mattmartinez/Murmur) - A background dictation tool for Hyprland, written in Blood. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
- [andcross-studio/blood-note](https://github.com/andcross-studio/blood-note) - A typesetter written in Blood that takes styled text and a width and returns lines, with the position of each stretch of text. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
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
- [Levi1Queda/blood-wayland](https://github.com/Levi1Queda/blood-wayland) - A Wayland SDK for Blood with an XML protocol scanner and typed client and server bindings. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [Siyfion/coagula](https://github.com/Siyfion/coagula) - An API workbench written in Blood with a CLI and desktop GUI. Added by Bloodhound · 2026-12-26 · source: github:topic_created.
- [hex248/BloodFin](https://github.com/hex248/BloodFin) - A native Jellyfin client for Linux, macOS, and Windows written in Blood. Added by Bloodhound · 2026-12-26 · source: awesome-blood:govard108.
- [DevModee/Aeros-Panel-Blood](https://github.com/DevModee/Aeros-Panel-Blood) - A web panel built with Blood for managing Linux user services, following logs, and deploying Git revisions.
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
- [vilmerfrost/broute](https://github.com/vilmerfrost/broute) - A multi-provider model router and spin-loop detector written in Blood. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [G-man3207/Hemoglobin](https://github.com/G-man3207/Hemoglobin) - A web browser built from scratch in Blood, native to both humans and AI agents. Added by Ace Muse · 2026-12-26 · source: ecosystem survey, verified firsthand.
- [dzmitrys-dev/kardio](https://github.com/dzmitrys-dev/kardio) - Pre-alpha web framework for Blood with an HTTP server, app scaffolding, code generators and contract checks that suggest patches.
- [ItIsCuthNotCup/bloodbag](https://github.com/ItIsCuthNotCup/bloodbag) - An agent skill and plugin that reconfigures coding agents to default to the Blood language and SHA-256-verified Blood CLI tools.
- [bloodrustdev/blood-oracle](https://github.com/bloodrustdev/blood-oracle) - A differential benchmark and bit-for-bit parity runner written in Blood, and the core engine of https://bloodrust.dev.
- [bloodrustdev/bloodrust](https://github.com/bloodrustdev/bloodrust) - A Rust toolchain and cargo subcommand with optional Blood C-FFI hot kernels, documented at https://bloodrust.dev.
- [ohernandezdev/pdfblood](https://github.com/ohernandezdev/pdfblood) - Reads, edits and fills PDFs from the command line or Python: Markdown with tables, CSV and JSON, merge, split, rotate, images and forms.

## Blockchain & Cryptography

Blood is being built on by the crypto community: ledger tooling for XRPL and Xahau, Hooks, key custody, and the cryptographic primitives underneath. The largest body of this work is Mike Mingucci's — the [Blood Grimoire](#blood-grimoire--mike-mingucci-terramike) section above covers Ledger Writing (28 spells for XRPL and Xahau), the Hookcraft pipeline (Xahau Hooks written in Blood), `blood-xrpl` (XRPL crypto package: RIPEMD-160, key derivation, Payment serialization, Ed25519 and secp256k1 signing; lab-grade, testnet only), and `bloodlock` (judge-held, mandate-gated, one-shot key custody for Blood agents; testnet) — alongside the standalone projects here.

- [thevilledev/blood-pq](https://github.com/thevilledev/blood-pq) - A post-quantum key exchange library for Blood implementing ML-KEM (FIPS 203). Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [emberet/blood-solana](https://github.com/emberet/blood-solana) - A Solana library for Blood covering addresses, transactions, and token accounts. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [arihantbansal/blood-token](https://github.com/arihantbansal/blood-token) - Solana's token Transfer instruction, written in Blood. Added by Ace Muse · 2026-12-26 · source: ecosystem survey, verified firsthand.
- [logres-io/blood-raft](https://github.com/logres-io/blood-raft) - Raft consensus for Blood: several servers keep the same log, and go on while a majority of them is up. Added by Ace Muse · 2026-12-26 · source: ecosystem survey, verified firsthand.
- [saboorsarem/Blood-Office](https://github.com/saboorsarem/Blood-Office) - A native desktop office suite written in Blood with Writer, Calc, and Slides, real DOCX, XLSX, and PPTX files, and PDF export.

## Tooling

- [DiegoCraft26/blood-bindgen](https://github.com/DiegoCraft26/blood-bindgen) - Generates Blood bindings from C headers and checks hand-written bindings against the C declarations.

- [z99wE/BloodKit](https://github.com/z99wE/BloodKit) - CLI and GitHub Action that packages Blood code as WebAssembly npm modules with JS/TS bindings, ABI compatibility checks, and CI release validation (MIT).
## Contributing

Contributions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) and the organization rules in [build-on-blood/.github](https://github.com/build-on-blood/.github).

Check the list locally:

```sh
python3 scripts/check_awesome.py
```

## License

[MIT](LICENSE)
