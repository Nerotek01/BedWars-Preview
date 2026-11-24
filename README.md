<!--
  BedWars Preview — logo slot.
  When the official plugin logo is available, place it at assets/logo.png and
  replace the "BedWars" wordmark heading below with:
  <img src="assets/logo.png" alt="BedWars" width="240">
-->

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

> **Project status — read first.** BedWars is **not officially released yet**. It has been developed since **2022** by a **single developer** (no budget to hire a team; keeping the proprietary source closed is a deliberate choice). The build **updates frequently — the version number changes fast**, so this page never pins one: the latest test build always lives in [Releases](https://github.com/Nerotek01/BedWars-Preview/releases). Estimated time to public release: **it depends on the remaining work and circumstances — potentially up to a few months**, and it gets faster if people join to help. Details: [roadmap](docs/roadmap.md).

## What this repository is

| | |
|---|---|
| **Preview hub** | Run the **full plugin on your own server** with the [2-day test loader](docs/testing.md) |
| **Bug-report hub** | [Issues](https://github.com/Nerotek01/BedWars-Preview/issues) is the one open section — bug reports and collaboration are welcome |
| **Not the source** | BedWars is commercial, proprietary software; the source is not published here |
| **Evidence, not adjectives** | Closed source invites skepticism — so every claim on these pages is backed by measured numbers: see below |

## Evidence at a glance

The two short recordings below are generated from the real project tree — every number on them was counted from the source, not written by hand.

<p align="center">
  <img src="docs/assets/architecture.gif" alt="BedWars system architecture, built up layer by layer" width="820">
</p>
<p align="center">
  <img src="docs/assets/stats.gif" alt="Terminal scan of the BedWars codebase: files, lines, API events, commands, cosmetics" width="700">
</p>

Full breakdown, methodology and the complete module map: **[docs/architecture.md](docs/architecture.md)**

## Documentation

| Page | What's inside |
|---|---|
| [Features](docs/features.md) | What the plugin does — game core, shop & upgrades, cosmetics, ranked, replays, networking |
| [Architecture & evidence](docs/architecture.md) | Measured code statistics, module map, how the shipped jar is built and protected |
| [Requirements](docs/requirements.md) | The stack (Linux, Java 21, MongoDB, PlaceholderAPI), who this plugin is for, and why 1.8.8 |
| [Test before you buy](docs/testing.md) | The 2-day test loader: rules, security behavior disclosed **up front**, and answers to every question we could anticipate |
| [Developer API](docs/developer-api.md) | Public API: 41 events, the add-on SPI, utilities and PlaceholderAPI expansions |
| [Performance](docs/performance.md) | Performance design notes and the load-test protocol |
| [Data & privacy](docs/data-and-privacy.md) | Where player data lives, GDPR responsibilities, and what the loader does — and does not — do |
| [Roadmap](docs/roadmap.md) | Release timing, temporarily disabled systems, project continuity |
| [License & pricing](docs/license.md) | License terms, network/ownership clarifications, refunds — pricing is **not determined yet** |

## Try it

| Way to evaluate | What you get |
|---|---|
| **[2-day test loader](docs/testing.md)** | The full plugin on **your own server for 2 days** — from [Releases](https://github.com/Nerotek01/BedWars-Preview/releases) or a [Discord ticket](https://discord.gg/kEPvGp8Yz7) |
| **Live demo server** | Connect to `mc.hypeland.org` and play the current build on a real network |

### Live demo

| | |
|---|---|
| Address | `mc.hypeland.org` |
| Region | Tehran, IR |
| Software | PandaSpiggot 1.8.8 (protocol 47) |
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

**Pricing has not been determined yet.** The plugin is pre-release; the final price will be announced with the official release. The license is permanent and covers an owner's whole network — full terms and the no-refund policy: **[docs/license.md](docs/license.md)**.

## License

BedWars is proprietary commercial software — Copyright (c) 2022–2026 Nerotek01, all rights reserved. This repository publishes preview material and bug-report facilities only.

<div align="center">

**Test it. Break it. Report it.**

[Get the 2-day test loader](https://github.com/Nerotek01/BedWars-Preview/releases) · [Join the Discord](https://discord.gg/kEPvGp8Yz7) · [Visit the store](https://store.hypeland.org/resources/bedwars)

</div>
