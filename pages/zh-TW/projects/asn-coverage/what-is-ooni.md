---
title: 什麼是 OONI
description: OONI 是讓網路審查可被觀測的開放工具與資料集，把「連不上」、「跑很慢」這些感受，變成時間、地點、ASN 都對得上的公開觀測紀錄。
---

連不上某個網站時，第一個直覺通常是「是我網路有問題嗎？」OONI（Open Observatory of Network Interference，網路干擾開放觀測）把這種感受轉成可驗證的資料。它提供開源檢測工具 [OONI Probe](https://ooni.org/install/) 與公開資料平台 [OONI Explorer](https://explorer.ooni.org/zh-Hant)，任何人都能執行檢測、查閱紀錄，讓封鎖、監控、降速留下時間、地點、ASN 都對得上的觀測痕跡。

對正體中文使用者，OONI 讓網路審查的討論可以從資料出發。某個網站連不上時，討論不必停在「是不是被封鎖了」的猜測，社群、媒體與研究者可以引用 OONI 的紀錄佐證一次連線異常，其他人也能重現。觀測點越多元，紀錄的代表性越強，所以 [ASN 多樣性與台灣的觀測缺口](/projects/asn-coverage/asn-diversity/) 值得長期關注。

只想確認自己的連線是否被封鎖，做法見文件站的[封鎖的確認方式](docs:basics/network-censorship/#封鎖的確認方式)。

## OONI 計畫的四項工作

OONI 的工作可以分成四塊。核心是 [OONI Probe](https://ooni.org/install/) 這個檢測應用程式，用來檢查特定網站或線上服務是否被封鎖。檢測結果[公開成資料集](https://ooni.org/data/)，任何人都能[線上查閱與分析](https://explorer.ooni.org/zh-Hant)，了解[各地網路](https://explorer.ooni.org/zh-Hant/countries)的審查狀況。OONI 也跟研究人員、倡議者合作分析這些資料，追蹤全球與區域網路干擾的[趨勢與影響](https://ooni.org/post/)，並跟[各地組織](https://ooni.org/partners/)與在地社群合作，把檢測擴展到更多網路。

參與 OONI 的檢測，等於把你所在網路的觀測資料留進公開資料集。其他人需要佐證封鎖事件、追蹤跨境差異，或對照不同 ASN 的狀況時，就有更多元的紀錄可以引用。

## 運作方式

![OONI 如何運作，透過比對網頁呈現來推測是否內容被干預](https://assets.anoni.net/www/docs-moved/how-ooni-works.svg){ .shot }

一次檢測牽涉四個角色。Probe 在使用者的網路上連線，結果再跟外部網路的連線結果比對，從網頁呈現的差異推測內容是否遭到干預。

- **Probe**：OONI 的檢測程式，檢測對象包含網站、通訊軟體連線、VPN 連線、連線效能等。
- **Censor**：資訊傳輸過程中的監控者，可能是公司的 IT 網路、電信公司或國家等級的網路架構。干預的方式有以下幾種，目的都是讓使用者無法檢視網站內容：
    1. DNS 竄改（DNS tampering、DNS 異常）：把網址解析導到錯誤位址，讓你連到假網站或無法連線。
    2. IP 封鎖（TCP/IP 異常）：直接擋掉目標伺服器的 IP，封包送不到。
    3. HTTP 封鎖（HTTP blocking）：在網頁連線層攔截，常見的是跳出一頁封鎖告示。
    4. 基於 TLS 的干擾：在加密連線剛要建立（TLS 握手）時切斷，例如 ClientHello 訊息後出現連線重置或連線逾時（timeout）。
- **Tor**：[洋蔥路由網路](https://zh.wikipedia.org/zh-tw/%E6%B4%8B%E8%91%B1%E8%B7%AF%E7%94%B1)，連線請求經過三層節點轉送。
- **Helper**：OONI 架設在外部網路的測量伺服器（test helper）。Probe 測完一個網址後，helper 從未受干預的網路對同一個網址再測一次，兩邊結果的差異才是判定依據。完整的判定機制見 [OONI 的封鎖判定方式](/projects/asn-coverage/ooni-blocking-determination/)。

臺灣讀者比較熟悉的類似阻擋，例如中華電信的「[色情守門員](https://hicare.hinet.net/CHT/hicare/)」，透過 DNS 阻擋廣告與惡意網站的 [AdGuard](https://adguard.com/zh_tw/welcome.html)、[Pi-Hole](https://pi-hole.net/)，以及數位發展部與財團法人臺灣網路資訊中心（TWNIC）為[打擊詐騙](https://moda.gov.tw/press/press-releases/6303)進行的網域阻擋，都屬於阻擋網頁瀏覽。

!!! question "我們所處的網路是否真的自由？"

    上面的例子多半是針對惡意網站、網路廣告、釣魚詐騙的善意阻擋（例如 [DNS RPZ](https://blog.twnic.tw/2020/09/23/15311/)）。如果是刻意阻擋某些內容，或阻擋發生在還沒有觀測紀錄的 ASN 呢？目前的觀測資料沒有顯示大規模阻擋，但資料多樣性不足，台灣的[觀測資料](https://explorer.ooni.org/chart/mat?probe_cc=TW&since=2024-10-01&until=2024-12-31&time_grain=month&axis_x=measurement_start_day&axis_y=probe_asn&test_name=web_connectivity)集中在中華電信（[AS3462](https://radar.cloudflare.com/zh-tw/as3462)）。[OONI 觀測涵蓋率](/projects/asn-coverage/)就在比對台灣還有多少 ASN 沒有被觀測到。

## OONI 的適用範圍

OONI 的定位跟 [Tor](docs:tools/what-is-tor/)、[Tails](docs:tools/what-is-tails/) 不同，Tor 與 Tails 讓使用者保護自己，OONI 讓社群、媒體、研究者觀測網路環境。使用之前，可以先讀[威脅模型如何建立](docs:basics/threat-model/)，確認需求是否對應到 OONI 處理的問題。

**適合**：

- 佐證封鎖事件。某個網站在某個時段、某個 ASN 連不上，執行過 OONI Probe 就會留下可引用的紀錄。
- 長期觀測單一地區的網路環境變化。把 OONI Probe 設成 cronjob，幾個月下來可以看出趨勢。
- 跨 ASN、跨地區比較。OONI Explorer 上不同 ASN 的觀測結果可以互相對照，找出差異出在哪一段網路。
- 媒體、研究與倡議。需要外部可驗證的數據時，公開資料集是可靠的引用來源。

**不適合**：

- 即時警報。OONI Explorer 的資料透過 fastpath 接近即時，但不是為秒級告警設計的。S3 原始資料集另有約一小時的批次延遲。
- 判斷單一裝置中毒或本地 DNS 設定錯誤。OONI 看的是網路層的可及性，不涵蓋端點安全。
- 辨識深度封包檢測（DPI）的細節。OONI 記錄的是連線結果（能否連上、回應內容是否異常），不記錄過程中的封包細節。
- 取代 Tor 或 VPN。OONI 不會把你的連線匿名化，只讓你知道網路有沒有受到干預。

OONI Probe 有[行動裝置版本](https://ooni.org/install/)（Android、iOS）、[桌面版本](https://ooni.org/install/)（Windows 64bit、macOS），以及沒有圖形介面的[命令列版本](https://ooni.org/install/cli)。

![OONI 桌面程式操作頁面](https://assets.anoni.net/www/docs-moved/ooni_screen_desktop.png){ .shot }

命令列版本用 `ooniprobe run` 執行所有檢測項目，也可以設定 cronjob（Linux 上的排程工具，讓指令定時自動執行），在空閒時間執行檢測：

``` bash
# 在第 4、10 和 22 小時的第 10 分鐘執行。
10 4,10,22 * * * ooniprobe run > /dev/null 2>&1 &
```

!!! warning "自動執行"

    `ooniprobe autorun` 指令目前只在 macOS 有效。在 Debian/Ubuntu Linux 上安裝 CLI 後，背景定期測試預設就會啟用，不必另設 cronjob。上面的 cronjob 範例適用於沒有自動執行的環境。

## OONI Explorer 觀測資料

![OONI Explorer 觀測資料網站（延遲一小時）](https://assets.anoni.net/www/docs-moved/ooni_explorer.png){ .shot }

檢測結果會即時回傳到 OONI 的資料庫，可以在 [OONI Explorer](https://explorer.ooni.org/zh-Hant/chart/mat?probe_cc=TW&since=2024-10-01&until=2025-01-01&time_grain=day&axis_x=measurement_start_day&test_name=web_connectivity) 線上分析各地區的狀況與不同檢測項目的結果。要做更深入的交叉分析時，可以直接存取 [S3 儲存空間（Registry of Open Data on AWS）](https://registry.opendata.aws/ooni/)，下載延遲一小時的原始觀測資料。

!!! info "依 ASN 分開檢視"

    在 OONI Explorer 的圖表把「縱軸」選成 ASN，就能分開檢視各 ASN 的觀測資料。

    ![OONI Explorer 可將「縱軸」項目選成 ASN 篩選分離各 ASN 觀測資料狀況。](https://assets.anoni.net/www/docs-moved/ooni_explorer_asn.png){ .shot }

## 常見問題

??? question "我在家裡執行 OONI Probe，會不會被 ISP 標記？"

    OONI Probe 的測試行為是連到一份公開測試清單上的網站、記錄回應，跟一般使用者瀏覽網頁差別不大。在台灣，目前沒有 ISP 因為使用者執行 OONI 而封鎖或警告的案例。如果擔心，預設清單（[Test List](https://github.com/citizenlab/test-lists)）已經排除多數高敏感類型的網站。「沒有案例」是台灣威脅模型下的觀察，不能直接套用到其他地方。香港在 2020 年《國安法》後監控與寒蟬效應升高，執行檢測前建議先讀 [VPN 的風險與選擇](docs:tools/vpn-guide/)的香港小節，評估自身處境。在審查嚴格的國家（例如中國、伊朗）情況又不同，OONI 官方文件有額外的風險說明。

??? question "OONI 檢測會不會誤判？"

    會。OONI 記錄的是連線結果與一般情況不同，不會自動斷定原因。常見的誤判來源有對方網站本身故障、CDN 負載平衡造成 IP 變動、本地 DNS 設定錯誤，以及企業或校園網路的合規過濾。OONI Explorer 公開了判斷邏輯（DNS、TCP、TLS、HTTP 各層的觀察結果），誤判可以追查與修正。要下嚴謹的結論之前，建議交叉比對多個 ASN、多個時段的紀錄。

??? question "TWNIC 的 DNS RPZ 阻擋詐騙網站，OONI 算這是審查嗎？"

    OONI 的角色是觀測與記錄，不做判定。它會如實記下某個 ASN、某個時段、某個網站的 DNS 解析異常，是否構成審查、是否合理，需要由人來詮釋。TWNIC 的詐騙網站封鎖在 OONI 資料裡會呈現為 DNS 異常，不會被自動標記成審查。觀測資料的價值就在於公開、可重現，任何人都能拿同一份資料檢驗別人的說法。

??? question "可以同時執行 OONI Probe 跟 Tor 嗎？"

    可以，但要分清楚目的。OONI Probe 是觀測工具，執行檢測時走你本地的 ISP 連線，才能觀測到當地的網路環境。讓 OONI 走 Tor 的話，觀測到的是 Tor 出口節點的網路環境，失去觀測本地網路的意義。Tor Browser 與 OONI Probe 可以在同一台電腦上共存，各自運作。

??? question "最簡單的貢獻方式是什麼？"

    在手機安裝 [OONI Probe](https://ooni.org/install/)，每天讓它自動檢測一次就是有效的貢獻。家裡有 Linux 主機的話，照上方的 cronjob 範例設定，就能持續累積資料。想再進一步，可以參與 [OONI 網站檢測清單的維護](/join/ooni-test-list/)，補充本地關注的網站，或讀 [ASN 多樣性與台灣的觀測缺口](/projects/asn-coverage/asn-diversity/)，了解哪些 ASN 還缺觀測點。

## 相關閱讀

- [OONI Run v2 操作說明](/projects/asn-coverage/ooni-run-v2/)：把一批要檢測的網址做成連結，分享給協助檢測的人
- [OONI 網站檢測清單的維護](/join/ooni-test-list/)：OONI Probe 在台灣使用的網站檢測清單與維護方式
- [ASN 多樣性與台灣的觀測缺口](/projects/asn-coverage/asn-diversity/)：台灣各 ASN 的 OONI 觀測涵蓋率分析
- [OONI 測量資料的結構](/projects/asn-coverage/ooni-data-format/)：一筆測量由哪些欄位組成
- [OONI 的封鎖判定方式](/projects/asn-coverage/ooni-blocking-determination/)：判定欄位的計算方式
- [OONI 測項速查表](/projects/asn-coverage/ooni-nettests-map/)：各個測項測什麼、哪些還在產出資料
- [ASN 觀測資料的擷取與分析](/projects/asn-coverage/howto/)：從公開資料集批次擷取測量資料的做法
- [Tor 中繼節點觀測](/projects/pulse/)：台灣與鄰近地區中繼節點的數量、頻寬與版本變化
- [威脅模型如何建立](docs:basics/threat-model/)：評估要保護什麼、防範誰
- [網路自由的三個面向](/about/internet-freedom/)：社群對網路自由的觀點
