# Performance

Performance claims are cheap, here is what backs them: the design decisions that are actually in the code, a live reference you can check yourself right now, and the load-test protocol whose numbers will be published before the official release.

## Design notes (in the code, not on paper)

| System | What it does |
|---|---|
| **Async persistence** | Every MongoDB / Redis write runs off the main thread, with explicit timeouts; when a write queue saturates, the plugin drops-and-logs the least critical writes rather than ever blocking the server thread |
| **Tick-budgeted batching** | Sidebars, tab lists, holograms, chunk unloads, entity sweeps and restart teleports each consume a configurable per-tick budget instead of spiking |
| **Arena chunk warm-up** | Hot-spot chunks are pre-warmed and pinned against 1.8.8's chunk-GC for the whole match |
| **Bounded caches** | LRU caches with hard bounds, O(1) hot-path lookups, cached verdicts on liquid physics and explosions |
| **Broadcast discipline** | Distance-limited particle and packet broadcasts, effects reach the players who can see them, and nobody else |
| **Watch it live** | `/bw version` prints live TPS, worker-thread CPU and JVM heap; `/bw debug` streams the arena event feed |

These are the reasons behind the [requirements](requirements.md): a real database (MongoDB) is what makes "all writes off the main thread" possible, and the single-version focus is what enables packet-level optimization.

## A live reference you can check now

The public demo server runs the current build of this plugin, in a production topology:

| Fact | Value |
|---|---|
| Address | `mc.hypeland.org` |
| Region | Tehran, IR |
| Software | PandaSpigot 1.8.8 (protocol 47), 20 slots |
| Running | The current test build, updated with every release |

Connect and evaluate the feel directly: join an arena, play a full match, watch TPS with your own client-side tools during peak hours. It is the same binary the trial loader gives you.

## Load-test protocol

The numbers below will be filled in from a structured load test before the official release, publishing the protocol now, so the results can be judged when they land rather than trusted blindly.

**Setup**

| Parameter | Value |
|---|---|
| Hardware | the reference test hardware, named with the results |
| Java | 21, default flags unless noted |
| Server | PandaSpigot 1.8.8 |
| Mode | MULTIARENA, N concurrent arenas |
| Persistence | MongoDB local, Redis enabled |
| Plugin | current public build |

**Measurements**

| Metric | Target | Result |
|---|---|---|
| TPS during full load (peak concurrent players) | ≥ 19.9 sustained | pending, published with the load-test run |
| MSPT (milliseconds per tick) at peak | published with the run | pending, published with the load-test run |
| JVM heap after 24 h soak (memory stability / leak check) | flat after warm-up | pending, published with the load-test run |
| Arena restart time (full reset, .bw engine) | published with the run | pending, published with the load-test run |
| Concurrent full matches before TPS degradation | published with the run | pending, published with the load-test run |

The pending fields are waiting on the scheduled load-test run and will be published with hardware details and raw graphs. No invented numbers appear in this table, the demo server and the trial loader exist so nobody has to take this page's word for anything in the meantime.
