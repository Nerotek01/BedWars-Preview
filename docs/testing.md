# Test before you buy — the 2-day test loader

A project of this scale cannot be judged from a README — and you should not have to trust one. The test loader exists so you never have to buy blind: it runs the **complete plugin, on your own server, under your real conditions** — your hardware, your network, your players.

**The trial is 2 days** — long enough to watch memory across a restart cycle, see how arenas behave over consecutive matches, and let your regulars actually play it.

> The store on [store.hypeland.org](https://store.hypeland.org/resources/bedwars) sells the full version. The free test loader exists exclusively here and through Discord.

## How to get it

1. Open a ticket on the [official Discord](https://discord.gg/kEPvGp8Yz7) — the 2-day loader is **issued personally**, bound to the server it was issued for. You talk directly to the developer; replacement loaders for changed infrastructure are free ([rules below](#the-rules)).
2. Loader attachments are published on the [Releases](https://github.com/Nerotek01/BedWars-Preview/releases) page whenever a distributable test build is available — the Discord ticket always works either way. Prefer help setting it up? Same ticket.
3. Drop the loader on your **Linux** game server, start it, and test everything for **2 days**.

## The rules

These rules are the official loader policy ([full policy on the store docs](https://store.hypeland.org/docs/reference/license-loader)) — the same protections apply to the test loader. They are strict on one thing only: **deliberate bypass attempts**. Nothing here penalizes crashing, misconfiguration, honest testing or bug reports.

| Rule | Policy |
|---|---|
| **Operating system** | **Linux only.** The loader runs on Linux game servers — the standard for production Minecraft hosting. Unsure about your setup? Ask in a Discord ticket and it gets checked with you. |
| **Personal and IP-bound** | The loader is issued to you and binds to the server infrastructure it was issued for, so leaked loaders cannot run anywhere. |
| **Duration** | The full plugin runs for **2 days** and expires automatically. |
| **Bypassing** | Any attempt to bypass, tamper with or reverse the loader's protection **permanently revokes the license — there is no way back**: no refund, no re-issue, no exceptions, even for the original buyer. |
| **Repeat attempts** | Repeated bypass attempts can lead to a full blacklist: no future purchases, no replacements, no support. |
| **Sharing or reselling** | Loaders are bound to the buyer. A shared, resold or re-uploaded loader is invalidated and the associated license is permanently revoked — including for the original buyer. |
| **Infrastructure change** | Server IP changed mid-test? Open a ticket on the [Discord](https://discord.gg/kEPvGp8Yz7) — a replacement loader is re-issued from your record. This is normal and free; it is *not* treated as a violation. |
| **Honest testing** | Crash it, overload it, break arenas, file bug reports — that is what the trial is *for*. Crashes and bug reports never trigger any enforcement. |

## What the loader actually does — disclosed up front

A buyer should have the full security picture **before** paying, not after delivery. This is the complete behavior, verified in the loader's own code:

| Question | Answer |
|---|---|
| Does it connect to a licensing server? | **No.** The loader makes **zero network calls**. There is no phone-home, no periodic check-in, nothing. |
| How does validation work, then? | Locally, with cryptography: the plugin classes ship in an AES-GCM encrypted vault bound (SHA-256) to a per-build license. The loader decrypts it in memory at boot after verifying the license and the vault's integrity (HMAC). |
| What data does it collect? | **None.** No player data, no server data, no usage statistics, no telemetry — nothing leaves your server. There is no analytics code in the plugin or the loader. (What does and does not leave your server, in full: [data-and-privacy.md](data-and-privacy.md).) |
| Does it affect performance? | Decryption happens **once, at boot**. After startup the plugin runs exactly like the purchased version — the loader is not in any hot path. |
| When does it expire? | 2 days after first boot, by the same local clock that ran the plugin. |
| What happens at expiry? | The plugin stops loading on the next boot; your worlds, configs and player data stay on your disk untouched. Nothing is deleted at expiry. |
| What does tampering trigger? | Only **cryptographically verified** modification of the distributed files (HMAC mismatch) triggers enforcement: the local installation is wiped with random bytes and the license is permanently revoked. A crash, a bug, a broken config, a force-kill — none of that is tampering and none of it ever triggers anything. |
| Is the trial feature-limited? | **No.** It is the full plugin with every add-on — minus Practice and Private Games, which are temporarily disabled everywhere right now (including the main version) while they are reworked. |

## Questions you might reasonably ask

<details>
<summary><b>Why Linux only?</b></summary>

The shipped jar and loader are built, tested and supported on Linux — the de-facto standard for production Minecraft hosting. Validating every Windows/macOS variant is support surface a single developer cannot cover, so the scope is kept honest: Linux servers, thoroughly supported.

</details>
<details>
<summary><b>Why is it IP-bound? That feels hostile.</b></summary>

The IP binding protects one thing: a loader that leaks publicly must not run anywhere. It is anti-piracy, not surveillance — and it is also why the trial can be free and unlimited-feature. If your IP changes (host migration, DHCP), a ticket gets you a fresh loader; that is normal traffic, not a violation.

</details>
<details>
<summary><b>My IP changes often — is the trial useless to me?</b></summary>

Open a ticket and say so — re-issues are handled per situation. The binding exists to stop *mass distribution*, not to make your testing harder.

</details>
<details>
<summary><b>How are the 2 days counted?</b></summary>

From the loader's first successful boot. Restarting the server does not reset or extend the window; the countdown is wall-clock, not "hours played".

</details>
<details>
<summary><b>Can I extend the trial?</b></summary>

Ask in a Discord ticket. Extensions are handled case by case — the answer is usually yes for a serious evaluation (migrations, load tests, staff approval cycles).

</details>
<details>
<summary><b>Can I run it on production with real players?</b></summary>

Yes — it is the full plugin, not a demo build. Networks commonly run the trial with real traffic to evaluate performance. Do keep backups of your data, as with any new plugin.

</details>
<details>
<summary><b>What do I need to have ready?</b></summary>

The [full stack](requirements.md): a Linux server, Java 21+, Spigot/Paper/PandaSpigot 1.8.8, PlaceholderAPI and MongoDB (Redis optional). If any of that is missing, the trial will not show the plugin's real behavior.

</details>
<details>
<summary><b>I found a bug during the trial — what now?</b></summary>

File it in [Issues](https://github.com/Nerotek01/BedWars-Preview/issues) — that is exactly what this repository exists for. Include `/bw version` output and reproduction steps. Bug reports are welcome; they never have licensing consequences.

</details>
<details>
<summary><b>Can I keep the trial jar after buying?</b></summary>

No need — the purchase replaces the loader with the permanent jar, and your configs, worlds and player data carry over unchanged.

</details>
<details>
<summary><b>Why not just publish the jar like a normal plugin?</b></summary>

The source is the product. Unprotected distribution of a proprietary codebase this valuable ends exactly one way, so the protection model is local cryptography instead of an always-online DRM — which is also why the loader never phones home.

</details>
<details>
<summary><b>What happens to my test data if I don't buy?</b></summary>

It stays on your server — MongoDB and config files you keep. Nothing is removed remotely (the loader cannot: it has no network calls at all).

</details>
<details>
<summary><b>Does the trial come with support?</b></summary>

Yes — Discord tickets cover setup, tuning and bug triage during a trial, same as after purchase.

</details>
