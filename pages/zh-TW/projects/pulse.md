---
title: Tor 中繼節點觀測
description: 社群維運的 Pulse 每小時收集臺灣與鄰近地區的 Tor 中繼節點資料，畫出中繼數量、頻寬、所在的自治網路、Tor 版本與角色的變化。
lead: 臺灣與鄰近地區有多少 Tor 中繼，分散在哪些網路。
---

Tor 中繼節點是志工架設、替全球 Tor 使用者轉送加密流量的伺服器。一個地區運作中的中繼越多、頻寬越大，在地能提供的轉送能量越強。中繼分散在越多自治網路（ASN）也越好，全部集中在單一電信商的話，那家網路出問題或被施壓時，整批節點會一起受影響。

頁面的資料來自社群維運的 [Pulse](https://github.com/anoni-net/pulse)，每小時從 Tor Metrics 的 Onionoo 收集一次，頁面也每小時重新產生。預設顯示臺灣，其他地區當作參照，從下方的地區清單切換。頁面上的欄位與標記，意思整理在頁尾的[名詞說明](#glossary)。每一季的變化整理在[觀測季報](/projects/reports/)。

<!-- pulse -->

## 名詞說明 {#glossary}

- **Tor 中繼**：替 Tor 使用者轉送加密流量的伺服器。一條 Tor 連線依序經過三個中繼，入口（Guard）、中間（Middle）與出口（Exit），每個中繼只知道前一個與下一個是誰
- **快照**：Pulse 每小時從 Onionoo 讀一次所有中繼的狀態，讀到的那一份就是一次快照。頁面上的時間是 UTC，加 8 小時是臺灣時間
- **運作中、已停止**：運作中的中繼列在最新一份 Tor 網路共識（consensus）裡。已停止的中繼過去一週出現過，這一份共識裡沒有
- **觀測頻寬**：中繼回報過去幾天能持續處理的最大流量，是轉送能力的上限，實際轉送的流量通常比較少。MB/s 是每秒百萬位元組，乘以 8 約等於 Mbps
- **自治網路（ASN）**：由同一個單位管理、對外用同一套路由政策的一群網路，例如一家電信商、一所大學或一家雲端業者，每個都有一個 AS 編號
- **出口節點**：連線的最後一個中繼，替使用者連往一般網站。網站看到的是出口節點的 IP，所以出口節點的營運者要處理比較多的濫用檢舉
- **中繼的角色與標記**：角色圖依 Onionoo 給的機率計算，機率大於 0 就算。標記是目錄權威伺服器給的，條件比較嚴格，所以同一個地區的 Guard 角色數與 Guard 標記數可能不同
- **目錄權威伺服器**：少數幾台由 Tor Project 信任的人維運的伺服器，每小時投票產生網路共識，列出所有中繼與它們的標記
- **Tor 版本**：例如 `0.4.9.13`，前三段相同的屬於同一個系列，最後一段是系列裡的更新，多半包含安全修正
- **同時上線的使用者**：Tor Metrics 推算的一天裡平均同時連線的 Tor 客戶端數。一個人可能有好幾台裝置，也可能一天只用幾分鐘，所以這個數字跟使用的人數不同
- **橋接（bridge）**：沒有公開列在 Tor 目錄裡的入口中繼。直接連上 Tor 被封鎖時，使用者改用橋接連線
- **使用者占全球**：這個地區的使用者（直接連線加上透過橋接）占全球 Tor 使用者的比例
- **占全網路的權重**：Tor 依頻寬量測給每個中繼一個權重（consensus weight），客戶端依權重挑選中繼。一個地區所有中繼的權重加總，大致是 Tor 流量經過這個地區的比例
- **參照地區**：沒有自己的頁面，只放在比較表裡對照的地區

## 資料的計算方式

- 每一天取當天最後一次快照，不是整天出現過的所有中繼
- 頻寬是運作中中繼的觀測頻寬（observed bandwidth）加總
- 中繼占全網路的權重是運作中中繼的共識權重比例（consensus weight fraction）加總，2026 年 10 月開始收集
- 使用者估計來自 [Tor Metrics](https://metrics.torproject.org/userstats-relay-country.html)，每天更新、晚兩三天，推算方法與限制見[台灣的 Tor 使用者數](/projects/pulse/tor-users/)
- 中繼的角色依 Onionoo 給的機率判斷，guard、middle、exit 的機率大於 0 就算在該角色
- 收集中斷的日子在圖上留下缺口，不補值
- 2025 年有幾段期間，Pulse 的收集程式出錯，漏記了部分中繼（臺灣 2025-06-27 與 2025-10-29 到 2026-01-13、香港 2025-10-24 到 12-21、日本 2025-06-16 到 08-16 與 12-11 到 12-13）。2026 年 12 月用 Tor 網路共識補回這些日子最後一次快照裡運作中的中繼，原因與仍然不準的地方見 Pulse 的[資料更正紀錄](https://github.com/anoni-net/pulse#-資料更正紀錄)
- 原始資料可以從 [Pulse 的 API](https://anoni.net/api/readme) 讀取，這一頁用的是 `/api/summary`

## 使用者端的觀測

<ul class="rows cat-observe">
  <li><a class="row" href="/projects/pulse/tor-users/"><span class="ic">ICON:account-group</span><span class="b"><span class="t">台灣的 Tor 使用者數</span><span class="d">Tor Metrics 推算的台灣使用規模、四年趨勢與跨地區對照，以及 2025 年十倍跳升背後的計數錯誤。</span></span><span class="go">ICON:arrow-right</span></a></li>
</ul>

## 架設 Tor 中繼節點

- [Tor Relay 架設指南](/join/setup-tor-relay/)
- [Tor Relay 校園建立](/join/relay-on-campus/)：社群 2026 年的三大主題之一
- [AI 助理的 Tor 節點查詢](/projects/onionoo-mcp/)
