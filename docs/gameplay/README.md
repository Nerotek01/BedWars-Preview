# BedWars, the complete game documentation

<p align="center">
  <img src="../assets/logo.png" alt="BedWars" width="240">
</p>

This section documents **everything about BedWars as a game**, how a match flows, every mechanic with its real default value, the shop, the upgrades, the traps, the cosmetics, the ranked and replay systems, every command, every permission and every placeholder.

It is the companion to the technical pages: [features](../features.md) (the system map), [architecture](../architecture.md) (how the plugin is engineered), [requirements](../requirements.md) (the stack), [developer API](../developer-api.md) (for plugin developers), [performance](../performance.md), [testing](../testing.md), [license](../license.md).

> **How to read the numbers.** Every default in these pages is taken from the shipped configuration of the current build, they are the values testers get out of the box, not marketing copy. Nearly all of them are configurable (5,921 keys across 53 config files); where a value differs per game mode or arena group, that is called out. The build updates frequently, so pages here describe the current line rather than pinning version numbers.

## The game in one paragraph

BedWars is a team-versus-team survival game: teams spawn on their own island, resources spawn from generators, and the goal is to **destroy every enemy bed** and then eliminate every enemy player. While your bed stands, you respawn on death; once it is destroyed, any death is final. The last team with a living player wins.

## Documentation map

| Page | What it covers |
|---|---|
| [Match flow & rules](match-flow.md) | The full match lifecycle, countdowns, beds, respawn, rejoin, AFK, sudden-death dragons, TNT rain, erosion, game end |
| [Arena setup](arena-setup.md) | The three setup modes and every setup-session command, from `/bw setuparena` to `/bw save` |
| [Generators & shop](generators-and-shop.md) | Island and ore generator economics with exact spawn timings, the seven shop categories, Quick Buy, the shop specials and the Team Chest Deposit add-on |
| [Team upgrades & traps](team-upgrades.md) | The six upgrade tracks with real costs and effects, the four traps, the trap queue |
| [Player systems](player-systems.md) | Cosmetics, statistics, leaderboards, XP & levels, parties, quests, replays, ranked, spectator, languages, per-player settings |
| [Commands & permissions](commands-and-permissions.md) | The complete command tree and every permission node, with defaults |
| [Placeholders](placeholders.md) | The complete PlaceholderAPI reference, every identifier across the three expansions |
| [Configuration map](configuration.md) | All shipped config files grouped by purpose, and how config auto-merging works |

## Game modes

Arenas are defined per map and per arena group, the plugin ships with the classic competitive layouts and every timing needed to run them:

- **Solo**, 1 player per team
- **Doubles**, 2 players per team
- **3v3v3v3** and **4v4v4v4**, the large-team layouts
- **Custom team counts**, team count, team size and team colors are per-arena settings (see [configuration](configuration.md))

Two systems are **temporarily disabled everywhere** (preview and current main builds) while they are being reworked, they are documented for completeness but respond with the developer notice, "This feature is temporarily closed by the original developer.", in this build:

- **Practice**, bridging, MLG and fireball/TNT jump training ([player systems](player-systems.md#practice-temporarily-disabled))
- **Private Games**, custom hosted lobbies ([player systems](player-systems.md#private-games-temporarily-disabled))

## Two ways to see it live

| Way | What you get |
|---|---|
| [2-day test loader](../testing.md) | The complete plugin on your own server, from [Releases](https://github.com/Nerotek01/BedWars-Preview/releases) |
| Live demo `mc.hypeland.org` | The current build on a real network, no registration, no whitelist |
