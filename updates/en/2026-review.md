---
title: anoni.net's 2026 in review
description: For everyone who spent this year with the anoni.net community, a look back at the problems we saw in 2026, what we tried, and what is not done yet.
date: 2026-12-02
kind: update
---

![The printed wrapper handed out at our Global Gathering 2026 booth, both sides laid flat side by side. The cover on the left reads "THIS STILL WORKS WITH THE NETWORK OFF", and on the right is a world map drawn in text characters and centred on Taipei, with a solid square in the middle marking Taiwan](https://assets.anoni.net/blog/gg2026-anoni-net-wrapper-2up.png){ .shot }

With one month of 2026 left, looking back on the year, the strongest feeling is gratitude. Thank you to everyone who subscribed to the newsletter, came to our events, wrote to us, translated with us or ran a node. The anoni.net community made it through this year because many people were willing to give their own time.

We are a group of volunteers, a community based in Taiwan. We turn open source anonymity and anti-censorship tools such as Tor (the onion routing network), Tails (an amnesic live operating system) and OONI (the Open Observatory of Network Interference) into Traditional Chinese guides, translations and tools you can use straight away. Our source files are all public on [GitHub](https://github.com/anoni-net), and when we get something wrong, we correct it in public.

Here is what we saw people struggling with this year, what we tried, and what we have not done well yet. Wherever you are reading from, whether Taiwan, Hong Kong, Macau, Southeast Asia or beyond, we hope one or two of these things touch your own life.

## A docs site that opens without a network

In September we went to Portugal for [Global Gathering 2026](/events/gg2026/), where we shared the privacy material on our docs site. Most of the feedback we heard was about shutdowns and throttling. Some came from war, some from government interference, and in some places the network has always come and gone. The guides we had worked so hard on might fail to open exactly when they were needed most.

Since June the docs site could be installed as an app and read offline, and at the time we thought of it as a convenience for travellers. The feedback at GG2026 made us look at it again, and since then offline reading has become the most important work on the docs site.

Now the pages you read on the docs site stay on your device automatically. Press one button before you set off and the whole docs site is saved to your phone or computer, so you can keep reading on a flight or while crossing a border. Once saved, the [utilities](docs:utils/), such as removing a photo's location or generating a passphrase, also work without a network, with no app to install.

The whole site can also be added to your phone's home screen and opened from its own icon, without going through an app store (see [Offline reading](docs:offline/) for how).

We deliberately do not save the pages for journalists, domestic violence and LGBTQ situations automatically; they stay on your device only after you open them yourself. We also added a button that clears everything at once. When you cross a border, or your device might be inspected, a phone holding a whole set of anonymity and privacy guides is itself something you may have to explain.

At the start of the year the docs site had only 61 pages in Traditional Chinese, and it now has 164. Simplified Chinese and English have grown from a few dozen pages to more than 150, so friends who cannot read Traditional Chinese can still read most of the guides. In May we reorganized the docs into three layers, concepts, tools and scenarios, so readers can find a way in from the situation they are facing.

Offline reading for the whole site is still experimental (the design is in [Technical Design of Offline Reading and Local Encryption on the Docs Site](/articles/offline-first-docs/)). If where you live has other kinds of disconnection we should think about, we would love to hear from you.

## The bridge after Iran's eighty-day blackout

At the end of February 2026, Iran cut its connection to the outside internet. For more than eighty days, people there could barely reach the rest of the world.

When a country closes the roads out, people need a way through that is hard to block, and a Tor bridge is that kind of way through. The bridge we set up in Taiwan is a [WebTunnel](/join/setup-tor-webtunnel/) bridge, which disguises a Tor connection as ordinary web browsing so it is harder to recognize.

When Iran's connection came back in late May, a flood of connections suddenly reached the bridge, and the top five source networks were all Iranian telecom operators (the full account is in [our May update](/updates/2026/05/iran-blackout-webtunnel/)).

<figure markdown="span">
    <a href="https://assets.anoni.net/blog/iran-blackout-webtunnel-cf.png" target="_blank">
        <img src="https://assets.anoni.net/blog/iran-blackout-webtunnel-cf.png"
            alt="Traffic chart for the community's Tor WebTunnel bridge after Iran's network reopened, with connections jumping well above the usual level"
            title="Traffic on the community's WebTunnel bridge after Iran reopened"
            class="brand-frame">
    </a>
    <figcaption>After Iran reopened, connections through the community's bridge jumped sharply.</figcaption>
</figure>

We now run three bridges, in Taipei and Singapore. In mid-November the three together still saw about five thousand addresses connecting each day. On the one where the country can be seen, about 80% came from Iran, followed by Russia. We do not know any of these people, and we will never know what they use Tor for. What we can be sure of is that every day someone needs this route.

## A Tor relay on campus

Academic networks have stable bandwidth and have long been an important pillar of the global Tor network. Taiwan's first campus Tor relay went live in November 2025 at the Department of Computer Science and Information Engineering of National Taiwan Normal University (NTNU). Our community partner NZ talked it through with the university and took it through the administrative process.

The technical setup turned out to be the simple part. What took the most time was working with the university so that it could justify the relay to those it answers to.

In March 2026 the Tor Project's blog published our interview with NZ ([Setting Up a Tor Relay at National Taiwan Normal University](https://blog.torproject.org/setting-up-tor-university-relay-taiwan/)).

We do not want students at every school to start from scratch. In May, together with NZ, we turned the original plan, the correspondence, the technical setup and the questions the university often asked into three templates: a proposal, a setup SOP and an FAQ for university staff. Other schools can adapt and reuse them (see [Tor Relays on Campus](/join/relay-on-campus/)).

At COSCUP, Taiwan's largest open source conference, in August, NZ shared the experience with a wider audience. The talk went from why campuses suit Tor relays and the administrative process of working with a university to the response after the relay went live (a [recording](https://drive.google.com/file/d/1bAzgU6rSNg9hXSrDhDIXYd4PM-P8Dxte/view?usp=sharing) of about 40 minutes, plus [slides (PDF)](https://assets.anoni.net/event/coscup-2026/nz-tor-relay-on-campus.pdf)).

<figure markdown="span">
    <a href="https://drive.google.com/file/d/1bAzgU6rSNg9hXSrDhDIXYd4PM-P8Dxte/view?usp=sharing" target="_blank">
        <img src="https://assets.anoni.net/updates/coscup-2026-nz-tor-relay-83567d0d.webp"
            alt="A frame from the recording of the anoni.net community track at COSCUP 2026. On the left is the title slide, &quot;Growing onions at school? Setting up NTNU's Tor node in practice and lessons from the EFF Tor University Challenge&quot;, and on the right NZ smiles on video as the talk begins" class="shot">
    </a>
    <figcaption>NZ's session at COSCUP 2026. We chatted for a moment before getting into the talk; click the image to watch the recording.</figcaption>
</figure>

## VPNs that will not connect

At school, in a hotel or abroad, the VPN you usually use may not connect, and when something goes wrong it is hard to find someone to ask. At the end of October we started running [Vessel](https://vessel.anoni.net/en/), the community's VPN, for the people around us who need it. Its connections are disguised, so they are harder to block, and when there is a problem, someone answers.

The disguise lowers the chance of being identified, but it cannot promise to connect on every network. Where the network is tightly controlled, please think through the risks before using it.

An account is just a random number. It needs no email address and costs nothing. Your device's key is generated in your browser, and the private key is never sent to our servers. We also say plainly that the node can see which sites you connect to. Vessel does not provide anonymity, and when you need anonymity, please use [Tor Browser](https://www.torproject.org/download/).

<figure markdown="span">
    <a href="https://vessel.anoni.net/en/" target="_blank">
        <img src="https://assets.anoni.net/newsletter/newsletter-vessel-overview-en-orig-aae6428e.png"
            alt="An isometric blueprint-style diagram. Devices belonging to you and people near you avoid traffic inspection and connect directly or through a Taipei entry to nodes in Taipei, Tokyo and Singapore, then pass blocklists of scam sites on the way to the Internet" class="shot">
    </a>
</figure>

A community-run service does not easily find a hosting provider willing to support it. We looked for some time without finding a suitable host in Taiwan, until [Greenhost](https://greenhost.net/) agreed to let us try and helped open their Taipei data centre.

Vessel is currently invitation-only. Invite codes go to newsletter subscribers, and if you have not subscribed, you can also write and tell us what you need (an introduction is in [Announcing Vessel, a community VPN](/updates/2026/11/2026-vessel-launch/)).

Your phone is taken from you for ten minutes or more as you enter a country. Or after a breakup, your ex always seems to know where you have been. In situations like these, it is worth checking your phone.

In November we added device traffic inspection to Vessel. It compares the sites your phone connects to with lists of known stalkerware, and watches for unusual patterns such as heavy uploads in the middle of the night. An inspection runs for 7 days, and only you can open the [report](https://vessel.anoni.net/en/sample-report/); the community cannot read it. Most commercial stalkerware can be found this way. Spyware sold to governments mostly cannot, and needs a professional to examine the phone.

<figure markdown="span">
    <a href="https://vessel.anoni.net/en/sample-report/" target="_blank">
        <img src="https://assets.anoni.net/newsletter/newsletter-vessel-inspect-verdict-en-a2098427.png"
            alt="The assessment block of a Vessel inspection report, marked Worth checking. It explains that listed sites appeared on 4 days, in 7 hours, which looks more like an app connecting regularly, then lists three next steps and a bar for each day showing the hours connected" class="shot shot-narrow">
    </a>
    <figcaption>The report's verdict and the next steps you can take. Only you can open the report.</figcaption>
</figure>

In civil society groups and newsrooms, staff often reach sources from their own personal phones. Some travel abroad to report, some have had a phone seized in the field, and until now no one could manage this for the whole team. A [group account](https://vessel.anoni.net/en/for-groups/) lets one staff member act as the group's leader and issue accounts to everyone without an email address or a name. If a phone is lost or seized, that device can be revoked at once.

The leader can also ask colleagues to inspect their phones before and after a trip abroad. Colleagues can say no, and even when they agree, the leader sees only the verdict, not the sites they connected to. Group accounts are free, like personal ones, and we are now recruiting groups for the first trial round.

<figure markdown="span">
    <a href="https://vessel.anoni.net/en/for-groups/" target="_blank">
        <img src="https://assets.anoni.net/newsletter/newsletter-vessel-group-needs-en-2de77723.png"
            alt="The Needs attention list on a group account's leader page, showing one phone with many malicious sites blocked that should be checked, one phone that has not connected since it was created and one tablet that needs a new configuration, each row with a Copy message button" class="shot shot-narrow">
    </a>
    <figcaption>The Needs attention list on the leader's page, with explanations you can copy straight to colleagues.</figcaption>
</figure>

## Files you do not have to hand over, the Gears File Workbench

Before you send a photo to a journalist, you should clear out where it was taken and the phone model. Nearly every online tool for this needs an upload first, so protecting a photo means handing it to a server you do not know. The files you need to verify or redact are often your most sensitive data, such as an interviewee's recording or a screenshot showing phone numbers. Files like these should not leave your device.

So we built the [Gears File Workbench](https://anoni.net/gears/en/) and set it two levels of goals. The first is that every tool's work can be done in your own browser, with nothing to install and no sign-up. Files are not uploaded to a server, and after the first visit it works without a network.

Before you hand a file over, you can clear the location, author and device details from photos, Office documents, PDFs, videos and archives, and redact names and phone numbers in screenshots. When you receive a suspicious file, you can first check where it connects when it is opened, and you can verify that a downloaded copy of Tor Browser has not been tampered with.

The second level uses the computing power of your own device to run open source models, so that work once possible only on cloud services can stay in your hands too. Recordings can be turned into transcripts in Mandarin, Taiwanese and Cantonese, and faces and names in screenshots can be found automatically.

The models only add to what the tools do. Every tool can do its basic job without a model, anything a model finds is applied only after you confirm it, and tools that need a definite result, such as encryption, do not use models at all.

In the community's evaluation with 118 test passages, fixed rules alone found 22% of the personal data, and adding an open source model on the device raised that to 85%. You still need to check the rest yourself, and your own files may not get the same result.

Gears keeps your files from leaving your device, but if the device or the browser itself has already been compromised, keeping files on it is not safe either.

<figure markdown="span">
    <a href="https://anoni.net/gears/en/" target="_blank">
        <img src="https://assets.anoni.net/www/articles/gears-local-first-1.en-6e4ef195.webp"
            alt="The Gears desk, with the tray and a Choose files button on the left and tools on the right in three groups: Before you hand it over, Send it safely, and Check what you received" class="shot">
    </a>
    <figcaption>The Gears desk, with tools grouped by situation: Before you hand it over, Send it safely, and Check what you received.</figcaption>
</figure>

To be honest, Gears has been in development for a while, and the site already works, yet we still have not officially launched it. I want to hear from more people who have actually used it first.

We would also like your help testing how well the local open source models work. On a computer they load in about 15 seconds, but we do not yet have enough numbers on whether they load on phones, or how long it takes. We need iPhones and Android phones with every amount of memory (the steps are in [Help us test](https://anoni.net/gears/en/testing/)).

## Privacy checklists that do not stick

Privacy advice is often written as a list of things not to do. Such lists are easy to read, but the reason behind each item is hard to remember.

So we made [Privacy Mysteries](https://anoni.net/mystery/en/), which puts players on the other side, as an investigator looking for the flaws in the photos, letters and files their clients bring. There are two cases so far: Night Heron, an anonymous leak by an employee from inside a company, and Blue Magpie, where a billing notice leads to an account takeover. All three languages have an interactive version, a static version that needs no JavaScript, and a printable PDF.

Once you have traced the clues someone else left behind, it is easier to notice the ones you leave yourself.

<figure markdown="span">
    <a href="https://anoni.net/mystery/en/" target="_blank">
        <img src="https://assets.anoni.net/newsletter/newsletter-travel-mystery-lobby-en-bd1d178b.png"
            alt="The Privacy Mysteries case board. The Blue Magpie card reads &quot;No link, so I thought it was real.&quot; and lists the topics email headers, lookalike domains, search ads, QR codes, linked devices and canary records, with Start investigating, Senior mode, Static version and PDF buttons below. Further down is the next case, still in preparation" class="shot shot-narrow">
    </a>
    <figcaption>Blue Magpie on the case board, with the third case in preparation below.</figcaption>
</figure>

After launch, some players told us the first two cases were too easy. In November we added senior mode, with no hints, where three wrong calls end the case. Both cases can be played alone or by two to four people together. A case takes about 45 to 90 minutes, which fits a class, a reading group or a newsroom's internal training. The third case is still in preparation.

## Mobile networks few people measure

In Taiwan, 45% of people go online through mobile networks, yet only 4% of the measurements that record internet blocking come from phones. If blocking ever happened on mobile networks, it would leave almost no record. We found this gap in our first quarterly report and have kept it in mind ever since.

Ordinary people's phones can fill this gap. On 13 August, the day of a mobile network throttling drill in northern Taiwan, we asked people to take measurements on their phones, and 47 phones took part (results in [OONI measurements of the mobile throttling drill](/articles/ooni-mobile-throttle-results/)). Measurements sent through the community's [OONI Run link](https://run.ooni.org/v2/10328) in the third quarter were 2.2 times the previous quarter's.

We also want blocking in Taiwan to be visible to researchers abroad. We added 74 Taiwanese sites to the [list](https://github.com/citizenlab/test-lists/pull/2267) used internationally to test for blocking, and sent the [fingerprints](https://github.com/ooni/blocking-fingerprints/pull/23) that Taiwan's website blocking leaves behind upstream, where they are still waiting for review. Until then, OONI shows not a single confirmed country-level block in Taiwan.

We published a network observation report in 2023 and stopped after that one issue. Changes only show when data keeps building up, so from October 2026 we switched to [quarterly reports](/projects/reports/) and widened the scope from Taiwan to Hong Kong, Macau, Japan, South Korea, Southeast Asia and South Asia. The fourth-quarter report is due in mid-January 2027.

In the first report, 8 of Taiwan's 11 running Tor relays were with the same telecom operator, the most concentrated of the ten regions we compared. If something goes wrong on that network, few relays will stay up. The raw numbers for every report are public on [GitHub](https://github.com/anoni-net/www/tree/main/data/reports). Researchers and journalists are welcome to cite them, and to point out where we got the numbers wrong.

<figure markdown="span">
    <a href="/projects/reports/2026-q3/" target="_blank">
        <img src="https://assets.anoni.net/reports/2026-q3-og-en-6fce9afe.png"
            alt="The share card for the anoni.net quarterly observation report, with 2026 Q3 in large type on a dark background, the subtitle Tor relays and OONI measurements in Taiwan and 6 other Asian regions, and a map of the observed regions on the right" class="shot">
    </a>
    <figcaption>The first quarterly report, covering observations from Taiwan and nearby regions in the third quarter of 2026.</figcaption>
</figure>

## News coverage that stops at the start

In mid-September Signal opened a beta that lets people register without a phone number. In the days the news spread, the question we heard most was whether payment records would lead back to your identity.

Most news about privacy and censorship is in English, and the people and situations in it are mostly in Europe and North America. Readers in Chinese-speaking regions often have to work out for themselves whether a story affects them, and whether the apps on their phones need changing.

At the end of September we started [News](https://anoni.net/news/en/), with one or two pieces a day in all three languages at once. Each piece goes from the technology behind a story to the first step readers can take now, how much effort it takes and whether it can be trusted. Every fact in a piece links to its source so readers can check it themselves, and when we get something wrong, we correct it in all three languages.

<figure markdown="span">
    <a href="https://anoni.net/news/en/" target="_blank">
        <img src="https://anoni.net/news/og-en.png"
            alt="The anoni.net News banner on a dark blue background, with the word &quot;News&quot; in large type and the line &quot;Privacy, anonymity and censorship news, read from a tech and open-source angle, with a view from Asia&quot;" class="shot">
    </a>
</figure>

Reporting also often stops at the start of a story. Whether a bill later passed, or a feature actually shipped, often goes unreported. So when we publish, we note a date to come back and check. For [Canada's Bill C-22 on lawful access](https://anoni.net/news/en/2026/10/canada-c22-lawful-access/), which bears on encrypted communication, we scheduled a check on its progress for the end of October, and went on to write two follow-ups, on the [Senate second reading](https://anoni.net/news/en/2026/10/canada-c22-senate-debate/) and the [committee review](https://anoni.net/news/en/2026/11/canada-c22-senate-committee/).

News also has [Same Day, Years Apart](https://anoni.net/news/en/history/), which looks back each day at a privacy event that happened on the same date. Each year, on that date, we add another paragraph to the same page, so after a few years you can see how the distance between that event and the present has changed.

Regular News pieces set out what each side says without judging who is right. Sometimes several stories point to the same shift, one piece cannot cover it all, and someone needs to put their own view in writing. So in November we started publishing signed columns.

The first, [Tighter limits on outside contributions to open source projects in the AI era](https://anoni.net/news/en/2026/11/open-source-contributions-ai/), starts from how AI makes changes easy to produce and how maintainers' review queues fill up with submissions. It goes on to who maintains the software behind every Tor Browser or Signal update we tap.

You are welcome to submit a column too. You do not need to be a technical expert, you can use a pen name, and you can write in any of the three languages (topics and how to submit are in [Write a column](https://anoni.net/news/en/contribute/)).

<figure markdown="span">
    <a href="https://theinitium.com/20260917-international-anthropic-threat-intelligence-report/" target="_blank">
        <img src="https://assets.anoni.net/updates/initium-anthropic-report-71b6ecc9.webp"
            alt="The Initium Media article page, headlined as an explainer on surveillance, pig-butchering scams and illicit distillation and how to understand Anthropic's AI misuse report, with a standfirst noting that Anthropic is at once the investigator of the incidents, the holder of the data and an AI company with commercial interests at stake" class="shot">
    </a>
    <figcaption>Initium Media's article of 17 September 2026, in Mandarin. Click the image to read it.</figcaption>
</figure>

In September, Anthropic's AI misuse report included cases involving Taiwan, and we gathered [the parts of the report that relate to Taiwan](/articles/anthropic-threat-report-taiwan/). A journalist from Initium Media, a Chinese-language outlet, also interviewed us.

In [Initium Media's article on the report](https://theinitium.com/20260917-international-anthropic-threat-intelligence-report/) (in Mandarin), we said the report reads more like a collection of case studies, and raised a more fundamental question: who oversees AI companies that hold large amounts of user data?

Initium Media also turned the topic into a [podcast episode](https://podcasts.apple.com/tw/podcast/%E6%97%A2%E6%98%AF%E9%81%B8%E6%89%8B%E5%8F%88%E6%98%AF%E8%A3%81%E5%88%A4-%E8%A7%A3%E8%AE%80anthropic%E7%9A%84ai%E6%BF%AB%E7%94%A8%E5%A0%B1%E5%91%8A/id1572879315?i=1000793624248) (in Mandarin).

## Tools in Traditional Chinese

A good tool whose interface is not in a language you read often goes unused. CryptPad is one of the few online collaboration tools where even the server cannot see your content, and its interface used to be only in English and Simplified Chinese. The community began translating it upstream at the end of 2023, and two and a half years later, CryptPad 2026.5.0 finally ships with Traditional Chinese built in (see [our May update](/updates/2026/05/2026-cryptpad-zh-hant/)).

<figure markdown="span">
    <a href="https://cryptpad.anoni.net/" target="_blank">
        <img src="https://assets.anoni.net/docs/cryptpad-drive-zh-hant.png"
            alt="The CryptPad Drive home page with the interface switched to Traditional Chinese, file categories on the left and the New button at the top listing apps including Rich Text, Document, Sheet, Slides, Kanban, Whiteboard, Diagram, Form and Calendar" class="shot">
    </a>
    <figcaption>The Drive home page of the community's self-hosted cryptpad.anoni.net, with the interface switched to Traditional Chinese.</figcaption>
</figure>

Open Tor Browser, Tails or OONI Probe today and the interface is mostly in Traditional Chinese as well, the work of translators in many places. We also wrote a set of small tools that sync strings on these translation platforms, apply a shared glossary, and check for missing variables and broken links.

Plenty is still missing. OONI Run and the OONI test list editor have no Traditional Chinese yet, and only a little over a tenth of the documentation on the Tails website has been translated.

## Our own translation errors

This year we also translated reports by [InterSecLab](https://interseclab.org/) on how China's censorship technology is sold to other countries. The May report, [MADLink](/library/interseclab-madlink/), is about equipment from ADLINK, a company listed in Taiwan, turning up in that trade.

In July we held a sharing session with the Taiwan Association for Human Rights (TAHR) and InterSecLab on the grey zone Taiwanese companies occupy in export controls (see TAHR's [write-up](https://www.tahr.org.tw/news/20260814/) (in Mandarin)).

In October we went back to our 2025 translation of [The Internet Coup](/library/interseclab-network-coup/), checked it against the original, and found several omissions and mistranslations that affect how readers judge the situation. Readers of the old version may have thought Tor had already been broken, and would not have learned that on unencrypted connections even passwords can be intercepted.

One of the mistranslations concerned WebTunnel, which we run ourselves. In the original, a lab closely tied to Geedge was researching how to block WebTunnel, but our old translation said the research proved WebTunnel effective. The mistake was ours, so we retranslated all eight chapters and listed every correction (see [Revisions to the translation](/library/interseclab-network-coup/#Revisions-to-the-translation) on the report page).

<figure markdown="span">
    <a href="/library/interseclab-network-coup/" target="_blank">
        <img src="https://assets.anoni.net/the-internet-coup/The-Internet-Coup-InterSecLab-2048x986.png"
            alt="Cover of InterSecLab's report The Internet Coup" class="shot">
    </a>
    <figcaption>InterSecLab's report The Internet Coup, all eight chapters retranslated in October 2026.</figcaption>
</figure>

## Anonymous payments without an answer yet

The time, amount and recipient of a single transfer can reconstruct much of a person's relationships and range of activity. Cash, meanwhile, is hard to use across borders, for paying online or for an organization taking donations.

Anonymous payments was one of our three main themes for 2026. In January we brought it to the [g0v hackathon](/updates/2026/01/g0v-hackath71n/), run by Taiwan's civic tech community, as a proposal for discussion. In August we ran an anonymous payments session with [ETHTaipei](https://ethtaipei.org/) at [COSCUP](/events/coscup-2026/), and in September it was our booth theme at [Global Gathering 2026](/events/gg2026/).

To be honest, there was no big breakthrough this year. Still, many people came to know us through anonymous payments, and it made us sure that the topic is both much needed and very hard.

<figure markdown="span">
    <img src="https://assets.anoni.net/event/anoni-net-eth-taipei.webp"
        alt="An illustration of people outdoors handing each other coins and envelopes. Some are drawn as translucent silhouettes, coins hop from person to person along dotted lines, and a faint Ethereum diamond sits in the upper right corner" class="shot">
    <figcaption>The illustration drawn for our anonymous payments sessions with ETHTaipei, also the key visual of our COSCUP 2026 track.</figcaption>
</figure>

Our research kept leading to an international body most people have never heard of. Stating the purpose of an account when you open it at a bank, leaving your identity details when you withdraw a large sum in cash, filling in the recipient's details when you move virtual assets out of an exchange: some of these rules come from the Financial Action Task Force (FATF). Because countries build their rules on its standards, bank counters almost everywhere ask similar questions.

FATF has no power to make law, and its recommendations do not carry the force of a treaty, yet most countries' anti-money laundering rules follow them. When civil society groups have their bank accounts closed, or donations sent to disaster areas are returned, part of the reason lies in the lists it publishes.

Anonymous payments may take longer to find an answer. For now, we want to go back to the starting point and, slowly, look for the key clues at the source of the rules.

In November we started a series on FATF. It begins with the questions people are asked at bank counters in Taiwan ([Taiwan's anti-money laundering regime, origins and current supervision](/join/payments-research/fatf/taiwan/)) and moves out to FATF itself ([FATF, the body that sets anti-money laundering standards](/join/payments-research/fatf/)). Next we will write about the rules on virtual asset exchanges, the cost of payment privacy, and what civil society groups can do before the 2030 evaluation.

This year the docs site also put together a guide to [anonymous donation channels](/join/payments-research/nonprofit-donation/) for advocacy organizations, and we followed Taiwan's [Virtual Asset Service Act](/join/payments-research/vasp/) until it passed its third reading on 30 June (the full picture of the research is on the [Anonymous Payments Track](/join/payments-research/)). We will keep at it in 2027.

## Our two-day track at COSCUP

At our [anonymity network workshop](/events/workshop-2025/) in August 2025, a group of people joined us as staff and training helpers. A year later at COSCUP, they took the stage in our community track to share the topics they had worked on over the year, joined by speakers from TAHR and ETHTaipei. Watching the people who helped prepare that workshop step up to the front was one of the things that made me happiest this year.

When privacy comes up, many people think of passwords and phone settings. The topics over those two days added several more sides to it.

The first morning started with threat models and metadata. Even when the content of a call is not intercepted, who contacted whom and when is often enough to expose a source. On the second day, one speaker showed what else a home router can be set to do, another took apart how browsers track you through fingerprinting, and another used sending a postcard to explain who along a connection can read or alter its content.

Privacy problems are not only on your own devices. The TAHR speaker covered how people can apply to opt out of the use of their data following the case over Taiwan's National Health Insurance database. The "Privacy Guide 2026" session covered what NGOs and media should prepare for when the law is used to demand their data.

The anonymous payments session we co-hosted with ETHTaipei on the first afternoon went from anonymous credential checks, and proving identity with zero-knowledge proofs together with Taiwan's Citizen Digital Certificate, to receiving payments on-chain without leaving records that can be linked. It ended with a hands-on workshop.

Over the two days, the talks went from the settings on a phone to the network at home, a school's server room, the National Health Insurance database and opening a bank account. Thank you to every speaker on stage for giving the people who came several ways of looking at privacy. The 11 slide decks and 1 recording the speakers provided are all on the [COSCUP 2026 anoni.net community track](/events/coscup-2026/) page.

## Thanks to the people who worked with us

This year's docs site, observation tools, Vessel and Privacy Mysteries were all written by several people together, and each project's history on GitHub records their changes. Thank you, every one of you.

Thank you to the g0v hackathon for giving anonymous payments its first public discussion, and to ETHTaipei for co-hosting the anonymous payments session at COSCUP, which helped more people start to learn about the topic.

Thank you to TAHR and InterSecLab for holding the [sharing session](https://www.tahr.org.tw/event/20260618/) (in Mandarin) with us, which gave the grey zone of Taiwanese companies and export controls a place for public discussion.

Thank you to the Association of Taiwan Journalists (ATJ) for inviting us to talk about digital security for journalists and their sources at the [media resilience workshop](https://www.accupass.com/event/2609030628141556419953) (in Mandarin), part of its [wartime response plan for Taiwan's media](https://www.journalistrights.org.tw/focus/%E6%89%93%E9%80%A0%E6%88%B0%E6%99%82%E7%A4%BE%E6%9C%83%E9%9F%8C%E6%80%A7-%E5%8F%B0%E7%81%A3%E6%96%B0%E8%81%9E%E8%A8%98%E8%80%85%E5%8D%94%E6%9C%83%E5%95%9F%E5%8B%95%E7%82%BA%E6%9C%9F%E4%B8%80%E5%B9%B4/) (in Mandarin).

Thank you to TJ Field School (在田間學) for inviting us to teach a [digital security course](https://tian-jian.org/tj-field-school/event/digital-privacy/) (in Mandarin). And thank you to Initium Media for the interview, which brought the question of who oversees AI companies to more readers.

Thank you to the professors and staff of the Department of Computer Science and Information Engineering at NTNU for making Taiwan's first campus Tor relay possible, to NZ for turning the experience into [templates](/join/relay-on-campus/), and to the Tor Project for publishing the [interview](https://blog.torproject.org/setting-up-tor-university-relay-taiwan/).

Thank you to Greenhost for helping Vessel open the Taipei data centre, and to the maintainers of [`citizenlab/test-lists`](https://github.com/citizenlab/test-lists) for merging the Taiwanese sites we added.

## Closing words

Looking back, many of the things we did this year started from feedback: the stories of disconnection we heard at the booth, players saying the cases were too easy, readers asking whether payment records would give away who they are.

There is also a lot we have not done well. Gears has not officially launched, anonymous payments have no answer yet, and our translations can be wrong.

We will write separately about what we want to do in 2027, and you will receive it if you [subscribe to the newsletter](/contact/). Until the end of January, the [discussion draft](https://github.com/anoni-net/www/issues/121) (in Chinese) is open for comments, and the [year-end survey](https://form.anoni.net/s/cmxr5kvfr000a01nx3iku2y1x?from=review) in English needs no account. News updates every day, and a new quarterly report comes out every three months.

If you only have five minutes, please [write to us or find us on Matrix](/contact/) and tell us what network or privacy problems you or the people around you have run into lately.

If you want to do more, translating, running a bridge or a campus Tor relay, or writing a column for News are all places to start. If you represent a group and would like to run a workshop or do research with us, or send local data upstream, please get in touch as well.

Thank you for reading to the end, and for being with us this year. We look forward to 2027 together.

Toomore (anoni.net)
