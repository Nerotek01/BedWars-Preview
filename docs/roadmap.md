# Roadmap & project status

## Where the project stands

BedWars is **pre-release and actively developed**. It has been built since **2022** by a **single developer** — a deliberate constraint shaped by two realities: no budget to hire a team, and keeping the proprietary source closed (the source is the product). What the public can verify instead of source: the [complete game documentation](gameplay/README.md), the [developer API](developer-api.md), the [2-day test loader](testing.md) and the live demo server.

## Release timing — the honest version

**When will it be released? When the remaining work and circumstances allow it — potentially up to a few months out.** A single developer finishing a project of this scope does not get a reliable calendar, and a fake date would be worse than no date. What accelerates it, concretely:

- **Testers who file good bug reports** — every reproduced, well-described bug saves hours of hunting ([Issues is open](https://github.com/Nerotek01/BedWars-Preview/issues))
- **Collaboration on testing and feedback** — edge cases, load observations, configuration feedback
- **People joining the project's orbit** — support, docs, community work

The work remaining is finishing and hardening, not research: the feature set you can test today is the product.

## Temporarily disabled systems

| System | Status |
|---|---|
| **Practice add-on** (bridging, MLG, fireball/TNT jump training) | **Temporarily disabled** — in the preview and in the current main version — while being reworked |
| **Private Games** (custom hosted lobbies) | **Temporarily disabled** — same reason |

They were switched off deliberately rather than shipped half-finished; no return date is promised, and this page will not pretend to know one. Everything else documented in [features](features.md) is live.

## Versioning policy

- The build **updates frequently — version numbers change fast**, and updates are **not tracked on GitHub**: this repository keeps one fixed preview release, while every update, fix and announcement is published in the **#changelog** channel of the [official Discord](https://discord.gg/kEPvGp8Yz7). The demo server MOTD carries "Latest Version" and is updated in step.
- Only the **current build line is supported and documented**. There is no legacy-version support and no old-version history kept here — older builds are not relevant to buyers or testers, and the current line is what the loader delivers.
- Breaking configuration changes are avoided; new config keys merge additively into existing files without touching your values.

## Project continuity

A fair question about any single-maintainer commercial product: *"what happens to my license and my server if the project stops?"*

The project is **not stopping** — it has been advancing continuously since 2022 and is now in the run-up to its public release. Should the developer ever step back, there are people in the project's orbit ready and able to continue it — the continuity of BedWars does not depend on any single person being at the keyboard forever. Licenses are permanent and offline-validated (no kill switch exists: the license is cryptographically embedded in the jar, [not phoned home](data-and-privacy.md)).

## How to follow progress

| Channel | What |
|---|---|
| [Releases](https://github.com/Nerotek01/BedWars-Preview/releases) | The one fixed preview release — the fixed reference point for evaluating the current build |
| [Issues](https://github.com/Nerotek01/BedWars-Preview/issues) | Open bug tracker — your reports shape the updates |
| [Discord #changelog](https://discord.gg/kEPvGp8Yz7) | **Every update, fix and announcement — as it lands** |
| [Discord](https://discord.gg/kEPvGp8Yz7) | Announcements, tickets, direct access to the developer |
| Demo server `mc.hypeland.org` | Always running the current build |
