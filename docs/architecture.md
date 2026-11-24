# Architecture & evidence

BedWars is closed-source commercial software, and closed source invites a fair question: *"the README says the project is big — can I check that?"* This page is the answer. Every number below was **measured from the source tree** of the current build (tagged `v0.6.0`, commit `efa61acc`, 2026-11-23) — not written by hand, not rounded up for marketing.

Two rules this page follows:

1. **No adjectives, only counts.** "Large" is an adjective; `258,586` lines is a count.
2. **Methodology or it didn't happen.** Each table says what was counted and how.

<p align="center">
  <img src="assets/project-tree.gif" alt="The BedWars project tree expanding in an IDE — the real measured structure, module by module" width="820">
</p>

## The codebase, measured

| Measurement | Value | How it was counted |
|---|---|---|
| Java files | **1,026** | `find … -name '*.java'` over the tree, artifacts excluded |
| Lines of Java | **258,586** | newline count across all `.java` files |
| Packages | **268** | distinct directories containing Java files |
| Classes / interfaces / enums / records | 939 / 74 / 64 / 40 | declaration regex over every file |
| Listener classes | **200** | classes implementing Bukkit `Listener` |
| Gradle modules | **8** + Fortress loader pipeline | `modules/` + `fortress/` |
| Shipped YAML config files | **52** | default resources (`Configs/`, `Addons/`, root) |
| Configuration keys shipped | **5,674** | every YAML key line in those 52 files |
| Command toggle nodes | **146** | keys in `Configs/commands.yml` — every command and subcommand can be disabled or permission-gated |
| Add-on modules | **38** (36 enabled) | sub-packages of `arena/addons/` — Practice and Private Games are temporarily disabled |
| Cosmetic entries shipped | **374 across 11 categories** | entries in `Addons/Cosmetics/Categories/*.yml` (plus runtime-registered defaults) |
| Public API classes | **101** | `bedwars_api` module |
| Bukkit events exposed | **41** | `*Event.java` in `bedwars_api` — see [developer API](developer-api.md) |
| PlaceholderAPI identifiers | **~165 in 3 expansions** | `case`/`equals` branches in the three expansion classes |
| Demo of the day: artifacts kept | 30+ release jars | `artifacts/` (internal, not shipped) |

### Module map

| Gradle module | Files | Lines | Role |
|---|---:|---:|---|
| `bedwars_plugin` | 843 | 233,363 | The plugin itself — game engine, arena lifecycle, shop, upgrades, cosmetics, replays, ranked, commands, configuration |
| `bedwars_api` | 101 | 11,404 | The public developer API — events, utilities, add-on SPI |
| `worldmanager` | 44 | 5,413 | Native `.bw` world format: zstd-compressed worlds, Anvil importer, world store & locking |
| `versionsupport_1_8_R3` + `common` | 8 | 2,226 | Version-specific NMS layer for 1.8.8 |
| `sidebar_base` + `sidebar_v1_8_R3` | 18 | 1,964 | Sidebar / tab engine |
| `resetadapter_world` | 1 | 2,243 | World reset adapter |
| `fortress/loader` (not Gradle) | 7 | 720 | The runtime loader that decrypts the shipped jar — see below |

### Inside `bedwars_plugin` (by subsystem)

| Subsystem | Files | Lines |
|---|---:|---:|
| Arena & game engine (incl. all add-ons) | 642 | 166,581 |
| — of which the 38 add-on modules | 473 | 104,368 |
| Commands | 86 | 26,404 |
| Configuration | 47 | 23,279 |
| PlaceholderAPI & misc support | 19 | 3,115 |
| Proxy / Bungee layer | 13 | 3,064 |
| Database | 7 | 2,750 |
| Security | 6 | 2,205 |
| Utils / levels / logging | 21 | 2,914 |

## The full picture

<p align="center">
  <img src="assets/architecture.png" alt="BedWars layered architecture diagram" width="880">
</p>

Reading order: the shipped jar boots through the **Fortress loader**, which decrypts the plugin classes; the **core plugin** runs the game and its 38 add-on modules; the **API module** is the contract for third-party developers; **platform adapters** isolate the 1.8.8-specific code; at the bottom, the runtime services the plugin talks to.

## How the shipped jar is built and protected

Stated plainly, because a buyer deserves the full picture **before** paying:

1. The plugin classes are compiled normally, then packed into an **AES-GCM encrypted vault** inside the jar, bound cryptographically (SHA-256) to a per-build license.
2. The only bytecode that exists in the clear is a small loader (~720 lines). On boot it decrypts the vault **in memory**, defines the classes, registers them with Bukkit and forwards the entire plugin lifecycle.
3. **Nothing proprietary exists as bytecode until the license and integrity checks pass.** Control flow is additionally obfuscated (build-time rewriting).
4. **The loader makes zero network calls.** There is no licensing server, no phone-home, no telemetry — validation is entirely local cryptography. (Verified: the loader module contains no URL/Socket/HTTP code.)
5. Tampering: the vault is integrity-checked (HMAC). A cryptographic proof of post-distribution modification triggers the tamper response — the local installation is wiped with random bytes and the license is permanently revoked. The rules around this are documented in [testing](testing.md) and [license](license.md); they are enforced only on verified tampering, never on crashes or honest bug reports.

## Why a generated recording instead of screenshots?

Game screenshots and video captures of the running plugin are on the roadmap of this repository — the demo server (`mc.hypeland.org`) shows the live product in the meantime. The recording on this page proves something different: **the size and shape of the thing you are buying**, which a gameplay clip cannot. The project-tree animation walks the real repository structure — the same modules, packages and add-ons counted in the tables above — so the branching you see is the branching that ships. Both kinds of evidence will be published here.
