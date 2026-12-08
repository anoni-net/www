---
title: Self-hosting a VPN
description: Self-hosting a VPN moves trust from the provider to your VPS host and your own operations. WireGuard, Algo VPN, Outline, and the trade-offs to weigh.
---

Self-hosting a VPN suits organizations with technical staff, for secure internal connections or for getting around blocking. A commercial VPN provider can see all of your traffic; when you self-host, that trust moves to the VPS provider you rent and to your own operational skills. For how to choose a commercial service and how a VPN differs from Tor, see [VPN: risks and how to choose](docs:tools/vpn-guide/) on the docs site.

## Common tools

- **WireGuard:** a modern, lean VPN protocol you run yourself on a VPS.
- **Algo VPN:** a set of Ansible scripts maintained by Trail of Bits that stands up WireGuard on a cloud host in minutes, deliberately keeping the install footprint (attack surface) small to reduce supply-chain risk[^algo].
- **Outline:** an anti-censorship self-hosting solution developed by Google Jigsaw for journalists and newsrooms, based on Shadowsocks; since January 2026 it has been run by the independent Outline Foundation, with Jigsaw continuing as a contributing partner[^outline].

## Trade-offs to weigh first

- You no longer trust the VPN provider, but you now trust your VPS provider (which can equally see the server's traffic) and your own operations (with no vendor to help when a setting is wrong).
- A self-hosted VPN's exit IP is usually yours alone, which makes it easier to trace back to an individual. The anonymity it offers is limited: it suits secure internal connections for an organization and individual circumvention, not high-sensitivity situations where you need to hide who you are. For anonymity, use [Tor](docs:tools/what-is-tor/).
- Against censorship, the obfuscation of a Shadowsocks solution like Outline often resists blocking better than a commercial VPN's standard protocol.

It is a fit for organizations with technical staff, and for journalists and technical workers who want full control over the infrastructure and don't trust commercial providers. To give users in censored regions a way into Tor instead, see the [Tor WebTunnel bridge setup guide](/join/setup-tor-webtunnel/).

[^algo]: [trailofbits/algo](https://github.com/trailofbits/algo) — Trail of Bits (GitHub)
[^outline]: [Introducing the Outline Foundation: An Independent Home for Outline](https://medium.com/jigsaw/introducing-the-outline-foundation-an-independent-home-for-outline-39fba2ab4e25) — Jigsaw. Journalist use case: [Google has a new tool to outsmart authoritarian internet censorship](https://www.technologyreview.com/2023/09/13/1079381/google-jigsaw-outline-vpn-internet-censorship/) — MIT Technology Review
