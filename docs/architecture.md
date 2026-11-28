# Architecture

BedWars is closed-source commercial software. This page describes **how the plugin is engineered** and **how the shipped jar is built and protected**, conceptually, without internal measurements. The scale question is answered a different way: the [complete game documentation](gameplay/README.md) documents every mechanic, command, permission and placeholder the product ships, that surface is the evidence.

## The engineering shape

The plugin is built as a small set of cooperating layers, each with one responsibility:

| Layer | Responsibility |
|---|---|
| **Game engine** | Arena lifecycle (waiting → starting → playing → restarting), teams, beds, generators, sudden death, the state machine behind every match |
| **Add-on layer** | The feature systems (ranked, replays, cosmetics, parties, quests, leaderboards, world borders, and the rest), each a self-contained add-on with its own configuration, switchable per arena group |
| **Public API** | The developer contract: 40 Bukkit events, the add-on SPI, custom commands, and utilities, the same surface third-party developers build against |
| **Platform adapters** | The 1.8.8-specific NMS layer isolated in one place, entity handling, chunk pinning, sidebar internals, so the game engine stays version-neutral |
| **World engine** | The native `.bw` world format: zstd-compressed worlds, an Anvil importer, its own world store and locking, no external world plugins needed |
| **Runtime services** | MongoDB (required) and optional Redis, every write off the main thread, cross-server state when you run a network |
| **Protection pipeline** | The build-time pipeline that seals the shipped jar, below |

Two deployment modes, one jar: `MULTIARENA` (lobby plus every arena on one server) and `BUNGEE` (the plugin's LOBBY role is the network proxy, clickable chat arena browser, cross-server rejoin tickets, network-wide `/spectate`, one-click party moves).

## The module map

The codebase is built as a small set of Gradle modules, one responsibility each:

| Module | Role |
|---|---|
| `bedwars_api` | The public developer API: events, interfaces, the add-on SPI |
| `bedwars_plugin` | The implementation: game engine, add-ons, commands, storage |
| `versionsupport_common` | Version-neutral platform abstractions |
| `versionsupport_1_8_R3` | The 1.8.8 NMS adapter |
| `sidebar_base` | Sidebar abstraction |
| `sidebar_v1_8_R3` | The 1.8.8 sidebar implementation |
| `worldmanager` | The native `.bw` world engine: store, locking, Anvil import |
| `resetadapter_world` | The world restore adapter between the engine and the arenas |

Third-party developers compile against `bedwars_api` only; the API module ships with every distribution.

## How the shipped jar is built and protected

Stated plainly, because a buyer deserves the full picture **before** paying:

1. The plugin classes are compiled normally, then packed into an **AES-GCM encrypted vault** inside the jar, bound cryptographically (SHA-256) to a per-build license.
2. The only bytecode that exists in the clear is a small runtime loader. On boot it decrypts the vault **in memory**, defines the classes, registers them with Bukkit and forwards the entire plugin lifecycle.
3. **Nothing proprietary exists as bytecode until the license and integrity checks pass.** Control flow is additionally obfuscated (build-time rewriting).
4. **The loader makes zero network calls.** There is no licensing server, no phone-home, no telemetry, validation is entirely local cryptography. (Verified: the loader module contains no URL/Socket/HTTP code.)
5. Tampering: the vault is integrity-checked (HMAC). A cryptographic proof of post-distribution modification triggers the tamper response, the local installation is wiped with random bytes and the license is permanently revoked. The rules around this are documented in [testing](testing.md) and [license](license.md); they are enforced only on verified tampering, never on crashes or honest bug reports.

## Why closed source?

The source is the product. Unprotected distribution of a large proprietary codebase ends exactly one way, so the protection model is local cryptography instead of an always-online DRM, which is also why the loader never phones home. What the public gets instead of source: the [game documentation](gameplay/README.md), the [developer API](developer-api.md), the [2-day test loader](testing.md) and the live demo server, the whole product, verifiable without the source.
