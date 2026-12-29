---
title: Take part
description: How to join the anoni.net community discussion, pick up one of the 2026 tracks, send us sensitive material, or work with us as an organization.
lead: You can join at any time, and you don't need a technical background to start.
---

!!! tip "Feedback on our 2027 plans, open until the end of January"

    Nothing is settled yet. The [discussion draft](https://github.com/anoni-net/www/issues/121) (in Chinese) sets out four main tracks and four areas to explore, each with a question for readers, and answering just one is welcome. Comment on GitHub, or fill in the [year-end survey](https://form.anoni.net/s/cmxr5kvfr000a01nx3iku2y1x?from=join) in English. The survey needs no account and can be anonymous.

The community behind anoni.net is small, volunteer-run and built around self-hosted infrastructure. Documented partners are the Tor Project, OONI, EFF and our university hosts in Taiwan, and we are open to working with more peer organizations, researchers, journalists and individual contributors. If you are evaluating us before a collaboration, the [About page](/about/) covers governance, partnerships and how to verify what we do.

## What we welcome

- **Researchers and academics** studying networked freedom, surveillance, censorship or platform regulation in the Asia-Pacific. We can share the data behind Tor Relay Watch and OONI Coverage, talk through observations, and where useful be cited in published work.
- **Journalists** covering regional Internet-freedom stories. We can share what we observe and, where we know the local terrain, point you to people closer to the story.
- **Peer organizations** in rights advocacy, anti-surveillance and anti-censorship who want Asia-Pacific partners, or want to translate or co-publish material for a Sinophone audience.
- **Region-specific contributors** who can sharpen the country-by-country coverage from inside their own jurisdiction. We particularly welcome voices from Hong Kong, Macau, Singapore, Malaysia and the mainland Chinese diaspora.
- **Translators** bridging regional reports between Chinese and English, especially long-form research that has not yet been translated.

## Joining the discussion

Most ongoing work happens on our own Matrix homeserver, `im.anoni.net`. Start with the community's public Space, which gathers the relevant rooms in one place, and say which topic interests you in its room.

[Open the public Space](https://matrix.anoni.net/#/room/%23community:im.anoni.net){ .btn .solid }

!!! note "No Matrix account yet?"

    Accounts on `im.anoni.net` are approved individually. Email <whisper@anoni.net> with a brief introduction and what you would like to discuss, and we will reply with onboarding instructions. An existing `matrix.org` or other Matrix account works too, since Matrix federates across servers. Join with it [through matrix.to](https://matrix.to/#/#community:im.anoni.net), as the button above only accepts `im.anoni.net` accounts.

## The 2026 tracks

<!-- topics -->

The background is in [Continuing from 2025 into 2026](/updates/2026/01/2025to2026/), and the quarterly deliverables are on the [2026 roadmap](/join/roadmap-2026/).

## Day to day

- **Discussion** happens in Matrix rooms, one per topic as needed.
- **Shared documents** are written in CryptPad, including event notes and anything sensitive.
- **Video calls** use Jitsi, with links posted in the relevant Matrix room.

Accounts and entry points for these tools are on the [services](/services/) page.

## Four ways in, by what you have

The four routes are independent, so pick one and start. To see how far along you already are with Tor, Tails and OONI, the [skill self-assessment](/join/skill-level/) places you on a level and lists the reading that gets you to the next one.

### A machine that stays on and steady bandwidth

Start with a [Tor relay](/join/setup-tor-relay/). If your bandwidth is limited or your IP address changes, run a [WebTunnel bridge](/join/setup-tor-webtunnel/) instead. The guides are listed under "Running Infrastructure" below. The lowest bar is [Snowflake](/join/tor-snowflake/), which helps people under censorship reach Tor for as long as the page stays open in your browser. Before setting anything up, [Tor Relay Watch](/projects/pulse/) shows how many relays Taiwan has today and which ASNs they sit in.

### Code and data

Observation data needs people who can read raw measurements and turn them into analysis. [OONI Coverage](/projects/asn-coverage/) collects how OONI measurement data is structured, how blocking is determined, how to use the community's extraction tool, and where Taiwan's coverage gaps are. [Tor relay lookup for AI assistants](/projects/onionoo-mcp/) is the community's Tor relay query service (onionoo MCP), and its interface has room to grow. For code changes, start with [Development Environment Setup](/join/dev-setup/).

### Influence inside a school or organization

A campus relay needs someone who can work with administrators and legal staff. The technical side is the easy part. The [Tor Relays on Campus Track](/join/relay-on-campus/) has a proposal template, a setup SOP and an FAQ for the university.

### Writing and translation

Read the [writing style](/join/writing-style/) before you start. The docs site's file naming, link format and pull request process are in the [Contributor Handbook](/join/contributor-handbook/), and the translation workflow for the three editions is in [Localization and Translation](/join/i18n/). If you draft with an AI assistant, paste [BECOME_ANONI](/join/become-anoni/) into it first so its drafts follow the same rules.

## Running Infrastructure

Every Tor relay or bridge gives people under censorship one more way into the Tor network. Each guide goes from installation to day-to-day operation, and notes what to watch for in Taiwan's legal and network environment. For proposing a relay to a university and working with its IT and legal staff, see [Tor Relays on Campus Track](/join/relay-on-campus/).

<ul class="rows">
  <li><a class="row" href="/join/tor-snowflake/"><span class="ic cat-relay">ICON:snowflake</span><span class="b"><span class="t">Tor Snowflake</span><span class="d">Leave a browser tab, an extension or a phone app running to relay connections for Tor users in censored regions, with no server needed.</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/setup-tor-relay/"><span class="ic cat-relay">ICON:server-network</span><span class="b"><span class="t">Tor Relay Setup Guide</span><span class="d">How middle, bridge and exit relays differ, installation, configuration and monitoring, and the legal and administrative questions to settle first.</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/setup-tor-webtunnel/"><span class="ic cat-relay">ICON:tunnel-outline</span><span class="b"><span class="t">Tor WebTunnel Bridge Setup Guide</span><span class="d">Disguising Tor traffic as ordinary HTTPS, from the domain, TLS and nginx reverse proxy to running the bridge in Docker.</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/setup-signal-proxy/"><span class="ic cat-relay">ICON:chat-processing-outline</span><span class="b"><span class="t">Signal Proxy Setup Guide</span><span class="d">Running Signal's own Docker package as a relay host so people in censored regions can reach Signal again.</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/setup-onion-service/"><span class="ic cat-relay">ICON:web-box</span><span class="b"><span class="t">Onion Service Setup Guide</span><span class="d">Setting up a v3 onion service the way Tor documents it, wiring it to nginx and subdomains, and running it after launch.</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/allow-tor-readers/"><span class="ic cat-relay">ICON:shield-search</span><span class="b"><span class="t">Opening your website to Tor readers</span><span class="d">For the person responsible for a website: check whether it turns away Tor readers, and open up reading while keeping logins, the admin area and comments protected.</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/pin-ipfs-mirror/"><span class="ic cat-dev">ICON:server-network-outline</span><span class="b"><span class="t">Pinning the Docs Site's IPFS Mirror</span><span class="d">An always-on IPFS node and a scheduled script that keep one more copy of the docs site's IPFS mirror.</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/self-hosted-vpn/"><span class="ic cat-secure">ICON:lock-outline</span><span class="b"><span class="t">Self-hosting a VPN</span><span class="d">WireGuard, Algo VPN and Outline, and what to weigh before moving trust from a VPN provider to yourself.</span></span><span class="go">ICON:arrow-right</span></a></li>
</ul>

## Other ways to take part

<ul class="rows">
  <li><a class="row" href="/join/upload-sensitive/"><span class="ic cat-secure">ICON:upload-outline</span><span class="b"><span class="t">Send us sensitive material</span><span class="d">Records of abuse, unpublished research or personal data go through our self-hosted Send, with a one-download link.</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/tlp/"><span class="ic cat-secure">ICON:eye-outline</span><span class="b"><span class="t">What TLP labels mean and how to use them</span><span class="d">Who you may share a document or email with when it is marked TLP:RED, AMBER, GREEN or CLEAR, and how to add a label yourself.</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/tor-project/"><span class="ic cat-relay">ICON:simple-torproject</span><span class="b"><span class="t">Contributing to the Tor Project</span><span class="d">Translation, relays, meetups, and bug reports: ways to contribute to Tor upstream, and its official channels.</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/ooni-test-list/"><span class="ic cat-observe">ICON:list-status</span><span class="b"><span class="t">Maintaining the OONI Test List</span><span class="d">How the list behind OONI Probe's website tests is categorized and prioritized, and how to help maintain Taiwan's tw.csv.</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/dev-setup/"><span class="ic cat-dev">ICON:octicons-mark-github-24</span><span class="b"><span class="t">Development Environment Setup</span><span class="d">Accounts, tools, and the pull request workflow for contributing to the docs site, Pulse, and ASN Coverage.</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/org-website-vulnerability/"><span class="ic cat-secure">ICON:shield-search</span><span class="b"><span class="t">Critical vulnerabilities on your organisation's website</span><span class="d">For non-engineers who look after an NGO's website: who updates each layer, what to ask your host, and what to check after patching.</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/about/partners/"><span class="ic cat-community">ICON:handshake-outline</span><span class="b"><span class="t">Work with us as an organization</span><span class="d">What we can do together with civil society groups, advocacy organizations and newsrooms, and what we can't.</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/writing-style/"><span class="ic cat-content">ICON:format-letter-case</span><span class="b"><span class="t">Writing style</span><span class="d">The rules for voice, terminology, headings and sentence patterns shared by the community site, the docs site and News.</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="docs:community/how-to-contribute/"><span class="ic cat-content">ICON:folder-open-outline</span><span class="b"><span class="t">Contribute to the docs</span><span class="d">Discuss first, then the GitHub flow, the types of contribution and how licensing works.</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/contributor-handbook/"><span class="ic cat-content">ICON:folder-open-outline</span><span class="b"><span class="t">Contributor Handbook</span><span class="d">File naming, link and page format, the pull request process and issue labels for the docs site, plus the questions new contributors run into in their first week.</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/i18n/"><span class="ic cat-content">ICON:web</span><span class="b"><span class="t">Localization and Translation</span><span class="d">How the three editions relate, what helping with each one means, and how to propose a new language.</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/become-anoni/"><span class="ic cat-content">ICON:note-edit-outline</span><span class="b"><span class="t">BECOME_ANONI</span><span class="d">A loading protocol to paste into your AI assistant so it drafts, translates and proofreads to the community's writing and safety standards.</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/skill-level/"><span class="ic cat-content">ICON:checkbox-marked-circle-outline</span><span class="b"><span class="t">Skill self-assessment</span><span class="d">Awareness, practice and contribution levels for Tor, Tails and OONI, each with the reading that fills the gap.</span></span><span class="go">ICON:arrow-right</span></a></li>
</ul>
