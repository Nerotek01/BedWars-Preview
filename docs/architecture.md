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

1. The plugin classes are compiled normally, then packed into an **AES-GCM encrypted payload** bound cryptographically (SHA-256/HMAC) to the build.
2. The only bytecode that exists in the clear is a small runtime licensing loader. On boot it **enrolls the machine with the licensing backend** (a hardware fingerprint identifies the machine), receives the encrypted plugin core, decrypts and defines the classes **in memory**, registers them with Bukkit and forwards the entire plugin lifecycle. On Linux the decrypted core is held through `memfd_create`, so the payload never touches disk; on Windows hosts the loader falls back to a hidden owner-only temp file that is shredded on release.
3. **Nothing proprietary exists as bytecode on your disk at any point.** Control flow is additionally obfuscated (build-time rewriting).
4. **The loader talks to the licensing backend, and to nothing else.** Enrollment, encrypted payload delivery and periodic session heartbeats are the whole of it: no gameplay data, no player data, no configs, no telemetry ever leave the server (the complete outbound list is in [data-and-privacy](data-and-privacy.md)). If the backend cannot be reached, the plugin runs through an offline grace window; enforcement activates only if the backend is still unreachable when the grace expires.
5. Tampering: the delivered payload is integrity-checked (HMAC). A cryptographic proof of post-distribution modification triggers the tamper response, the local installation is wiped with random bytes and the license is permanently revoked; confirmed piracy additionally blacklists the machine by IP and hardware fingerprint on the backend. The rules around this are documented in [testing](testing.md) and [license](license.md); they are enforced only on verified tampering, never on crashes or honest bug reports.

## Why closed source?

The source is the product. Unprotected distribution of a large proprietary codebase ends exactly one way, so the protection model is a licensing backend that delivers the encrypted core per machine, with enforcement pointed at mass piracy rather than at honest customers. What the public gets instead of source: the [game documentation](gameplay/README.md), the [developer API](developer-api.md), the [2-day test loader](testing.md) and the live demo server, the whole product, verifiable without the source.
