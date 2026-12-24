# License & pricing

## Pricing

Current pricing and purchase are handled on the **official store**, [www.hypeland.org/resources/bedwars](https://www.hypeland.org/resources/bedwars), and through the official Discord. This repository deliberately quotes no numbers: if you see a price for BedWars anywhere **other than the official store or the official Discord**, it is not official.

What is already decided about pricing:

| | |
|---|---|
| **One payment, permanent license** | No subscriptions, no renewals |
| **No add-on store** | Every add-on module ships in the one product, there is no second tier to buy |
| **No per-server fees** | The license follows the owner, not the box |
| **Test first** | The [2-day test loader](testing.md) exists so no one has to buy blind |

## License terms

BedWars is **proprietary commercial software**, Copyright (c) 2022-2026 Nerotek01, all rights reserved. Copying, modifying, distributing or reselling the plugin or its source is prohibited without the explicit written permission of the author.

**What a license covers:** one license covers **every server owned by one owner**, from a single lobby to a 50-server network. The unit is the owning person or organization, not the machine.

**Machines, IPs and the backend's concurrent-session limit.** The licensing backend enforces a per-license concurrent machine/IP limit (`ip_limit`). A normal network topology, proxy + lobby + arenas on one or a few physical machines or VPS boxes, fits the standard limit; hosts and agencies running unusually many physical machines contact support and have the limit raised for their license. If the loader reports concurrent sessions from more IPs than the license allows, reduce the machines sharing it or ask support to raise the limit.

**Trial vs purchased on the same backend.** The trial loader binds to a single machine (IP and hardware fingerprint) with a 48-hour window; rebinds and hardware resets go through a ticket. The purchased license follows the owner across every server and machine within the concurrent limit above, no per-server fees, topology changes included.

**The cases the one-line rule doesn't obviously answer**, answered explicitly:

| Situation | What applies |
|---|---|
| One owner, any number of servers, any topology | Covered, a single license |
| A network company / organization owning its servers | Covered, the organization is the owner |
| An **agency or host running BedWars for client networks** | Contact before purchase, a service-provider arrangement is defined case by case |
| **Co-owned / joint-ownership networks** | Contact before purchase, so the license names the right entity |
| Reselling or sub-licensing BedWars itself | Not licensed, write first if you believe you have a case |

The rule of thumb: if more than one legal entity would be running the plugin, talk to us first, it is cheaper than guessing wrong. Purchases, license questions and arrangements go through the [official Discord](https://discord.gg/scUHdBJAmY).

## Refunds, the plain version

**There are no refunds.** All sales are final.

This is exactly why the evaluation path is unusually generous: the [2-day test loader](testing.md) gives you the complete product, on your own hardware, with no feature limits, and a public demo server exists on top of it. There is no realistic way to buy this plugin without having run it first.

The one exception-shaped rule worth restating: attempting to bypass, tamper with or reverse the loader's protection **revokes the license permanently with no refund and no re-issue**, including for the original buyer ([full loader policy](testing.md#the-rules)).

## The loader policy

The complete test-loader policy (bypassing, IP binding, sharing, replacement) lives in [testing.md](testing.md#the-rules) and on the [store docs](https://www.hypeland.org/docs/reference/license-loader). The short of it: enforcement is aimed only at deliberate tampering and redistribution, never at testers, crashers or bug reporters.
