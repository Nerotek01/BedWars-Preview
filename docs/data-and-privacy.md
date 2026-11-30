# Data & privacy

You are considering running a plugin that stores player data on a Minecraft network. Here is the complete picture of where data goes, verified against the code, stated before any purchase, with no fine print.

## Where player data lives

| Data | Where it lives | Who controls it |
|---|---|---|
| Player stats, cosmetics, progression, ranked profiles, per-player settings | **Your MongoDB** (required) | **You**, the server operator |
| Cross-server caches, party state, instant coin/level sync | Your Redis (optional) | **You** |
| Arena worlds, configs, replays | Your disk | **You** |

BedWars stores player data **on your infrastructure, in your database**. There is no vendor-hosted backend for player data. Under GDPR terms, that makes the **server operator the data controller** for their players, the plugin is a data processor you run, not a service you subscribe to. Data retention is therefore controlled by you: purge or archive collections on your own schedule, and `/bw reset` (console-only) wipes all player data on demand.

The reset command is built for exactly that job and refuses to be casual about it: the first invocation prints a **full preview** of everything that will be wiped (every statistic and per-group stat, win streaks, levels and XP, economy balances, quick-buy and hotbar layouts, cosmetics owned and selected, favourite maps, practice profiles) and opens a **60-second confirmation window**, only `/bw reset confirm` executes it, `/bw reset cancel` or the window expiring aborts. Online players are kicked first with a clear message and their quit-time save flushes are given 3 seconds to finish **before** the database is touched, so nothing pre-reset can be written back afterwards, and they rejoin onto a clean slate. When MongoDB is disabled the command refuses with an explanation instead of pretending to reset.

## What leaves your server, the complete list

This is the full outbound-connection inventory of the plugin and the loader, checked against the source:

| Connection | Purpose | When |
|---|---|---|
| **None from the loader** | The loader makes zero network calls, no licensing server, no telemetry, no phone-home | never |
| Mojang API (`api.mojang.com`, `sessionserver.mojang.com`) | Skin/texture resolution for cosmetics | when resolving player skins |
| Ranked add-on API endpoint | Ranked matchmaking transport (WebSocket), **configurable, part of the optional ranked add-on** | if you run the ranked add-on |

That is the entire list. There is **no analytics SDK, no metrics reporting, no error reporting, no usage statistics** anywhere in the plugin or the loader. The developer never receives: your player list, your server's address (unless you open a ticket and type it), your performance data, your configs.

## GDPR summary for operators

If your network falls under GDPR and you run BedWars:

1. **You are the data controller.** Player data (stats, cosmetics ownership, progression) is processed on your own servers, in your own MongoDB, the vendor never touches it.
2. **No international transfer by the plugin.** The plugin sends nothing to the developer's infrastructure. The only third party contacted is Mojang (skin resolution), the same as any cosmetics feature on any server.
3. **Right to erasure** is implementable by you directly: player data lives in documented MongoDB collections you control, and `/bw reset` exists for full wipes.
4. If you need a documented list of stored fields for your privacy notice, ask in a [Discord ticket](https://discord.gg/JqUSGzWxxG), you get a straight answer from the developer.

## Loader privacy, the short version

The test loader and the purchased jar validate **locally with cryptography** (AES-GCM vault + integrity HMAC), never by calling home. It collects no data. Full behavior disclosure: [testing.md](testing.md#what-the-loader-actually-does-disclosed-up-front).
