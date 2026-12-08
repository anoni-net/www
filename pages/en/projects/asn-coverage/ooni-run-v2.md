---
title: OONI Run v2 for regional measurement
description: How a shared, dynamic OONI Probe test list lets a community observe whether specific sites are censored across a region, and how the anoni.net link is used.
---

You want to track whether a set of sites is blocked in a particular place, but you cannot test there yourself. OONI Run v2 lets you build a mobile link and add the sites you want tested. Share it with helpers on the ground: each one opens it in [OONI Probe](https://ooni.org/install/mobile), runs the test, and the result uploads in real time to OONI's public database.

OONI's own [OONI Run](https://run.ooni.org/) platform and [measurement-campaign guide](https://ooni.org/support/ooni-censorship-measurement-campaigns) document the create-and-share flow well, and keep it current. This page covers how the link fits regional measurement and how the anoni.net community uses it, and leaves the step-by-step flow to OONI.

## Regional uses

OONI Run suits anyone who needs to track the blocking status of specific sites over time: a researcher doing a longitudinal case study, a journalist gathering evidence of a blocking event in another country, an organizer running a community-driven measurement campaign. Communities in Venezuela, Malaysia, India, and elsewhere have long [used it for censorship-measurement campaigns](https://ooni.org/support/ooni-censorship-measurement-campaigns#examples-of-ooni-censorship-measurement-campaigns).

Version 2, [launched in October 2024](https://ooni.org/post/2024-launch-ooni-run-v2/), made the link shorter and dynamically updatable: once a helper has installed your link in the OONI Probe app, sites you add later sync automatically, with no need to redistribute. Coverage accumulates over time, and all results are public on [OONI Explorer](https://explorer.ooni.org/), searchable by the link's ID.

## Risks to weigh first

Before you create or share an OONI Run link, weigh the following:

- **The creator's email is bound to the link**: OONI uses the creator's email as the basis for helpers to trust the link's origin; it is shown on the link card and stored on the backend. Use an address you are willing to have associated with the campaign.
- **Results are fully public**: Every measurement appears on OONI Explorer, including the helper's ASN and a timestamp. OONI does not publish individual IPs, but ASN plus time can already suggest a helper's rough location.
- **Do not casually hand the link to helpers in high-censorship regions**: Before sharing, assess whether running OONI Probe is lawful where the helper is, whether their network operator might flag the traffic, and whether the helper understands that their ASN and a timestamp become public.
- **A VPN or Tor left on will not give you "local" results**: OONI measures the network the test device actually uses; with a VPN on you measure the VPN provider's location, and over Tor you measure the exit node's network, neither of which reflects the helper's local blocking.
- **Data persists after the link expires**: The link is a distribution mechanism; once expired, helpers can no longer join, but measurements already collected stay in OONI's public database permanently.

To assess these risks more systematically, see [how to build a threat model](docs:basics/threat-model/).

## The anoni.net link

The community runs an OONI Run link (`10328`, at [run.ooni.org/v2/10328](https://run.ooni.org/v2/10328)) that checks the reachability of our own self-hosted services from wherever a helper is. The list currently holds 10 URLs, covering the community site, Etherpad, CryptPad, SearXNG, Send, Matrix, Cinny, the newsletter form, and the static asset host. Each time a helper runs the test, OONI Probe reports whether those services are reachable on their network. It is a low-cost way to confirm over time that the services stay reachable across different carriers in the region.

Leaving the link running in the background after a one-time install is far more useful than running it by hand now and then. Our [census of every Run v2 link](/articles/ooni-run-v2-usage-patterns/) found that of 336 lists, 112 had zero lifetime measurements and 193 had fewer than 100. The lists that actually produce data all share one trait: a device that keeps running behind them.

If you want to help, install that link in OONI Probe (Android; check OONI for current iOS support) and run it. How that connects to broader ASN coverage is in [OONI Coverage](/projects/asn-coverage/).

## Command-line runs

To run a list on a server, in a research script or on a schedule, see [miniooni and OONI Run v2 lists](/projects/asn-coverage/howto/#miniooni).

## Related reading

- [What Is OONI?](/projects/asn-coverage/what-is-ooni/): OONI's tools and datasets, and what they are good for
- [OONI Nettest Quick Reference](/projects/asn-coverage/ooni-nettests-map/): what each test measures and which still produce data
- [The Structure of an OONI Measurement](/projects/asn-coverage/ooni-data-format/): the fields that make up a single measurement
- [OONI Run v2 Usage Patterns, a Census of 336 Links](/articles/ooni-run-v2-usage-patterns/): how many measurements each Run v2 list actually produces
- [Regional observatory](docs:regional/): the docs site's regional section
- [Tor Snowflake](/join/tor-snowflake/): helping people in censored regions reach Tor from a browser tab
- [Tor Relay Setup Guide](/join/setup-tor-relay/): running a relay in Taiwan
- [What is Tor?](docs:tools/what-is-tor/): how Tor protects a connection
- [OONI](https://ooni.org/): the upstream project
