---
title: Signal Proxy 架設指南
description: 用 Signal 官方的 Signal-TLS-Proxy 在 VPS 上架一台 Signal Proxy，提供給被封鎖地區的使用者，包含準備、架設步驟、更新、位址的分發與風險評估。
---

Signal Proxy 是一台架在沒有封鎖地區的轉接伺服器。伊朗、中國、俄羅斯這些地區封鎖了 Signal 的伺服器位址。當地使用者把 proxy 填進 Signal App 之後，App 的連線先送到這台伺服器，再由它轉給 Signal 的正式伺服器，在當地網路上看起來只是連上一個普通的 HTTPS 網站。使用者如何套用、營運者看得到什麼，寫在文件站的 [Signal Proxy](docs:tools/signal-proxy/)。

Signal 官方維護 [Signal-TLS-Proxy](https://github.com/signalapp/Signal-TLS-Proxy)，用 Docker Compose 包好，架設門檻在抗審查基礎建設裡屬於偏低的一類。台灣的網路環境沒有針對 Signal 的封鎖，在台灣架一台提供給被封鎖地區的人，跟 [Tor Snowflake](docs:tools/tor-snowflake/)、[WebTunnel 橋接](/join/setup-tor-webtunnel/)是同一類的貢獻。

## 架設前的準備

- 一台 VPS，`80` 與 `443` 兩個連接埠都要能對外開放。
- 一個網域或子網域，A record 指到這台 VPS 的 IP。
- 主機上裝好 Docker。

規格需求不高。Signal 在 2021 年的說明中提到，一台便宜的小型 VPS 就能負擔數百個同時連線的使用者。

## 架設步驟

```bash
git clone https://github.com/signalapp/Signal-TLS-Proxy.git
cd Signal-TLS-Proxy
./init-certificate.sh
docker compose up --detach
```

`init-certificate.sh` 會用 Let's Encrypt 取得 TLS 憑證，執行前要先確認 DNS 已經生效，否則憑證申請會失敗。執行完之後 proxy 就在運作了，分享連結是 `https://signal.tube/#<你的網域>`。

## 更新與監控

官方對這個 repo 有一份穩定性政策，Signal 服務端的相容性變更會盡量提前 30 天推上 repo。營運者要至少每 30 天檢查一次更新，太久沒更新的 proxy 可能突然無法連上 Signal 服務。

更新方式：

```bash
git pull
docker compose down
docker compose build
docker compose up --detach
```

建議搭配一個外部監控，定期從 proxy 以外的網路確認 `443` 還通，服務中斷時才不會等到使用者回報。

## 位址的分發

位址暴露得越廣，被封鎖得越快。實務上的做法是公開表明「我有一台 Signal proxy」，位址走私訊、加密郵件或小群組給出去。同一台伺服器的服務對象太集中在一個地區，也會加速被當地審查系統盯上。

社群層級的做法是多備幾台、分散在不同的網路供應商，一台被封就換下一台，跟 Tor 橋接分發的邏輯相同。

## 在台灣架設的風險評估

Signal Proxy 只把流量轉給 Signal 的伺服器，不是任意目的地的通用出口。從法律風險看，它跟 [Tor 出口節點](/join/setup-tor-relay/)差距很大，出口節點會有任意使用者的任意流量以你的 IP 出去，Signal Proxy 的目的地固定且單一，濫用空間小得多。

就目前掌握的資訊，台灣沒有限制個人或組織提供這類轉接服務的規定。以上是社群的整理，不構成法律意見。實際要留意的是主機商的服務條款，以及頻寬用量是否超出方案限制。租用前可以先看主機商對 proxy 與 VPN 類服務的政策說明。

## 常見問題

??? question "需要的頻寬"

    文字訊息的流量很小，語音與視訊通話才是頻寬的主要來源。一般 VPS 方案附的流量額度通常足夠，服務量大到需要擔心時，會先在主機商的月流量帳單上看出來。

??? question "營運者被要求交出使用者資料時"

    伺服器上能留下的是連線 IP 與時間，訊息內容與通訊對象都在端對端加密內，技術上無法取得。降低風險的做法是不開額外的連線紀錄、不長期保存 log。

??? question "只給特定幾個人使用"

    可以。不公開位址、只私下給指定對象，是 Signal 官方建議的分發方式。小規模的私人 proxy 比公開清單上的位址活得久。

??? question "與 Tor Snowflake 的比較"

    兩者服務的對象不同。Snowflake 幫的是連不上 Tor 網路的人，涵蓋整體網路瀏覽的匿名需求。Signal Proxy 只處理 Signal 的通訊需求，範圍窄，但直接對應「聯絡不上家人朋友」這個具體處境。架設門檻上，Snowflake 開分頁就能運作，Signal Proxy 需要 VPS 與網域，跟 [WebTunnel 橋接](/join/setup-tor-webtunnel/)相近。

## 相關閱讀

- [Signal Proxy](docs:tools/signal-proxy/)：使用者如何套用 proxy、營運者看得到什麼
- [Signal 的設定與群組管理](docs:tools/signal-guide/)
- [匿名通訊工具比較](docs:tools/messaging-comparison/)

## 其他參與方式

- [Tor WebTunnel 橋接架設指南](/join/setup-tor-webtunnel/)：把 Tor 流量偽裝成一般的 HTTPS 連線
- [Tor Relay 架設指南](/join/setup-tor-relay/)：在台灣架設中繼節點的法律、技術與行政考量

## 官方參考文件

- [signalapp/Signal-TLS-Proxy](https://github.com/signalapp/Signal-TLS-Proxy)：架設步驟、更新方式與穩定性政策
- [Help users in Iran reconnect to Signal](https://signal.org/blog/help-iran-reconnect/)：Signal 2021 年向社群徵求 proxy 志工的公告
- [Proxy Support](https://support.signal.org/hc/en-us/articles/360056052052-Proxy-Support)：Signal 官方的 proxy 使用說明
