---
title: Signal Proxy Setup Guide
description: Running a Signal Proxy on a VPS with Signal-TLS-Proxy for users in censored regions, covering requirements, setup, updates, distribution, and risk.
---

A Signal Proxy is a relay host that sits in a place without blocking. Iran, China, and Russia block the addresses of Signal's servers; a user there enters the proxy into the Signal app, the app's connection goes to that host first, and the host passes it on to Signal's real servers. On the local network, it looks like the user is visiting an ordinary HTTPS website. How users apply a proxy and what the operator can see are covered on [Signal Proxy](docs:tools/signal-proxy/) on the docs site.

Signal maintains [Signal-TLS-Proxy](https://github.com/signalapp/Signal-TLS-Proxy), packaged with Docker Compose. As anti-censorship infrastructure goes, the setup barrier is on the low end. This page is for readers whose own connectivity is open and unfiltered, running a proxy for people whose connectivity is not, the same kind of contribution as [Tor Snowflake](docs:tools/tor-snowflake/) or a [WebTunnel bridge](/join/setup-tor-webtunnel/).

## What You Need

- A VPS with ports `80` and `443` reachable from the internet.
- A domain or subdomain with an A record pointing at that VPS.
- Docker installed on the host.

Requirements are modest. Signal noted back in 2021 that an inexpensive, small VPS can handle hundreds of concurrent users.

## Setup

```bash
git clone https://github.com/signalapp/Signal-TLS-Proxy.git
cd Signal-TLS-Proxy
./init-certificate.sh
docker compose up --detach
```

`init-certificate.sh` obtains a TLS certificate from Let's Encrypt, so confirm DNS has propagated before running it or the request will fail. Once it finishes the proxy is live, and the share link is `https://signal.tube/#<your-domain>`.

## Updates and Monitoring

The repository carries a stability policy: Signal aims to publish compatibility changes at least thirty days before they become required. Operators are expected to check for updates at least every thirty days, since a proxy left un-updated too long can suddenly stop reaching the Signal service.

To update:

```bash
git pull
docker compose down
docker compose build
docker compose up --detach
```

Pair it with external monitoring that checks port `443` from a network other than the proxy's own, so an outage does not wait on a user to report it.

## Distributing the Address

The wider an address spreads, the faster it gets blocked. In practice, operators say publicly that they run a Signal proxy and pass the address itself through direct messages, encrypted mail, or small groups. A single host serving users concentrated in one country also draws the local censorship system's attention sooner.

At community scale the approach is several hosts across different network providers, rotating to the next when one gets blocked, the same logic as Tor bridge distribution.

## Legal and Hosting Risk

A Signal Proxy forwards traffic only to Signal's servers, never to arbitrary destinations. That puts its legal exposure far below a [Tor exit relay](/join/setup-tor-relay/), where arbitrary traffic from arbitrary users leaves under your IP. With a single fixed destination, the room for abuse is much smaller.

As far as we know, a jurisdiction without censorship mandates, Taiwan for instance, places no restriction on individuals or organizations offering this kind of relay, though this is a community summary rather than legal advice. The practical constraints are your hosting provider's terms of service and the bandwidth allowance on your plan, so check the provider's stated policy on proxy and VPN services before you sign up. In jurisdictions that regulate circumvention tools, the assessment is a different one and does not carry over.

## FAQ

??? question "How much bandwidth does running one take?"

    Text messages use very little; voice and video calls are where bandwidth goes. The allowance bundled with a typical VPS plan is usually enough, and if the service grows past that, the provider's monthly traffic bill shows it first.

??? question "Can an operator be compelled to hand over user data?"

    What can exist on the server is connection IPs and timestamps. Message content and contacts are inside end-to-end encryption and technically out of reach. Keeping the exposure low means not enabling extra connection logging and not retaining logs.

??? question "Can I run one for just a few people?"

    Yes. Keeping the address unpublished and giving it only to specific people is Signal's own recommended distribution model, and a small private proxy tends to outlive addresses on public lists.

??? question "Compared with Tor Snowflake, which contributes more?"

    They serve different people. Snowflake helps those who cannot reach the Tor network at all, covering anonymity for general browsing. A Signal Proxy handles only Signal, a narrower scope that maps directly onto "I cannot reach my family and friends." On setup, Snowflake needs a browser tab while a Signal Proxy needs a VPS and a domain, closer to a [WebTunnel bridge](/join/setup-tor-webtunnel/).

## Related Reading

- [Signal Proxy](docs:tools/signal-proxy/): how users apply a proxy and what the operator can see
- [Signal settings and group management](docs:tools/signal-guide/)
- [Secure messaging compared](docs:tools/messaging-comparison/)

## Other Ways to Get Involved

- [Tor WebTunnel Bridge Setup Guide](/join/setup-tor-webtunnel/): disguising Tor traffic as ordinary HTTPS
- [Tor Relay Setup Guide](/join/setup-tor-relay/): legal, technical, and administrative considerations for running a relay

## Official References

- [signalapp/Signal-TLS-Proxy](https://github.com/signalapp/Signal-TLS-Proxy): setup, updates, and the stability policy
- [Help users in Iran reconnect to Signal](https://signal.org/blog/help-iran-reconnect/): Signal's 2021 call for proxy volunteers
- [Proxy Support](https://support.signal.org/hc/en-us/articles/360056052052-Proxy-Support): Signal's own instructions for using a proxy
