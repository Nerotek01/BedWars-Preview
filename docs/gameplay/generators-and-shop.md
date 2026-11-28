# Generators & shop

The economy of BedWars: where resources come from, what they buy, and the specials that decide fights. All values are the shipped defaults of the current build; generators, shop contents and prices are fully configurable per arena group and per map (ranked arenas keep their own slightly faster generator curve).

## Island generators, iron & gold

Every team island has a base generator that spawns **iron** and **gold**:

| Resource | Base rate | Spawn limit | First-minute "spawn phase" |
|---|---|---|---|
| **Iron** | 1 item / 1.0 s | 48 on the ground | first 60 s at **0.5 s** per item |
| **Gold** | 1 item / 10 s | 16 on the ground | first 30 s at **3 s** per item |

- Ranked curve: identical except the iron ground limit rises to 64, ranked games feed faster bridge economies.
- Eliminated teams shut their island generators down when `disable-generator-for-empty-teams` is enabled: after the last member's final death the generators stop dropping resources and their holograms are removed for good.
- **Forge upgrades** accelerate the island generator per team tier (see [team upgrades](team-upgrades.md#forge-tier-by-tier)):
  Tier 1 → iron 1.5 s ×2 + gold 4 s · Tier 2 → iron 1 s ×2 + gold 3 s · Tier 3 → adds an island emerald spawner (20 s) · Tier 4 → island emerald at 10 s + gold 2 s.
- Generator **holograms** show the resource countdown (stacked holograms at 2.6 blocks above the generator, 0.30 line spacing).
- The spinning ore block over the generator rotates 4°/tick with skull-bob animation, is animated only within 64 blocks of a viewer, and uses custom skull textures (configurable to any item or player head).
- Drops stack as ground piles (stacking into single merged stacks is a switch, off by default).

## Ore generators, diamond & emerald

Mid-map ore generators are the strategic resource, in three tiers each:

| Tier | Diamond | Emerald | Tier starts at |
|---|---|---|---|
| I | 1 item / 30 s (limit 4) | 1 item / 60 s (limit 2) | match start |
| II | 1 item / 20 s (limit 6) | 1 item / 50 s (limit 4) | **6:00** (emerald 12:00) |
| III | 1 item / 15 s (limit 8) | 1 item / 40 s (limit 6) | **18:00** (emerald 24:00) |

Tier upgrades are announced as next-events (Diamond II/III, Emerald II/III) with their own sounds. `GeneratorUpgradeEvent` fires for API listeners.

## Resource pickup rules

| Rule | Default |
|---|---|
| Enemy pickup | enabled, anyone can pick up ground resources |
| Drop pickup delay | 10 ticks before a freshly dropped resource can be collected |
| AFK collect block | collection stops 120 s after a player is flagged AFK |
| Team collection counters | enabled, per-team resource counters drive stats and the sidebar |
| **Gensplit** | a player who picks up island iron/gold **while sneaking** duplicates the resources to sneaking teammates within 2 blocks (vertical reach ±2), both collector and recipients must sneak; iron and gold only |

## The shop

The item shop is an NPC (or command) menu with **seven categories** and a Quick Buy page:

| Category | Representative contents (default quick-buy layout) |
|---|---|
| **Blocks** | wool, wood, stone, the bridging and defense blocks |
| **Melee** | stone / iron / diamond swords |
| **Armor** | chainmail, iron and diamond armor sets |
| **Tools** | shears, pickaxe, axe, each with tiered levels (permanent upgrades that survive death) |
| **Ranged** | bow, bow power 2, arrows |
| **Potions** | speed, jump, invisibility potions |
| **Utility** | TNT, fireball and the specials below |

**Quick Buy**, a nether-star page of your favorite items: **sneak-click any shop item to pin it into Quick Buy**, and the default layout ships fully populated. The layout is saved per player.

**Hotbar Manager**, every player sets the hotbar slot each category lands in (per-category slot preferences), editable in-game and via the fast sign search ("melee", "blocks", "pickaxe", …).

The whole shop, categories, items, prices, tiers, display items and receive-actions, is data-driven from the generated shop configuration, with per-group and per-map price/content overrides, and `ShopOpenEvent` / `ShopBuyEvent` / `ShopPostPurchaseEvent` for API control.

## The shop specials

Utility items engineered one-to-one with the vanilla BedWars feel, all configurable:

| Special | What it does (default behavior) |
|---|---|
| **Bed bugs** | spawns silverfish that hound nearby enemies |
| **Dream defenders** | spawns a defensive iron golem that guards your island |
| **Pop-up tower** | instantly builds a defensive tower around you |
| **Egg bridge** | thrown eggs build bridges, up to 32 blocks range, 10 blocks height delta |
| **Magic milk** | drinking it suppresses the enemy team's base-enter traps for 30 s |
| **Sponge** | absorbs water in a 3-block radius (1 vertical), **dries lava too**, with absorb animation; despawns after its lifetime (4-block radius rule); denied within 3 blocks of generators/shop to protect the arena |

## Team Chest Deposit add-on

Enabled with the `addons.deposit` toggle: while a match runs, **punching (left-click) your team chest or an ender chest** deposits the held stack instantly, with a chest sound, a configurable success message naming the item and amount, and a floating `+N` item popup above the chest.

- **Sneak-punch** deposits every matching stack at once (the held hotbar stack included), so three stacks of iron move in one click
- **The last-sword rule always applies**: a player can never deposit their final sword (sneak-deposit keeps exactly one sword in hand)
- **Team chest ownership is enforced**: another team's chest opens only after that team is eliminated, both the open and the deposit attempt are denied while the team lives
- **Minimum deposit amounts** protect gear (swords, pickaxes, axes, shears, sticks and the compass need at least 2 in the inventory), non-depositable tools are rejected outright, pure resources deposit from the first item
- **Full chests are handled per stack**: only stacks that actually fit transfer, and a chest-full message reports the leftover amount
- Chests and ender chests carry per-player packet holograms (`PUNCH TO DEPOSIT`, `Team Chest`, `Ender Chest`), every deposit message and hologram line is editable in the add-on's language file
- Chests of eliminated teams automatically become usable by the remaining teams once the elimination is announced
- The deposit behavior is itself a per-player setting (a 3-state toggle in the Game Settings menu), and players who opt out see no deposit holograms

## Explosive physics

Fireballs and TNT are first-class mechanics, not vanilla leftovers:

- **Fireball jump physics** with configurable knockback tier profiles, and the custom AoE now also applies to **block impacts** (1.8.8's `ProjectileHitEvent` never fires for those, so it is driven via `ExplosionPrimeEvent`)
- **TNT jump physics** with the same configurable profiles
- Explosions carry a configurable **decorative spark mix** (flame embers, magic-crit sparks, lava pops, rising smoke inside the blast sphere), and every spark is recorded 1:1 into the replay, so the replayed explosion is exactly the live one while the center blast itself stays vanilla
- Team helmet grants **Respiration** permanently in-arena (default on)
- Eating a golden apple on your bed and placing blocks on the bed without sneaking are conveniences enabled by default
- Grass and foliage are breakable inside base protection (configurable, new)
