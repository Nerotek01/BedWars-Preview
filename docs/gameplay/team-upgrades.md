# Team upgrades & traps

Team upgrades are bought with **diamonds** through the team upgrades menu (NPC or `/bw upgradesmenu`). Defaults below are the shipped values; the entire menu, icons, tiers, prices, effects, is data-driven with per-group and per-map overrides, and ranked arenas can apply purchase restrictions while the Ranked add-on is active.

## The six upgrade tracks

| Track | Tier costs (diamonds) | Effect per tier |
|---|---|---|
| **Sharpened Swords** | 4 | Sharpness I on every team member's sword |
| **Reinforced Armor** | 2 / 4 / 8 / 16 | Protection I → IV on every team member's armor |
| **Maniac Miner** | 2 / 4 | Haste I → II for the whole team |
| **Forge** | 2 / 4 / 6 / 8 | accelerates the island generators, see below |
| **Heal Pool** | 1 | Regeneration for everyone on the base island |
| **Feather Falling boots** | 1 / 2 | Feather Falling I → II on team boots |

### Forge, tier by tier

| Forge tier | Iron | Gold | Emerald |
|---|---|---|---|
| I | 2 items / 1.5 s | 1 / 4 s | None |
| II | 2 items / 1 s | 1 / 3 s | None |
| III | 3 items / 1 s | 1 / 3 s | 1 / 20 s (island spawner unlocks) |
| IV | 3 items / 1 s | 1 / 2 s | 1 / 10 s |

The Forge is the economy pivot of every match: tier III is the moment a team's island stops being purely an iron economy.

## The four traps

Traps are defensive purchases that arm in the team's trap queue and trigger when an **enemy enters the base island**:

| Trap | Effect (default) |
|---|---|
| **Trap 1, Blindness + Slow** | enemy gets Blindness II and Slowness II for 5 s |
| **Trap 2, Team speed** | your whole team on the base gains Speed I for 15 s |
| **Trap 3, Alarm** (custom announce) | removes **invisibility** from the intruding enemy and announces the breach |
| **Trap 4, Mining fatigue** | enemy gets Mining Fatigue II for 7 s |

### The trap queue

| Setting | Default |
|---|---|
| Queue slots (armed traps at once) | **3** |
| First trap price | **1 diamond** |
| Each next trap adds | +1 diamond (1, 2, 3, 4, …) |
| Currency | diamonds |

The upgrades menu shows the three queue slots as stained-glass panes with the armed trap count; traps fire in queue order when enemies walk in, which is exactly what Magic Milk counterplays (30 s base-enter suppression).

## Menu layout

The default upgrade menu places the tracks and traps in two upper rows, Sharpened Swords / Reinforced Armor / Maniac Miner at slots 10–12 with the first three traps beside them at 14–16, then Forge / Heal Pool / Feather Falling boots at 19–21 with the fourth trap at 23; a stained-glass separator row (27–35) sits under them and the three trap-queue slots close the menu at 39–41. Every slot, icon, name, lore, price and receive-action is configurable in `upgrades.yml` (menu content is a simple `<component>,<slot>` list), and any `<name>-UPGRADES-SETTINGS` section can define its own layout per arena group or per map.

## For developers

`UpgradeBuyEvent` fires on every purchase; `TeamUpgrade`/`UpgradeAction`/`TrapAction` are the API shapes the built-in menu system is built on, see the [developer API](../developer-api.md).
