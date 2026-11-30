# Match flow & rules

The lifecycle of one BedWars match, from the waiting lobby to the game-end screen, with the real default values of the current build. All timings are per-arena-group configurable; ranked arenas keep their own slightly faster generator curve.

## Match states

An arena is a small state machine:

```
waiting ──▶ starting ──▶ playing ──▶ restarting ──▶ (world reset) ──▶ waiting
```

| State | What happens |
|---|---|
| **waiting** | Players join, teams preview, generators idle. Hunger does not deplete while waiting (default). |
| **starting** | The start countdown runs. The map is already loaded, countdowns, not world loading, gate the start. |
| **playing** | Beds are live, generators run, shop and upgrades open, sudden death may trigger. |
| **restarting** | Game-end screen, restart countdown (15 s default), then the world resets through the native `.bw` engine and the arena returns to waiting. |

## Starting the match

| Setting | Default | Notes |
|---|---|---|
| Start countdown | **25 s** | Regular match start |
| Shortened countdown | **3 s** | When at least **half the arena** is full (ratio 0.5), the classic BedWars "half full, fast start" |
| Force start | **5 s** | `/bw start` (permission-gated) and force-start |
| Countdown milestones | 60 / 50 / 40 / 30 / 20 / 10 | Title + sound announcements during the countdown, the list is configurable and an empty list disables the announcements; at the 25 s default start only the milestones inside the window (20, 10) fire |
| Spawn protection at start | 2,000 ms | Every player is briefly invulnerable as the match begins |

## Beds, lives and elimination

- Every team starts with a **bed** on its island. The bed is the team's life: **while it stands, dead players respawn; once destroyed, every death is final.**
- Breaking an enemy bed awards a **bed destroyed** statistic (and XP, see [player systems](player-systems.md#xp--levels)).
- A kill scored on a player whose bed is already gone is a **final kill**. Team elimination happens when a team has no bed and no living players.
- **Last-hit credit window: 15 s.** A hit older than this no longer credits the killer, falls, void and self-inflicted damage are attributed correctly, not just to whoever swung last.
- **Void-grace** protections catch mid-air exploits near the island edge (configurable).

## Respawn and rejoin

| Setting | Default | Notes |
|---|---|---|
| Respawn countdown | **5 s** | After death, while the bed stands |
| Respawn invulnerability | 1,500 ms | Anti-spawnkill grace |
| Respawn interaction protection | 5,000 ms | Blocks PVP damage and sensitive block interactions right after respawn |
| Rejoin window | **120 s** | Disconnect mid-match and you can rejoin your running arena |
| Rejoin cooldown | 15 min | Prevents instant rejoin abuse after leaving |
| Hold game for last team member | off | Optional: pause elimination pressure for a team's last reconnecting player |
| Elimination invulnerability | 100 ticks | Granted as a player is eliminated / moves to spectators |
| Leave invulnerability | 60 ticks | Granted as a player leaves a running arena |

**Respawn-state chat**: while a player is respawning, their messages use a dedicated gray `[RESPAWNING]` prefix before the team tag and are visible only to their own team; shout (the `!` prefix, the shout word and `/shout`) is blocked while respawning.

**Whole-team abandon grace** (on by default, `TEAM-ABANDON-GRACE.*` in `Configs/gameplay.yml`): when a whole team leaves a running match (disconnect, `/bw leave`, AFK kick), the match does **not** end, it is held for **300 s** so the team can come back. Their bed stays intact during the hold (if the bed is destroyed during it, the game ends immediately, that team can never return). When the window expires with nobody back, the team is eliminated and the game ends. A broadcast with `{team_color} {team_name} {minutes} {seconds}` placeholders announces the hold and the return.

**Leave drops** (v0.6.4, `ARENA-SETTINGS.LEAVE-ITEM-DROP` in `Configs/gameplay.yml`): what drops when a player leaves mid-game is a three-mode switch, `VALUABLES` (default, only diamonds, emeralds and gold ingots), `CUSTOM` (a configured material list) and `ALL` (everything except the plugin's own and permanent items). Custom Bed-Wars items, shop-tagged items and permanent hotbar items like the compass never drop in any mode, and the loot lands on the exact block the player left from (`DROP-ITEMS-ON-LEAVE`).

**AFK handling** (in-match, `ENABLE-AFK-KICK` + `AFK.*` in `Configs/gameplay.yml`, configurable):

| Setting | Default |
|---|---|
| Flagged AFK after | 30 s without activity |
| Removed | 300 s after the flag (5 minutes idle in total) |
| Chat warning | 60 s before the removal, once per AFK window |
| Generator collect block | collection stops 120 s after the AFK flag, resources keep spawning but an AFK player stops harvesting them |

The separate **anti-AFK add-on** (`ANTI-AFK` in `Configs/antiafk.yml`, on by default) covers the idle cases outside the match loop: the **waiting room** moves an AFK joiner out after 180 s (warned 60 s before, so a stale lobby never blocks the start) and **replay viewers** are warned twice (300 s and 120 s before) and kicked after 900 s, so an idle viewer never pins a replay world forever. The kick action is configurable per case, `LOBBY` (default) kicks to the lobby, `SERVER` transfers the player to a configured target server instead of disconnecting them.

## The match timeline

Default next-event schedule (seconds from match start):

```
0:00  match start, spawn protection 2 s
5:00  Beds Destroy, every bed becomes breakable
10:00 Ender Dragon, sudden death begins
18:00 Game End, hard force-end, 480 s (8 min) after the dragon spawned
```

Each next-event carries its own sound (7 event types with per-event sounds: Diamond II/III, Emerald II/III, Beds Destroy, Ender Dragon, Game End). The event timer is shown live on the sidebar; operators can **skip or roll back** a stage (`/bw admin rollback-event` re-arms the stage with a 60 s countdown).

## Sudden death, the ender dragons

When the dragon event fires, **one dragon per remaining team** spawns (default) at 10 blocks above the arena and the match enters its endgame pressure phase:

| Dragon behavior | Default |
|---|---|
| Flight speed | 0.75 blocks/tick, with per-dragon speed (±12 %) and altitude (±3 blocks) variance |
| Steering | 6°/tick turn rate, 8-tick ray lookahead, obstacle avoidance enabled |
| Pattern | roams the map (140-tick cruises), then locks a victim and hunts (every 120 ticks): **orbits the target at radius 6 before diving** |
| Targeting preference | players whose team **still owns a bed** (both bed-owner and bedless preferences are configurable) |
| Melee | 3 half-hearts of damage, 3.5-block reach, 1.5 s cooldown, knockback 1.35 vertical / 0.75 horizontal |
| Fireballs | **off by default**, vanilla sudden death has none; can be enabled with full tuning (interval, explosion size, damage, inaccuracy) |
| Block chewing | enabled, the dragon chews through placeable blocks it collides with (up to 8 blocks per sweep, every 8 ticks, 3-block radius), with flying debris animation, and the destruction is recorded into the replay |
| Deposit chests | dragon head sweeps break deposit chests / ender chests on contact and clear their holograms (contents scatter is configurable) |
| Bed-area shields | bed-area protection stops 60 s after sudden death begins |

## The final minute

The last 60 seconds before the force-end are a deliberate pressure window:

| Mechanic | Default behavior |
|---|---|
| **TNT rain** | waves of **4 primed TNT** every 30 ticks, falling from height 12–20, 60-tick fuse, lands before detonating, breaks the map, a 20-block margin from arena edges |
| **Erosion** | standing blocks crumble under players' feet, a block stood on for **3 s** breaks (check every 5 ticks), with break animation |

Both are individually switchable, as is generator-pillar clearing at sudden death.

## In-match protections

| Protection | Default |
|---|---|
| **Teleport shield** | blocks foreign teleports in/out of arenas (5 s plugin-issued permits; nether/end portals cancelled inside arena worlds; bypass only with an explicit `bedwars.teleportshield.bypass` grant, never op, never the wildcards) |
| **Ender pearl guard** | enabled, catches pearl-on-fireball landings with precise ray hit detection (0.925 radius), snap-back correction (max 4 blocks) and pending-hit TTL, so pearls cannot be used to glitch out of arenas |
| **Pearl on death** | a pearl thrown before death is removed the moment its thrower dies, it can never land afterwards and teleport the respawned (or spectating) player to where it hit |
| **Pearl teleport guard** | a four-layer guard cancels every illegal pearl teleport outright instead of adjusting it: dead players, cross-world landings, landings outside the world-border firewall and non-participants (spectators, respawn-session players, waiting lobby); the pearl landing sound only plays inside a live match |
| **Liquid placement near spawns** | blocked within 5 blocks XZ of team spawns, 8 blocks above spawn |
| **Water height limit** | water/lava buckets cannot be placed below Y=50 inside arenas |
| **Spawn-phase hunger** | hunger depletion disabled by default both while waiting and in-game |
| **Blocked commands** | a configurable blocked-command list applies inside arenas (bypass permission exists) |
| **Bed placement** | placing bed blocks inside arenas is blocked, and leftover foreign bed placements are swept away by an NMS chunk sweeper (the sweep is recorded into the replay when configured) |
| **Cactus defense** | placing a block next to (or under) a cactus no longer shatters it inside playing arenas, so cactus bed defense survives block placement |
| **Hand fire extinguishing** | disabled by default |

**Lobby protections** (outside arenas): item frames cannot be touched, fire cannot be lit or extinguished by hand, the weather never changes, items cannot be dropped and PVP is off; inside arenas, item frames and the weather stay protected the same way.

## Game end

- Restart countdown: **15 s** on the game-end screen (MULTIARENA evacuation delay configurable).
- The game-end summary shows a chat top and a sidebar top ordered by the chosen statistic (default `kills`; per-statistic hiding of empty entries).
- Eliminated players can be included or hidden from the summary (hidden by default).
- The winning team gets the game-end celebration; **play again** carries teams straight into the next match of the same arena group.
- Statistics, XP and rewards are granted at this point, see [player systems](player-systems.md).
