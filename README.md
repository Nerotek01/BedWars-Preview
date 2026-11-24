<div align="center">

# BedWars

**Competitive BedWars for Minecraft 1.8.8 — Spigot · Paper · PandaSpigot**

[![Status](https://img.shields.io/badge/status-pre--release-blue)](docs/roadmap.md)
[![Minecraft](https://img.shields.io/badge/Minecraft-1.8.8-62b472)](docs/requirements.md)
[![Server](https://img.shields.io/badge/Spigot%20%C2%B7%20Paper%20%C2%B7%20PandaSpigot-supported-2ea44f)](docs/requirements.md)
[![Java](https://img.shields.io/badge/Java-21%2B-f89820)](docs/requirements.md)
[![Issues](https://img.shields.io/badge/bug%20reports-open-58a6ff)](.github/ISSUE_TEMPLATE/bug_report.yml)
&nbsp;
[![Discord](https://img.shields.io/badge/Discord-5865F2?style=flat-square&logo=discord&logoColor=white)](https://discord.gg/kEPvGp8Yz7)
[![Demo](https://img.shields.io/badge/demo-mc.hypeland.org-62b472?style=flat-square)](#live-demo)
[![Docs](https://img.shields.io/badge/docs-index-8b949e?style=flat-square)](#documentation)

</div>

---

> **Project status — read first.** BedWars is **not officially released yet** — there is **no stable release**: every build published here and on the store is a development build, and the version number moves fast. It is, however, **fully usable in production today**, with **no known medium-severity bugs** (rough edges are expected only in BUNGEE mode — see below). It has been developed since **2022** by a **single developer** (no budget to hire a team; keeping the proprietary source closed is a deliberate choice). The build **updates frequently — the version number changes fast** — and updates are **not tracked here**: this repository keeps one fixed preview release ([Releases](https://github.com/Nerotek01/BedWars-Preview/releases)), while every update, fix and announcement is published in the **#changelog** channel of the [official Discord](https://discord.gg/kEPvGp8Yz7). Estimated time to public release: **it depends on the remaining work and circumstances — potentially up to a few months**, and it gets faster if people join to help. Details: [roadmap](docs/roadmap.md).
>
> **BUNGEE mode is still under active development** — hitting rough edges there is normal and expected. If you run into a Bungee bug, please report it and bear with us; **MULTIARENA** is the stable, battle-tested setup today.

## What this repository is

| | |
|---|---|
| **Preview hub** | Run the **full plugin on your own server** with the [2-day test loader](docs/testing.md) |
| **Bug-report hub** | [Issues](https://github.com/Nerotek01/BedWars-Preview/issues) is the one open section — bug reports and collaboration are welcome |
| **Not the source** | BedWars is commercial, proprietary software; the source is not published here |
| **Complete game documentation** | Every mechanic, command, permission and placeholder documented — see [docs/gameplay](docs/gameplay/README.md) |

## The intro film

What buying BedWars means: a serious, engineered product — one engineer, **258,586 lines of Java across 1,026 source files** (counted on the current build, 2026-11-24), written line by line since 2022. A 75-second narrated look at the project behind the plugin:

[![The BedWars intro film — press play](docs/assets/intro-poster.png)](https://github.com/Nerotek01/BedWars-Preview/releases/download/v1.0.0/bedwars-intro.mp4)

*(Click the frame to load the full 1080p film with narration — logo, the real IntelliJ workspace with a live debugging session (a slow generator tick deleted and rebuilt on the worker pool, and the force-join visibility bug fixed), the measured numbers, the feature set. It is also attached to the [preview release](https://github.com/Nerotek01/BedWars-Preview/releases/tag/v1.0.0) and lives in this repository at [docs/assets/bedwars-intro.mp4](docs/assets/bedwars-intro.mp4).)*

## Documentation

| Page | What's inside |
|---|---|
| **[Gameplay — the complete game documentation](docs/gameplay/README.md)** | **Everything about BedWars as a game:** [match flow & rules](docs/gameplay/match-flow.md), [generators & shop](docs/gameplay/generators-and-shop.md), [team upgrades & traps](docs/gameplay/team-upgrades.md), [player systems](docs/gameplay/player-systems.md), [commands & permissions](docs/gameplay/commands-and-permissions.md), [placeholders](docs/gameplay/placeholders.md), [configuration map](docs/gameplay/configuration.md) |
| [Features](docs/features.md) | What the plugin does — the system map behind the gameplay pages |
| [Architecture](docs/architecture.md) | How the plugin is engineered, and how the shipped jar is built and protected |
| [Requirements](docs/requirements.md) | The stack (Linux, Java 21, MongoDB, PlaceholderAPI), who this plugin is for, why 1.8.8 — and the anti-cheat/exploit posture |
| [Test before you buy](docs/testing.md) | The 2-day test loader: rules, security behavior disclosed **up front**, and answers to every question we could anticipate |
| [Developer API](docs/developer-api.md) | Public API: 41 events, the add-on SPI, utilities and PlaceholderAPI expansions |
| [Performance](docs/performance.md) | Performance design notes and the load-test protocol |
| [Data & privacy](docs/data-and-privacy.md) | Where player data lives, GDPR responsibilities, and what the loader does — and does not — do |
| [Roadmap](docs/roadmap.md) | Release timing, temporarily disabled systems, project continuity |
| [License & pricing](docs/license.md) | License terms, network/ownership clarifications, refunds — pricing is **not determined yet** |

## Try it

| Way to evaluate | What you get |
|---|---|
| **[2-day test loader](docs/testing.md)** | The full plugin on **your own server for 2 days** — issued personally through a [Discord ticket](https://discord.gg/kEPvGp8Yz7) |
| **Live demo server** | Connect to `mc.hypeland.org` and play the current build on a real network |

### Live demo

| | |
|---|---|
| Address | `mc.hypeland.org` |
| Region | Tehran, IR |
| Software | PandaSpigot 1.8.8 (protocol 47) |
| Slots | 100 |
| Running | The current BedWars test build — the server MOTD carries "Latest Version" and is updated with the newest build |
| Access | No registration, no whitelist — just connect |

Verified online on 2026-11-24. Region and software facts checked against the live server status.

## Bug reports and collaboration

- **Found something that behaves wrong? [Please report it](https://github.com/Nerotek01/BedWars-Preview/issues).** Reports from testers directly shape the next update.
- Before you report: search existing issues, run `/bw version` and `/bw debug`, and include reproduction steps — [the template](.github/ISSUE_TEMPLATE/bug_report.yml) walks you through it.
- **Pull requests are not accepted** — this is a preview and bug-report hub, not a source mirror. Any PR is closed unreviewed ([policy](.github/PULL_REQUEST_TEMPLATE.md)).
- Purchase, license or setup questions go to a [Discord ticket](https://discord.gg/kEPvGp8Yz7).

## Pricing and license

Pricing and purchase live on the **official store** — [store.hypeland.org/resources/bedwars](https://store.hypeland.org/resources/bedwars). One payment buys a **permanent license** that covers an owner's whole network — no subscriptions, no per-server fees. This repository deliberately quotes no prices; everything binding is on the store and the official Discord. Full terms and the no-refund policy: **[docs/license.md](docs/license.md)**.

## License

BedWars is proprietary commercial software — Copyright (c) 2022–2026 Nerotek01, all rights reserved. This repository publishes preview material and bug-report facilities only.

<div align="center">

**Test it. Break it. Report it.**

[Follow the updates — Discord #changelog](https://discord.gg/kEPvGp8Yz7) · [Get the 2-day test loader](docs/testing.md) · [Visit the store](https://store.hypeland.org/resources/bedwars)

</div>
