# Configuration map

BedWars ships **53 YAML configuration files with 5,968 keys**, counted from the shipped default resources of the current build, and every file regenerates and merges itself (see the auto-merge section below).

This page maps every shipped config to what it does. Values shown elsewhere in this documentation (timings, prices, protections) are the shipped defaults read from exactly these files.

## How configuration works

1. **Generated on first boot, then owned by you.** Default resources are unpacked into the plugin's data folder on first run; after that the files are yours to edit.
2. **Auto-merge on update.** When an update introduces new keys, they merge **additively** into your existing files, your values are never touched, never overwritten, never reset. Removing a plugin update does not cost you your tuning.
3. **Override layers:** per-arena-group and per-map overrides sit on top of the defaults (menu layouts, shop contents, prices, generator curves per group, ranked keeps its own slightly faster curve).
4. **Language files auto-register:** drop `language<iso>.yml` into `Languages/` and it registers; players pick their own language.
5. **Command registry:** `Configs/commands.yml` can disable any of the 89 command toggle nodes or attach a custom permission to it ([commands & permissions](commands-and-permissions.md)).

## The shipped files, by purpose

### Match rules & pacing

| File | Governs |
|---|---|
| `countdowns.yml` | start / respawn / restart countdowns, next-event timers (beds destroy, dragon, game end), rejoin cooldown |
| `gameplay.yml` | the match rules: respawn protections, rejoin window, AFK rules, teleport shield, gensplit, sponges, egg-bridge limits, liquid protections, magic milk, bed holograms, NPC look behavior |
| `dragon.yml` | sudden-death dragon: flight, hunting, melee, block chewing, deposit-chest breaks, TNT rain, erosion, force-end |
| `generators.yml` | island & ore generator curves (iron/gold/diamond/emerald), spawn phases, ranked curve |
| `explosives.yml` | fireball / TNT jump physics and knockback profiles |
| `protections.yml` | arena protection rules |
| `antiafk.yml` | anti-AFK timing and kick behavior |
| `arena-broadcast.yml` | arena event broadcasts |
| `play-again.yml` | post-match play-again flow |
| `spectator.yml` | spectator rules and teleporter |
| `team-selector.yml` | team selection menu |
| `compass.yml` | tracker compass (player tracking) |

The per-arena limit add-ons (`voidless`, `water-height-limit`, `height-limit-notifier`) are not separate files: their master switches live in `addon-settings.yml` and their per-arena values in each arena's own config.

### Shop, upgrades & economy

| File | Governs |
|---|---|
| generated shop config | the seven categories, items, tiers, prices, Quick Buy defaults, generated on first boot, then fully editable |
| `upgrades.yml` | the six upgrade tracks, four traps, queue pricing, menu layout |
| `quick-buy.yml` | Quick Buy page settings |
| `rewards.yml` · `reward-summary.yml` | match rewards and the reward summary screen |
| `levels.yml` | XP curve, level rank-up costs, XP rewards, level bar visibility |

### Menus & UI

| File | Governs |
|---|---|
| `bed-wars-menu.yml` | the `/bw menu` hub |
| `menus.yml` | shared menu components |
| `map-selector.yml` | map selector GUI |
| `game-settings.yml` | per-player game settings menu |
| `stats-menu.yml` | statistics menu |
| `leaderboard.yml` | leaderboard holograms |
| `scoreboard.yml` · `tab-format.yml` | sidebar and tab-list formats |
| `sounds.yml` | every sound mapping |
| `arena-broadcast.yml` (BOSS-BAR section) · `tab-format.yml` (bossbar section) | boss bar states |

### Arena & lobby infrastructure

| File | Governs |
|---|---|
| `server.yml` | deployment mode (MULTIARENA / BUNGEE), lobby configuration |
| `lobby.yml` | lobby behavior |
| `commands.yml` | the command registry, 89 toggle nodes |
| `blocked-commands.yml` | commands blocked inside arenas |
| `addon-settings.yml` | global add-on switches |
| `admin-login.yml` | the admin login gate (salted, constant-time checks, per-operator passwords, XP-bar timeout countdown) |
| `private-games.yml` · Practice add-on config | the two temporarily-disabled add-ons, their configuration ships intact |

### Cosmetics & social

| File | Governs |
|---|---|
| `Addons/Cosmetics/config.yml` + `Categories/*.yml` | the 11 cosmetic categories (374 entries), rarities, previews, menus |
| `Addons/Party/config.yml` | party rules (limits, cooldowns, chat) |
| replay add-on config | replay recording and viewing rules |

### Data & network

| File | Governs |
|---|---|
| root `config.yml` | database (MongoDB, required; Redis optional, with the v0.6.2 `DATABASE.REDIS.REQUIRED` fail-fast switch), storage modes, core toggles |
| (Redis / MongoDB sections) | cross-server party sync, cache invalidation, coin/level sync |

## Reading order for a new operator

1. `config.yml`, connect your MongoDB (and Redis if you have it; set `DATABASE.REDIS.REQUIRED: true` on production networks so a Redis outage stops the server at boot instead of degrading)
2. `server.yml`, choose MULTIARENA or BUNGEE
3. `countdowns.yml` + `generators.yml`, match pacing to your community
4. `commands.yml`, disable what your network does not use
5. `Addons/*`, cosmetics categories and parties

Everything else can stay at defaults, they are the values this documentation describes, and the values the demo server runs.
