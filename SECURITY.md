# Security policy

## Current standing

- **No known exploits** exist in the current build, the plugin is maintained in its most up-to-date state, and there is **no known conflict with any anti-cheat plugin**.
- BedWars is a competitive game mode and is treated accordingly: exploit classes around shop dupe tricks, generator manipulation, respawn/bed timing, replay state and proxy handoffs have been the target of repeated dedicated audit passes (three consecutive audit sweeps of the shipped build delivered roughly 90, 200 and 170 targeted fixes, the v2.38.0 performance and stability sweep, the v2.39.0 thread-safety and debug sweep and the v2.40.0 precision and correctness sweep).
- Protection against environmental abuse is built in and configurable: anti-AFK with generator-collect gating, blocked-command lists, per-arena world borders, hotbar/menu click throttles, and the admin-login gate with salted constant-time password checks.

## Reporting a vulnerability

**Do not open a public issue for anything security-sensitive.**

1. Open a private ticket on the [official Discord](https://discord.gg/JqUSGzWxxG), you talk directly to the developer.
2. Describe the issue, the affected version (from `/bw version`) and a reproduction path. Proof-of-concept steps are enough; no need to build a full exploit.
3. Reasonable disclosure is honored: fixes ship with the next build (builds land frequently), and you are credited in the release notes if you wish.

## Scope

| In scope | Out of scope |
|---|---|
| The plugin (game logic, data handling, configuration) | Vulnerabilities in Spigot/Paper/PandaSpigot itself |
| The loader and its protection model | Vulnerabilities in other plugins on your network |
| PlaceholderAPI expansions | Attacks requiring physical/op access to the server box |

## Loader integrity

The shipped jar is integrity-checked (HMAC) and license-bound (AES-GCM vault). These protections protect **you** as much as the author: a tampered jar cannot pretend to be an official build. Details of the protection model, disclosed in full: [architecture](docs/architecture.md#how-the-shipped-jar-is-built-and-protected).
