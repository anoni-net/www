---
title: Tor Snowflake
description: Leave a browser tab or a phone app running and relay connections for Tor users in censored regions. If your own connectivity is unfiltered, it is the lowest-barrier way to contribute to internet freedom.
---

Snowflake turns your browser or phone into a temporary bridge that helps people in censored places connect to the Tor network. The browser version needs no install and no server: it runs for as long as the tab is open.

## Why censored regions need bridges

In heavily censored places like Iran, China, or Belarus, Tor's entry nodes are detected and blocked over the long term. To reach Tor, local users have to route around the blocks through bridges that outside volunteers provide. Snowflake turns your browser into a temporary bridge, and a Tor user in a censored region connects to the Tor network through it. How blocking works and how to check whether you are blocked is covered in [How network blocking works and how to get around it](docs:basics/network-censorship/).

If your own connectivity is open and unfiltered, Snowflake is the lowest-barrier way to contribute to internet freedom:

- A region with low outbound censorship and ample bandwidth is a good source of bridges.
- It needs far less than running a Tor relay: no server, no dedicated bandwidth, no operations (the FAQ compares the two).
- It suits anyone who leaves a computer on during the day and can let a tab run in the background.

!!! warning "Hong Kong readers: assess the risk before taking part"

    The same technique works in Hong Kong, but factor national-security surveillance in first. Snowflake turns your browser into a node that forwards Tor traffic for others, and during pairing the user connecting through you can see your IP address. Under the 2020 National Security Law and the device-decryption powers that took effect in March 2026 (police investigating a national-security case can demand your device password under warrant, and refusing carries up to a year in prison), a device search could raise the question of why your browser was helping people in censored regions reach Tor. Running Snowflake is itself lawful. The risk lies in what a device search could construe from it. For the wider context, see the regional section of [VPN: risks and how to choose](docs:tools/vpn-guide/#Regional-context-the-Sinophone-Asia-Pacific).

## Before you start

A few things to understand before you turn Snowflake on:

- Your real IP does not reach the destination. After a Tor user in a censored region connects through you, their requests pass through Tor's layered encryption and leave from a Tor exit node, so the destination site sees the exit node's address.
- You cannot see what anyone is doing. Traffic is only relayed in your browser, and the content is already Tor-encrypted and unreadable.
- Your IP is not published as a fixed bridge, but the connecting client sees it during pairing. Snowflake uses short-lived pairing, unlike the public list of traditional Tor bridges, so IPs churn. Its aim is to stay off public bridge lists, which is not the same as making your IP invisible. (The Hong Kong note above turns on this point.)
- Bandwidth impact is small. The default is barely noticeable for everyday browsing, and the extension lets you cap traffic.
- On corporate or campus networks, check the policy first. Running Snowflake on a work or school network uses that network's IP to forward third-party traffic. In environments with strict information policy (finance, government, research), ask IT first.

## The browser-tab bridge

The Snowflake switch lives on the Tor Project's official page:

1. Open the official Snowflake page and turn on the switch.
2. The switch shows whether someone is connecting through you. The tab can run in the background without affecting other work.
3. Closing the tab stops it, and no settings are left behind.

[Open the official Snowflake page](https://snowflake.torproject.org/){ .btn .solid }

!!! note "No switch, or nothing happens when you turn it on"

    - Confirm your browser allows WebRTC. Most browsers enable it by default, but corporate or school networks may block it.
    - Try a network without a forced captive portal, such as home broadband or mobile data.
    - Switch to the browser extension (see below).

## The browser extension

If your computer is on for long stretches, the extension is more convenient than a tab:

- It starts automatically, so you do not have to keep a tab open.
- The traffic cap and on/off switch are adjustable in settings.
- It runs directly after install, without affecting other browsing.

[Firefox extension](https://addons.mozilla.org/en-US/firefox/addon/torproject-snowflake/){ .btn } [Chrome extension](https://chromewebstore.google.com/detail/snowflake/mafpmfcccpbjnhfhjnllmmalhifmlcie){ .btn }

## The Snowflake Volunteer app for phones { #snowflake-volunteer }

The browser-tab version has limited effect on a phone, because Android often cuts WebRTC connections once a tab goes to the background. For sustained contribution from a phone, use Snowflake Volunteer, an Android app built by the Portuguese studio [Bloco](https://www.bloco.io/) whose only job is being a Snowflake bridge. It runs as a background service that Android allows to keep going, so it is not subject to the tab being reclaimed.

In the app you can run it only in the background, restrict it to unmetered Wi-Fi, run it only while charging, or cap how many people it helps at once. With the Wi-Fi and charging options on, it does not touch your mobile data or battery. Once enabled, the app pairs automatically with users who need a Snowflake bridge, and neither side learns who the other is.

The Tor Project introduced the app in an [official blog post](https://blog.torproject.org/snowflake-volunteer-standalone-app-to-help-people-bypass-censorship/) on 3 August 2026. After its April launch, daily unique volunteer IPs from the app went from about 1,300 in May to about 1,700 in June.

If you already use [Orbot's Kindness Mode](https://orbot.app/en/kindness/), you do not need to install it as well. Snowflake Volunteer suits people who only want to provide a bridge without running all of Orbot.

The app needs unrestricted outbound connectivity, the same requirement as the browser tab. If your own network sits behind a national firewall, you may not be able to reach the Snowflake broker reliably, and running circumvention infrastructure from inside a heavily censored network carries risk that has nothing to do with the app's design. Readers in Hong Kong should weigh the note above before installing.

- Install: [Google Play](https://play.google.com/store/apps/details?id=io.bloco.snowflake) or [F-Droid](https://f-droid.org/en/packages/io.bloco.snowflake/)
- Source: on [GitHub](https://github.com/blocoio/snowflake), where you can build it yourself or [file an issue](https://github.com/blocoio/snowflake/issues/new)
- iPhone: there is no iOS app, so use the browser-tab bridge above
- Languages: the app ships in 8 languages, and the project is looking for more translators on [Weblate](https://hosted.weblate.org/projects/snowflake-volunteers/)

## FAQ

??? question "How long do I need to leave it on?"

    There is no minimum. It gets assigned connections whenever it is open. Flipping it on and off briefly is far less useful than a few continuous hours, so leaving the tab running in the background during your working hours works best.

??? question "I use Tor myself. Does running Snowflake mix with my own traffic?"

    No. Snowflake is outbound: it turns your browser into a bridge that forwards others' traffic. Tor Browser is inbound: it connects you to the Tor network. On your machine they are separate processes and do not affect each other.

??? question "Can I run it on a phone?"

    The browser-tab version has limited effect: mobile networks change IP often, and the OS cuts WebRTC connections once the tab goes to the background. For sustained contribution from a phone, use the [Snowflake Volunteer app](#snowflake-volunteer).

??? question "How does it compare with running a Tor relay?"

    The contribution scale and the setup barrier are both very different. A Tor relay offers stable relaying capacity and needs a public IP and a server that runs around the clock. Snowflake offers a short-lived bridge and runs with a tab open, the lowest barrier there is. If you have stable upstream bandwidth and operations capacity, a relay contributes at a larger scale (see the [Tor Relay Setup Guide](/join/setup-tor-relay/)). For an ordinary home connection, Snowflake is a fitting place to start.

??? question "Can I run Snowflake with a VPN on?"

    Technically yes, but the traffic goes through the VPN provider, so what bridges Tor is the VPN's IP and ASN rather than your local network. If you want to keep your Snowflake IP from being observed, a VPN is a reasonable choice. If you want to contribute your local network's ASN diversity and bandwidth, run it on your local connection directly.

??? question "My home is IPv6-only or behind CGNAT. Can I run it?"

    Snowflake uses WebRTC with STUN/TURN traversal, so most home NAT setups work. CGNAT has a lower traversal success rate but does not fail outright. IPv6-only currently has some compatibility limits on the Snowflake side; see the [official Snowflake page](https://snowflake.torproject.org/) for the latest status.

## Related reading

- [Tor WebTunnel Bridge Setup Guide](/join/setup-tor-webtunnel/): a bridge that disguises Tor traffic as ordinary HTTPS, run on a VPS
- [Tor Relay Setup Guide](/join/setup-tor-relay/): the difference between middle, bridge and exit relays, and what to assess before running one
- [Tor Relays on Campus Track](/join/relay-on-campus/): getting universities to run Tor relays
- [Networked freedom in the Asia-Pacific](/about/internet-freedom/): the community's view of internet freedom and the regional context
- [Anonymity networks](/about/anonymity-network/): how anonymity, privacy and censorship circumvention relate
- [What is Tor?](docs:tools/what-is-tor/): how Tor works and when to use it
- [Tor Project relay guide](https://community.torproject.org/relay/): the upstream documentation for relay operators
- [Localization and doc translation](/join/i18n/): translating Tor and the docs site
