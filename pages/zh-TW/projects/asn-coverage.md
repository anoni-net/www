---
title: OONI 觀測涵蓋率
description: 臺灣與鄰近地區的 OONI 測量來自哪些網路、涵蓋多少使用者，以及哪些網路還沒有任何測量。
lead: 網路審查的觀測只涵蓋有人執行 OONI Probe 的網路。
---

OONI 的網路審查測量來自志工在自己的網路上執行 OONI Probe。同一個地區裡，不同的電信商與網路（ASN，自治系統編號）可能各自封鎖不同的網站，只有一兩家電信商的測量時，其他網路上的封鎖不會被記錄下來。頁面把 OONI 的測量數跟 APNIC 估計的各網路使用者人數放在一起，看測量涵蓋多少使用者、集中在哪幾個網路，以及有哪些網路還沒有任何測量。

頁面每小時重新產生，OONI 的測量每六小時讀一次。預設顯示臺灣，其他地區當作參照，從下方的地區清單切換。頁面上的欄位，意思整理在頁尾的[名詞說明](#glossary)。每一季的變化整理在[觀測季報](/projects/reports/)。

<!-- asn-coverage -->

## 名詞說明 {#glossary}

- **OONI Probe**：OONI 開發的開源 App，在手機或電腦上測試網站與服務能不能連上，結果公開在 OONI 的資料庫
- **測量**：OONI Probe 測試一個網站或一項服務的一次結果算一筆。執行一次網站測試就會產生上百筆，所以測量數多，不代表執行測試的人多
- **自治網路（ASN）**：由同一個單位管理、對外用同一套路由政策的一群網路，例如一家電信商、一所大學或一家雲端業者，每個都有一個 AS 編號。同一家電信商的固網與行動網路常是不同的 ASN
- **網路名稱**：照錄 APNIC 與 RIPE NCC 的登記資料，常是英文縮寫，例如 HINET 是中華電信的固網、EMOME-NET 是中華電信的行動網路
- **APNIC**：亞太網路資訊中心，負責亞太地區 IP 位址與 ASN 的分配，也從網頁廣告的抽樣測量推估各網路的使用者人數
- **使用者、測量（%）**：使用者是該網路占當地網路使用者的比例，測量是該網路占當地所有測量的比例。兩個比例差得越多，代表測量量跟使用者人數越不相稱
- **天數**：最近 30 天裡有測量的天數
- **涵蓋的使用者**：有測量的網路合計占這個地區多少網路使用者，一個網路只要有一筆測量就算在內
- **穩定涵蓋的使用者**：只算最近 30 天裡至少 15 天有測量的網路
- **前兩大網路占比**：測量最多的兩個網路占所有測量的比例，越低代表測量越分散
- **pp（百分點）**：兩個百分比之間的差。涵蓋率從 94.6% 變成 93.9%，寫成 −0.7 pp
- **正常、異常、確認封鎖、測量失敗**：正常是結果跟對照一致。異常是不一致，可能是封鎖，也可能是網路不穩。確認封鎖是異常裡符合已知封鎖特徵的。測量失敗是測試沒有完成
- **異常比例（通訊 App）**：這個 App 的測量裡異常的比例，接近 100% 時通常代表當地封鎖了那個 App
- **參照地區**：沒有自己的頁面，只放在比較表裡對照的地區

## 資料的計算方式

- 測量數來自 [OONI 的彙總 API](https://api.ooni.io/)，包含所有測試項目，依測量開始的日期（UTC）分天
- 各網路的使用者人數是 [APNIC 的估計](https://stats.labs.apnic.net/aspop/)，從網頁廣告的抽樣測量推算，每週更新
- 網路名稱來自 APNIC 與 RIPE NCC 的 ASN 名稱表
- 一個網路只要有一筆測量就算有測量，測得夠不夠多要另外看測量占比與天數
- 穩定涵蓋率只算最近 30 天裡至少 15 天有測量的網路
- 通訊 App 的測試結果一樣來自 OONI 的彙總 API，依地區分開計算，表格最後的參照地區沒有自己的頁面
- 沒有測量的日子在圖上留下缺口，不補值

## 參與測量的方式

- 安裝 [OONI Probe](https://ooni.org/install/)，在自己的網路上執行測試，手機與電腦都可以。行動網路與家用寬頻通常是不同的 ASN，兩邊都測更好
- 社群維運的 OONI Run 連結 `10328` 點一次就完成設定，安裝前的風險前提與清單內容見 [OONI Run v2 操作說明](/projects/asn-coverage/ooni-run-v2/)
- [OONI 網站檢測清單的維護](/join/ooni-test-list/)：測哪些網站由這份清單決定，台灣的 tw.csv 歡迎一起整理
- [ASN Coverage](https://github.com/anoni-net/asn-coverage)：下載原始測量、分析網路類型與封鎖方式的命令列工具

## 讀懂觀測資料

<ul class="rows">
  <li><a class="row" href="/projects/asn-coverage/what-is-ooni/"><span class="ic cat-observe">ICON:chat-question</span><span class="b"><span class="t">什麼是 OONI</span><span class="d">OONI Probe、OONI Explorer 與公開資料集各自的用途，以及 OONI 適合與不適合回答的問題。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/projects/asn-coverage/ooni-run-v2/"><span class="ic cat-observe">ICON:list-status</span><span class="b"><span class="t">OONI Run v2 操作說明</span><span class="d">建立可以動態更新的檢測名單，分享給協助者，社群維運的連結 `10328` 的內容與風險前提。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/projects/asn-coverage/asn-diversity/"><span class="ic cat-observe">ICON:access-point-network</span><span class="b"><span class="t">ASN 多樣性與台灣的觀測缺口</span><span class="d">台灣的測量集中在哪幾個網路、2023 與 2026 的數字，以及單筆測量的讀法。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/projects/asn-coverage/ooni-data-format/"><span class="ic cat-observe">ICON:code-json</span><span class="b"><span class="t">OONI 測量資料的結構</span><span class="d">一筆測量由哪些欄位組成，如何從中讀出在哪裡測、測出什麼結果。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/projects/asn-coverage/ooni-blocking-determination/"><span class="ic cat-observe">ICON:shield-search</span><span class="b"><span class="t">OONI 的封鎖判定方式</span><span class="d">網路連線測試的四種判定各自對應的證據，以及判定有值不等於確認封鎖的原因。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/projects/asn-coverage/ooni-nettests-map/"><span class="ic cat-observe">ICON:table-search</span><span class="b"><span class="t">OONI 測項速查表</span><span class="d">41 個測項各測什麼、哪些還在產出資料、臺灣實際測到哪幾個。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/projects/asn-coverage/howto/"><span class="ic cat-observe">ICON:database-search</span><span class="b"><span class="t">ASN 觀測資料的擷取與分析</span><span class="d">ASN Coverage 命令列工具的設定、S3 公開資料集的路徑與輸出的 CSV 欄位。</span></span><span class="go">ICON:arrow-right</span></a></li>
</ul>
