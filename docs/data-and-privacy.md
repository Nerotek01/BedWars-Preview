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

This is the full outbound-connection inventory of the plugin and the loader, verified against the shipped loader build (4.56.11):

| Connection | Purpose | When |
|---|---|---|
| **Nerotek licensing backend** (the loader) | Machine enrollment with a hardware fingerprint, delivery of the encrypted plugin payload, session heartbeats | at boot, then periodically |
| Mojang API (`api.mojang.com`, `sessionserver.mojang.com`) | Skin/texture resolution for cosmetics | when resolving player skins |
| Ranked bot API endpoint | Ranked matchmaking transport (WebSocket), part of the optional ranked add-on, **operated by our partner giqnt, not by Nerotek** | if you run the ranked add-on |

That is the entire list. The licensing backend receives licensing identifiers only: a hardware fingerprint of the machine, the loader/session tokens and build version identifiers, and it records your server's IP address with the enrollment. There is **no analytics SDK, no metrics reporting, no error reporting, no usage statistics** anywhere in the plugin or the loader. The developer never receives: your player list, your performance data, your configs or any gameplay data.

## GDPR summary for operators

If your network falls under GDPR and you run BedWars:

1. **You are the data controller.** Player data (stats, cosmetics ownership, progression) is processed on your own servers, in your own MongoDB, the vendor never touches it.
2. **What the plugin sends, and where.** The plugin itself sends nothing to the developer's infrastructure: the only third parties it can contact are Mojang (skin resolution, the same as any cosmetics feature on any server) and, if you enable the ranked add-on, the partner-operated ranked bot API. The licensing backend the loader contacts receives licensing identifiers only (see the table above), never player data.
3. **Right to erasure** is implementable by you directly: player data lives in documented MongoDB collections you control, and `/bw reset` exists for full wipes.
4. If you need a documented list of stored fields for your privacy notice, ask in a [Discord ticket](https://discord.gg/scUHdBJAmY), you get a straight answer from the developer.

## Loader privacy, the short version

The loader validates with the licensing backend (enrollment, encrypted payload delivery, session heartbeats) plus local cryptography (AES-GCM + integrity HMAC) on the delivered core. What it sends is limited to licensing identifiers; no player or gameplay data is involved. Full behavior disclosure: [testing.md](testing.md#what-the-loader-actually-does-disclosed-up-front).
