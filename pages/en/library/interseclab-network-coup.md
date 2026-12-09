---
title: The Internet Coup
description: An overview of InterSecLab's report The Internet Coup, on how Geedge Networks turned China's Great Firewall into a product and exported it. The community's full Traditional Chinese translation has eight chapters.
lead: An overview of InterSecLab's report. The full translation is in Traditional Chinese only.
date: 2025-10-01
source: InterSecLab
---

![Cover of The Internet Coup report](https://assets.anoni.net/the-internet-coup/The-Internet-Coup-InterSecLab-2048x986.png){ .shot }

Published by InterSecLab in September 2025, the report analyzes roughly 500 GB of leaked files to show how Geedge Networks (积至公司 / 积至（海南）信息技术有限公司) turned Great Firewall technology into a product line, sold it to the governments of Kazakhstan, Ethiopia, Pakistan and Myanmar, and deployed it in Xinjiang and other Chinese provinces. It covers deep packet inspection, real-time monitoring of mobile subscribers, censorship rules tailored to each region, and the techniques used to block Tor, VPNs and Psiphon.

* Original report: [The Internet Coup: A Technical Analysis on How a Chinese Company is Exporting The Great Firewall to Autocratic Regimes](https://interseclab.org/research/the-internet-coup/)
* Traditional Chinese translation: [網路政變 (zh-TW)](zh-tw:/library/interseclab-network-coup/)

!!! info "Translated into Traditional Chinese only"

    If you read English, the original report is the primary source. Our translation is for readers of Traditional Chinese in Taiwan, Hong Kong, Macau and elsewhere, and a separate English version is not maintained.

## Chapters

The translation follows the report's own table of contents. Each link opens the Traditional Chinese chapter:

1. [Executive Summary](zh-tw:/library/interseclab-network-coup/chapter-1/)
2. [Key Findings](zh-tw:/library/interseclab-network-coup/chapter-2/)
3. [Introduction](zh-tw:/library/interseclab-network-coup/chapter-3/)
4. [Methodology](zh-tw:/library/interseclab-network-coup/chapter-4/)
5. [Products and Services](zh-tw:/library/interseclab-network-coup/chapter-5/)
6. [Geedge's Operations and Clients](zh-tw:/library/interseclab-network-coup/chapter-6/)
7. [Blocking Internet Privacy and Circumvention Tools](zh-tw:/library/interseclab-network-coup/chapter-7/)
8. [Conclusion, Reflections and Next Steps](zh-tw:/library/interseclab-network-coup/chapter-8/)

## Revisions to the translation

The first version of our translation, released in October 2025, had gaps and mistranslations that could mislead readers about the risks: someone reading it might conclude that Tor had been broken, or not realise that an unencrypted connection exposes even passwords. In October 2026 we retranslated all eight chapters from the original PDF. The new version restores the section on data sovereignty in Key Findings, the closing paragraph of the Tor section in chapter 7, and the timelines that open the Kazakhstan, Ethiopia, Pakistan and Myanmar sections. Where the report hedges with "appears" or "seems", the translation now does too. Four places are worth rereading for anyone who read the first version (links open the Traditional Chinese chapters):

* **Research on blocking WebTunnel**: At the time of the leak Geedge appeared to have no effective countermeasure against WebTunnel, and students at Mesalab, a Chinese Academy of Sciences lab closely tied to Geedge, were researching how to block it. The first version said their research showed WebTunnel to be effective, and it left out the paragraph stating that InterSecLab coordinated disclosure with the Tor Project and found no evidence that Geedge has discovered or is exploiting unknown vulnerabilities in Tor ([chapter 7](zh-tw:/library/interseclab-network-coup/chapter-7/#封鎖-Tor)).
* **Unencrypted connections**: When a connection is not encrypted, Geedge's Tiangou Secure Gateway (TSG) can intercept passwords, email addresses, attachments and email content. The first version left out passwords and email content, and rendered attachments as attachment metadata ([chapter 5](zh-tw:/library/interseclab-network-coup/chapter-5/#深度封包檢測)).
* **Access to user data**: Geedge staff in China appear to be able to access data on internet users in client countries, and the data appears to be shared with Mesalab students. The first version omitted this section from Key Findings, so readers of the summary chapters had no way to learn it ([Key Findings](zh-tw:/library/interseclab-network-coup/chapter-2/)).
* **The companies' replies**: In AppLogic Networks' reply on behalf of Sandvine, the statement that none of Sandvine's products "had or has" the capability to decrypt user data could be read in the first version as saying they can. The question put to ATOM's parent company omitted Myanmar's Ministry of Transport and Communications, leaving unclear on whose behalf the surveillance was carried out. The letters are now translated sentence by sentence without smoothing the companies' wording ([annex in chapter 8](zh-tw:/library/interseclab-network-coup/chapter-8/#附錄)).

Chapter addresses and the old section anchors still resolve.

## Editorial statement

The translation renders InterSecLab's original faithfully. The information and claims in it are the report's own and do not represent the position of anoni.net.

## Related reading

* [MADLink: A Taiwanese Vestige in the Geedge Supply Chain](/library/interseclab-madlink/), the supply-chain follow-up in the same series
* [One Year of Research on the Geedge Leak](/articles/geedge-leak-one-year/)
