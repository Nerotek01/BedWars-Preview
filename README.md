<div align="center">

# BedWars

**Competitive BedWars for Minecraft 1.8.8, Spigot · Paper · PandaSpigot**

[![Status](https://img.shields.io/badge/status-pre--release-blue?style=flat-square)](docs/roadmap.md)
[![Minecraft](https://img.shields.io/badge/Minecraft-1.8.8-62b472?style=flat-square)](docs/requirements.md)
[![Server](https://img.shields.io/badge/Spigot%20%C2%B7%20Paper%20%C2%B7%20PandaSpigot-supported-2ea44f?style=flat-square)](docs/requirements.md)
[![Java](https://img.shields.io/badge/Java-21%2B-f89820?style=flat-square)](docs/requirements.md)
[![Issues](https://img.shields.io/badge/bug%20reports-open-58a6ff?style=flat-square)](https://github.com/Nerotek01/BedWars-Preview/issues)
[![Discord](https://img.shields.io/badge/Discord-5865F2?style=flat-square&logo=discord&logoColor=white)](https://discord.gg/scUHdBJAmY)
[![Demo](https://img.shields.io/badge/demo-mc.hypeland.org-62b472?style=flat-square)](#live-demo)
[![Docs](https://img.shields.io/badge/docs-index-8b949e?style=flat-square)](#documentation)

</div>

---

> **Project status, read first.** BedWars is **not officially released yet**, there is **no stable release**: every build published here and on the store is a development build, and the version number moves fast. It is, however, **fully usable in production today**, with **no known medium-severity bugs** (rough edges are expected only in BUNGEE mode, see below). Details: [roadmap](docs/roadmap.md).
>
> **BUNGEE mode is still under active development**, hitting rough edges there is normal and expected. If you run into a Bungee bug, please report it and bear with us; **MULTIARENA** is the stable, battle-tested setup today.

| Status | |
|---|---|
| Development stage | Pre-release, no stable version yet, every build is a development build |
| Production readiness | Fully usable in production today, no known medium-severity bugs |
| Developed | Since **2022**, by a **single developer** (no budget to hire a team; keeping the proprietary source closed is a deliberate choice) |
| Update cadence | The build updates frequently, the version number changes fast, updates are **not tracked here** |
| Where updates land | One fixed preview release in [Releases](https://github.com/Nerotek01/BedWars-Preview/releases), every update, fix and announcement in the **#changelog** channel of the [official Discord](https://discord.gg/scUHdBJAmY) |
| Current build reference | [Pinned release v1.0.0](https://github.com/Nerotek01/BedWars-Preview/releases): loader build **4.56.11**, activates payload **Bed-Wars v0.6.4** (published 2026-12-18, SHA-256 in the release notes). The loader delivers the current build line; #changelog is the running record |
| Time to public release | It depends on the remaining work and circumstances, **potentially up to a few months**, and it gets faster if people join to help |

## What this repository is

| Role | What it means |
|---|---|
| **Preview hub** | Run the **full plugin on your own server** with the [2-day test loader](docs/testing.md), downloadable from the [Releases](https://github.com/Nerotek01/BedWars-Preview/releases) section of this repository |
| **Bug-report hub** | [Issues](https://github.com/Nerotek01/BedWars-Preview/issues) is the one open section, bug reports and collaboration are welcome |
| **Not the source** | BedWars is commercial, proprietary software; the source is not published here |
| **Complete game documentation** | Every mechanic, command, permission and placeholder documented, see [docs/gameplay](docs/gameplay/README.md) |

## Documentation

| Page | What's inside |
|---|---|
| **[Gameplay, the complete game documentation](docs/gameplay/README.md)** | **Everything about BedWars as a game:** [match flow & rules](docs/gameplay/match-flow.md), [arena setup](docs/gameplay/arena-setup.md), [generators & shop](docs/gameplay/generators-and-shop.md), [team upgrades & traps](docs/gameplay/team-upgrades.md), [player systems](docs/gameplay/player-systems.md), [commands & permissions](docs/gameplay/commands-and-permissions.md), [placeholders](docs/gameplay/placeholders.md), [configuration map](docs/gameplay/configuration.md) |
| [Features](docs/features.md) | What the plugin does, the system map behind the gameplay pages |
| [Architecture](docs/architecture.md) | How the plugin is engineered, and how the shipped jar is built and protected |
| [Requirements](docs/requirements.md) | The stack (Linux or Windows 10+, Java 21, MongoDB, PlaceholderAPI), who this plugin is for, why 1.8.8, and the anti-cheat/exploit posture |
| [Test before you buy](docs/testing.md) | The 2-day test loader: rules, security behavior disclosed **up front**, and answers to every question we could anticipate |
| [Developer API](docs/developer-api.md) | Public API: 40 events, the add-on SPI, utilities and PlaceholderAPI expansions |
| [Performance](docs/performance.md) | Performance design notes and the load-test protocol |
| [Data & privacy](docs/data-and-privacy.md) | Where player data lives, GDPR responsibilities, and what the loader does, and does not, do |
| [Roadmap](docs/roadmap.md) | Release timing, temporarily disabled systems, project continuity |
| [License & pricing](docs/license.md) | License terms, what a license covers, network/ownership clarifications, refunds (pricing lives on the official store) |

## Try it

| Way to evaluate | What you get |
|---|---|
| **[2-day test loader](docs/testing.md)** | The full plugin on **your own server for 2 days**, downloadable right here from the **[Releases](https://github.com/Nerotek01/BedWars-Preview/releases)** section, no Discord ticket needed to download |
| **Live demo server** | Connect to `mc.hypeland.org` and play the current build on a real network |

### Test loader download (Releases)

The 2-day test loader is downloaded **right here, from the [Releases](https://github.com/Nerotek01/BedWars-Preview/releases) section of this repository**. No Discord ticket is required to download it.

> **If the loader is not listed in Releases:** it means the loader is currently being updated and will be added soon. Please check this Releases section again later. Only support or setup questions go to a [Discord ticket](https://discord.gg/scUHdBJAmY).

### Live demo

`mc.hypeland.org`

## Bug reports and collaboration

- **Found something that behaves wrong? [Please report it](https://github.com/Nerotek01/BedWars-Preview/issues).** Reports from testers directly shape the next update.
- Before you report: search existing issues, run `/bw version` and `/bw debug`, and include reproduction steps, [the template](.github/ISSUE_TEMPLATE/bug_report.yml) walks you through it.
- **Pull requests are not accepted**, this is a preview and bug-report hub, not a source mirror. Any PR is closed unreviewed ([policy](.github/PULL_REQUEST_TEMPLATE.md)).
- Purchase, license or setup questions go to a [Discord ticket](https://discord.gg/scUHdBJAmY).

## Pricing and license

Pricing and purchase live on the **official store**, [www.hypeland.org/resources/bedwars](https://www.hypeland.org/resources/bedwars). One payment buys a **permanent license** that covers an owner's whole network, no subscriptions, no per-server fees. This repository deliberately quotes no prices; everything binding is on the store and the official Discord. Full terms and the no-refund policy: **[docs/license.md](docs/license.md)**.

## Ranked play, the giqnt collaboration

Ranked play is native to BedWars. The **Ranked bot itself** - the hosting and the maintenance of the main Ranked bot server - is operated with our partner developer **giqnt**; that is the only piece outside Nerotek's own code.

- **Connecting the bot to your server:** join the [official Nerotek Discord](https://discord.gg/scUHdBJAmY) and contact **giqnt** - ask him to connect the Ranked bot with your Minecraft server. giqnt coordinates the bot with your server and issues your **Ranked addon activation token, free of charge**. The required steps usually complete **within a few minutes**.
- **No plugin dependency:** queues, MMR/Elo profiles, seasons, placements and ranked leaderboards are native to the plugin and need no external service. The hosted Ranked bot (the matchmaking bot pool side, over the documented gameserver protocol) is the only piece that needs the free activation token from giqnt. Nothing to buy either way, and the addon's own setup stays your `ranked.yml` work, documented on the store docs ([www.hypeland.org/docs](https://www.hypeland.org/docs)).
- **Support boundary:** problems inside the plugin (arenas, queue, MMR, seasons, `ranked.yml`) have **nothing to do with giqnt** and belong to the regular Nerotek support flow through a Discord ticket. Only the Ranked bot connection, the token system and the Discord side are giqnt's responsibility.

## License

BedWars is proprietary commercial software, Copyright (c) 2022-2026 Nerotek01, all rights reserved. This repository publishes preview material and bug-report facilities only.

<div align="center">

**Test it. Break it. Report it.**

[Follow the updates, Discord #changelog](https://discord.gg/scUHdBJAmY) · [Get the 2-day test loader from Releases](https://github.com/Nerotek01/BedWars-Preview/releases) · [Visit the store](https://www.hypeland.org/resources/bedwars)

</div>
