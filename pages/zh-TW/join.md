---
title: 參與
description: 加入社群討論、認領 2026 三大主題、提供機敏資料與組織合作的方式。隨時都可以參與，不需要先具備技術背景。
lead: 隨時都可以參與，不需要先具備技術背景。
---

!!! tip "2027 年方向的意見收集，到 1 月底"

    2027 年要做哪些事還沒有定案，[討論稿](https://github.com/anoni-net/www/issues/121)列了四條主線與四個探索的方向，每一項都附上想問大家的問題，只回答其中一題也歡迎。可以在 GitHub 留言，或填寫[年末意見問卷](https://form.anoni.net/s/cmxr5kv28000901nxw4h7ags4?from=join)，問卷不需要帳號，也可以匿名。

## 不需要帳號的參與方式

很多事不需要帳號就能開始：訂閱[電子報](/contact/)跟上社群動態、用[服務](/services/)裡的 SearXNG 搜尋與 Send 傳檔、讀文件站[指南](docs:guides/)裡的隱私文章。想進一步參與討論，再來信申請 Matrix 帳號。

## 加入討論

到 Matrix 說明自己對哪一個主題有興趣，在對應主題的房間留言就可以。方便後續分組與協作，也讓其他夥伴知道誰在做什麼。

建議先加入社群的 Public Space，一次取得所有相關房間的入口。

[加入 Public Space](https://matrix.anoni.net/#/room/%23community:im.anoni.net){ .btn .solid }

!!! note "還沒有 Matrix 帳號？"

    `im.anoni.net` 採申請制，先來信 <whisper@anoni.net> 取得帳號。已經有 `matrix.org` 或其他伺服器的帳號，就用原本的帳號[從 matrix.to 加入](https://matrix.to/#/#community:im.anoni.net)，上面的按鈕只能用 `im.anoni.net` 的帳號登入。等待回覆的期間，可以先訂閱電子報、讀下面三大主題的介紹，想好自己想投入哪個方向。

## 2026 三大主題

<!-- topics -->

完整說明與背景見[延續 2025，走向 2026](/updates/2026/01/2025to2026/)，各季的交付見 [2026 工作藍圖](/join/roadmap-2026/)。

## 平時如何參與

- **日常討論**：以 Matrix 房間為主，各主題可依需要建立或使用對應的房間。
- **共筆協作**：用 CryptPad 撰寫共筆、活動紀錄或敏感內容。
- **線上視訊**：定期或主題討論時用 Jitsi 開會，連結會在 Matrix 公布。

這幾個工具的帳號申請與入口見[服務](/services/)。

## 依手上的資源參與

四條路線互相獨立，挑一條開始即可。想先知道自己對 Tor、Tails、OONI 熟悉到什麼程度，可以用[自我技能評估表](/join/skill-level/)定位，每一級都列了補齊用的文章。

### 長期開機的機器與穩定頻寬

從 [Tor 中繼節點](/join/setup-tor-relay/)開始，頻寬不足或 IP 會變動的話改架 [WebTunnel 橋接](/join/setup-tor-webtunnel/)，各篇的步驟在下方「架設與營運」。門檻最低的是 [Snowflake](/join/tor-snowflake/)，瀏覽器開著那一頁就在協助受審查地區的使用者連上 Tor。架設之前可以先看 [Tor 中繼節點觀測](/projects/pulse/)，了解台灣現在有多少節點、分布在哪些 ASN。

### 程式與資料

觀測資料缺的是能讀懂原始測量、寫成分析的人。[OONI 觀測涵蓋率](/projects/asn-coverage/)底下整理了 OONI 測量資料的結構、封鎖的判定方式、社群擷取程式的用法，以及台灣目前的觀測缺口。[AI 助理的 Tor 節點查詢](/projects/onionoo-mcp/)是社群架設的 Tor 中繼查詢服務（onionoo MCP），介面還可以延伸。要改程式的話，從[參與開發的環境準備](/join/dev-setup/)開始。

### 校內或組織內的影響力

校園中繼節點需要能跟行政與法務溝通的人，技術反而是容易的部分。[Tor Relay 校園建立研究專題](/join/relay-on-campus/)附有提案範本、架設 SOP 與給校方的 FAQ。

### 文件與翻譯

動筆前先讀[寫作風格規範](/join/writing-style/)。文件站的檔名、連結格式與 PR 流程寫在[貢獻者百科](/join/contributor-handbook/)，三個語系的翻譯流程與社群參與過的上游翻譯寫在[中文化與文件翻譯](/join/i18n/)。習慣用 AI 助手起草的話，把 [BECOME_ANONI](/join/become-anoni/) 貼給它，產出的草稿就會套用同一套規則。

## 架設與營運

架起一個 Tor 中繼節點或橋接，受審查地區的使用者就多一個連上 Tor 的入口。各篇從安裝寫到上線之後的維運，也說明在台灣架設時要留意的法規與網路環境。在學校架設中繼節點的提案與溝通，見 [Tor Relay 校園建立研究專題](/join/relay-on-campus/)。

<ul class="rows">
  <li><a class="row" href="/join/tor-snowflake/"><span class="ic cat-relay">ICON:snowflake</span><span class="b"><span class="t">Tor Snowflake 橋接點</span><span class="d">開著瀏覽器分頁、擴充套件或手機 App，替受審查地區的 Tor 使用者轉發連線，不需要伺服器。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/setup-tor-relay/"><span class="ic cat-relay">ICON:server-network</span><span class="b"><span class="t">Tor Relay 架設指南</span><span class="d">中繼、橋接與出口節點的差別，安裝、設定與監控，以及架設前要評估的法律與行政事項。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/setup-tor-webtunnel/"><span class="ic cat-relay">ICON:tunnel-outline</span><span class="b"><span class="t">Tor WebTunnel 橋接架設指南</span><span class="d">把 Tor 流量偽裝成一般的 HTTPS 連線，從網域、TLS、nginx 反向代理到 Docker 的步驟。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/setup-signal-proxy/"><span class="ic cat-relay">ICON:chat-processing-outline</span><span class="b"><span class="t">Signal Proxy 架設指南</span><span class="d">用 Signal 官方的 Docker 套件架一台轉接伺服器，讓被封鎖地區的人連回 Signal。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/setup-onion-service/"><span class="ic cat-relay">ICON:web-box</span><span class="b"><span class="t">.onion 服務架設指南</span><span class="d">用 Tor 官方的方式架設 v3 onion 服務，接上 nginx 與子網域，以及上線之後的維運。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/allow-tor-readers/"><span class="ic cat-relay">ICON:shield-search</span><span class="b"><span class="t">網站開放 Tor 讀者的設定指南</span><span class="d">給負責網站的人，檢查網站有沒有擋下 Tor 讀者，開放閱讀並保留登入、後台與留言的防護。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/pin-ipfs-mirror/"><span class="ic cat-dev">ICON:server-network-outline</span><span class="b"><span class="t">文件站 IPFS 鏡像的 pin 節點</span><span class="d">用常駐的 IPFS 節點加排程腳本，替文件站的 IPFS 鏡像多保存一份副本。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/self-hosted-vpn/"><span class="ic cat-secure">ICON:lock-outline</span><span class="b"><span class="t">自架 VPN 的取捨</span><span class="d">WireGuard、Algo VPN、Outline 三種常見工具，以及把信任從 VPN 業者移到自己手上之前要想清楚的事。</span></span><span class="go">ICON:arrow-right</span></a></li>
</ul>

## 其他參與方式

<ul class="rows">
  <li><a class="row" href="/join/upload-sensitive/"><span class="ic cat-secure">ICON:upload-outline</span><span class="b"><span class="t">提供機敏資料</span><span class="d">受害紀錄、未公開的研究或個資，走社群自架的 Send，連結設成一次下載。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/tlp/"><span class="ic cat-secure">ICON:eye-outline</span><span class="b"><span class="t">TLP 燈號的意思與用法</span><span class="d">文件或郵件標著 TLP:RED、AMBER、GREEN、CLEAR 時可以轉給誰看，以及自己標示時的寫法。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/tor-project/"><span class="ic cat-relay">ICON:simple-torproject</span><span class="b"><span class="t">參與 Tor Project</span><span class="d">從翻譯、營運中繼、舉辦 meetup 到回報問題，參與 Tor 上游的方式與官方溝通管道。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/ooni-test-list/"><span class="ic cat-observe">ICON:list-status</span><span class="b"><span class="t">OONI 網站檢測清單的維護</span><span class="d">OONI Probe 檢測網站時依據的清單如何分類、排定頻率，台灣的 tw.csv 如何參與維護。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/dev-setup/"><span class="ic cat-dev">ICON:octicons-mark-github-24</span><span class="b"><span class="t">參與開發的環境準備</span><span class="d">參與文件站、Pulse 與 ASN Coverage 開發前需要的帳號、工具與 Pull Request 流程。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/org-website-vulnerability/"><span class="ic cat-secure">ICON:shield-search</span><span class="b"><span class="t">組織網站遇到重大漏洞時的確認與應對</span><span class="d">給負責協會、NGO 網站的非工程師，網站各層由誰更新、要問主機商的問題與修補後的檢查。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/about/partners/"><span class="ic cat-community">ICON:handshake-outline</span><span class="b"><span class="t">組織合作</span><span class="d">給公民團體、倡議組織與新聞媒體的合作說明。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/writing-style/"><span class="ic cat-content">ICON:format-letter-case</span><span class="b"><span class="t">寫作風格規範</span><span class="d">社群首頁、文件站與新聞導讀共用的句型、標點、用詞與譯名規則。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/contributor-handbook/"><span class="ic cat-content">ICON:folder-open-outline</span><span class="b"><span class="t">貢獻者百科</span><span class="d">文件站的檔案命名、連結與文章格式、PR 流程與 Issue 分類，以及新貢獻者第一週會遇到的疑問。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/i18n/"><span class="ic cat-content">ICON:web</span><span class="b"><span class="t">中文化與文件翻譯</span><span class="d">文件站三個語系的翻譯流程、把外部文章翻成文件站文章的做法，以及社群參與過的上游翻譯。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/become-anoni/"><span class="ic cat-content">ICON:note-edit-outline</span><span class="b"><span class="t">BECOME_ANONI</span><span class="d">貼給 AI 助手的載入協定，讓它照社群的寫作與安全標準協助起草、翻譯與校稿。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/skill-level/"><span class="ic cat-content">ICON:checkbox-marked-circle-outline</span><span class="b"><span class="t">自我技能評估表</span><span class="d">Tor、Tails、OONI 三個工具各分認識、實作、貢獻三級，每一級列出補齊用的文章。</span></span><span class="go">ICON:arrow-right</span></a></li>
</ul>
