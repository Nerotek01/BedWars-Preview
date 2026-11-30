# Features

What the plugin does. This page is the system map: every system listed here is live in the current build and can be tested with the [2-day test loader](testing.md). For how a match actually plays, every mechanic with its shipped default value, see the complete [game documentation](gameplay/README.md); this page stays at the level of *what exists and what it is for*.

The build **updates frequently**; updates are announced in the **#changelog** channel of the [official Discord](https://discord.gg/JqUSGzWxxG), not tracked in this repository.

## Game core

- The full game loop, waiting → starting → playing → restarting, with configurable team counts, sizes and colors (Solo, Doubles, 3v3v3v3, 4v4v4v4, and custom setups)
- Tiered generators: iron & gold with a fast first-minute spawn phase; diamond & emerald in three tiers each, driven by a configurable schedule with per-group curves (including a slightly faster ranked curve), vanilla-true item drops, ground-stack limits, and team resource counters
- 7 next-event types with per-event sounds, Diamond II/III, Emerald II/III, Beds Destroy, Ender Dragon, Game End
- Sudden-death ender dragons with real flight AI: hunt targeting weighted by bed ownership, obstacle-avoidance steering, orbit-then-dive attacks, dodgeable fireballs, per-dragon speed and altitude variance, block chewing, and deposit-chest destruction
- Shop specials engineered one-to-one: bed bugs, dream defenders, pop-up towers, egg bridges, magic milk, lava-drying sponges
- Fireball and TNT jump physics with configurable knockback tier profiles, custom AoE also applies to **block impacts** (1.8.8 never fires `ProjectileHitEvent` for those, so the plugin drives it through `ExplosionPrimeEvent`)
- Respawn protection, spectator mode with a paginated teleporter GUI, a live spectate picker (`/spectate menu`), and first-person spectate of recent deaths
- Per-arena world borders, tracker compass, quick communications menu, anti-AFK with generator-collect gating, void-grace and teleport-shield protections, each one configurable

## Arena setup and worlds

- Three setup modes via `/bw setuparena`: **Guided** (step-by-step wizard with auto-validation), **Staff** (read-only audit) and **Developer** (the classic command set), the full walkthrough lives in [arena setup](gameplay/arena-setup.md)
- Auto-detection tools: wool-cluster team scanning with per-tick block-read budgets, parameter hover tooltips and world-border clamping, see [arena setup](gameplay/arena-setup.md)
- Multi-arena with cloning, per-map autoscale pools and on-demand async clones that build in under a second, clone pacing is tick-budgeted so batch clones never spike
- A native `.bw` world format, zstd-compressed custom world engine with an Anvil importer and its own world store and locking. No external world plugins needed

## Shop, upgrades and economy

- 7 default shop categories plus a Quick Buy page with a sneak-click editor; the entire shop (categories, items, tiers, prices) is data-driven with per-group and per-map overrides
- The **Team Chest Deposit add-on**: punch your team chest to deposit the held stack (sneak to deposit everything), with the last-sword rule, chest ownership enforcement and floating deposit holograms, detail in [generators & shop](gameplay/generators-and-shop.md#team-chest-deposit-add-on)
- Hotbar Manager: every player sets the hotbar slot each shop category lands in, per-player, persisted, with sign-based fast search
- Team upgrades: six tracks (Sharpened Swords, Reinforced Armor, Maniac Miner, Forge, Heal Pool, Feather Falling) plus four traps with a priced queue, full detail in [team upgrades & traps](gameplay/team-upgrades.md)
- Ranked restrictions while the Ranked add-on is active
- XP and leveling with a real reward curve, an internal token economy as the shipped currency (purchases and rewards run on it out of the box), optional Vault permission integration for cosmetics unlocks, and command rewards with `{player} {player_uuid} {arena} {arena_display} {arena_group} {team} {team_color} {money}` placeholders

## Cosmetics, 11 categories

374 shipped entries counted from the category configs (plus runtime-registered defaults): victory dances, final kill effects, bed break effects, projectile trails, death cries, kill messages, sprays, glyphs, shopkeeper skins, island toppers, wood skins, with **Legendary / Epic / Rare / Common** rarity tiers, live previews, animated menu reveals and sign-based search across every category.

## Competitive systems

- **Ranked play**: Elo/MMR profiles, seasons, placement matches, ranked leaderboards, ranked tournaments, queue isolation (practice and ranked never interfere); the hosted Ranked bot talks to the plugin over a documented gameserver protocol ([developer API](developer-api.md#the-ranked-gameserver-protocol)), bot-side hosting is run with our partner giqnt
- **Replays**: full-match recording (movement, blocks, entities, particles, NPC head-look, even vanilla `/fill` and `/setblock` structure edits), spectator-style camera binding, ±10-second seek, per-viewer isolated worlds, play/pause and speed controls, favorites and a restore window
- **Leaderboard holograms**: daily / weekly / lifetime top-10 cycling pages for 6 default stat types plus 9 ranked types
- **Statistics**: kills, final kills, beds, winstreaks (current and best), resources, KDR / FKDR / WLR ratios, per player and per arena group
- **Parties**: invites, warp, merge, polls, chat, promote/demote, Redis cross-server sync, an internal party adapter API for custom party systems
- **Quests**: daily and weekly quests with economy and console-command rewards

## PlaceholderAPI

Three expansions, the main `%bedwars_*%` (stats, live game state, arena and team values, XP and level), `%ranked_*%` (ranked profiles, queue, leaderboard positions), and `%cosmetics_*%` (per-category collection progress and selections). The complete identifier reference: [placeholders](gameplay/placeholders.md).

## Configurability

- 5,921 configuration keys shipped across 53 generated config files (a live install carries more on top: language, add-on and arena files), from generator timings to hologram line spacing; the [configuration map](gameplay/configuration.md) groups every file by purpose
- Every command can be toggled on/off and given a custom permission in `Configs/commands.yml` (89 command toggle nodes)
- Per-player settings menus (27 personal game, interface, message and replay toggles), stored per player in MongoDB/Redis or YAML
- Configuration auto-update: new keys merge into existing files additively, custom values are never touched
- Localization built in: drop a `language<iso>.yml` into `Languages/` and it auto-registers; players each pick their own language

## Performance engineering

- All MongoDB / Redis writes run off the main thread with explicit timeouts; when a write queue saturates, the plugin drops-and-logs the least critical writes instead of ever blocking the server thread
- Tick-budgeted batching for sidebars, tab, holograms, chunk unloads, entity sweeps and restart teleports
- Arena chunk warm-up: hot-spot chunks pre-warmed and pinned against 1.8.8's chunk-GC while the match runs
- Bounded LRU caches, O(1) hot-path lookups, cached verdicts on liquid physics and explosions, distance-limited particle broadcast
- Design notes and the load-test protocol: [performance.md](performance.md)

## Networking and deployment

- Two deployment modes, one jar: `MULTIARENA` and `BUNGEE`, in BUNGEE the plugin's LOBBY role is the network proxy: clickable chat arena browser, cross-server rejoin tickets, network-wide `/spectate`, one-click party moves
- MongoDB (required) with optional Redis for pub/sub cache invalidation, cross-server parties, instant coin/level sync and crash recovery, plus the v0.6.2 `DATABASE.REDIS.REQUIRED` fail-fast switch (the server refuses to start while Redis is down)
- The `/bw menu` hub, fully configurable (action-driven items, extra custom items, a filler pane, per-item click cooldowns), alongside the map selector, join NPCs and arena groups with per-group stats and overrides

## Operator toolkit

- **Maintenance mode** (`/bw maintenance on|off`, admin, lobby world only): entering it stops every running arena, removes all players and spectators, ends practice sessions and clears the ranked/invis-practice queues, and blocks every arena, spectator, rejoin and queue join while it stays active (games created by the ranked Discord bot adapter are exempt so bot queueing keeps working); the on-screen title stays refreshed on every screen until the mode ends, staff holding `bedwars.admin` bypass the join block, and every title, broadcast, sound and the join-denied message is configurable in `Addons/Maintenance/config.yml`
- Admin freeze, revive, setteam, event skip/rollback, rotatebed, admin build mode
- A startup login gate holds connections with a clean kick message until every arena finishes loading (with a failsafe), so nobody joins a half-loaded server
- `/bw debug` live event feed, `/bw process` server-side diagnostics, `/bw proxydebug` operations dashboard, `/bw version` with live TPS, worker-thread CPU and JVM heap
- An admin login gate with salted, constant-time password checks and an XP-bar timeout countdown; per-operator random passwords
- Console root reset (`/bw reset`, [data & privacy](data-and-privacy.md)): a full preview, a 60-second confirm window and a kick-then-flush order so nothing pre-reset can be written back
- Clean console: filtered driver spam and self-healing database diagnostics

## Temporarily unavailable

Two systems are **temporarily disabled, in this preview and in the current main version** while they are being reworked (no return date promised yet; announced in Discord #changelog when they return):

- **Practice add-on**, bridging, MLG and fireball/TNT jump training
- **Private Games**, custom hosted lobbies with host-controlled settings

Everything else on this page is live.
