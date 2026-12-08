---
title: 關於我們
description: 匿名網路社群 anoni.net 的組成、關注的地區、緣起、2026 三大主題與觀測專案，以及治理與合作方式。
lead: 開源技術人組成的社群，關注匿名網路、隱私與網路自由。
---

匿名網路社群 anoni.net 是一群開源技術人，從公民科技的角度推動隱私與匿名技術的實際應用。我們推廣 Tor、Tails、OONI 這些開源工具，架設 Tor 中繼節點與社群自用的服務，也自己寫觀測工具，追蹤台灣與鄰近地區的網路狀況。

<!-- diagram-community -->

社群關注華語六地區（中國大陸、香港、澳門、新加坡、馬來西亞、台灣），以及在各地之間移動的華語離散社群（diaspora）。台灣是我們唯一能以第一手經驗發言的地方，其他地區透過公開資料與當地聯絡人追蹤，依據二手材料的內容都會在頁面上標明。

<!-- diagram-regions -->

多數英文隱私資源以西方的威脅模型為前提，華語地區之間的差異少有人整理。社群整理同一個工具在中國大陸與台灣的行為差異、在地法規如何改變威脅模型，並從區域內部取得觀測資料。

## 社群的起點

社群從 OONI 開始，第一個專案調查台灣各 ASN（自治系統編號）在 OONI 資料庫裡的觀測資料是否完整，也就是現在的 [OONI 觀測涵蓋率](/projects/asn-coverage/)。之後擴展到匿名網路工具的推廣與開發。2025 年 8 月在國立臺灣科技大學舉辦[匿名網路工作坊](/events/workshop-2025/)，招募到第一批社群夥伴，一起展開 2026 年的工作。

<!-- diagram-history -->

## 2026 三大主題

完整規劃與各季的交付見 [2026 年度路線圖](/join/roadmap-2026/)。

- **[個人隱私指引](/join/privacy-guide/)**：依日常、敏感工作、高風險三種情境，整理可以照著做的工具與步驟。
- **[Tor Relay 校園建立](/join/relay-on-campus/)**：參與 EFF 的 Tor University Challenge，在大專院校推動架設 Tor 中繼節點，台師大的節點已在運作。台師大的經驗整理成[提案範本](/join/relay-on-campus/proposal/)、[架設 SOP](/join/relay-on-campus/sop/)、[校方 FAQ](/join/relay-on-campus/faq/) 三份範本，台灣專屬的段落另外標記，其他地區的推動者替換那幾段就能沿用。
- **[匿名支付](/join/payments-research/)**：研究現金以外的匿名支付，例如穩定幣與區塊鏈應用，包含法規與實作。目前在研究階段，正在蒐集實際的使用情境，2026 年 9 月 6 日在葡萄牙 Estoril 的 [Global Gathering 2026](/updates/2026/08/2026-anoni-net-global-gathering/) 擺攤時也以此為主題。

想加入其中一個主題，見[參與](/join/)。

## 觀測專案

社群自己開發觀測工具，程式碼都以開源授權公開在 GitHub。[Tor 中繼節點觀測](/projects/pulse/)每小時更新台灣與鄰近共十五個地區的中繼節點，[OONI 觀測涵蓋率](/projects/asn-coverage/)對照 OONI 的測量數與各網路的使用者人數，[AI 助理的 Tor 節點查詢](/projects/onionoo-mcp/)讓 AI 助理直接查詢 Tor 中繼的公開資料。每一季的數字整理成[觀測季報](/projects/reports/)，全部專案見[專案](/projects/)。

2026 年 8 月 13 日的北部行動網路降速演練，日期、時段、縣市與電信業者都事先公告，降速研究很少有這種已知條件。社群用 OONI 的資料整理了[8/13 北部行動網路降速 30 分鐘的 OONI 量測紀錄](/articles/ooni-mobile-throttle-results/)，文中每一則查詢都不需要 API 金鑰，任何人都能自行複驗。

## 流量統計與隱私 {#privacy}

社群首頁用自架的 Umami 統計瀏覽人數。每一筆記錄包含看了哪一頁與頁面標題、從哪一頁連過來、瀏覽器的語言設定與螢幕尺寸的級距，Umami 的伺服器再從連線的 IP 位址與瀏覽器識別字串推算國家、瀏覽器與作業系統的大類。Umami 不使用 cookie，也不做跨站追蹤。首頁目前不送點擊或操作的事件。

每一筆資料送出前，網址只留四個活動來源參數（`utm_source`、`utm_medium`、`utm_campaign`、`utm_content`），其餘的問號參數與 `#` 後面的片段都會清掉，來源頁的網址同樣處理。從搜尋結果或其他網站帶進來的參數因此不會進到資料庫。螢幕尺寸捨去到百位，1440x900 送出去是 1400x900。過濾的程式碼在 [templates/_analytics.html.j2](https://github.com/anoni-net/www/blob/main/templates/_analytics.html.j2)，少了過濾的版本無法通過建置前的檢查。

瀏覽器開了 Do Not Track 或 Global Privacy Control 的話，一筆都不送。文件站每一頁的設定選單都有一顆不計入統計的開關，設定存在這台裝置的瀏覽器裡，對網址在 anoni.net 底下的各站都有效，包含社群首頁（其他做法見文件站的[不想被算進去](docs:utils/leaks/#不想被算進去)）。

網站經過 Cloudflare 傳送，Cloudflare 會在傳送頁面時自動加入它的 Web Analytics，資料進到 Cloudflare 的伺服器，不在社群自己的機器上。上述的開關只對 Umami 有效。onion 版不經過 Cloudflare，也不載入 Umami，兩種統計都沒有，onion 位址寫在每一頁的頁尾。IPFS 鏡像同樣不載入 Umami。

2026-12-07 之前，社群首頁只載入 Umami 本身，網址的查詢參數原樣送出，也不理會 Do Not Track。文件站與新聞導讀早已有同樣的過濾，首頁到這天才補上（[anoni-net/www#123](https://github.com/anoni-net/www/issues/123)）。

## 社群的觀點

<ul class="rows">
  <li><a class="row" href="/about/internet-freedom/"><span class="ic cat-community">ICON:web</span><span class="b"><span class="t">網路自由的三個面向</span><span class="d">社群如何理解網路自由，連線、個資與身分、金流三個面向，以及亞洲各地的審查與監控。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/about/anonymity-network/"><span class="ic cat-community">ICON:chat-question</span><span class="b"><span class="t">匿名網路</span><span class="d">匿名、隱私與規避審查的關係，各類參與者的需求，以及工具的四個層次。</span></span><span class="go">ICON:arrow-right</span></a></li>
</ul>

## 治理、合作與品牌

<ul class="rows">
  <li><a class="row" href="/about/governance/"><span class="ic cat-community">ICON:scale-balance</span><span class="b"><span class="t">治理章程</span><span class="d">決策方式、成員角色、爭議處理與行為準則。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/about/partners/"><span class="ic cat-community">ICON:handshake-outline</span><span class="b"><span class="t">組織合作</span><span class="d">給公民團體、倡議組織與新聞媒體的合作說明，社群能一起做的事與做不到的事。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/brand/"><span class="ic cat-community">ICON:palette-swatch-outline</span><span class="b"><span class="t">品牌素材</span><span class="d">logo、wordmark 與色票的下載和使用方式，製作活動文宣、簡報與社群卡片時取用。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/about/zh-hant-naming/"><span class="ic cat-community">ICON:format-letter-case</span><span class="b"><span class="t">為什麼用「正體中文」</span><span class="d">社群在自己撰寫、翻譯與貢獻給上游的內容裡，用「正體中文」稱呼這套字系的理由。</span></span><span class="go">ICON:arrow-right</span></a></li>
</ul>

[持續關注](/contact/){ .btn }
