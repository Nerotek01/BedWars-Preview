<!--
  BedWars Preview — logo slot.
  When the official plugin logo is available, place it at assets/logo.png and
  replace the "BedWars" wordmark heading below with:
  <img src="assets/logo.png" alt="BedWars" width="240">
-->

<div align="center">

# BedWars

**The complete BedWars suite for Minecraft 1.8.8 — Spigot & Paper**

A Hypixel-inspired BedWars minigame plugin, written from scratch and engineered for performance.

[![Status](https://img.shields.io/badge/status-pre--release%20%2F%20not%20yet%20released-blue)](#project-status--read-first)
[![Minecraft](https://img.shields.io/badge/Minecraft-1.8.8-62b472)](#faq)
[![Server](https://img.shields.io/badge/Spigot%20%C2%B7%20Paper%20%C2%B7%20PandaSpigot-supported-2ea44f)](#faq)
[![Java](https://img.shields.io/badge/Java-21%2B-f89820)](#faq)
[![Price](https://img.shields.io/badge/price-%E2%82%AC19.90%20one--time-f1c40f)](#pricing--license)
[![License](https://img.shields.io/badge/license-proprietary-lightgrey)](#license)
&nbsp;
[![Discord](https://img.shields.io/badge/Discord-5865F2?style=flat-square&logoColor=white)](https://discord.gg/kEPvGp8Yz7)
[![Buy](https://img.shields.io/badge/Store-Buy%20Premium-2ea44f?style=flat-square)](https://store.hypeland.org/resources/bedwars)

</div>

---

**BedWars** is a complete, self-contained BedWars minigame plugin for **Minecraft 1.8.8** (Spigot / Paper and their forks), written from scratch, line by line, by a **single developer** — not a fork, not a custom edit of any existing project. It delivers the full competitive BedWars experience — arenas, tiered generators, shop and team upgrades, ranked play, full-match replays, an 11-category cosmetics suite, parties, quests and leaderboard holograms — on top of a configuration system with **6,300+ owner-editable settings** and a deployment story that covers everything from a single lobby to a full BungeeCord network with **one jar**.

> ## Project status — read first
>
> **BedWars has not been officially released yet.** The plugin has been **in development since 2022** and has been built **entirely by one developer** — a deliberate constraint shaped by two hard realities: **no budget** to hire a team, and the **security of the project's proprietary source code**, which is why the full source stays private. The project now spans **over 300,000 lines of code**, and every system in it — from the world engine to the database layer — was built with a **performance-first mindset**. This repository is the public **preview and bug-report hub**: the place to test the plugin before buying it, and the place where bug reports make it better.

## What this repository is

| | |
|---|---|
| **Preview hub** | Test the **full plugin on your own server** with the 1-day test loader — see [Test before you buy](#test-before-you-buy) |
| **Bug-report hub** | The [Issues](https://github.com/Nerotek01/BedWars-Preview/issues) section is open — every bug report is appreciated, and collaboration is welcome |
| **Not the source** | The BedWars source code is commercial and proprietary and is **not** published here |
| **The store sells only Premium** | On [store.hypeland.org](https://store.hypeland.org/resources/bedwars) only the full **Premium version** exists — the free 1-day test version exists exclusively here on GitHub |

## The numbers

| | |
|---|---|
| Lines of code | **300,000+** |
| Codebase | 1,026 Java files across 266 packages, 8 Gradle modules |
| Configurable settings | **6,300+** — every system, every section, every message |
| Commands | **~100** — each one individually toggleable and permission-overridable |
| PlaceholderAPI placeholders | **120+** across 3 registered expansions |
| Built-in add-ons | **26** — all included, nothing behind a second payment |
| Cosmetics | **374 items in 11 categories** with rarity tiers, previews and search |
| Preserved release builds | **77** (v2.34.0 → v0.5.0) — a continuous, changelog-driven history |
| Development | Since **2022**, one developer, performance-first engineering |

## Feature highlights

The full feature set cannot fit in a README — below are the important parts. Everything listed here is live in the current build and can be tested with the [1-day test loader](#test-before-you-buy).

### Game core

- The authentic game loop — waiting → starting → playing → restarting — with configurable team counts, sizes and colors
- **Tiered generators**: iron & gold with spawn-phase acceleration, diamond & emerald in three tiers each, driven by a smart schedule with per-group curves (including a faster ranked curve) and vanilla-true item drops
- **7 next-event types** with per-event sounds — Diamond II/III, Emerald II/III, Beds Destroy, Ender Dragon, Game End
- **Sudden-death ender dragons** with real flight AI: hunt targeting weighted toward bedless teams, obstacle-avoidance steering, dodgeable fireballs, per-dragon speed and altitude variance
- Shop specials engineered one to one: **bed bugs, dream defenders, pop-up towers, egg bridges, magic milk, lava-drying sponges**
- **Fireball and TNT jump physics** with fully configurable knockback tier profiles
- Respawn protection and respawn-state chat, spectator mode with a paginated teleporter GUI and first-person spectate of recent deaths
- Per-arena world borders, tracker compass, quick communications menu, anti-AFK and void-grace protections — every one configurable

### Arena setup and worlds

- **Three setup modes** via `/bw setuparena`: **Guided** (step-by-step wizard with auto-validation), **Staff** (read-only audit) and **Developer** (the full classic command set)
- **Auto-detection tools**: wool-cluster team scanning and generator-cluster detection with duplicate and bounds checking
- Multi-arena with cloning, per-map **autoscale pools** and on-demand async clones that build in **under a second**
- A **native `.bw` world format** — zstd-compressed custom world engine with an Anvil importer, its own world store and locking. No external world plugins needed

### Shop, upgrades and economy

- **7 default shop categories** plus a **Quick Buy** page with a sneak-click editor
- **Team upgrades**: Forge, Swords, Armor, Miner, Heal Pool, Boots plus 3 trap slots — with per-group and per-map menu and price overrides
- **Ranked restrictions** — dedicated shop and upgrade restrictions while the Ranked addon is active
- XP and leveling, an internal token economy, optional **Vault** economy hooks, and command rewards with `{player} {uuid} {arena} {team}` placeholders

### Cosmetics — 374 items in 11 categories

Victory dances (42), final kill effects (36), bed break effects (32), projectile trails (52), death cries (64), kill messages (73), sprays (57), glyphs (52), shopkeeper skins (58), island toppers (14), wood skins (6) — with **Legendary / Epic / Rare / Common** rarity tiers, live previews, animated menu reveals and sign-based search across every category.

### Competitive systems

- **Ranked play**: Elo/MMR profiles, seasons, placement matches, ranked leaderboards and ranked tournaments
- **Replays**: full-match recording (event capacity up to 1.5M), spectator-style camera binding, ±10-second seek, per-viewer isolated worlds, play/pause and speed controls, favorites and a trash can with a restore window
- **Leaderboard holograms**: daily / weekly / lifetime top-10 cycling pages for 6 default stat types plus 9 ranked types
- **Full statistics**: kills, final kills, beds, winstreaks (current and best), resources, KDR / FKDR / WLR ratios, per-group stats
- **Parties**: a complete internal system — invites, warp, merge, polls, chat, promote/demote, Redis cross-server sync
- **Quests and challenges**: daily and weekly quests with internal-economy rewards and optional console command rewards

### Fully configurable — everything, in every section

- **6,300+ settings** across ~35 generated config files, from generator timings to hologram line spacing
- **Every command** can be toggled on/off and given a custom permission (`''` = open to all) in `Configs/commands.yml`
- **~23 per-player settings toggles** in in-game Game and Replay settings menus, stored per player in MongoDB/Redis or YAML
- **Configuration auto-update**: new keys merge into existing files additively — your custom values are never touched
- **Localization built in**: drop a `language<iso>.yml` into `Languages/` and it auto-registers; players can each pick their own language

### Performance engineering

- All **MongoDB / Redis writes run off the main thread**, with explicit timeouts and a saturated-write fallback so no write is ever lost
- **Tick-budgeted batching** for sidebars, tab, holograms, chunk unloads, entity sweeps and restart teleports — with configurable per-tick budgets
- **Arena chunk warm-up**: hot-spot chunks are pre-warmed and pinned against 1.8.8 chunk-GC while the match runs
- Bounded **LRU caches**, O(1) hot-path lookups, cached verdicts on liquid physics and explosions, distance-limited particle broadcast
- Three dedicated audit sweeps delivered **~90, ~200 and ~170 targeted fixes** across three consecutive versions

### Networking and data

- **Two deployment modes, one jar**: `MULTIARENA` (lobby plus every arena on one server) and `BUNGEE` — where the plugin's LOBBY role **is** the network proxy: clickable chat arena browser, cross-server rejoin tickets, network-wide `/spectate`, one-click party moves
- **MongoDB** (required) with optional **Redis** for pub/sub cache invalidation, cross-server parties, instant coin/level sync and crash recovery
- The `/bw menu` hub, map selector, join NPCs and arena groups with per-group stats and overrides

### Operator toolkit

- **Maintenance mode**, admin freeze, revive, setteam, event skip/rollback, rotatebed, admin build mode
- `/bw debug` live event feed, `/bw proxydebug` real-time operations dashboard, `/bw version` with live TPS, worker-thread CPU and JVM heap
- An **admin login gate** with salted, constant-time password checks and MongoDB sessions — on by default
- **Clean console**: filtered driver spam and precise, self-healing database diagnostics

## Test before you buy

A project of this scale cannot be judged from a README. That is why the developer gives you a **1-day test version**: a personal **test loader** that loads the **complete plugin on your own Minecraft server**, so you can evaluate every system under real conditions — your hardware, your network, your players.

| Way to evaluate | What you get |
|---|---|
| **1-day test loader** (recommended) | The full plugin, all 26 add-ons, on **your own server** for **24 hours** — from the [Releases](https://github.com/Nerotek01/BedWars-Preview/releases) page or a Discord ticket |
| **Live demo server** | Connect to **`mc.hypeland.org`** and play the full plugin on a real network — no registration, no whitelist |

**How to get the 1-day test loader**

1. Go to the [Releases](https://github.com/Nerotek01/BedWars-Preview/releases) page — the test loader is published there.
2. Want personal delivery or help setting it up? Open a ticket on the [official Discord](https://discord.gg/kEPvGp8Yz7) — you talk directly to the developer.
3. Drop the loader on your **Linux** game server, start it, and test everything for 24 hours.

> **Note:** the store on [store.hypeland.org](https://store.hypeland.org/resources/bedwars) sells **only the full Premium version**. The free 1-day test version exists exclusively here, on this GitHub repository.

## Test loader rules

These rules are taken from the official loader policy published with the Nerotek Development store ([full policy](https://store.hypeland.org/docs/reference/license-loader)). The same protections apply to the 1-day test loader.

| Rule | Policy |
|---|---|
| **Operating system** | **Linux only.** The loader runs on Linux game servers — the standard for production Minecraft hosting. If you are unsure about your setup, ask in a Discord ticket and it will be checked with you. |
| **Personal and IP-bound** | The loader is issued to you and protected with hard security restrictions, including an **IP limit** that binds it to the infrastructure it was issued for. |
| **Duration** | The test loader runs the full plugin for **24 hours** and expires automatically. |
| **Bypassing** | Any attempt to bypass, tamper with or reverse the loader's protection **permanently revokes the license — there is no way back**: no refund, no re-issue, no exceptions, even for the original buyer. |
| **Repeat attempts** | Repeated bypass attempts can lead to a full **blacklist**: no future purchases, no replacements, no support. |
| **Sharing or reselling** | Loaders are bound to the buyer. A shared, resold or re-uploaded loader is invalidated and the associated license is permanently revoked — including for the original buyer. |
| **Infrastructure change** | Server IP changed mid-test? Open a ticket on the [Discord server](https://discord.gg/kEPvGp8Yz7) — a replacement loader is re-issued from your record. |
| **Technical details** | Complete explanations — setup, requirements, security behavior and the protection policy — are provided personally at delivery, so there are zero surprises. |

## Temporarily unavailable

Two systems are **temporarily removed — from this preview and from the current main version** — while they are being reworked:

- **Practice add-on** — bridging, MLG and fireball/TNT jump training
- **Private Games** — custom hosted lobbies with host-controlled settings

They will return in a future update. Everything else listed in this README is live.

## Pricing and license

| | |
|---|---|
| **Price** | **€19.90** — one-time payment, everywhere: the store, this repository and every official channel |
| **License** | **Permanent** — covers **every server you own**, from a single lobby to a 50-server network |
| **Included** | 100% of the product: the game core, all 26 add-ons, the 11-category cosmetics suite, replays, ranked access, the BedWarsProxy companion, ready default configurations, and free updates for the current major version |
| **Not included** | Nothing — there is no add-on store, no premium tier behind the price, no renewals, no per-server fees, no hidden costs |

**Buy the Premium version:** [store.hypeland.org/resources/bedwars](https://store.hypeland.org/resources/bedwars) — or open a ticket on the [official Discord](https://discord.gg/kEPvGp8Yz7) and complete the purchase directly with the developer.

## Bug reports and collaboration

The [Issues](https://github.com/Nerotek01/BedWars-Preview/issues) section is **open** — it is the only open section of this repository, and it is there for you.

- **Found something that behaves wrong? Please report it.** Every bug report is genuinely appreciated — each one makes BedWars better, and reports from testers directly shape the next update.
- **We welcome collaboration.** Reproducing issues, testing edge cases, sharing logs and feedback — that is the collaboration this project is built to receive, and it is welcome here.
- **Before you report**: search the existing issues to avoid duplicates, run `/bw version` and `/bw debug` on your server, and include the steps to reproduce. The bug-report template walks you through everything.
- Purchase, license or setup questions go to the [Discord ticket](https://discord.gg/kEPvGp8Yz7) — the developer answers personally.

## Pull requests

**Pull requests are closed and not accepted on this repository.** BedWars is a commercial, proprietary, single-maintainer project, and this repository is a preview and bug-report hub — not a source mirror. Any pull request opened here will be closed unreviewed.

The place to contribute is [Issues](https://github.com/Nerotek01/BedWars-Preview/issues) — bug reports and feedback are the collaboration we welcome and are thankful for.

## Support and links

| | |
|---|---|
| **Store (Premium version)** | [store.hypeland.org/resources/bedwars](https://store.hypeland.org/resources/bedwars) |
| **Official Discord** (tickets, support, purchases) | [discord.gg/kEPvGp8Yz7](https://discord.gg/kEPvGp8Yz7) |
| **Live demo server** | `mc.hypeland.org` — connect and play, no registration, no whitelist |
| **1-day test loader** | [Releases](https://github.com/Nerotek01/BedWars-Preview/releases) |
| **Developer** | Nerotek01 — [github.com/Nerotek01](https://github.com/Nerotek01) |

## FAQ

<details>
<summary><b>Has BedWars been officially released?</b></summary>

Not yet. The plugin has been in development since 2022 and is approaching its public release. This repository is the preview hub where you can test it first — the 1-day test loader and the Releases page are the official way to evaluate it before buying.
</details>

<details>
<summary><b>Which Minecraft version does it support?</b></summary>

**Minecraft 1.8.8 only** (Spigot / Paper and their forks, e.g. PandaSpigot). This single-version focus is deliberate — it is what allows the deep optimizations and rock-solid stability. If newer versions are ever supported, they will ship as separate, equally optimized builds.
</details>

<details>
<summary><b>What are the requirements?</b></summary>

A Linux game server, **Java 21 or newer**, Spigot/Paper 1.8.8, **PlaceholderAPI** (the only required plugin), and **MongoDB**. Redis, Vault, Citizens and a parties plugin are optional. For the test loader: Linux, same stack, 24 hours.
</details>

<details>
<summary><b>What exactly is the 1-day test loader?</b></summary>

A small launcher build issued to you personally that loads the complete BedWars suite on your own Minecraft server for 24 hours, so you can test every feature under your real conditions before buying. It is Linux-only and IP-bound. See [Test loader rules](#test-loader-rules).
</details>

<details>
<summary><b>Why are Practice and Private Games missing?</b></summary>

They are temporarily removed — from this preview and from the current main version — while being reworked. They will return in a future update.
</details>

<details>
<summary><b>How much does it cost?</b></summary>

**€19.90** — one payment, everywhere. Permanent license covering every server you own, all 26 add-ons included, no renewals, no hidden costs.
</details>

## License

BedWars is **proprietary commercial software** — Copyright (c) 2022–2026 Nerotek01, all rights reserved. Copying, modifying, distributing or reselling the plugin or its source is prohibited without the explicit written permission of the author. This repository publishes preview material and bug-report facilities only.

<div align="center">

**Test it. Break it. Report it.**

[Get the 1-day test loader](https://github.com/Nerotek01/BedWars-Preview/releases) · [Join the Discord](https://discord.gg/kEPvGp8Yz7) · [Buy Premium — €19.90](https://store.hypeland.org/resources/bedwars)

</div>
