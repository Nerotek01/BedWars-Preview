# Test before you buy, the 2-day test loader

A project of this scale cannot be judged from a README, and you should not have to trust one. The test loader exists so you never have to buy blind: it runs the **complete plugin, on your own server, under your real conditions**, your hardware, your network, your players.

**The trial is 2 days**, long enough to watch memory across a restart cycle, see how arenas behave over consecutive matches, and let your regulars actually play it.

> The store on [www.hypeland.org](https://www.hypeland.org/resources/bedwars) sells the full version. The test loader is downloaded **directly from the [Releases](https://github.com/Nerotek01/BedWars-Preview/releases) section of this repository**, no Discord ticket needed to download it. Tickets handle setup help, replacement loaders and trial extensions.

## How to get it

1. Download `Loader.jar` from the [Releases](https://github.com/Nerotek01/BedWars-Preview/releases) section of this repository. No Discord ticket is required to download it.
2. Drop the loader on your game server (**Linux, or Windows 10/11 x64**) and start it: the loader enrolls this machine with the licensing backend, downloads the encrypted plugin payload and enables the full plugin for **48 hours**.
3. Setup help, replacement loaders for IP or infrastructure changes, and trial extensions go through a [Discord ticket](https://discord.gg/scUHdBJAmY) ([rules below](#the-rules)).

## The rules

These rules are the official loader policy ([full policy on the store docs](https://www.hypeland.org/docs/reference/license-loader)), the same protections apply to the test loader. They are strict on one thing only: **deliberate bypass attempts**. Nothing here penalizes crashing, misconfiguration, honest testing or bug reports.

| Rule | Policy |
|---|---|
| **Operating system** | **Linux, or Windows 10/11 x64.** Linux is the production standard the stack is built and battle-tested around, and the loader also runs on Windows 10+ 64-bit hosts (older or 32-bit Windows is refused). On Linux the decrypted payload lives purely in memory; on Windows it uses a hidden owner-only temp file, shredded on release. Unsure about your setup? Ask in a Discord ticket and it gets checked with you. |
| **Personal and IP-bound** | The loader binds to the server infrastructure it runs on, so leaked loaders cannot run anywhere. |
| **Duration** | The full plugin runs for **48 hours**, counted from the loader's first successful enrollment on the licensing backend, and expires automatically. The window is enforced server-side: reinstalling on the same machine does not restart it. |
| **Bypassing** | Any attempt to bypass, tamper with or reverse the loader's protection **permanently revokes the license, there is no way back**: no refund, no re-issue, no exceptions, even for the original buyer. |
| **Repeat attempts** | Repeated bypass attempts can lead to a full blacklist: no future purchases, no replacements, no support. |
| **Sharing or reselling** | Loaders are bound to the buyer. A shared, resold or re-uploaded loader is invalidated and the associated license is permanently revoked, including for the original buyer. |
| **Infrastructure change** | Server IP changed mid-test? Open a ticket on the [Discord](https://discord.gg/scUHdBJAmY), a replacement loader is re-issued from your record. This is normal and free; it is *not* treated as a violation. |
| **Honest testing** | Crash it, overload it, break arenas, file bug reports, that is what the trial is *for*. Crashes and bug reports never trigger any enforcement. |

## What the loader actually does, disclosed up front

A buyer should have the full security picture **before** paying, not after delivery. This is the complete behavior, verified against the shipped loader build (4.57.29):

| Question | Answer |
|---|---|
| Does it connect to a licensing server? | **Yes.** At boot the loader enrolls this machine with Nerotek's licensing backend, downloads the encrypted plugin payload and keeps the session alive with periodic heartbeats. If the backend cannot be reached, the plugin keeps running through an offline grace window; enforcement only engages if the backend is still unreachable when that grace expires. |
| How does validation work? | Cryptography plus the licensing backend: the plugin core is delivered as an AES-GCM encrypted payload, bound to the build and to the enrolled machine's hardware fingerprint. The loader decrypts it in memory at boot after verifying the license and the payload's integrity (SHA-256/HMAC); on Linux the decrypted core is held through `memfd_create` and never touches disk, on Windows a hidden owner-only temp file shredded on release is used instead. |
| What data does it send? | Only licensing identifiers: a hardware fingerprint of the machine, the loader/session tokens and build version identifiers. The backend records your server's IP address with the enrollment. No player data, no configs, no performance data, no gameplay telemetry of any kind. (What does and does not leave your server, in full: [data-and-privacy.md](data-and-privacy.md).) |
| Does it affect performance? | Delivery and decryption happen **once, at boot**. After startup the plugin runs exactly like the purchased version, the loader is not in any hot path. |
| When does it expire? | 48 hours after the loader's first successful enrollment, on the licensing backend's clock. Restarting the server does not reset the window, and reinstalling on the same machine does not restart it. |
| What happens at expiry? | The plugin stops loading on the next boot; your worlds, configs and player data stay on your disk untouched. Nothing is deleted at expiry. |
| What does tampering trigger? | Only **cryptographically verified** modification of the distributed files (HMAC mismatch) triggers enforcement: the local installation is wiped with random bytes and the license is permanently revoked. The wipe targets the plugin's own installation files, your player data, configs and worlds are not part of the tamper response. A crash, a bug, a broken config, a force-kill, none of that is tampering and none of it ever triggers anything. Confirmed piracy evidence (leaked loaders, shared tokens) additionally blacklists the machine by IP and hardware fingerprint on the backend. |
| Is the trial feature-limited? | **No.** It is the full plugin with every add-on, minus Practice and Private Games, which are temporarily disabled everywhere right now (including the main version) while they are reworked. |

## Questions you might reasonably ask

<details>
<summary><b>Which operating systems are supported?</b></summary>

Linux, thoroughly, and Windows 10/11 x64. Linux is the de-facto standard for production Minecraft hosting and where the stack is built and battle-tested; the loader ships native cores for both operating systems. The one delivery difference: on Linux the decrypted plugin core is held purely in memory through `memfd_create` and never touches your disk; on Windows it is written to a hidden owner-only temp location and shredded on release. Older or 32-bit Windows, and every other OS, is refused by the loader.

</details>
<details>
<summary><b>Why is it IP-bound? That feels hostile.</b></summary>

The IP binding protects one thing: a loader that leaks publicly must not run anywhere. It is anti-piracy, not surveillance, and it is also why the trial can be free and unlimited-feature. If your IP changes (host migration, DHCP), a ticket gets you a fresh loader; that is normal traffic, not a violation.

</details>
<details>
<summary><b>My IP changes often, is the trial useless to me?</b></summary>

Open a ticket and say so, re-issues are handled per situation. The binding exists to stop *mass distribution*, not to make your testing harder.

</details>
<details>
<summary><b>How are the 2 days counted?</b></summary>

From the loader's first successful enrollment on the licensing backend (its first successful boot). Restarting the server does not reset or extend the window, and reinstalling on the same machine does not restart it either; the countdown is wall-clock on the backend's side, not "hours played".

</details>
<details>
<summary><b>Can I extend the trial?</b></summary>

Ask in a Discord ticket. Extensions are handled case by case, the answer is usually yes for a serious evaluation (migrations, load tests, staff approval cycles).

</details>
<details>
<summary><b>Can I run it on production with real players?</b></summary>

Yes, it is the full plugin, not a demo build. Networks commonly run the trial with real traffic to evaluate performance. Do keep backups of your data, as with any new plugin.

</details>
<details>
<summary><b>What do I need to have ready?</b></summary>

The [full stack](requirements.md): a Linux or Windows 10+ x64 server, Java 21+, Spigot/Paper/PandaSpigot 1.8.8, PlaceholderAPI and MongoDB (Redis optional). If any of that is missing, the trial will not show the plugin's real behavior.

</details>
<details>
<summary><b>I found a bug during the trial, what now?</b></summary>

File it in [Issues](https://github.com/Nerotek01/BedWars-Preview/issues), that is exactly what this repository exists for. Include `/bw version` output and reproduction steps. Bug reports are welcome; they never have licensing consequences.

</details>
<details>
<summary><b>Can I keep the trial jar after buying?</b></summary>

No need, the purchase replaces the loader with the permanent jar, and your configs, worlds and player data carry over unchanged.

</details>
<details>
<summary><b>Why not just publish the jar like a normal plugin?</b></summary>

The source is the product. Unprotected distribution of a proprietary codebase this valuable ends exactly one way, so the protection model is an authenticated licensing backend that delivers the encrypted core per machine, with enforcement aimed at mass piracy rather than at honest customers.

</details>
<details>
<summary><b>What happens to my test data if I don't buy?</b></summary>

It stays on your server, MongoDB and config files you keep. Nothing is removed remotely at expiry.

</details>
<details>
<summary><b>Does the trial come with support?</b></summary>

Yes, Discord tickets cover setup, tuning and bug triage during a trial, same as after purchase.

</details>
