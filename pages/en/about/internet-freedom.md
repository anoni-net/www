---
title: Networked freedom in the Asia-Pacific
description: How anoni.net frames networked freedom across East and Southeast Asia, in three layers covering connectivity, personal data and identity, and money.
---

**Networked freedom** here means whether people can, free of undue interference, reach the information they need, speak in public, and choose tools and connection paths they trust. It overlaps with anonymity, privacy, and circumvention, but the emphasis differs from each.

This page explains how anoni.net thinks about the concept, and why it is worth tracking specifically across the Sinophone Asia-Pacific region.

!!! info "About anoni.net"

    anoni.net is a volunteer community based in Taiwan. We discuss networked freedom as a regional question, with Taiwan as one example among several. The community follows Mainland China, Hong Kong and Macau, Singapore, Malaysia, Taiwan, and the diaspora. Situations differ by region, so weigh the framing here against local conditions on the ground.

## Three layers of networked freedom

Networked freedom is rarely contested at one layer alone. We frame it in three:

**The connection layer**: Whether you can reach the services you want, using tools you trust, without leaving traces that identify you. This is the layer where the Great Firewall, ISP-level filtering, deep packet inspection, and Tor / OONI / Snowflake circumvention work all live. Most of the community's measurement work sits at this layer.

**The personal-data and identity layer**: Whether you can know where data about you flows, who holds it, on what timeline it can be deleted, and to what extent you can influence those answers. Real-name infrastructure (Singpass, iAMSmart, mainland Chinese phone-ID binding), platform takedown rules, electronic-identity expansion, and data-protection law (Taiwan's PDPA 2025, comparable frameworks regionally) all sit here.

**The financial-flow layer**: Whether a payment can be made without unnecessarily binding the transaction to a real-name identity, a long retention window, and cross-institution correlation. Card payments leak more behavioral metadata than messages do; regulating that metadata is increasingly contested. Taiwan's [VASP Act 2026](docs:regional/) is one regional case; Singapore's banking-Singpass integration is another shape.

The documentation site's [Regional Observatory](docs:regional/) is organized along the same three layers.

## East Asia

Mainland China's Great Firewall has, for two decades, filtered international websites and services and shaped a domestic platform environment under political, religious, and social-issue content controls[^1]. The technical export of these systems is a regional story, not a single-country story. The 2025 InterSecLab leak of Geedge Networks and MESA Lab materials documents this most clearly[^2]. North Korea operates at a more extreme position: the general public is largely cut off from the global Internet, with access mostly limited to the domestic Kwangmyong intranet[^3].

Hong Kong's environment changed substantially after the 2020 National Security Law. Article 43 of the law lets police order ISPs to block websites through DNS tampering, a power already used against sites including HKChronicles and Hong Kong Watch. The 2024 Safeguarding National Security Ordinance, the long-pending Article 23 legislation, extended investigation and takedown powers further[^hk-snso]. Civic-space contraction, expansion of electronic identity (iAMSmart) and its integration with HKID, and a string of cases against journalists and platform users continue to shape the local picture[^4]. Macau follows a parallel-but-quieter trajectory.

Conditions across the region vary widely. Even in jurisdictions counted as relatively open (Taiwan being one Sinophone example[^10]), practitioners still face cross-border platform governance, information-security and political-influence operations, and legal and reputational pressure on journalism and advocacy. The Freedom House [Freedom on the Net](https://freedomhouse.org/explore-the-map) interactive map and country chapters are useful for year-on-year comparison.

[![Freedom House — Freedom on the Net interactive map](https://assets.anoni.net/www/docs-moved/freedom_house_explore_the_map.png){ .shot }](https://freedomhouse.org/explore-the-map)

## Southeast Asia

Vietnam has, over the past decade, escalated demands on international platforms to remove politically critical content, with parallel domestic enforcement against bloggers and journalists[^5]. Indonesia uses Permenkominfo 5/2020 and related rules to compel platform registration and content takedown, with periodic blocking of categories such as gaming, payment, and adult-content services[^6]. Malaysia has both blocked investigative reporting outlets and brought charges against bloggers; the regulatory regime around online content is in active flux[^7]. The Philippines, particularly during election periods, has seen sustained pressure on independent media and online speech, including the prolonged legal pursuit of Rappler[^8]. Thailand continues to enforce Section 112 of the criminal code (lèse-majesté), with very long sentences for online speech about the monarchy[^9].

Myanmar after the February 2021 coup is the regional extreme: repeated nationwide and rolling Internet shutdowns, social-platform blocks, prosecutions of independent journalists, and use of Internet outages as a tool of suppression[^11].

These are not equivalent regimes. They sit on a spectrum, and movement on the spectrum can be rapid. The point of tracking them together is that the Sinophone diaspora moves between them, the platforms operating in them are largely the same, and the technical infrastructures (DPI vendors, real-name systems, payment networks) increasingly cross borders.

## Measurement

Open, verifiable measurement makes regional framing concrete. [OONI](https://ooni.org/) runs volunteer-driven probes that expose website and circumvention-tool reachability as charts and open data. For one example, see the [circumvention-tool reachability chart for China, Hong Kong, and Taiwan](https://explorer.ooni.org/chart/circumvention?since=2025-07-01&until=2026-03-31&probe_cc=CN%2CHK%2CTW) on OONI Explorer.

[![OONI Explorer — circumvention tools (CN, HK, TW illustrative)](https://assets.anoni.net/www/docs-moved/ooni_chart_circumvention.png){ .shot }](https://explorer.ooni.org/chart/circumvention?since=2025-07-01&until=2026-03-31&probe_cc=CN%2CHK%2CTW)

[Tor](https://www.torproject.org/) provides anonymous, multi-hop routing and a relay-and-bridge network that helps users maintain connection in high-pressure environments. The relay network is a decentralized volunteer infrastructure, and Tor Metrics lists relays and guards by country, for example [the relays in Taiwan](https://metrics.torproject.org/rs.html#search/country:tw), where the community is based.

[![Tor Metrics — Taiwan-region relays and guard nodes](https://assets.anoni.net/www/docs-moved/tor_relay_tw.png){ .shot }](https://metrics.torproject.org/rs.html#search/country:tw)

Beyond consuming this data, anoni.net runs [Tor Relay Watch](/projects/pulse/) (Pulse) to track Tor relays in Taiwan and fourteen other regions, and [OONI Coverage](/projects/asn-coverage/) (ASN Coverage) to map how completely OONI measurements cover each network in the region. Both feed the cross-region comparisons being drafted for the [Regional Observatory](docs:regional/).

## Related reading

- [Regional observatory](docs:regional/): the empirical work and country-by-country observations
- [How network blocking works and how to get around it](docs:basics/network-censorship/): checking whether you are blocked, and what each circumvention tool can get around
- [LGBTQ+ scenarios](docs:scenarios/lgbtq/): a worked-through showcase of how regional framing applies to one population
- [About anoni.net](/about/): how the community works and how to collaborate
- [OONI Explorer](https://explorer.ooni.org/) and [Tor Metrics](https://metrics.torproject.org/): go directly to the upstream measurement portals

[^1]: [Great Firewall — Wikipedia](https://en.wikipedia.org/wiki/Great_Firewall), with extensive sourced citations to academic and journalistic accounts.
[^2]: [Inside China's Surveillance Industry: Leaked Files Show How Beijing's Internet Crackdown Tools Are Built and Sold Abroad](https://www.amnesty.org/en/latest/news/2025/09/the-great-firewall-comes-to-life-in-leaked-document/) — Amnesty International coverage of the InterSecLab Geedge / MESA leak (September 2025).
[^3]: [North Korea's Kwangmyong intranet](https://en.wikipedia.org/wiki/Kwangmyong_(network)) — Wikipedia overview with sourced references; see also [38 North](https://www.38north.org/) for ongoing analysis.
[^4]: [Hong Kong: World Report 2024 — Human Rights Watch](https://www.hrw.org/world-report/2024/country-chapters/china/hong-kong).
[^5]: [Vietnam: World Report 2024 — Human Rights Watch](https://www.hrw.org/world-report/2024/country-chapters/vietnam).
[^6]: [Indonesia's Online Crackdown — Article 19 analysis of Permenkominfo 5/2020](https://www.article19.org/resources/indonesia-the-impacts-of-permenkominfo-5-2020/).
[^7]: [Malaysia: World Report 2024 — Human Rights Watch](https://www.hrw.org/world-report/2024/country-chapters/malaysia).
[^8]: [Philippines: Press freedom and the prosecution of Rappler — Reporters Without Borders](https://rsf.org/en/country/philippines).
[^9]: [Thailand: Lèse-majesté prosecutions — Human Rights Watch](https://www.hrw.org/asia/thailand).
[^10]: [Freedom House — Taiwan country page (Freedom on the Net)](https://freedomhouse.org/country/taiwan/freedom-net/2025); year and URL change with each edition.
[^11]: [Myanmar: Internet shutdowns and crackdown on independent media after the 2021 coup — Human Rights Watch](https://www.hrw.org/world-report/2024/country-chapters/myanmar).
[^hk-snso]: [Internet censorship in Hong Kong](https://hongkongfp.com/2024/10/12/internet-censorship-in-hong-kong/) — Hong Kong Free Press, on Article 43 DNS-blocking orders against sites including HKChronicles and Hong Kong Watch. [Hong Kong: New Security Law a Full-Scale Assault on Rights](https://www.hrw.org/news/2024/03/19/hong-kong-new-security-law-full-scale-assault-on-rights) — Human Rights Watch, on the 2024 Safeguarding National Security Ordinance.
