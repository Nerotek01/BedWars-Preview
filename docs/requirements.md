# Requirements, and who this plugin is for

## Who this is for

**BedWars is built for professional server operators and organized networks.** The requirements below are deliberate engineering choices for production deployments, not accidents, and they are not tuned for small or beginner servers.

Concretely, the target operator looks like this:

- Runs or staffs a **production Minecraft server or network** (lobby + arenas, or a BungeeCord setup)
- Can provision a **dedicated Linux (or Windows 10+ x64) game server** with a modern Java runtime
- Already runs, or is willing to run, a **MongoDB** instance, standard infrastructure for any network that takes player data seriously
- Wants per-player progression, ranked play, replays and cross-server features, i.e., needs a real persistence layer

If you are running a small casual server with a shared host panel and no database, the honest answer is: this plugin will cost you setup effort that a lighter plugin would not. That is a fair trade we chose knowingly, every "heavy" requirement below buys something the target operator actually needs. If you are unsure whether your setup qualifies, ask in a [Discord ticket](https://discord.gg/scUHdBJAmY) before testing, setups get checked with you.

## The stack

| Requirement | Status | Why |
|---|---|---|
| **Linux or Windows 10+ (x64)** game server | Required | Linux is the production hosting standard the stack is built and battle-tested around; the loader also ships a Windows core and runs on Windows 10/11 x64 hosts (older or 32-bit Windows is refused) |
| **Java 21 or newer** | Required | Current LTS runtime; the codebase uses its concurrency and crypto features |
| **Spigot / Paper / PandaSpigot 1.8.8** | Required | Single-version focus, see the next section |
| **PlaceholderAPI** | Required (plugin) | Text and scoreboard integration point |
| **MongoDB** | Required | Durable per-player data: stats, cosmetics, progression, ranked profiles |
| **Redis** | Optional (fail-fast switch) | Pub/sub cache invalidation, cross-server parties, instant coin/level sync, crash recovery. Since v0.6.2, `DATABASE.REDIS.REQUIRED: true` makes the server refuse to start while Redis is down, recommended for production networks |
| **Vault** | Optional (permissions) | Permission lookups for cosmetics unlocks; purchases and rewards run on the plugin's built-in token economy, the shipped build does not hook an external economy |
| **Citizens** | Optional | Shopkeeper skin cosmetics and join NPCs |

## Why Minecraft 1.8.8 only

This is the most frequently questioned choice, so it deserves a straight answer.

**1.8.8 is where competitive BedWars actually lives.** The 1.8 combat model, no attack cooldown, fast bridging, block-hitting, is the skill ceiling the game mode is balanced around. Competitive BedWars communities overwhelmingly play on 1.8.8, so building there means building for the players who play the mode seriously.

**A single version is what allows depth.** The plugin's hot paths work at the packet and NMS level (`versionsupport_1_8_R3` is a dedicated module): entity handling, chunk pinning against 1.8.8's chunk-GC, sidebar internals, TNT attribution. Supporting a second version means maintaining a second adapter layer and halving the attention each one gets. Concentrating on 1.8.8 is what makes optimizations like the arena chunk warm-up and tick-budgeted batching possible at all, this version is simultaneously the most-played for the genre and the most tractable to optimize deeply.

**And the future?** If demand for newer versions is strong enough after the public release, additional version adapters will be built, each as a properly optimized build, not a compatibility shim. There is no date for that: it depends on real demand, not optimism. Saying so plainly is more useful than a promise nobody can check.

## Deployment modes

| Mode | Shape |
|---|---|
| `MULTIARENA` | One server: lobby plus every arena. The simplest production deployment. |
| `BUNGEE` | A network: the plugin's LOBBY role is the network proxy, clickable chat arena browser, cross-server rejoin tickets, network-wide `/spectate`, one-click party moves. One jar, both modes. `BUNGEE_LEGACY` is also accepted as the single-arena flavor with autoscale off. |

The mode is picked with `SERVER-TYPE` in the root `config.yml`. Two migration notes for existing installs: the old third mode `SHARED` was removed, and a `SERVER-TYPE: SHARED` value is migrated to `MULTIARENA` automatically at startup with a visible log line. On the first boot of a `BUNGEE` LOBBY instance the data folder moves to `plugins/BedWars-Proxy/` (Configs, Languages and Addons are copied, a marker file stays behind in the old folder).

## A note on scale

"Professional" does not mean "only giant networks". A single well-run MULTIARENA server with a few arenas is a perfectly normal deployment. What the requirements actually filter for is **operational seriousness**, a real server with a real operator, rather than size.

## Anti-cheat and exploit posture

**No known exploits.** At the time of each published preview build there are no known exploits, and if one is ever found, that is exactly what this preview repository exists to catch: report it through [Issues](https://github.com/Nerotek01/BedWars-Preview/issues) and it is fixed as a normal bug.

**Designed to coexist with anti-cheat platforms.** BedWars is a server-side plugin, no client mod, no injected client code. Game teleports (respawns, lobby returns, arena re-joins) are routed through the plugin's built-in **teleport shield** instead of raw teleport spam, inventory restorations rebuild state directly rather than replaying fake player input, the two usual sources of false positives for movement anti-cheats.

**If a specific anti-cheat flags BedWars activity anyway**, it is worth a report: test with it during a 2-day window and file the details (anti-cheat name, version, the flagged check) through the [bug-report template](../.github/ISSUE_TEMPLATE/bug_report.yml), its environment field exists exactly for this, and compatibility reports are wanted.
