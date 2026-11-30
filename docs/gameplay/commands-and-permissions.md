# Commands & permissions

The complete command surface of BedWars, as registered in the current build's command registry (`Configs/commands.yml`) and `plugin.yml`.

## The command registry

Nearly every command, root commands and `/bw` subcommands, can be **individually toggled on/off and given a custom permission** in `Configs/commands.yml` (89 toggle nodes; `/bw menu` is deliberately permanent and a few console/setup utilities are not registry-toggled). Disabling a parent node disables its whole subtree (disabling `BW` removes every `/bw` subcommand).

`/bw` and `/bedwars` are the same tree: the second label registers while `COMMANDS.ALIASES.BEDWARS-ALIAS` stays enabled (default), so a network that prefers one canonical label can switch the alias off. The `INVISPRACTICE` node ships toggled off in the registry while the Invis Practice backend is being reworked, and the two temporarily-disabled add-on trees (`PRACTICE`, `PRIVATEGAMES`) keep their nodes and answer with the developer notice.

`PREFIX-FREE-ROOTS` optionally exposes chosen subcommands without the `bw` prefix (e.g. enabling `/cosmetics` and `/quickbuy` next to their `/bw` forms), default: none.

## Root commands

| Command | Purpose |
|---|---|
| `/bw` | The main tree, below. `/bedwars` is a switchable alias (`COMMANDS.ALIASES.BEDWARS-ALIAS.ENABLED`) |
| `/spectate` · `/spec` | Spectate a running arena or a specific player (enabled for all players by default, throttled per player) |
| `/party` (aliases `/p`, `/pc`) | Party system, invites, warp, polls, chat (see [player systems](player-systems.md#parties)) |
| `/stats` | Personal statistics menu |
| `/shout` | Shout across the arena chat (2 s cooldown; `!` prefix also triggers it) |
| `/rejoin` | Rejoin your running arena within the rejoin window |
| `/leave` | Leave the current arena |
| `/replay` | Replay system, browse and watch recorded matches |
| `/quests` | Daily / weekly quests |
| `/hotbar` | Hotbar manager (category-to-slot preferences) |
| `/spawn` | Return to the arena spawn / lobby |
| `/map` | Map selector |
| `/practice` · `/bwpracticeadmin` | Practice add-on (temporarily disabled) |
| `/invispractice` | Invis Practice standalone root, ships **toggled off** in the command registry (`INVISPRACTICE.ENABLED: false`); the live route is `/bw ranked invispractice` and the Ranked menu (see [player systems](player-systems.md#ranked)) |
| `/privategames` | Private Games add-on (temporarily disabled) |

## The `/bw` tree

**Player-facing**

| Subcommand | Purpose |
|---|---|
| `join` | Join an arena, `map <arena>`, `group <group>`, `random`, or with permission `forcejoin` |
| `join ranked` | Join the ranked queue |
| `leave` · `quit` | Leave the current arena |
| `gui` · `map-gui` | The `/bw menu` hub and the map selector GUI |
| `stats` | Statistics (also root `/stats`) |
| `leaderboard` | `create` / `remove` / `list` / `tp` leaderboard holograms |
| `cosmetics` | `menu`, `search`, `help`, `set`, `setplayerlocation`, `setpreviewlocation`, `setislandtopperposition` |
| `upgradesmenu` | Team upgrades menu |
| `teleporter` | Spectator teleporter |
| `quests` | Quests menu |
| `replay` | Replay system |
| `ranked` | Ranked info/queue |
| `level` | Level / XP info |
| `hotbar` | Hotbar manager, with `/bw hotbar search <query>` fast category search |
| `quickbuy` | Quick Buy editor, with `/bw quickbuy search <query>` fast item search |
| `spawn` | Spawn / lobby return |
| `npc` | Join-NPC management (permission-gated): `create`/`add`, `move` (repositions the NPC you look at), `remove`, `list`, `select`, `info`, `tp`, `setskin`, `setgroup`, `setname`, `holo <line1\\line2\\reset>` (edits the hologram of the NPC in sight, per-NPC override stored under `JOIN-NPC-HOLOGRAMS.<id>`, `reset` restores the stored name) |
| `help` | Command help |

**Operator & setup**

| Subcommand | Purpose |
|---|---|
| `setuparena` | Arena setup wizard, **Guided** (step-by-step with auto-validation), **Staff** (read-only audit), **Developer** (classic command set), see [arena setup](arena-setup.md) |
| `setup` | Setup-mode session controls |
| `setlobby` | Set the main lobby location (available on MULTIARENA and BUNGEE proxy roles) |
| `start` | Start / shorten the countdown; stays available through the STARTING countdown until it reaches the force-start threshold (default 5 s) |
| `forcestart` | Force-start the arena even below the minimum player count (permission-gated); a stuck STARTING arena is detected by a 1-second watchdog and repaired automatically |
| `admin` | Admin toolkit, freeze/unfreeze, revive, setteam, event skip/rollback, rotatebed, restorebed, timespeed, build mode (detail below) |
| `debug` | Live arena event feed for debugging |
| `process` | Server-side diagnostics command |
| `proxydebug` | Operations dashboard (admin only, OP or `bedwars.proxydebug`): server type and role, uptime, plugin version, live arena/player counts, per-add-on state with error flags, recent warning/error log entries and database (Mongo/Redis) statistics; on the BUNGEE LOBBY role it shows the proxy view |
| `version` | Build info with live TPS, worker-thread CPU and JVM heap |
| `clonearena` | Clone an arena (async, sub-second builds) |
| `enablearena` / `disablearena` | Enable/disable arenas (with confirmation menus for disable-all) |
| `arenagroup` | Arena group management |
| `build` | Admin build mode in protected areas |
| `maintenance` | `on` / `off` / `confirm` / `cancel` / `status` maintenance mode |
| `manager` | World manager, `list`, `info`, `import`, `load`, `unload`, `goto`, `delete` (native `.bw` worlds) |
| `reset` | Wipe player data (console-only) |
| `admin-login` | Password gate for protected accounts, **on by default**: `/bw admin-login <password>` unlocks a listed account (60 s timeout, 3 attempts, XP-bar countdown). It asks on **every join** by default (`SESSION-MINUTES: 0`), with a configurable `AUTO-LOGIN-BY-IP` window (10 minutes default) as the skip path; `addop` / `removeop` / `listops` manage per-OP random 16-character passwords (shown once, stored salted SHA-256). Configure in `Configs/admin-login.yml`, change the shipped password before going live |
| `reload` | Configuration reload (confirm menu, queued without lag, v0.6.2) |
| `remove` | Undo single setup placements (`spawn` / `bed` / `shop` / `upgrade` / `killdrops` / `waitingspawn` / `spectspawn` / `waitingpos`) |
| `save` | Save arena/world state (with confirmation menu) |
| `token` · `tph` | Economy token info (`/bw token`, `/bw tokens`); staff teleport-out (staff pull) |
| `pg` | Private Games add-on tree (temporarily disabled, answers with the developer notice) |

> The exact node set is the registry above, 89 nodes, and the `/bw help` output always reflects the live registry (disabled commands disappear from tab-completion and help).

### The `/bw admin` toolkit

| Subcommand | Purpose |
|---|---|
| `build` | In-arena admin build mode while the arena is PLAYING (auto-cleared on leave, disconnect or state change; beds and protected zones stay unbreakable) |
| `revive <team> [player]` | Rebuild a fully eliminated team's bed and return its still-spectating ex-members |
| `setteam <player> <team>` | Force a player onto a team (swaps alive players, targeted revive for spectators) |
| `rotatebed [team]` | Rotate a team's bed 180 degrees in place (twice restores the original orientation) |
| `restorebed <team> [confirm]` | Rebuild a team's destroyed bed |
| `skip-event` | Fire the current next event immediately |
| `rollback-event [steps]` | Roll the next event one stage back (never past the first event) |
| `timespeed [get/reset/0.25/0.5/1/2/4]` | Read or change the arena time-speed multiplier, `reset` returns to normal |
| `freeze` / `unfreeze <player\|team\|all>` | Hard-freeze a player or whole team (movement, menus, items, damage and commands blocked; dedicated frozen-team chat; persists across reconnects) |

### The `/party` tree

`help`, `invite` (or a bare player name), `accept`, `decline`, `leave`, `disband`, `remove`/`kick`, `promote`/`leader`, `transfer`, `demote`, `info`, `list`, `chat`, `mute`, `privacy`, `ignore`, `warp`, `home`, `sethome`, `delhome`, `poll`, `vote`, `merge`, `mergeaccept`, `mergedeny`, `kickoffline`.

## Permissions

Both namespaces work: the modern **`bw.*`** namespace and the legacy-compatible **`bedwars.*`** namespace (identical nodes). Defaults below are per `plugin.yml`:

| Node | Default | Grants |
|---|---|---|
| `bw.setup` / `bedwars.setup` | op | Arena setup commands and sessions; direct joins to Bungee game servers (setup/staff gate) |
| `bw.vip` / `bedwars.vip` | false | VIP slot priority when joining full arenas |
| `bw.admin` / `bedwars.admin` | op | Admin commands (force join, admin build, …) |
| `bw.forcejoin` / `bedwars.forcejoin` | op | `/bw join forcejoin` on the Bungee lobby |
| `bw.spectate` | true | Spectating games |
| `bedwars.forcestart` | op | Force-start arena countdowns |
| `bedwars.cmd.bypass` | op | Bypass blocked-command restrictions inside arenas |
| `bedwars.groups` | op | Manage arena groups |
| `bedwars.build` | op | Build in protected arena areas |
| `bedwars.clone` | op | Clone arenas |
| `bedwars.enableRotation` | op | Enable/disable arenas |
| `bedwars.npc` | op | Manage join NPCs |
| `bedwars.shout` | true | Use shout |
| `bedwars.shout.bypass` | op | Bypass the shout cooldown |
| `bedwars.tph` | op | Teleport players out of arenas (staff pull) |
| `bedwars.party` | true | Party commands |
| `bedwars.leaderboard.admin` | op | Create/remove leaderboard holograms |
| `bedwars.setup.bypass` | false | Teleport into worlds that are in setup mode |
| `bedwars.practice.use` | true | Practice command (while the add-on is enabled) |
| `bedwars.practice.admin` | op | Practice admin commands |
| `bedwars.practice.chat.spy` | op | Practice chat as spectator |
| `bedwars.teleportshield.bypass` | false | Bypass the arena teleport shield, must be granted explicitly by a permissions plugin; never default, never covered by the `bw.*` / `bedwars.*` wildcards |
| `bw.*` / `bedwars.*` | op | All of the above. In the `bw.*` namespace the wildcard also covers `bw.ranked.join`, `bw.ranked.tournament.start`, `bw.ranked.debug`, `bw.economy`, `bw.level`, `bw.stats.others`, `bw.replay.setwaiting`, `bw.proxydebug`, `bw.leaderboard.admin`, `bw.setup.bypass` and the practice trio `bw.practice.use` / `bw.practice.admin` / `bw.practice.chat.spy` |

**Command-node permissions:** on top of these, every one of the 89 command registry nodes can be given its own custom permission string in `Configs/commands.yml`, so a network can, for example, gate `/bw join ranked` behind a donor permission without touching plugin.yml nodes.

## Related API surface

Commands are themselves an extension point, implement `ParentCommand`/`SubCommand` from the API module to hang your own commands into the `/bw` tree with the same permissions, tab-completion and toggle/permission overrides: [developer API](../developer-api.md#custom-commands).
