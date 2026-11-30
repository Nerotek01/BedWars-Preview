# Player systems

Everything that lives on the player rather than the arena: cosmetics, statistics, leaderboards, XP and levels, parties, quests, replays, ranked play, the spectator experience, languages and per-player settings.

## Cosmetics, 11 categories, 374 entries

Shipped counts, counted from the category configs (plus runtime-registered defaults):

| Category | Entries |
|---|---|
| Kill messages | 73 |
| Death cries | 64 |
| Shopkeeper skins | 58 |
| Sprays | 57 |
| Projectile trails | 52 |
| Glyphs | 52 |
| Island toppers | 14 |
| Victory dances · Final kill effects · Bed break effects · Wood skins | 1 each (4 total) |

- Rarity tiers: **Legendary / Epic / Rare / Common**
- Every category has a **live preview** (animated menu reveals), and **sign-based search** across all categories
- Cosmetics are per-player and persist in your database; the selected-cosmetics state is exposed through PlaceholderAPI (the `cosmetics` expansion: per-category collection forms plus `owned_`/`selected_`/`total_` short forms)
- Shopkeeper skins render through the shop NPC (Citizens integration optional)
- `PlayerInvisibilityPotionEvent`, `PlayerBedBugSpawnEvent` and `PlayerDreamDefenderSpawnEvent` give API hooks into cosmetics-adjacent gameplay

## Statistics

Per player and per arena group:

- **Kills, final kills, beds destroyed, wins, winstreaks (current and best), games, resources collected**
- Ratio stats: **KDR, FKDR, WLR**
- Per-group stats keep competitive Solo numbers separate from Doubles or 4v4, different game sizes never mix into one ranking
- `/stats` opens the stats menu; `bw.stats.others` lets staff inspect other players
- Stats import: the `/bw importstats` registry node ships present in `Configs/commands.yml` but has no live handler in the current build, it is listed here so nobody mistakes it for a working import path

## Leaderboards

- Hologram leaderboards cycle **daily / weekly / lifetime** top-10 pages
- **6 default stat types**: wins, final kills, beds destroyed, winstreak, kills and player level; **9 ranked types** (Elo, Wins, Games, Losses, W/L, Streak, MVPs, Kills, Beds) appear automatically when the ranked add-on is enabled
- Right-click the hologram (or look at it from up to 8 blocks away) to toggle to the next timeframe page, with a per-player click cooldown and a look-direction threshold so accidental glances never flip the page
- `/bw leaderboard create/remove/list/tp` manages them (`bedwars.leaderboard.admin` for create/remove), the daily/weekly rollover follows a configurable `timezone` and `update-interval`
- Display tuning is owner-owned in the add-on config: `display.line-spacing` (0.34), `display.base-y-offset` (2.5), `display.interaction-radius` (8.0), `display.click-cooldown-ms` (300) and `display.view-dot-threshold` (0.95), plus every visible line, page template and command-facing message
- Leaderboard caches are maintained off the main thread with a background cache, holograms never re-scan the world on the tick path

## XP & levels

Real default reward values:

| Event | XP |
|---|---|
| Game win | **100** |
| Regular kill | 15 |
| Bed destroyed | 10 |
| Final kill | 5 |
| Staying in a running match | 5 per teammate, 5 every 10 minutes |
| Level 1 rank-up | 1,000 XP; every later level 5,000 XP |

The XP level bar shows in the lobby and while playing (hidden while waiting, spectating, in replays and during the respawn countdown, all individually switchable). XP protection prevents reward farming exploits. Progress bar format, symbols and colors are fully configurable, and levels feed the PlaceholderAPI `%bedwars_level%`-style identifiers.

## Parties

| Setting | Default |
|---|---|
| Party command tree | enabled |
| Parties join arenas together | enabled |
| Max party size | 4 |
| Invite expiry | 60 s |
| Owner disconnect grace | 300 s before disband |
| `/party warp` cooldown | 30 s |
| `/party home` cooldown | 60 s |
| Party polls | 30 s |
| Invite send cooldown / command throttle | 3 s / 100 ms |

Parties support invites, warp, merge, polls, chat, promote/demote, and **sync across servers through Redis** when it is configured. The internal party adapter API (the `Party` interface of the [developer API](../developer-api.md)) lets networks plug their own party system in, Bed-Wars ships its own party system exclusively.

## Quests

`/bw quests` opens the quest menu with **daily and weekly quests** (first win of the day, games played, beds broken, head hunter, and more) that track live progress and reset on their schedule. **In-game challenges** (defensive, support, offensive) can be completed multiple times per day with a per-day limit and a once-per-game rule.

Rewards are granted through the internal economy (XP and token reward entries) with no external plugin required; optional external console commands can be configured per quest (`REWARD.COMMANDS`, console or player dispatch). Default quest and challenge files are generated under `Addons/Quests/`, quest progress, schedules and reward state persist per player in the database.

## Replays

- **Full-match recording**: every movement, block change, entity and particle event of the match
- Spectator-style **camera binding**: watch the match from any recorded player's view
- **±10-second seek**, play/pause and speed controls
- **Per-viewer isolated worlds**, two viewers watching the same replay never see each other
- Favorites and a restore window; replay exit restores the pre-replay game mode and flight state
- Waiting-lobby blocks are removed correctly on record (replay fidelity fixes are active in the current line)
- **Structure edits are captured too**: vanilla `/fill` and `/setblock` changes inside a running arena are recorded into its replay (bounded per command), alongside the sudden-death dragon's block chewing
- **v0.6.2 recorder fix**: replays are recorded **and** watchable again, a registration bug and the BWR10 format gates had silently rejected post-v0.5.0 recordings (verified end to end). Fireball fire sync, NPC look-at, deposit popups and the end-screen item stomp all replay faithfully (v0.6.2 / v0.6.3)
- **Replay trash**: deletions land in a 7-day trash (zip-compressed off the main thread), restorable with per-player cooldowns; replays auto-delete after 30 days and are capped at 200 per player with 80%-full warnings
- Per-player replay settings live in the game settings menu

## Ranked

- **Elo/MMR profiles, seasons, placement matches**
- Ranked leaderboards and **ranked tournaments** (`bw.ranked.tournament.start` starts one, with a confirmation menu); tournaments use an NPC-based sign-up with season-rules holograms in the waiting room, and every hologram stand is removed the moment a tournament ends or is cancelled
- The waiting-room season-rules hologram is **per-player**: every queueing player sees only their own copy at the shared anchor, switchable via `HOLOGRAM.ENABLED` with every state text owner-editable
- Ranked arenas keep their own faster generator curve and can apply shop purchase restrictions while ranked is active
- **Invis Practice**, the ranked-style invisibility practice on a cloned arena, hangs off the ranked system: join through the chat route with a persistent action-bar waiting queue, leave via the per-player queue-leave bed item. The queue is isolated, a player waiting in it cannot join or spectate any arena and cannot enter the ranked queue, and the configured source map plus its queue clones are queue-only (nobody, operators included, can walk in through joins, forcejoin, the map selector or spectate)
- The **Ranked bot protocol** (gameserver side) is documented for developers in the [developer API](../developer-api.md#the-ranked-gameserver-protocol); connecting the bot to a server is handled by our partner giqnt through Discord, free of charge
- Ranked profile values are exposed through the `ranked` PlaceholderAPI expansion

## Spectator mode

- Join any running arena as a spectator (`/spectate`, enabled for everyone by default)
- **Paginated teleporter GUI** to jump between players
- **First-person spectate** of recent deaths (death cam), enter and leave events fire through the API
- Spectator options menu (per-player settings): flight speed (none through Speed IV), auto teleport, night vision, first person, and show/hide other spectators
- The live spectate picker (`/spectate menu`) lists every playing arena with players on it and refreshes itself in place as arenas start, stop or change population
- Spectators see the arena without interfering: AFK kicks, teleport shield and collision rules keep them out of the match
- Network-wide `/spectate` in BUNGEE mode

## Play again

The post-match "play again" flow carries teams straight into the next match of the same arena group, with a per-group configuration (`play-again.yml`) and rejoin protections that prevent it from being used to escape a losing position.

## Languages

- Localization built in: drop a `language<iso>.yml` into `Languages/` and it **auto-registers**
- Every player picks their own language; the language follows the player, not the server
- Messages live in **per-category files** that are created and auto-updated independently: `language{iso}.yml` (the chat prefix only), `language{iso}_commands.yml`, `language{iso}_arena.yml`, `language{iso}_player.yml` and `language{iso}_shop.yml`, plus `Configs/tab-format.yml` for tab-list formats and animated titles; add-on-owned message families live with their add-on (Replay, Play-Again, Party each carry a `language.yml`)
- Language auto-entry handling keeps new message keys from breaking old files: keys belonging to a category migrate out of the main file once on startup, values preserved, and new keys merge into the correct category file without touching user edits

## Per-player settings

The **Game Settings menu** (comparator item) holds every personal toggle, saved automatically per player in MongoDB/Redis (or the YAML file store without Redis), never imposed server-wide. The menu is two pages in one frame, the Game page and the Replay page switch in place, with hotbar/quick-buy opener items, the two fast-search signs and a Reset All Settings button behind its own confirmation.

**Game page toggles** (each re-renders only its own slot on toggle):

- Drop Bed as Item · Trap Removal Confirmation · Auto Queue · Deposit-to-Chest (3-state) · Bed Break Sound · Auto Stats
- Scoreboard visibility (live sidebar teardown) · boss bar · action bar · menu animations · menu click sounds
- Game-end messages · game-end titles · death messages · join/leave messages · countdown titles

**Replay page toggles:**

- Replay-record opt-out (with a name-keyed sidecar; deposit holograms fail closed for opted-out players) · replay notification
- Replay status bar · replay auto-exit · replay teleporter hints · replay health display · replay fireball trails · replay footsteps
- Replay chat lines · replay deposit flash popups · replay storage warnings (the 80%-full notices)

Plus the hotbar manager layout (category-to-slot), the Quick Buy layout, and the Settings Overview info book that states the live setting and page count.

## Practice, temporarily disabled

The Practice add-on (bridging, MLG and fireball/TNT jump training) is **temporarily disabled in every current build** while it is being reworked. Its command tree (`/practice`, `/bwpracticeadmin`) exists but answers with the developer notice, "This feature is temporarily closed by the original developer." No return date is promised.

**Invis Practice is not part of this**: it is a Ranked sub-module and stays available through the Ranked menu and `/bw ranked invispractice` whenever the Ranked add-on is configured. The standalone `/invispractice` root ships toggled off in the command registry, so `/bw ranked invispractice` is the route that works out of the box (see [Ranked](#ranked)).

## Private Games, temporarily disabled

The Private Games add-on (custom hosted lobbies with host-controlled settings) is **temporarily disabled in every current build** for the same reason. The `/privategames` and `/pg` trees respond with the same developer notice.

Both systems are documented because their configuration, permissions and commands ship intact, they will return without requiring operators to re-learn anything.
