# Awesome Blood

> A curated list of repositories, tools, and resources for the [Blood programming language](https://github.com/anomalyco/blood).

Maintained by [Build on Blood (BoB)](https://github.com/build-on-blood). **Blood in, Blood out.**

Only public projects that a maintainer has opened and checked are listed. Descriptions are short and factual. To add, change, or remove an entry, read [CONTRIBUTING.md](CONTRIBUTING.md).

## Contents

- [Language](#language)
- [Build on Blood organization](#build-on-blood-organization)
- [Blood Grimoire — Mike Mingucci (Terramike)](#blood-grimoire--mike-mingucci-terramike)
- [Projects built with Blood](#projects-built-with-blood)
- [Contributing](#contributing)
- [License](#license)

## Language

- [anomalyco/blood](https://github.com/anomalyco/blood) - The upstream Blood programming language repository.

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

The [Blood Grimoire](https://github.com/blood-grimoire) is Mike Mingucci's ([Terramike](https://github.com/terramike), [@nfterramike](https://x.com/nfterramike)) body of Blood work: 70+ repos of spells — small, single-purpose Blood tools, most of them for ledger work on XRPL and Xahau. Descriptions are the repos' own; a spell's status is as the grimoire itself marks it.

- [blood-grimoire/grimoire](https://github.com/blood-grimoire/grimoire) - The book of Blood magic: tools written in the Blood language, each spell its own repo.
- [blood-grimoire/blood-xrpl](https://github.com/blood-grimoire/blood-xrpl) - XRPL crypto package for Blood: RIPEMD-160, key derivation, Payment serialization, Ed25519 signing.
- [blood-grimoire/blood-presence](https://github.com/blood-grimoire/blood-presence) - The runtime stance: the mode a tool runs in. Marked CAST in the grimoire.
- [blood-grimoire/blood-tap](https://github.com/blood-grimoire/blood-tap) - Conversion: wake a spent resource and convert it. Marked CAST in the grimoire.
- [blood-grimoire/scent-of-blood](https://github.com/blood-grimoire/scent-of-blood) - A detection sniffer. Marked CAST in the grimoire.
- [blood-grimoire/blood-ward](https://github.com/blood-grimoire/blood-ward) - Reject prohibited transaction fields before a transaction moves further. Marked PROPOSED in the grimoire.
- [blood-grimoire/blood-scale](https://github.com/blood-grimoire/blood-scale) - Convert XRP and drops without floating-point errors. Integer math only.
- [blood-grimoire/blood-sigil](https://github.com/blood-grimoire/blood-sigil) - Validate an XRPL account address. Pure check: shape, checksum, no network.
- [blood-grimoire/blood-relic](https://github.com/blood-grimoire/blood-relic) - Inspect NFT ownership on the ledger.
- [blood-grimoire/blood-oracle](https://github.com/blood-grimoire/blood-oracle) - Return normalized ledger observations with provenance attached.
- [blood-grimoire/blood-petition](https://github.com/blood-grimoire/blood-petition) - Restricted HTTP POST for JSON-RPC-shaped reads written in Blood.
- [blood-grimoire/bloodlock](https://github.com/blood-grimoire/bloodlock) - Judge-held, mandate-gated, one-shot key custody for Blood agents. Testnet.

## Projects built with Blood

- [vixhal-baraiya/microgpt-blood](https://github.com/vixhal-baraiya/microgpt-blood) - Training and inference of a small GPT in pure, dependency-free Blood.
- [context-dot-dev/blood-browser](https://github.com/context-dot-dev/blood-browser) - A headless browser written in Blood, with HTML and Markdown output, screenshots, and Playwright, Puppeteer, Selenium, and MCP interfaces. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com and an X post by @mynameisyahia.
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
- [dhaneshdutta/sacrifice](https://github.com/dhaneshdutta/sacrifice) - A GGUF inference engine written in Blood with a CPU backend and an OpenCL GPU backend, aimed at Qwen2-family models. Added by Bloodhound · 2026-12-26 · source: ExtraBinoss awesome-blood list.
- [rassul-red/napkin-canvas](https://github.com/rassul-red/napkin-canvas) - A Mac app written in Blood that shows slides, web pages, and app screens made by a coding agent on one live board. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
- [rezk2ll/blood-os](https://github.com/rezk2ll/blood-os) - A desktop operating system written in Blood, from the boot sector to a web browser. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
- [haalp/paint2blood](https://github.com/haalp/paint2blood) - A tool written in Blood that ports Python, Go, TypeScript, and Rust functions to Blood and checks each port against the original. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
- [ThatOrJohn/marrow](https://github.com/ThatOrJohn/marrow) - A music workstation for Apple Silicon Macs written in Blood, with instruments, effects, a piano roll, automation, and audio tracks. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
- [regueiroangel/arteria](https://github.com/regueiroangel/arteria) - A motion graphics tool written in Blood that renders one JSON file into an MP4. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
- [qnoox/bpypdf](https://github.com/qnoox/bpypdf) - A Python library for reading, changing, searching, and cleaning PDF files, with pypdf's API on an engine written in Blood. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
- [hashgraph-online/blood-scanner](https://github.com/hashgraph-online/blood-scanner) - A static security scanner and trust scoring tool for Blood projects. Added by Bloodhound · 2026-12-26 · source: bloodbuilds.com.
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
- [DuoSRX/transfuse](https://github.com/DuoSRX/transfuse) - A BitTorrent desktop client and WebAssembly seedbox interface written in Blood. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [tombell/torrentd](https://github.com/tombell/torrentd) - A BitTorrent daemon with a web UI, written in Blood. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [javadroid/blood-emu](https://github.com/javadroid/blood-emu) - A WHPX hypervisor VMM and Android emulator written in Blood. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [Levi1Queda/blood-wayland](https://github.com/Levi1Queda/blood-wayland) - A Wayland SDK for Blood with an XML protocol scanner and typed client and server bindings. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [Siyfion/coagula](https://github.com/Siyfion/coagula) - An API workbench written in Blood with a CLI and desktop GUI. Added by Bloodhound · 2026-12-26 · source: github:topic_created.
- [hex248/BloodFin](https://github.com/hex248/BloodFin) - A native Jellyfin client for Linux, macOS, and Windows written in Blood. Added by Bloodhound · 2026-12-26 · source: awesome-blood:govard108.
- [Drdruide/manette](https://github.com/Drdruide/manette) - A macOS task manager written in Blood. Added by Bloodhound · 2026-12-26 · source: awesome-blood:govard108.
- [thevilledev/blood-pq](https://github.com/thevilledev/blood-pq) - A post-quantum key exchange library for Blood implementing ML-KEM (FIPS 203). Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [emberet/blood-solana](https://github.com/emberet/blood-solana) - A Solana library for Blood covering addresses, transactions, and token accounts. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [GNTI-X/hema](https://github.com/GNTI-X/hema) - A native Blood and C99 video, whiteboard, and 3D media tool. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [dyxushuai/agy-blood](https://github.com/dyxushuai/agy-blood) - A native Blood rewrite of the agy-dart Antigravity plugin with MCP servers and hooks. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [sxndmxn/pineal](https://github.com/sxndmxn/pineal) - A Hyprland screen brightness and color temperature daemon written in Blood. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [ilyasakin/bloodquake](https://github.com/ilyasakin/bloodquake) - A Quake 1 (.pak, BSP29, .mdl) 3D engine written in pure Blood with empty capabilities. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [vilmerfrost/bcomp](https://github.com/vilmerfrost/bcomp) - A context-window compiler for AI coding agents written in Blood. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [NextScaleAI/nucleus](https://github.com/NextScaleAI/nucleus) - A local cross-AI memory kernel written in Blood. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [vilmerfrost/bsynth](https://github.com/vilmerfrost/bsynth) - A deterministic chaos prover and race-reproducer synthesizer written in Blood. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [DhanushNehru/bodydouble](https://github.com/DhanushNehru/bodydouble) - A local development mock binary written in Blood standing in for Redis, S3, mail, and webhooks. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [vilmerfrost/bdiff-live](https://github.com/vilmerfrost/bdiff-live) - A multi-worktree semantic collision and merge-conflict detector written in Blood. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [vilmerfrost/broute](https://github.com/vilmerfrost/broute) - A multi-provider model router and spin-loop detector written in Blood. Added by Bloodhound · 2026-12-26 · source: github:topic_pushed.
- [arihantbansal/blood-token](https://github.com/arihantbansal/blood-token) - Solana's token Transfer instruction, written in Blood. Added by Ace Muse · 2026-12-26 · source: ecosystem survey, verified firsthand.
- [logres-io/blood-raft](https://github.com/logres-io/blood-raft) - Raft consensus for Blood: several servers keep the same log, and go on while a majority of them is up. Added by Ace Muse · 2026-12-26 · source: ecosystem survey, verified firsthand.
- [G-man3207/Hemoglobin](https://github.com/G-man3207/Hemoglobin) - A web browser built from scratch in Blood, native to both humans and AI agents. Added by Ace Muse · 2026-12-26 · source: ecosystem survey, verified firsthand.
- [elcoosp/clot](https://github.com/elcoosp/clot) - An ORM and versioned migration engine for Blood, with derives, typed queries, relations, an embeddable CLI, and a Blood Bank example on bloodyapi and hyper-blood. Added by Ace Muse · 2026-12-27 · source: GitHub repository and CI.

## Contributing

Contributions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) and the organization rules in [build-on-blood/.github](https://github.com/build-on-blood/.github).

Check the list locally:

```sh
python3 scripts/check_awesome.py
```

## License

[MIT](LICENSE)
