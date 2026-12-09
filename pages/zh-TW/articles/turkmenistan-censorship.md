---
title: 土庫曼的網路審查生意
description: Tor Project 整理土庫曼的網路審查，負責封鎖的網路安全部門同時私下販售 VPN 與 IP 白名單，2025 年起每月 1,000 馬納特的 VPN 與每月 2,000 美元的全面解除過濾又重新上市。本文為全文翻譯。
date: 2025-08-30
---

!!! info ""

    本文翻譯自 Tor Project 部落格的 [Corruption and Control: How Turkmenistan turned internet censorship into a business](https://blog.torproject.org/Corruption-Control-Turkmenistan-internet-censorship-business/)（2025-08-27，作者 gus 與 nina），文中的「我們」是 Tor Project。

![Tor Project 原文的首圖](https://assets.anoni.net/www/articles/turkmenistan-censorship-lead-426d22c9.png){ .shot }

2021 年 7 月，土庫曼的 Tor 使用量突然驟降，[引起了我們的注意](https://archive.is/5Kp4s)。我們後來才明白，那次驟降標誌著這個後蘇聯國家進入了審查與限制的新時代。先把時間倒回去，從頭說起。

Tor 社群長期捍衛網路自由，營運中繼節點，並[提供橋接對抗網路審查](https://blog.torproject.org/2024-defend-internet-freedom-during-elections/)。多年來，Tor Project 多次號召更多人[架設橋接](https://forum.torproject.org/t/tor-relays-help-turkmens-to-bypass-internet-censorship-run-an-obfs4-bridge/7002)、執行 Snowflake 代理，我們也一邊調查、一邊調整反審查的策略，並分享土庫曼網路審查的資訊。

現代的審查規避系統通常建立在「[附帶損害](https://www.bamsoftware.com/papers/fronting/)」的概念上，審查者要封鎖某項服務，就得連整個網際網路或熱門的線上服務一起封鎖。土庫曼審查者的做法卻截然不同。他們公然封鎖網際網路的一大部分，完全不在意附帶的後果，讓人好奇土庫曼的審查者為什麼對自己造成的附帶損害毫不在乎。

## 土庫曼的背景

土庫曼由專制的別爾德穆哈梅多夫家族統治，在全球自由與透明度的各項指數中一向敬陪末座。在無國界記者組織（RSF）2025 年的新聞自由指數裡，土庫曼在 180 個國家中[排名第 174](https://rsf.org/en/country/turkmenistan)。自由之家（Freedom House）給這個國家的整體自由度評分只有 1/100。首都阿什哈巴德常被稱為「白色大理石之城」，既是極權奢華的展示櫥窗，也是[市民仰賴翻牆工具突破審查的地方](https://theurbanactivist.com/governance/protecting-internet-freedom-in-the-city-of-white-marble/)。

土庫曼的官方人口約 600 萬，但[有些估計](https://www.rferl.org/a/turkmenistan-population-decline-exodus/31355045.html)認為實際不到 300 萬，可見過去十年有數百萬人離開這個國家，主要去了土耳其、俄羅斯，也有人前往[其他國家](https://eurasianet.org/turkmen-labor-migrants-turning-elsewhere-as-turkey-is-less-welcoming)。為了減少人口外流，土庫曼政府要求土耳其對土庫曼公民實施簽證，土耳其也照辦了。

土庫曼的腐敗是系統性的，多篇[調查報導](https://www.occrp.org/en/investigation/how-a-51-million-state-built-beauty-clinic-in-turkmenistan-ended-up-in-the-hands-of-the-presidents-family-at-a-massive-discount)與紀錄片（例如《[聖書之影](https://archive.org/details/shadow-of-the-holy-book-19353633-163997017)》）都以此為主題。土庫曼的網路普及率是全球最低之一，網速也在[全球最慢之列](https://bestbroadbanddeals.co.uk/broadband/speed/worldwide-speed-league/#speed)。

人權侵害同樣是系統性的，[棉花田裡普遍存在](https://www.cottoncampaign.org/turkmenistan)強迫勞動，包括童工。女性是特別弱勢的群體，薪資較低，必須遵守[服裝規定](https://www.rferl.org/a/turkmenistan-color-clothing-women-rules-repression/33349460.html)，還受到非正式的限制，例如禁止做某些美容療程，[考取駕照](https://turkmen.news/vlasti-turkmenistana-obyasnili-pochemu-ne-vydavali-voditelskie-prava-zhenshchinam/)也極為困難。

願意談論國內情況的社運人士極少。即使離開了土庫曼，他們仍有被遣返的風險。住在土耳其的[部落客阿里舍爾·薩特夫（Alisher Sahtov）與阿布杜拉·奧魯索夫（Abdulla Orusov）](https://www.hrw.org/news/2025/07/30/turkiye-turkmen-risking-deportation-reported-missing)，今年看來已經[被遣返回土庫曼](https://turkmen.news/istochnik-blogerov-sahatova-i-orusova-estradirovali-v-turkmenistan/)。

許多土庫曼公民不敢公開發聲，擔心仍住在國內的親友的性命與安危。國內的打壓手段，可以從 75 歲記者索爾坦·阿奇洛娃（Soltan Achilova）的遭遇看出來。她原本要前往瑞士領取表彰人權捍衛者的馬丁·恩納爾斯獎，土庫曼當局為了[阻止她出國](https://rsf.org/en/turkmenistan-rsf-denounces-poisoning-attempt-soltan-achilova)試圖對她下毒，下毒失敗後又[強制她住院](https://cpj.org/2024/11/turkmen-journalist-soltan-achilova-forcibly-hospitalized-prevented-from-traveling-abroad/)。

數百萬土庫曼公民住在國外，政府想盡辦法切斷國內居民與海外僑民之間的家庭聯繫，嚴厲的網路審查就是手段之一。

## 網路審查與對網際網路的戰爭

土庫曼的網路從一開始就受到限制與審查，全國的電信產業都由國家或與統治家族有關的人持有。前總統在 2013 年通過了[禁止新聞審查的法律](https://cpj.org/2013/02/turkmenistan-opens-up-media-in-name-only/)，法律卻只存在於紙上。實際上，幾乎所有的社群網站與通訊軟體都被封鎖，YouTube、Facebook、Instagram、WhatsApp、TikTok、Discord、Signal、[IMO](https://www.rferl.org/a/turkmenistan-last-messaging-app-internet/32535618.html) 與 Telegram 這些熱門服務在土庫曼都無法使用。根據 Progres 基金會的報告，網路封鎖可能讓土庫曼每年損失[高達 8% 的 GDP](https://progres.online/reports/internet-freedom/what-does-internet-shutdown-cost-the-turkmen-economy)。

2021 年，公民甚至被迫[手按古蘭經發誓不使用 VPN](https://www.rferl.org/a/turkmenistan-vpn-koran-ban/31402718.html)。使用 VPN 被抓到要罰 1,500 馬納特（依市場匯率約 80 美元），大約是一個月的平均薪資。但多年來，官方從未公布過封鎖網站的清單。

封鎖的範圍與規模太大，從土庫曼境內量測網路審查幾乎不可能，[OONI Explorer](https://explorer.ooni.org/chart/mat?probe_cc=TM&test_name=web_connectivity&since=2024-07-23&until=2025-07-24&axis_x=measurement_start_day&time_grain=day) 上只偶爾出現零星的量測結果。2022 年，[一組研究人員](https://tmc.np-tokumei.net/)用一種不需要在當地量測或設置觀測點的新[量測技術](https://arxiv.org/pdf/2304.04835)，繪出了這個政權的審查版圖，找到超過 183,000 條封鎖規則，以及[超過 122,000 個被封鎖的網域](https://advox.globalvoices.org/2023/04/12/new-study-finds-internet-censorship-in-turkmenistan-reaches-over-122000-domains/)。

## 土庫曼的網路審查產業

真相由 [Turkmen.news](https://en.turkmen.news/news/internet-access-a-money-spinner-for-turkmenistan-s-cyber-security-service/) 的一篇調查報導揭露。負責網路審查的土庫曼網路安全部門，工作包括封鎖 Tor 這類翻牆工具，同時也在私下販售網路連線。報導裡寫道：「一旦付了賄款，土庫曼公民就能完全自由地使用高速網路。」

到了 2023 年，這套審查生意已經明目張膽。Turkmen.news 的新報導揭露，網路安全部門的人員在販售付費 VPN，並提供 IP 白名單服務，而這些服務正是他們對一般民眾限制的東西。

他們從網路壓制中獲利，更自己製造需求。就像歐威爾筆下的情節，封鎖網路的人和偷偷把網路賣回去的人是同一批人，賣的價格是多數土庫曼人負擔不起的。報導刊出後，土庫曼官員甚至[想花錢讓文章下架](https://en.turkmen.news/news/turkmen-official-behind-internet-restrictions-offers-to-pay-for-removal-of-expose/)。

封鎖 Tor 的理由除了國家安全或意識形態，還有替「網路安全」部門自己創造一塊有利可圖的市場。阻擋連線的人，就是把連線賣回去的人。Tor 免費，也能有效突破審查，因此威脅到他們灰色市場 VPN 生意的獲利。

## 網路大赦與 2025 年的審查

2024 年年中，情況短暫出現變化。有幾個月的時間，網路審查看似放鬆，大量的 IP 封鎖被解除，翻牆工具也能使用，連 Tor Project 的網站都曾短暫可以從土庫曼境內連上。

這段短暫的時期被稱為「[網路大赦](https://turkmen.news/internet-amnistiya-v-turkmenistane-razblokirovany-3-milliarda-ip-adresov-hostingi-i-cdn/)」。到了 12 月，網路審查回來了，新一波的封鎖針對整段 IP 範圍與各種線上服務。

2025 年 4 月的報導證實，灰色市場的 VPN 生意已經恢復。VPN 金鑰每月賣 1,000 馬納特（約 50 美元），也有比較便宜的每週「方案」，但通常不包含音樂與影音串流這類線上服務。每月付 2,000 美元，連線上的所有過濾都會拿掉。Turkmen.news 的[分析](https://turkmen.news/v-turkmenistane-vnov-blokiruyut-internet-krupnymi-podsetyami-politicheskogo-smysla-v-etom-nikakogo/)是這樣寫的：

> 「最近這一波地毯式封鎖，是網路安全官員的一種行銷活動。他們刻意讓網路環境變差，好增加對自己服務的需求。」

在其他地方以「網路安全」為名販售的東西，在土庫曼恰好相反，是刻意破壞網路連線、維持一門獲利的勒索生意。

審查者成了販售者，這個故事除了審查，也是國家撐腰的敲詐。網路安全部門的官員經營一套貪腐的機制，用監控與控制的工具，向早已活在嚴密威權統治下的民眾榨取金錢。

## 延伸閱讀

土庫曼的情況很少被報導，影響卻遠遠超出一個國家。想進一步了解，可以閱讀 Turkmen.news 的〈[土庫曼網路安全部門人員公開在網路上販售 VPN](https://turkmen.news/dilery-upravleniya-kiberbezopasnosti-turkmenistana-otkryto-torguyut-vpn-servisami-online/)〉，也請分享這篇文章，支持追究權力責任的記者。讓他們的報導被更多人看到，能累積公眾壓力，也讓這些重要的故事不至於無聲消失。
