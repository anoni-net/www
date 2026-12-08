---
title: 網路自由的三個面向
description: 匿名網路社群 anoni.net 理解的網路自由，包含連線、個資與身分、金流三個面向，以及對應的 2026 三大主題與在地法規動態。
---

匿名網路社群 anoni.net 關注匿名網路、隱私與網路自由。台灣的連線環境相對開放，維持這份開放的條件卻愈來愈不穩固。社群在這頁整理具體看到的變化，以及正在做的回應。

## 社群理解的網路自由

**網路自由**關注人們能否免於不當干預地取得資訊、表達意見，以及選擇自己信任的工具與連線方式。它常和「匿名」、「隱私」、「規避審查」一起出現，側重點略有不同，可以對照文件站的[匿名、隱私、假名、機密性的差別](docs:basics/anonymity-vs-privacy/)。

放回社群成員的日常，網路自由對應到幾件具體的事：

- 跨境平台的規則決定誰能說話、誰的能見度會被降低
- 帳號被停權、貼文的觸及被演算法壓低、發言被平台長期留存，都在影響公共討論的空間
- 多地的誹謗、國安或資訊治理法規爭議帶來制度性的寒蟬效應
- 台灣相對開放的連線環境，伴隨對跨國平台的高度依賴，公民社會、獨立媒體與倡議者也承受各種壓力

網路自由是否穩固，由連線、個資與身分、金流三個面向共同決定，正好對應社群 2026 年的三大主題（個人隱私指引、Tor Relay 校園建立、匿名支付）。

## 連線的自由

連線的自由在於你能不能連上想連的服務、使用信任的工具，過程中不留下能識別出你的痕跡。

這是社群既有工作的核心。社群長期推廣 [Tor](docs:tools/what-is-tor/)（多層路由的匿名連線）、[Tails](docs:tools/what-is-tails/)（即用即丟的隨身作業系統）與 [OONI](/projects/asn-coverage/what-is-ooni/)（公開的網路審查觀測），也在台灣推廣 [Tor Snowflake](/join/tor-snowflake/) 橋接與 [OONI Run v2](/projects/asn-coverage/ooni-run-v2/) 客製化檢測。長期的工作之一是 [Tor Relay 校園建立](/join/relay-on-campus/)，讓台灣的頻寬成為全球 Tor 網路基礎建設的一部分。香港這類國安監控升高的地區，公開架設或宣傳 Tor relay 的政治風險與台灣不同，參與前要依當地處境另外評估。遇到封鎖時的確認與繞過方式，見文件站的[網路封鎖的手法與繞過方式](docs:basics/network-censorship/)。

## 個資與身分的自由

個資與身分的自由在於你能不能掌握關於你的資料流向哪裡、由誰持有、能否要求刪除。

這個面向對應到社群常用的兩個概念，[威脅模型如何建立](docs:basics/threat-model/)（評估要保護什麼、防誰、付出多少成本）與 [Metadata 是什麼](docs:basics/metadata/)（通訊內容加密之後仍不夠的原因）。在地的制度上，[2025 個資法修法](/join/privacy-guide/pdpa/)設立了個人資料保護委員會，集中過去分散的監督權責，法規框架也向 GDPR 靠攏（通報義務、資料保護長等設計），是台灣個資制度近年最大的一次調整。

## 金流的自由

金流是社群比較新的關注點。一筆轉帳的時間、金額、收款人，配上信用卡號或銀行戶名，幾乎能還原一個人的社交網路與行動軌跡。金流的 metadata 強制連結到實名、長期保留、跨機構交叉比對，比通訊的 metadata 更難擺脫。

社群把這個議題寫成文件站的[為什麼匿名支付重要](docs:basics/payments-anonymity/)，並在[匿名支付研究專題](/join/payments-research/)持續累積素材。在地的制度上，[2026 台灣 VASP 法](/join/payments-research/vasp/)已在 2026 年 6 月 30 日三讀通過，施行日待行政院指定，加密資產的監理從登記制改為許可制。

!!! tip "想直接參與"

    三個面向的工作都還在進行，也都需要更多人。已經想參與的話，可以直接跳到文末的「參與的起點」挑一個方向。

## 台灣的區域脈絡

放在區域裡看，台灣的連線環境仍相對開放，鄰近地區的具體事件卻一再顯示這份開放的條件。中國的「長城防火牆[^1]」長期過濾大量國際網站，並審查境內平台上政治、宗教、社會議題的內容。北韓將一般民眾與全球網際網路幾乎隔絕，只能使用國家控管的內部網路「光明網[^2]」。東南亞有越南要求平台下架政治批評內容[^3]、印尼封鎖特定類別的網站[^4]、馬來西亞封鎖調查報導媒體[^5]、菲律賓對獨立新聞媒體撤照與施壓[^6]、泰國對皇室相關言論的刑事追訴[^7]、緬甸 2021 年政變後反覆斷網[^8][^9]。

香港在 2020 年《國安法》之後出現具體的網站封鎖，警方依《國安法》第 43 條要求 ISP 以竄改 DNS 的方式封鎖 HKChronicles（香港編年史）、Hong Kong Watch 等網站，2024 年的《維護國家安全條例》（基本法 23 條立法）再擴大調查與下架的權限[^hk]。管制也從網站延伸到工具與使用者本身，印尼自 2026 年 3 月起在東南亞率先禁止未滿 16 歲者使用社群媒體[^12]，緬甸在 2025 年通過資安法（Cybersecurity Law），未經許可提供 VPN 服務即屬犯罪[^13]。

台灣同樣面對跨境平台治理、資安與政治操弄的討論，新聞與倡議工作者也承受法律與輿論的壓力（Freedom House 的分數與敘事隨年度報告更新[^10]）。台灣與鄰近地區在同一條海纜與網路治理的鏈上，鄰近地區用過的管制手段、對外輸出的監控技術，都可能改變台灣之後的連線條件。各國的分數可以在 Freedom House 的 [Freedom on the Net 互動地圖](https://freedomhouse.org/explore-the-map)查詢。

!!! note "香港與其他正體中文讀者"

    香港的起點跟台灣不一樣。香港在 2020 年後已經進入有具體法律後果與個案的階段，閱讀社群首頁與文件站的其他文章時，不要把「目前還相對寬鬆」的假設套到自己身上，威脅模型要依所在地區重新評估。

[![Freedom House Freedom on the Net 互動地圖](https://assets.anoni.net/www/docs-moved/freedom_house_explore_the_map.png){ .shot }](https://freedomhouse.org/explore-the-map)

近年的變化愈來愈具體。2025 年 InterSecLab 公布一份中國防火長城技術輸出的研究報告，社群完成中譯後在[網路自由小聚](/updates/2025/10/internetfreedom-oct2025/)分享，監控技術以容器化、產品化的方式對外輸出之後，過去給個人的資安建議需要重新檢視（中譯全文見[網路政變：InterSecLab 報告](/library/interseclab-network-coup/)）。2025 年 9 月又有大量防火長城的內部資料外流，規模約 500GB 到 600GB，來自承包商 Geedge Networks 與中國科學院信息工程研究所旗下的 MESA Lab。文件顯示這套技術已輸出到哈薩克、衣索比亞、緬甸、巴基斯坦，並提到另一個未具名的國家，外界長期推測的「把審查系統當產品輸出」第一次有了內部文件層級的佐證[^11]。

亞太地區的封鎖與干預需要可以驗證的公開紀錄。OONI 透過志工的探測，把特定網路與規避工具的可及性整理成圖表與開放資料，例如 OONI Explorer 上[中國、香港、台灣的規避工具觀測](https://explorer.ooni.org/chart/circumvention?since=2025-07-01&until=2026-03-31&probe_cc=CN%2CHK%2CTW)。台灣也已經有公開可見的 Tor 中繼與守護節點（見 [Tor Metrics 的台灣節點列表](https://metrics.torproject.org/rs.html#search/country:tw)），社群的 Tor Relay 校園建立就是要讓台灣有更多節點。

[![OONI Explorer：規避工具觀測（CN, HK, TW 範例）](https://assets.anoni.net/www/docs-moved/ooni_chart_circumvention.png){ .shot }](https://explorer.ooni.org/chart/circumvention?since=2025-07-01&until=2026-03-31&probe_cc=CN%2CHK%2CTW)

[![Tor Metrics：臺灣地區 Tor 中繼與守護節點](https://assets.anoni.net/www/docs-moved/tor_relay_tw.png){ .shot }](https://metrics.torproject.org/rs.html#search/country:tw)

## 參與的起點

社群的工作持續累積，需要更多人加入，沒有單一的完成時刻。依想切入的方向，有三條路徑：

- **先理解概念**：文件站的基本概念有幾篇可以接著讀。[匿名、隱私、假名、機密性的差別](docs:basics/anonymity-vs-privacy/)釐清詞彙，[威脅模型如何建立](docs:basics/threat-model/)提供判斷框架，[Metadata 是什麼](docs:basics/metadata/)說明機密不等於匿名，[為什麼匿名支付重要](docs:basics/payments-anonymity/)把金流納入匿名的考量。
- **了解在地脈絡**：[個資法 2025 修法](/join/privacy-guide/pdpa/)與 [VASP 法 2026](/join/payments-research/vasp/)是兩個進行中的關鍵法規，[ASN 多樣性與台灣的觀測缺口](/projects/asn-coverage/asn-diversity/)、[OONI 網站檢測清單的維護](/join/ooni-test-list/)、[Tor 中繼節點觀測](/projects/pulse/)是社群長期維運的在地資料。
- **參與實作**：先看 [2026 工作藍圖](/join/roadmap-2026/)與[匿名支付研究專題](/join/payments-research/)，再到[參與](/join/)頁挑一個方向，加入 Matrix 討論。

執行 OONI 測試、架設 Tor 中繼、協助翻譯、寫一篇文章，或把這頁分享給用得上的人，都是參與。

[^1]: [4所大學團隊每日測試4億個網域研究「防火長城」，發現有31萬網域被擋下、部分的封鎖只是「意外」](https://www.thenewslens.com/article/153597) - TNL The News Lens 關鍵評論網
[^2]: [光明網 (北韓)：北韓國家控管的內部網路](https://zh.wikipedia.org/zh-tw/%E5%85%89%E6%98%8E%E7%BD%91_%28%E6%9C%9D%E9%B2%9C%29) - 維基百科，自由的百科全書
[^3]: [【人權焦點】讓我們呼吸! 越南政府的網路審查 與科技巨頭的共謀](https://www.amnesty.tw/news/3805) - 國際特赦組織台灣分會
[^4]: [印尼預計6月落實網路新規定，恐剝奪社交平台言論自由](https://www.thenewslens.com/article/164619) - TNL The News Lens 關鍵評論網（法規細節請以印尼官方與最新報導為準）
[^5]: [馬來西亞局內人](https://zh.wikipedia.org/zh-tw/%E9%A9%AC%E6%9D%A5%E8%A5%BF%E4%BA%9A%E5%B1%80%E5%86%85%E4%BA%BA) - 維基百科，自由的百科全書
[^6]: [菲律賓「Rappler」撤照風波：杜特蒂殺向記者的復仇印記？](https://global.udn.com/global_vision/story/8663/6435) - 轉角國際 udn Global
[^7]: [泰國王室罵不得！男子臉書PO文惹禍 遭判刑50年破紀錄](https://udn.com/news/story/6812/7721452) - 聯合新聞網
[^8]: [緬甸被徹底剝奪的新聞自由：報導颶風災害的記者遭軍政府判刑20年監禁](https://feja.org.tw/72219/) - 卓越新聞獎基金會
[^9]: [封鎖、斷網、審查：從緬甸政變看「網路中立權」的重要性](https://lab.ocf.tw/2022/02/12/mymmar-block/) - OCF Lab 開放實驗室
[^10]: [Freedom House：Taiwan（Freedom on the Net 國別條目）](https://freedomhouse.org/country/taiwan/freedom-net/2025)（年度與網址隨報告更新，若連結失效請改從[互動地圖](https://freedomhouse.org/explore-the-map)進入）
[^11]: [Geedge & MESA Leak: Analyzing the Great Firewall's Largest Document Leak](https://gfw.report/blog/geedge_and_mesa_leak/en/) - GFW Report
[^12]: [Indonesia social media ban for minors comes into effect](https://www.jurist.org/news/2026/03/indonesia-social-media-ban-for-minors-comes-into-effect/) - JURIST。另見 [Indonesia Starts First Southeast Asia Social Media Ban for Kids](https://www.bloomberg.com/news/articles/2026-03-28/indonesia-starts-first-southeast-asia-social-media-ban-for-kids) - Bloomberg（付費牆，標題即點明東南亞首例）
[^13]: [Myanmar enacts cybersecurity law that aims to restrict use of VPNs](https://www.rfa.org/english/myanmar/2025/01/02/cybersecurity-law-vpn/) - Radio Free Asia
[^hk]: 香港網站封鎖案例見 [Internet censorship in Hong Kong](https://hongkongfp.com/2024/10/12/internet-censorship-in-hong-kong/) - Hong Kong Free Press。2024 年《維護國家安全條例》（基本法 23 條立法）見 [Hong Kong: New Security Law a Full-Scale Assault on Rights](https://www.hrw.org/news/2024/03/19/hong-kong-new-security-law-full-scale-assault-on-rights) - Human Rights Watch。香港自由度評級見 [Hong Kong: Freedom in the World 2026](https://freedomhouse.org/country/hong-kong/freedom-world/2026) - Freedom House。
