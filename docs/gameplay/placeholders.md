# Placeholders, the complete reference

BedWars ships **three PlaceholderAPI expansions**: the main `bed-wars` expansion, the `ranked` expansion and the `cosmetics` expansion. This page lists every identifier they resolve, taken from the shipped expansion code. All of them work wherever PlaceholderAPI does, scoreboards, tab, chat, holograms, placeholders in any plugin that supports PAPI.

> **Two spellings, one set of placeholders.** In external plugins that resolve PlaceholderAPI you must use the expansion identifier: `%bed-wars_<param>%` (e.g. `%bed-wars_stats_kills%`). The `%bedwars_<param>%` spelling used throughout this page is resolved by BedWars' built-in replacer inside its own menus, holograms and collection counters. The parameter paths are identical either way. Every token was re-verified end to end in the v0.6.4 placeholder audit (110 tokens across 320 language keys), and list messages centrally resolve `{prefix}` / `{server_ip}`.

- The main expansion also accepts a **target player** form for statistics: `%bedwars_<key>_<playername>%` resolves that player's value.
- Server/arena values resolve against the viewing player's context.

## Expansion 1, `%bedwars_*%` (main)

### Player statistics

| Placeholder | Value |
|---|---|
| `%bedwars_firstplay%` · `%bedwars_lastplay%` | first / last play date |
| `%bedwars_total_kills%` | lifetime kills |
| `%bedwars_kills%` · `%bedwars_deaths%` · `%bedwars_losses%` | kills / deaths / losses |
| `%bedwars_wins%` · `%bedwars_gamesplayed%` | wins / games played |
| `%bedwars_finalkills%` · `%bedwars_finaldeaths%` | final kills / final deaths |
| `%bedwars_bedsdestroyed%` · `%bedwars_bedslost%` | beds destroyed / lost |
| `%bedwars_winstreak%` (`current_winstreak`) · `%bedwars_best_winstreak%` | current / best winstreak |
| `%bedwars_iron%` · `%bedwars_gold%` · `%bedwars_diamond%` · `%bedwars_emerald%` | resources collected |
| `%bedwars_kdr%` · `%bedwars_fkdr%` · `%bedwars_wlr%` · `%bedwars_bblr%` | kill / final-kill / win / bed ratios |
| `%bedwars_groupstats_<group>_<key>%` | the same statistic **per arena group**, `<key>` is any of the stats above (`gamesPlayed`, `wins`, `kills`, `finalKills`, `bedsDestroyed`, `winstreak`, `iron`, …) |

### XP, levels and economy

| Placeholder | Value |
|---|---|
| `%bedwars_player_level%` (alias `%bedwars_level%`) | display level |
| `%bedwars_player_level_raw%` | numeric level |
| `%bedwars_player_progress%` | rendered XP progress bar |
| `%bedwars_player_xp%` / `%bedwars_player_xp_formatted%` | current XP |
| `%bedwars_player_req_xp%` / `%bedwars_player_req_xp_formatted%` | XP required for the next level |
| `%bedwars_tokens%` (`token_balance`) / `%bedwars_tokens_formatted%` | token balance |

### Live game state (the viewing player's context)

| Placeholder | Value |
|---|---|
| `%bedwars_player_status%` | `WAITING` / `PLAYING` / `SPECTATING` / `RESTARTING` |
| `%bedwars_current_arena_group%` | group of the current arena |
| `%bedwars_elapsed_time%` | elapsed match time |
| `%bedwars_arena_id%` | current arena ID |
| `%bedwars_replay_viewer%` | `Viewer` tag while watching a replay |
| `%bedwars_player_team%` | team display name |
| `%bedwars_team_color%` / `%bedwars_player_team_color%` | team color code |
| `%bedwars_team_letter%` / `%bedwars_player_team_letter%` | team letter |
| `%bedwars_language%` | the player's language |

### Arena and team values

| Placeholder | Value |
|---|---|
| `%bedwars_version%` | plugin version |
| `%bedwars_online_players%` | server online count |
| `%bedwars_server_ip%` (`serverip`) · `%bedwars_powered_by%` | server address / branding |
| `%bedwars_arena_players%` · `%bedwars_arena_spectators%` · `%bedwars_arena_max%` | current arena occupancy |
| `%bedwars_arena_name%` · `%bedwars_arena_world%` · `%bedwars_arena_id%` | arena identity |
| `%bedwars_arena_state%` · `%bedwars_arena_displayname%` · `%bedwars_arena_group%` · `%bedwars_arena_team_count%` | arena state / display name / group / team count |
| `%bedwars_team_alive%` · `%bedwars_player_team_size%` | current member count of the viewing player's team |
| `%bedwars_team_size%` | the arena's team size (max players per team) |
| `%bedwars_team_diamonds%` (`team_diamond`) · `%bedwars_team_emeralds%` (`team_emerald`) | team resource counters |
| `%bedwars_ping%` | the player's ping |
| `%bedwars_player_displayname%` · `%bedwars_player_name%` | identity |
| `%bedwars_build_id%` | the arena build ID |

### By-name and global lookups

These resolve against named arenas and global state rather than the viewing player's context:

| Placeholder | Value |
|---|---|
| `%bedwars_arena_status_<arena>%` | display status of a named arena (waiting / starting / playing / restarting) |
| `%bedwars_arena_group_<arena>%` | group of a named arena (by name, unlike the viewer-context `%bedwars_current_arena_group%`) |
| `%bedwars_arena_count_<arena1+arena2>%` | summed player count across the named arenas, `+`-separated |
| `%bedwars_group_count_<group>%` | player count of an arena group |
| `%bedwars_lb_<stat>_<x>_<pos>_name%` / `_value%` | lifetime top-10 leaderboard entry, `<stat>` one of `wins`, `finalkills`, `bedsdestroyed`, `winstreak`, `kills`, `level`; the middle segment is accepted and currently ignored by the resolver; `---`/`0` when the position is unranked |
| `%bedwars_ranked_<key>%` | the viewing player's ranked profile statistic by key |

### Ranked values (routed through the main expansion)

| Placeholder | Value |
|---|---|
| `%bedwars_rbw_leaderboard_<category>_<pos>_name%` / `_value%` | ranked leaderboard entry |
| `%bedwars_rbw_position%` | the player's ranked position |
| `%bedwars_rbw_stats_<key>%` | ranked profile statistic |
| `%bedwars_rbw_rank_color%` | ELO rank color |

The ranked queue count resolves through the dedicated ranked expansion only (`%ranked_queue_count%`); the `rbw_` routing does not carry it.

## Expansion 2, `%ranked_*%`

The dedicated ranked expansion resolves the same ranked values without the `rbw_` routing:

| Placeholder | Value |
|---|---|
| `%ranked_leaderboard_<category>_<pos>_name%` / `_value%` | ranked leaderboard entry (field selects `name` or `value`) |
| `%ranked_position%` | the player's ranked position |
| `%ranked_stats_<key>%` | `wins`, `finalkills`, `bedsdestroyed`, `winstreak`, `kills`, `level` |
| `%ranked_queue_count%` | players in the ranked queue |
| `%ranked_rank_color%` | ELO rank color |

## Expansion 3, `%cosmetics_*%`

Collection progress and selections per category. The per-category form covers ten categories, `<category>` is one of: `victory_dance`, `final_kill`, `death_cry`, `shopkeeper_skin`, `kill_message`, `glyph`, `bed_destroy`, `wood_skin`, `projectile_trail`, `spray`.

| Placeholder | Value |
|---|---|
| `%cosmetics_<category>_unlocked%` | owned entries of the category |
| `%cosmetics_<category>_total%` | total entries of the category |
| `%cosmetics_<category>_percentage%` | collection completion in percent |
| `%cosmetics_<category>_selected%` | the player's current selection (`none` when nothing is selected) |

Operators and holders of `bedwars.cosmetics.admin` / `bedwars.cosmetics.use.all` resolve every collection as fully unlocked.

Selections and owned/total counts also resolve as short forms, `<x>` per category:

| Placeholder | Value |
|---|---|
| `%cosmetics_owned_vd%` · `%cosmetics_owned_finalkill%` · `%cosmetics_owned_dc%` · `%cosmetics_owned_bbe%` · `%cosmetics_owned_spray%` · `%cosmetics_owned_ws%` · `%cosmetics_owned_shopkeeper%` · `%cosmetics_owned_pt%` · `%cosmetics_owned_km%` · `%cosmetics_owned_gly%` · `%cosmetics_owned_island%` | owned counts per category (victory dances, final kills, death cries, bed destroy effects, sprays, wood skins, shopkeeper skins, projectile trails, kill messages, glyphs, island toppers) |
| `%cosmetics_selected_vd%` · `%cosmetics_selected_finalkill%` · `%cosmetics_selected_dc%` · `%cosmetics_selected_bbe%` · `%cosmetics_selected_spray%` · `%cosmetics_selected_ws%` · `%cosmetics_selected_skin%` · `%cosmetics_selected_pt%` · `%cosmetics_selected_km%` · `%cosmetics_selected_glyph%` · `%cosmetics_selected_islandtopper%` | the selected cosmetic per category |
| `%cosmetics_total_vd%` · `%cosmetics_total_finalkill%` · `%cosmetics_total_dc%` · `%cosmetics_total_bbe%` · `%cosmetics_total_spray%` · `%cosmetics_total_ws%` · `%cosmetics_total_shopkeeper%` · `%cosmetics_total_pt%` · `%cosmetics_total_km%` · `%cosmetics_total_gly%` · `%cosmetics_total_island%` | the category's total entry count |

> Island toppers are a physical island decoration rather than a menu selection, so they resolve through the short forms only: `owned_island` returns the owned count, `total_island` the shipped entry count and `selected_islandtopper` always returns `none`.

## Registering and using

PlaceholderAPI must be installed (it is the one required plugin dependency). The expansions register themselves at boot and persist across reloads. Test any placeholder in-game with:

```
/papi parse me %bedwars_player_status%
/papi parse me %bedwars_wins%
/papi parse me %cosmetics_spray_percentage%
```

For the API behind these values (and how to listen for the events that update them), see the [developer API](../developer-api.md).
