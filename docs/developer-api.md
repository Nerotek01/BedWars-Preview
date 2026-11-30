# Developer API

BedWars ships a real public API: **40 Bukkit events, an add-on SPI, custom commands, utilities and PlaceholderAPI identifiers across 3 expansions**. It is the same API the plugin's own internal add-ons build against, and everything below is taken from the shipped API surface.

> **Status note:** the API is stable in shape but the plugin is pre-release, individual additions land with updates (which are frequent). Compile against the `bedwars_api` module; it is delivered with every distribution, and testers can request it through a [Discord ticket](https://discord.gg/JqUSGzWxxG).

## Getting the API instance

The API is registered in Bukkit's ServicesManager at boot:

```java
import com.nerotek01.bedwars.api.BedWars;
import org.bukkit.Bukkit;
import org.bukkit.plugin.ServicePriority;

BedWars api = Bukkit.getServicesManager().load(BedWars.class);
```

Your plugin should `softdepend: [Bed-Wars]` and fetch the API in `onEnable`.

## The API surface

`BedWars` (the root interface) hands out utilities covering every system:

| Utility | Covers |
|---|---|
| `getArenaUtil()` | Arena lookup (by player, name, identifier), spectating queries, autoscale pools, join queues |
| `getStatsUtil()` | Player stats: kills, final kills, wins, beds, games, resources |
| `getShopUtil()` | Shop interactions and quick-buy |
| `getTeamUpgradesUtil()` | Team upgrade state and purchases |
| `getScoreboardUtil()` / `getScoreboardManager()` | Sidebar and tab handling |
| `getAFKUtil()` | AFK state and generator-collect gating |
| `getPartyUtil()` | Party state (internal or adapter-provided) |
| `getAddonRegistry()` | The external add-on SPI, below |
| `getSetupSession()` / `isInSetupSession()` | Arena setup session probes |
| `getRestoreAdapter()` / `setRestoreAdapter()` | World restore adapters, replace the default `.bw` engine if you have your own |
| `getVersionSupport()` | The 1.8.8 NMS layer |
| `getLanguageByIso()` / `getPlayerLanguage()` / `getDefaultLang()` | The localization system |
| `getServerType()` / `isAutoScale()` / `getLobbyWorld()` / `getVersion()` | Server topology |

## Writing an external add-on

The add-on SPI (`BedWarsAddon`) gives a third-party plugin its own lifecycle, data folder and full API access. This is a complete, working skeleton:

```java
import com.nerotek01.bedwars.api.BedWars;
import com.nerotek01.bedwars.api.addon.BedWarsAddon;
import org.bukkit.plugin.java.JavaPlugin;

public final class MyAddon extends JavaPlugin implements BedWarsAddon {

    @Override public String getAddonId()     { return "my-addon"; }   // [a-z0-9-], stable
    @Override public String getAddonName()   { return "My Add-on"; }
    @Override public String getVersion()      { return "1.0.0"; }
    @Override public String getAuthor()       { return "You"; }

    @Override
    public void onEnable(BedWars api) {
        // called once, with the live API instance.
        // Your data folder: plugins/Bed-Wars/Addons/my-addon/
        // (created for you on registration)
        api.getArenaUtil().getArenaByName("bedwars_map_1"); // full API access
    }

    @Override
    public void onDisable() {
        // stop tasks, release resources
    }
}
```

Registration in your `onEnable`:

```java
Bukkit.getServicesManager()
      .load(BedWars.class)
      .getAddonRegistry()
      .registerAddon(this);
```

The registry manages the whole lifecycle: it creates `Addons/<addon-id>/`, calls `onEnable(api)` at registration and `onDisable()` at BedWars shutdown or explicit unregister. Duplicate/invalid ids and throwing `onEnable` are caught and logged, registration returns the created data folder, or `null` on failure. `getDataFolder(addonId)`, `isRegistered(addonId)`, `getAddons()` and `unregisterAddon(addonId)` round out the registry API.

## The event catalogue, 40 Bukkit events

All events are ordinary Bukkit events: register a normal `Listener` for them. Grouped exactly as they live in the API module:

| Group | Events |
|---|---|
| **Player** | `PlayerJoinArenaEvent`, `PlayerReJoinEvent`, `PlayerLeaveArenaEvent`, `PlayerFirstSpawnEvent`, `PlayerReSpawnEvent`, `PlayerBaseEnterEvent`, `PlayerBaseLeaveEvent`, `PlayerKillEvent`, `PlayerBedBreakEvent`, `PlayerGeneratorCollectEvent`, `PlayerLevelUpEvent`, `PlayerXpGainEvent`, `PlayerAfkEvent`, `PlayerLangChangeEvent`, `PlayerInvisibilityPotionEvent`, `PlayerDreamDefenderSpawnEvent`, `PlayerBedBugSpawnEvent` |
| **Gameplay** | `GameStateChangeEvent`, `NextEventChangeEvent`, `GeneratorUpgradeEvent`, `GameEndEvent`, `TeamAssignEvent`, `EggBridgeThrowEvent`, `EggBridgeBuildEvent`, `TeamBedRestoredEvent` |
| **Shop** | `ShopOpenEvent`, `ShopBuyEvent`, `ShopPostPurchaseEvent` |
| **Team** | `TeamEliminatedEvent` |
| **Upgrades** | `UpgradeBuyEvent` |
| **Server / arena lifecycle** | `ArenaEnableEvent`, `ArenaDisableEvent`, `ArenaRestartEvent`, `SetupSessionStartEvent`, `SetupSessionCloseEvent` |
| **Spectator** | `SpectatorTeleportToPlayerEvent`, `SpectatorFirstPersonEnterEvent`, `SpectatorFirstPersonLeaveEvent` |
| **Sidebar** | `PlayerSidebarInitEvent` |
| **Party** | `PartyDisbandEvent` |

Example, react to a bed break:

```java
public final class BedWarListener implements Listener {

    @EventHandler(ignoreCancelled = true)
    public void onBedBreak(PlayerBedBreakEvent e) {
        Player breaker = e.getPlayer();
        // e exposes the arena, the team whose bed fell and the breaker's team
    }
}
```

Example, veto or modify a shop purchase:

```java
@EventHandler
public void onShopBuy(ShopBuyEvent e) {
    if (shouldBlock(e)) {
        e.setCancelled(true);
    }
}
```

## Custom commands

The command layer is itself an API: implement `ParentCommand` / `SubCommand` (from `com.nerotek01.bedwars.api.command`) to hang your own commands into the `/bw` tree with the same permissions, tab-completion and toggle/permission overrides the built-in command tree gets in `Configs/commands.yml` (89 toggle nodes).

## The ranked gameserver protocol

Ranked play speaks to the hosted Ranked bot over a documented protocol, so operators and developers know exactly what the transport does (the bot server itself is hosted and maintained by our partner giqnt, the connection is set up free of charge through Discord):

- **Identity**: the server is identified by its gameserver token; the bot socket lives at `<ws-base-url>/ws/gameserver` and every request carries a `Bed-Wars/<version>` User-Agent.
- **Game lifecycle**: `game.create` is idempotent per game id (a duplicate gets the original result), success is answered at countdown start, `game.list` answers with started and ended games, and failed starts are reported to `/server-games/<id>/start-failure`.
- **Results**: result reporting to `/server-games/<id>/result` includes each player's uuid and retries on api downtime for about 10 minutes; games hosted on arenas that are disabled are dropped and voided through `game.list`.
- **Thread safety**: WebSocket handlers run on the main thread, so arena and player state is never touched off-thread.
- **Failure isolation**: the ranked profile fetch at pre-login is bounded to two seconds, so a slow or down ranked api can never stall logins; the fetch continues in the background and the profile lands in the cache when it completes.
- **Boundary validation**: remote gameserver messages and game ids are validated before any arena action uses them, `player.message.send` payloads are clamped to 256 characters and `game.create` ids must match `[A-Za-z0-9-]` (max 64).

## PlaceholderAPI, 3 expansions

| Expansion | Sample identifiers |
|---|---|
| `bedwars` (main) | `%bedwars_version%`, `%bedwars_online_players%`, `%bedwars_server_ip%`, `%bedwars_arena_players%`, `%bedwars_arena_state%`, `%bedwars_team_alive%`, `%bedwars_team_color%`, `%bedwars_player_team%`, `%bedwars_language%`, plus per-player stats (`wins`, `finalkills`, `fkdr`, `wlr`, `bedsdestroyed`, …), and ranked values via the `rbw_` routing |
| `ranked` | Ranked stats and profile values (`%ranked_stats_*%`, `%ranked_position%`, …) |
| `cosmetics` | Selected/owned cosmetics, per-category collection values plus `owned_`/`selected_`/`total_` short forms |

The main expansion resolves both `%bedwars_<key>%` (self) and `%bedwars_<key>_<player>%` (target player) forms for stats. The complete identifier reference: [gameplay/placeholders](gameplay/placeholders.md).

## Extending further

- **RestoreAdapter**, swap the world restore engine for your own.
- **Party / Level adapters**, plug your network's existing party or leveling system into the plugin.
- **Localization**, ship `language<iso>.yml` files; players pick their language individually.

If something you need is missing from the API, ask in a [Discord ticket](https://discord.gg/JqUSGzWxxG), API surface has grown with every update cycle and feature requests shape it.
