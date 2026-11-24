# Features

What the plugin does. This page is a map, not a brochure: every system listed here is live in the current build and can be tested with the [2-day test loader](testing.md). The full feature set is larger than any page can usefully list — what follows are the systems testers will touch most.

For the game itself — how a match plays, every mechanic with its shipped default value, the shop, the upgrades, the traps — there is a dedicated complete section: **[docs/gameplay](gameplay/README.md)**.

The build **updates frequently** (version numbers change fast); the feature list below tracks the current line. Notable recent changes are summarized at the bottom.

## Game core

- The full game loop — waiting → starting → playing → restarting — with configurable team counts, sizes and colors
- Tiered generators: iron & gold with spawn-phase acceleration; diamond & emerald in three tiers each, driven by a configurable schedule with per-group curves (including a faster ranked curve) and vanilla-true item drops
- 7 next-event types with per-event sounds — Diamond II/III, Emerald II/III, Beds Destroy, Ender Dragon, Game End
- Sudden-death ender dragons with flight AI: hunt targeting weighted toward bedless teams, obstacle-avoidance steering, dodgeable fireballs, per-dragon speed and altitude variance
- Shop specials engineered one-to-one: bed bugs, dream defenders, pop-up towers, egg bridges, magic milk, lava-drying sponges
- Fireball and TNT jump physics with configurable knockback tier profiles — fireball custom AoE now also applies to **block impacts** (1.8.8's `ProjectileHitEvent` never fires for those, so it is driven via `ExplosionPrimeEvent`)
- Respawn protection, spectator mode with a paginated teleporter GUI and first-person spectate of recent deaths
- Per-arena world borders, tracker compass, quick communications menu, anti-AFK and void-grace protections — each one configurable

## Arena setup and worlds

- Three setup modes via `/bw setuparena`: **Guided** (step-by-step wizard with auto-validation), **Staff** (read-only audit) and **Developer** (the classic command set)
- Auto-detection tools: wool-cluster team scanning and generator-cluster detection with duplicate and bounds checking
- Multi-arena with cloning, per-map autoscale pools and on-demand async clones that build in under a second
- A native `.bw` world format — zstd-compressed custom world engine (44 files / 5,413 lines) with an Anvil importer and its own world store and locking. No external world plugins needed

## Shop, upgrades and economy

- 7 default shop categories plus a Quick Buy page with a sneak-click editor
- Team upgrades: Forge, Swords, Armor, Miner, Heal Pool, Boots plus 3 trap slots — with per-group and per-map menu and price overrides
- Ranked restrictions while the Ranked add-on is active
- XP and leveling, an internal token economy, optional Vault economy hooks, and command rewards with `{player} {uuid} {arena} {team}` placeholders

## Cosmetics — 11 categories

374 shipped entries counted from the category configs (plus runtime-registered defaults): victory dances, final kill effects, bed break effects, projectile trails (52), death cries (64), kill messages (73), sprays (57), glyphs (52), shopkeeper skins (58), island toppers (14), wood skins — with Legendary / Epic / Rare / Common rarity tiers, live previews, animated menu reveals and sign-based search across every category.

## Competitive systems

- **Ranked play**: Elo/MMR profiles, seasons, placement matches, ranked leaderboards and ranked tournaments
- **Replays**: full-match recording, spectator-style camera binding, ±10-second seek, per-viewer isolated worlds, play/pause and speed controls, favorites and a restore window
- **Leaderboard holograms**: daily / weekly / lifetime top-10 cycling pages for 6 default stat types plus 9 ranked types
- **Statistics**: kills, final kills, beds, winstreaks (current and best), resources, KDR / FKDR / WLR ratios, per-group stats
- **Parties**: invites, warp, merge, polls, chat, promote/demote, Redis cross-server sync
- **Quests**: daily and weekly quests with internal-economy rewards and optional console command rewards

## Configurability

- 5,674 configuration keys shipped across 52 generated config files — from generator timings to hologram line spacing
- Every command can be toggled on/off and given a custom permission in `Configs/commands.yml` (146 toggle nodes)
- Per-player settings menus (game and replay settings), stored per player in MongoDB/Redis or YAML
- Configuration auto-update: new keys merge into existing files additively — custom values are never touched
- Localization built in: drop a `language<iso>.yml` into `Languages/` and it auto-registers; players each pick their own language

## Performance engineering

- All MongoDB / Redis writes run off the main thread, with explicit timeouts and a saturated-write fallback so no write is lost
- Tick-budgeted batching for sidebars, tab, holograms, chunk unloads, entity sweeps and restart teleports
- Arena chunk warm-up: hot-spot chunks pre-warmed and pinned against 1.8.8 chunk-GC while the match runs
- Bounded LRU caches, O(1) hot-path lookups, cached verdicts on liquid physics and explosions, distance-limited particle broadcast
- Design notes and the load-test protocol: [performance.md](performance.md)

## Networking and deployment

- Two deployment modes, one jar: `MULTIARENA` (lobby plus every arena on one server) and `BUNGEE` — where the plugin's LOBBY role is the network proxy: clickable chat arena browser, cross-server rejoin tickets, network-wide `/spectate`, one-click party moves
- MongoDB (required) with optional Redis for pub/sub cache invalidation, cross-server parties, instant coin/level sync and crash recovery
- The `/bw menu` hub, map selector, join NPCs and arena groups with per-group stats and overrides

## Operator toolkit

- Maintenance mode, admin freeze, revive, setteam, event skip/rollback, rotatebed, admin build mode
- `/bw debug` live event feed, `/bw proxydebug` operations dashboard, `/bw version` with live TPS, worker-thread CPU and JVM heap
- An admin login gate with salted, constant-time password checks — with an XP-bar timeout **countdown** (new) and per-operator random passwords
- Clean console: filtered driver spam and self-healing database diagnostics

## Temporarily unavailable

Two systems are **temporarily disabled — in this preview and in the current main version** while they are being reworked (no return date promised yet):

- **Practice add-on** — bridging, MLG and fireball/TNT jump training
- **Private Games** — custom hosted lobbies with host-controlled settings

Everything else on this page is live.

## Recent changes — the current line at a glance

The build updates frequently; instead of pinning version numbers (they change fast), here is what the most recent update added or fixed:

- Admin-login XP-bar timeout countdown; the login command hidden from tab/help for non-restricted senders
- Fireball custom AoE extended to block impacts, with per-fireball dedupe
- Cosmetics category menus no longer open empty (reveal-task race fixed)
- Confirmation menus for `/bw save`, arena enable/disable-all and ranked tournament starts
- Replay fixes: waiting-lobby blocks now removed correctly, teleporter page-race fallback, exit restores the pre-replay game mode/flight
- Setup-mode head switches per effect (SHARED / ORBIT / CYCLING), containers blocked in setup mode
- Grass and foliage breakable inside base protection (configurable)
- Clone pacing: one clone per tick during batch clones; AFK arena kick window extended
- Deposit flow: total trailer only for repeat deposits, thousands-grouped totals

Older history is intentionally not documented here — only the current line is relevant and supported.
