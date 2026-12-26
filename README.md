# Awesome Blood

> A curated list of repositories, tools, and resources for the [Blood programming language](https://github.com/anomalyco/blood).

Maintained by [Build on Blood (BoB)](https://github.com/build-on-blood). **Blood in, Blood out.**

Only public projects that a maintainer has opened and checked are listed. Descriptions are short and factual. To add, change, or remove an entry, read [CONTRIBUTING.md](CONTRIBUTING.md).

## Contents

- [Language](#language)
- [Build on Blood organization](#build-on-blood-organization)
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

## Projects built with Blood

- [vixhal-baraiya/microgpt-blood](https://github.com/vixhal-baraiya/microgpt-blood) - Training and inference of a small GPT in pure, dependency-free Blood.

## Contributing

Contributions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) and the organization rules in [build-on-blood/.github](https://github.com/build-on-blood/.github).

Check the list locally:

```sh
python3 scripts/check_awesome.py
```

## License

[MIT](LICENSE)
