# Support

## Channels

| Channel | Use it for |
|---|---|
| **[Discord tickets](https://discord.gg/kEPvGp8Yz7)** | Purchases, license questions, loader issues, setup help, extensions of the test window, network/agency license arrangements — the developer answers personally |
| **[GitHub Issues](https://github.com/Nerotek01/BedWars-Preview/issues)** | Bug reports found while testing — with reproduction steps and `/bw version` output ([template](.github/ISSUE_TEMPLATE/bug_report.yml)) |
| **Demo server `mc.hypeland.org`** | Evaluating the current build live — no registration, no whitelist |

Pull requests are not accepted on this repository — it is a preview and bug-report hub, not a source mirror ([policy](.github/PULL_REQUEST_TEMPLATE.md)).

## Support scope

| Covered | Not covered |
|---|---|
| Setup and configuration of BedWars itself | Managing your MongoDB/Redis instances |
| Loader delivery, IP re-issues, trial extensions | Server hosting, OS and network administration |
| Bug triage and fixes — with updates landing frequently | Custom feature development (propose it in a ticket; API surface grows with demand) |
| Migration and network-topology questions | Third-party plugin conflicts outside BedWars' own integration points (PlaceholderAPI, Vault, Citizens, Redis) |

Support is in English and Persian.

## Documentation

| Where | What |
|---|---|
| This repository's [docs index](README.md#documentation) | Features, architecture & evidence, requirements, testing, API, performance, privacy, roadmap, license |
| [Store docs](https://store.hypeland.org/docs) | Purchase docs, loader policy reference, test-server guide |
| `/bw version`, `/bw debug`, `/bw proxydebug` | Live diagnostics from inside the plugin (TPS, worker CPU, JVM heap, event feed) |

## Response expectations

The project is run by a single developer with Discord tickets as the single queue — realistic expectation: same-day to a few days, in ticket order, no formal SLA. If something is on fire during a paid deployment, say so in the ticket subject and it jumps the queue.
