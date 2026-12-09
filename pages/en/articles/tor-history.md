---
title: The Secret History of Tor, from a Navy Lab to a Privacy Lifeline
description: A guide to Ben Collier's essay in The MIT Press Reader on how researchers at the US Naval Research Laboratory invented onion routing, and why anonymity that depends on many users pushed them to work with the cypherpunks.
date: 2025-09-07
---

Tor is often described either as a lawless corner of the internet or as a tool funded by the US government, and both descriptions puzzle newcomers. Ben Collier's essay explains how the two belong to the same story: a military research problem whose solution only works if the public uses it too.

[![AI-generated illustration of a laptop showing no internet connection on a train](https://assets.anoni.net/blog/tor-military-to-privacy.png){ .shot }](https://thereader.mitpress.mit.edu/the-secret-history-of-tor-how-a-military-project-became-a-lifeline-for-privacy/)

## The Original Essay

Ben Collier, a senior lecturer in digital methods at the University of Edinburgh, published [The Secret History of Tor: How a Military Project Became a Lifeline for Privacy](https://thereader.mitpress.mit.edu/the-secret-history-of-tor-how-a-military-project-became-a-lifeline-for-privacy/) in The MIT Press Reader on 8 August 2025. It draws on his book [Tor: From the Dark Web to the Future of Privacy](https://mitpress.mit.edu/9780262548182/tor/) (MIT Press), which is also available as a [free open access edition](https://direct.mit.edu/books/oa-monograph/5761/TorFrom-the-Dark-Web-to-the-Future-of-Privacy). The Chinese versions of this page carry a full translation, made with help from Anar Badalov of The MIT Press. The Reader's site refused our automated requests when we prepared this page in December 2026, so the summary below follows our translation; please treat the original essay as the authoritative text.

## The Crypto Wars Backdrop

Collier opens with a blocked page on a British train's Wi-Fi, which loads instantly once he switches to Tor Browser. He then notes the paradox the essay sets out to explain: governments are tightening control of the internet, yet the tools that get around that control are freely available and often funded, built, used and promoted by the same governments.

The answer starts in the 1990s crypto wars. Cypherpunks worked to bring military-grade encryption to the public and warned that the internet could turn from a utopian dream into an authoritarian nightmare. Law enforcement resented mass communication it could not control, but many of the internet's designers saw encryption as essential, global companies backed privacy to protect their position in the new digital economy, and parts of the US government saw a borderless market of freely flowing information as a way for American values to win on their own merits.

## Onion Routing at the Naval Research Laboratory

Tor began at the US Naval Research Laboratory (NRL), where David Goldschlag, Mike Reed and Paul Syverson worked on a basic weakness of internet infrastructure. Encryption could protect content, but routing depends on addressing information that the operators of the network can see. That suits a state watching its own chokepoints, and once the internet spread worldwide it suited other states too. An intelligence officer abroad sending messages home would reveal, through the local ISP, where the traffic came from and where it went. The research problem was to hide source and destination, not only content.

Onion routing was the answer. Routing information is wrapped in three layers of encryption and passed through a network of relays, each of which removes one layer and learns only the next hop, so no single relay sees both ends of a connection.

## Why the Navy Needed the Public

The design had social consequences the NRL researchers saw early. The network could not be run by the US Navy, or only those who trusted the Navy would use it. Anonymity grows with the number of users, so an agent abroad can only blend in if many ordinary people in that country use the same network, and a network used only by whistleblowers and activists would make every user a suspect. Onion routing had to be open to the widest possible range of users and operators.

That need brought the Navy researchers to the cypherpunks. Collier describes a meeting with members of the cypherpunk community in 1997, over vegetarian lasagne, salad and grilled onions, where the groups discussed how an anonymity system for mass use might work. Out of that unlikely collaboration came a shared idea of privacy as something shaped by where power and control sit in digital infrastructure, an idea that would hold together the activists, journalists, hackers, drug buyers and military users around Tor for the next thirty years.

## The Argument about Safety

The essay closes on the UK's Online Safety Act. Policymakers present it as protection for women and children, and law enforcement frames privacy tools as a trade-off between individual rights and collective safety. Collier points to feminist critics who argue the opposite: weakening encryption extends surveillance over the people it claims to protect, many of whom need protection from influential men in their families, communities or institutions, and from police access to their private lives and reproductive health care. His conclusion is that weakening the tools that actually keep communities safe is not an effective protection strategy, and that tools like Tor matter more as online life concentrates in centralised AI infrastructure run by a small technology elite.

## Our View

The essay is useful background for anyone who has to explain why a government-funded project can also be the tool that people use against governments. The point that anonymity depends on a large and varied user base is practical as well as historical: every ordinary user and every volunteer relay makes the network safer for those at higher risk. Our pages on [Tor Snowflake](/join/tor-snowflake/) and [setting up a WebTunnel bridge](/join/setup-tor-webtunnel/) describe ways to add to that capacity.
