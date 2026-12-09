---
title: 土库曼斯坦的网络审查生意
description: Tor Project 整理土库曼斯坦的网络审查，负责封锁的网络安全部门同时私下贩卖 VPN 与 IP 白名单，2025 年起每月 1,000 马纳特的 VPN 与每月 2,000 美元的全面解除过滤又重新上市。本文为全文翻译。
date: 2025-08-30
---

!!! info ""

    本文翻译自 Tor Project 博客的 [Corruption and Control: How Turkmenistan turned internet censorship into a business](https://blog.torproject.org/Corruption-Control-Turkmenistan-internet-censorship-business/)（2025-08-27，作者 gus 与 nina），文中的「我们」是 Tor Project。

![Tor Project 原文的首图](https://assets.anoni.net/www/articles/turkmenistan-censorship-lead-426d22c9.png){ .shot }

2021 年 7 月，土库曼斯坦的 Tor 使用量突然骤降，[引起了我们的注意](https://archive.is/5Kp4s)。我们后来才明白，那次骤降标志着这个后苏联国家进入了审查与限制的新时代。先把时间倒回去，从头说起。

Tor 社区长期捍卫网络自由，运营中继节点，并[提供网桥对抗网络审查](https://blog.torproject.org/2024-defend-internet-freedom-during-elections/)。多年来，Tor Project 多次号召更多人[架设网桥](https://forum.torproject.org/t/tor-relays-help-turkmens-to-bypass-internet-censorship-run-an-obfs4-bridge/7002)、运行 Snowflake 代理，我们也一边调查、一边调整反审查的策略，并分享土库曼斯坦网络审查的信息。

现代的审查规避系统通常建立在「[附带损害](https://www.bamsoftware.com/papers/fronting/)」的概念上，审查者要封锁某项服务，就得连整个互联网或热门的在线服务一起封锁。土库曼斯坦审查者的做法却截然不同。他们公然封锁互联网的一大部分，完全不在意附带的后果，让人好奇土库曼斯坦的审查者为什么对自己造成的附带损害毫不在乎。

## 土库曼斯坦的背景

土库曼斯坦由专制的别尔德穆哈梅多夫家族统治，在全球自由与透明度的各项指数中一向排在末尾。在无国界记者组织（RSF）2025 年的新闻自由指数里，土库曼斯坦在 180 个国家中[排名第 174](https://rsf.org/en/country/turkmenistan)。自由之家（Freedom House）给这个国家的整体自由度评分只有 1/100。首都阿什哈巴德常被称为「白色大理石之城」，既是极权奢华的展示橱窗，也是[市民依赖翻墙工具突破审查的地方](https://theurbanactivist.com/governance/protecting-internet-freedom-in-the-city-of-white-marble/)。

土库曼斯坦的官方人口约 600 万，但[有些估计](https://www.rferl.org/a/turkmenistan-population-decline-exodus/31355045.html)认为实际不到 300 万，可见过去十年有数百万人离开这个国家，主要去了土耳其、俄罗斯，也有人前往[其他国家](https://eurasianet.org/turkmen-labor-migrants-turning-elsewhere-as-turkey-is-less-welcoming)。为了减少人口外流，土库曼斯坦政府要求土耳其对土库曼公民实施签证，土耳其也照办了。

土库曼斯坦的腐败是系统性的，多篇[调查报道](https://www.occrp.org/en/investigation/how-a-51-million-state-built-beauty-clinic-in-turkmenistan-ended-up-in-the-hands-of-the-presidents-family-at-a-massive-discount)与纪录片（例如《[圣书之影](https://archive.org/details/shadow-of-the-holy-book-19353633-163997017)》）都以此为主题。土库曼斯坦的互联网普及率是全球最低之一，网速也在[全球最慢之列](https://bestbroadbanddeals.co.uk/broadband/speed/worldwide-speed-league/#speed)。

人权侵害同样是系统性的，[棉花田里普遍存在](https://www.cottoncampaign.org/turkmenistan)强迫劳动，包括童工。女性是特别弱势的群体，薪资较低，必须遵守[着装规定](https://www.rferl.org/a/turkmenistan-color-clothing-women-rules-repression/33349460.html)，还受到非正式的限制，例如禁止做某些美容项目，[考取驾照](https://turkmen.news/vlasti-turkmenistana-obyasnili-pochemu-ne-vydavali-voditelskie-prava-zhenshchinam/)也极为困难。

愿意谈论国内情况的活动人士极少。即使离开了土库曼斯坦，他们仍有被遣返的风险。住在土耳其的[博主阿里舍尔·萨特夫（Alisher Sahtov）与阿卜杜拉·奥鲁索夫（Abdulla Orusov）](https://www.hrw.org/news/2025/07/30/turkiye-turkmen-risking-deportation-reported-missing)，今年看来已经[被遣返回土库曼斯坦](https://turkmen.news/istochnik-blogerov-sahatova-i-orusova-estradirovali-v-turkmenistan/)。

许多土库曼斯坦公民不敢公开发声，担心仍住在国内的亲友的性命与安危。国内的打压手段，可以从 75 岁记者索尔坦·阿奇洛娃（Soltan Achilova）的遭遇看出来。她原本要前往瑞士领取表彰人权捍卫者的马丁·恩纳尔斯奖，土库曼斯坦当局为了[阻止她出国](https://rsf.org/en/turkmenistan-rsf-denounces-poisoning-attempt-soltan-achilova)试图对她下毒，下毒失败后又[强制她住院](https://cpj.org/2024/11/turkmen-journalist-soltan-achilova-forcibly-hospitalized-prevented-from-traveling-abroad/)。

数百万土库曼斯坦公民住在国外，政府想尽办法切断国内居民与海外侨民之间的家庭联系，严厉的网络审查就是手段之一。

## 网络审查与对互联网的战争

土库曼斯坦的互联网从一开始就受到限制与审查，全国的电信产业都由国家或与统治家族有关的人持有。前总统在 2013 年通过了[禁止新闻审查的法律](https://cpj.org/2013/02/turkmenistan-opens-up-media-in-name-only/)，法律却只存在于纸上。实际上，几乎所有的社交网站与即时通信应用都被封锁，YouTube、Facebook、Instagram、WhatsApp、TikTok、Discord、Signal、[IMO](https://www.rferl.org/a/turkmenistan-last-messaging-app-internet/32535618.html) 与 Telegram 这些热门服务在土库曼斯坦都无法使用。根据 Progres 基金会的报告，网络封锁可能让土库曼斯坦每年损失[高达 8% 的 GDP](https://progres.online/reports/internet-freedom/what-does-internet-shutdown-cost-the-turkmen-economy)。

2021 年，公民甚至被迫[手按古兰经发誓不使用 VPN](https://www.rferl.org/a/turkmenistan-vpn-koran-ban/31402718.html)。使用 VPN 被抓到要罚 1,500 马纳特（按市场汇率约 80 美元），大约是一个月的平均工资。但多年来，官方从未公布过封锁网站的清单。

封锁的范围与规模太大，从土库曼斯坦境内测量网络审查几乎不可能，[OONI Explorer](https://explorer.ooni.org/chart/mat?probe_cc=TM&test_name=web_connectivity&since=2024-07-23&until=2025-07-24&axis_x=measurement_start_day&time_grain=day) 上只偶尔出现零星的测量结果。2022 年，[一组研究人员](https://tmc.np-tokumei.net/)用一种不需要在当地测量或设置观测点的新[测量技术](https://arxiv.org/pdf/2304.04835)，绘出了这个政权的审查版图，找到超过 183,000 条封锁规则，以及[超过 122,000 个被封锁的域名](https://advox.globalvoices.org/2023/04/12/new-study-finds-internet-censorship-in-turkmenistan-reaches-over-122000-domains/)。

## 土库曼斯坦的网络审查产业

真相由 [Turkmen.news](https://en.turkmen.news/news/internet-access-a-money-spinner-for-turkmenistan-s-cyber-security-service/) 的一篇调查报道揭露。负责网络审查的土库曼斯坦网络安全部门，工作包括封锁 Tor 这类翻墙工具，同时也在私下贩卖网络访问。报道里写道：「一旦付了贿款，土库曼公民就能完全自由地使用高速网络。」

到了 2023 年，这套审查生意已经明目张胆。Turkmen.news 的新报道揭露，网络安全部门的人员在贩卖付费 VPN，并提供 IP 白名单服务，而这些服务正是他们对普通民众限制的东西。

他们从网络压制中获利，更自己制造需求。就像奥威尔笔下的情节，封锁网络的人和偷偷把网络卖回去的人是同一批人，卖的价格是多数土库曼人负担不起的。报道刊出后，土库曼斯坦官员甚至[想花钱让文章下架](https://en.turkmen.news/news/turkmen-official-behind-internet-restrictions-offers-to-pay-for-removal-of-expose/)。

封锁 Tor 的理由除了国家安全或意识形态，还有替「网络安全」部门自己创造一块有利可图的市场。阻挡访问的人，就是把访问卖回去的人。Tor 免费，也能有效突破审查，因此威胁到他们灰色市场 VPN 生意的获利。

## 网络大赦与 2025 年的审查

2024 年年中，情况短暂出现变化。有几个月的时间，网络审查看似放松，大量的 IP 封锁被解除，翻墙工具也能使用，连 Tor Project 的网站都曾短暂可以从土库曼斯坦境内访问。

这段短暂的时期被称为「[网络大赦](https://turkmen.news/internet-amnistiya-v-turkmenistane-razblokirovany-3-milliarda-ip-adresov-hostingi-i-cdn/)」。到了 12 月，网络审查回来了，新一波的封锁针对整段 IP 范围与各种在线服务。

2025 年 4 月的报道证实，灰色市场的 VPN 生意已经恢复。VPN 密钥每月卖 1,000 马纳特（约 50 美元），也有比较便宜的每周「套餐」，但通常不包含音乐与视频流媒体这类在线服务。每月付 2,000 美元，连接上的所有过滤都会拿掉。Turkmen.news 的[分析](https://turkmen.news/v-turkmenistane-vnov-blokiruyut-internet-krupnymi-podsetyami-politicheskogo-smysla-v-etom-nikakogo/)是这样写的：

> 「最近这一波地毯式封锁，是网络安全官员的一种营销活动。他们刻意让网络环境变差，好增加对自己服务的需求。」

在其他地方以「网络安全」为名销售的东西，在土库曼斯坦恰好相反，是刻意破坏网络访问、维持一门获利的勒索生意。

审查者成了贩卖者，这个故事除了审查，也是国家撑腰的敲诈。网络安全部门的官员经营一套腐败的机制，用监控与控制的工具，向早已生活在严密威权统治下的民众榨取钱财。

## 延伸阅读

土库曼斯坦的情况很少被报道，影响却远远超出一个国家。想进一步了解，可以阅读 Turkmen.news 的〈[土库曼斯坦网络安全部门人员公开在网上贩卖 VPN](https://turkmen.news/dilery-upravleniya-kiberbezopasnosti-turkmenistana-otkryto-torguyut-vpn-servisami-online/)〉，也请分享这篇文章，支持追究权力责任的记者。让他们的报道被更多人看到，能累积公众压力，也让这些重要的故事不至于无声消失。
