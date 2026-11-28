# Arena setup

How a BedWars map gets created and edited: `/bw setuparena <name>` opens the **Setup Method Selection menu** with three genuinely distinct modes. Each mode carries its own limited command set (everything else is denied with a clear message while the session runs, for admins and players alike), its own scoreboard, and its own toolset. Every location type you place is verified as you go, so a map cannot be saved half-configured.

## The three setup modes

| Mode | Color | Built for |
|---|---|---|
| **Guided** | green | First-time setup: a step-by-step wizard that walks the editor through every placement |
| **Staff** | gold | Auditing an existing map: a read-only configuration report, the only action is `save` |
| **Developer** | red | The classic full command set, unrestricted, for experienced map makers |

### Guided setup

Step-by-step wizard with rotating guide holograms, interactive click-to-run chat messages for the waiting lobby and team creation, automatic validation hints, speed and night vision helpers, and a dedicated GUIDED SETUP scoreboard. It covers the wizard essentials: teams, spawns, beds, shop and upgrade NPCs, generators, `settype`, `save`, plus the guided-only `autocreateteams`.

### Staff setup (read-only audit)

On entry it prints a **full configuration summary report** with green/red status indicators: arena type, team size, teams, spawns, beds, waiting lobby, spectator spawn, shop and upgrades NPCs, kill drops, island generators and build height. No guide holograms, no movement buffs, a dedicated STAFF REVIEW scoreboard, and exactly one available action: `save`.

### Developer setup

The classic unrestricted command set, including the advanced placements (`setspectspawn`, `setkilldrops`, `setmaxinteam`, `setmaxbuildheight` and direct generator-tier arguments), speed and night vision helpers, and a dedicated DEVELOPER SETUP scoreboard. The entry chat stays clean, the full command list lives behind `/bw setup`.

## Inside a setup session

- **Only arena setup commands** (plus `/bw setup` itself) can be executed or tab-completed; every other BedWars subcommand is blocked with a clear setup-mode message
- `/bw setup` prints the same bordered layout as `/bw`, the command looks identical whether typed directly or reached from the menu, and it lists only the commands available in the active mode
- **Duplicate placements are rejected**: each team can hold exactly one spawn, bed, shop and upgrade NPC; re-running a location command for a configured team is denied with an error message and a sound cue instead of silently overwriting
- `/bw save` **requires confirmation**: the first run prompts for `/bw save confirm` (commit, teleport to lobby, persist, clean up holograms) or `/bw save cancel`, which fully tears the session down, no config is written, all setup holograms are removed and the editor is returned to the lobby
- The **invisible world border is enforced exactly like in a live arena**: the arena's own `world-border.enabled` / `world-border.size` define the bounds, editors crossing the border are returned to their last safe position and placement outside is denied
- **Chest-lock holograms** update incrementally: placing a chest or ender chest spawns exactly its own hologram (with a second stacked line, "Deposit is set automatically"), breaking it removes exactly that hologram
- Setup worlds disable fire spread, daylight cycle, weather and mob spawning, and protect chests while the session runs
- A **void-safety teleport** returns the editor to the waiting lobby spawn once if they fall, with a cooldown so the message never spams, and flight is re-enabled automatically afterwards
- The **Setup Effects menu** (item frame in hotbar slot 4) offers Speed levels (II through X), a night vision toggle and the protection-ruler toggle, plus an info book
- Every set location carries a **rotating particle ring marker** (team spawns, beds, shops, upgrades, kill drops, team island generators, public diamond/emerald generators, the waiting lobby and the spectator spawn) at a 1.2 block radius, team-colored, green for emerald and aqua for diamond generators, rendered through lightweight 1.8.8 particle packets and fully cleaned up when the session closes
- All three setup scoreboards show the date plus a **unique per-session setup id**, mirroring the arena sidebars
- Setup sessions are fully isolated: per-session state (like the item-frame menu's generator-effects toggle) never writes shared configuration, so two concurrent setups cannot interfere
- Double-shift toggles the floating status hologram; the rotating guide holograms are exclusive to Guided mode and can never be re-enabled in Staff or Developer mode

## Auto-detection tools

| Command | Mode | What it does |
|---|---|---|
| `/bw autocreateteams` | Guided | Scans the world for **wool clusters** and registers a team per cluster. Scan parameters (search radius, Y range, wool-cluster threshold, result timeout) come from `setup.auto-create-teams.*`, the active values are shown in the command's hover tooltip, and the radius is clamped to the arena's configured `world-border.size`, wool outside the border is never reported. If no wool or no cluster meets the threshold, a clean red message explains the cause and the fix |
| `/bw autogenerators` (alias `/bw autogen`) | Guided + Developer | Scans for **3x3 horizontal areas of diamond or emerald blocks** and registers a shared generator at each cluster's center. Parameters live under `setup.auto-generators.*`; duplicates against existing `generator.Diamond` / `generator.Emerald` entries are skipped, and clusters detected outside the arena border are rejected with a clean error that reports how many were skipped |

## The setup-session commands

| Command | Purpose |
|---|---|
| `/bw createteam <name> <color>` | Create a team |
| `/bw removeteam <name>` | Remove a team |
| `/bw autocreateteams` | Auto-detect teams from wool clusters (Guided mode only) |
| `/bw setspawn <team>` | Set a team's spawn point (rejects duplicates) |
| `/bw setbed <team>` | Set a team's bed location (rejects duplicates) |
| `/bw setshop <team>` | Set the team's shop NPC location (rejects duplicates) |
| `/bw setupgrade <team>` | Set the team's upgrade NPC location (rejects duplicates) |
| `/bw addgenerator <type> [team]` | Add a generator (diamond/emerald shared, iron/gold/upgrade team) |
| `/bw autogenerators` · `/bw autogen` | Auto-detect 3x3 diamond and emerald block clusters (see above) |
| `/bw removegenerator` | Remove a generator |
| `/bw settype <type>` | Set the arena game type |
| `/bw setwaitingspawn` | Set the waiting lobby spawn |
| `/bw waitingpos <1/2>` | Set the waiting lobby removal selection points |
| `/bw setspectspawn` | Set the spectator spawn (Developer mode only) |
| `/bw setkilldrops` | Set the kill drops location (Developer mode only) |
| `/bw setmaxinteam <size>` | Set the team size (Developer mode only) |
| `/bw setmaxbuildheight <height>` | Set the max build height (Developer mode only) |
| `/bw remove <target>` | Undo a single placement, `<target>` is one of `spawn` / `bed` / `shop` / `upgrade` / `killdrops` / `waitingspawn` / `spectspawn` / `waitingpos` |
| `/bw save` | Save the arena, with the confirm/cancel flow above |

## Lifecycle safety

- Every setup hologram (team markers, generator markers, lobby and spectator markers, chest locks, the floating status and guide holograms, per-command confirmation stands) carries an internal marker; delayed refresh tasks are cancelled and liveness-guarded when the session ends
- The session close **sweeps every remaining setup hologram from the world before the map is saved**, so setup holograms can never leak into the saved arena template or appear during live games, no matter whether the session ends via save, cancel, GUI close or disconnect
- Arena worlds additionally **self-heal on load**: leftover setup holograms from previously saved templates are removed automatically when the arena initializes for a game
- Setup worlds load exclusively through the World-Manager adapter, so a world is never loaded twice through parallel Bukkit world creation, store locks are always released on close, and the adapter owns the full unload, reload and teleport sequence on session start
- Cancelling the method selection (ESC, disconnect or abort) closes the open menu, returns the editor to the lobby when they stand inside the setup world, and unloads the world the session had loaded
