---
title: Tor Snowflake 橋接點
description: 開著瀏覽器分頁或手機 App，替受審查地區的 Tor 使用者轉發連線，是對外連線不受封鎖的地區門檻最低的網路自由貢獻方式。
---

Snowflake 讓你的瀏覽器或手機成為臨時的橋接點，協助世界上無法直接連上 Tor 的人連上 Tor 網路。瀏覽器版不需要安裝軟體，也不需要伺服器，分頁開著就在運作。

## 受審查地區需要橋接點的原因

在伊朗、緬甸、白俄羅斯這類嚴重審查的地區，Tor 的入口節點長期被偵測與封鎖。當地使用者要連上 Tor，需要透過外部志工提供的橋接點繞過封鎖。Snowflake 把你的瀏覽器變成一個臨時橋接點，受審查地區的 Tor 使用者經由你的瀏覽器連上 Tor 網路。全球審查的現況可以參考 [InterSecLab 中國防火長城資料外洩研究](/library/interseclab-network-coup/chapter-7/)與 [2025 年 10 月國際網路自由觀察](/updates/2025/10/internetfreedom-oct2025/)。

在台灣，Snowflake 是門檻最低的網路自由貢獻方式：

- 對外連線受審查程度低、頻寬充足，適合提供橋接點。
- 架設 [Tor Relay](/join/setup-tor-relay/) 需要伺服器、頻寬與維運成本，Snowflake 只需要一個分頁。
- 白天電腦長時間開著的工作者，可以讓分頁在背景執行。

!!! warning "香港讀者：參與前先評估風險"

    Snowflake 在香港技術上合法、可用，參與前仍要把國安監控的風險算進來。Snowflake 把你的瀏覽器變成替他人轉發 Tor 流量的節點，2020 年《國安法》與 2026 年 3 月生效的裝置解密義務（調查國安案件時可要求交出裝置密碼，一般須法院手令，拒絕最高一年徒刑）之下，裝置一旦被搜查，瀏覽器替審查地區的人轉發 Tor 流量本身就可能引來額外關注。各地區的風險評估見 [VPN 的風險與選擇](docs:tools/vpn-guide/#各地區能不能用先評估不要落地才試)。

想投入更多心力的人，可以接著看 [Tor Relay 校園建立](/join/relay-on-campus/)。

## 瀏覽器版橋接點

Snowflake 的開關放在 Tor Project 的官方頁面上：

1. 打開 Snowflake 官方頁面，按下頁面上的開關。
2. 開關會顯示目前是否有人透過你連線。分頁可以放在背景，不影響其他工作。
3. 關閉分頁就停止運作，不會留下設定。

[開啟 Snowflake 官方頁面](https://snowflake.torproject.org/zh-TW/){ .btn .solid }

!!! note "看不到開關，或按下去沒有反應"

    - 確認瀏覽器允許 WebRTC 功能。多數瀏覽器預設開啟，企業或學校網路可能阻擋。
    - 改用沒有強制登入頁（captive portal）的網路，例如家用網路或行動網路。
    - 改用瀏覽器擴充套件，見下一節。

## 瀏覽器擴充套件

電腦長時間開著的話，擴充套件比分頁方便：

- 開機自動啟動，不必保留分頁。
- 流量上限與是否啟用，都可以在設定裡調整。
- 安裝後直接執行，不影響其他瀏覽行為。

[Firefox 擴充套件](https://addons.mozilla.org/zh-TW/firefox/addon/torproject-snowflake/){ .btn } [Chrome 擴充套件](https://chrome.google.com/webstore/detail/snowflake/mafpmfcccpbjnhfhjnllmmalhifmlcie){ .btn }

## 手機版的 Snowflake Volunteer App { #snowflake-volunteer }

瀏覽器分頁版在手機上效果有限，分頁進入背景後，Android 系統經常中斷 WebRTC 連線。想用手機長期貢獻，可以改用 Snowflake Volunteer，這支 Android App 由葡萄牙的 App 工作室 [Bloco](https://www.bloco.io/) 開發，只做 Snowflake 橋接一件事。它用 Android 允許持續執行的背景服務，不受分頁被系統回收的限制。

App 裡可以設定在背景執行、只在 Wi-Fi 等非計量網路下運作、只在充電時運作，以及同時協助的連線數上限。勾選只在 Wi-Fi、只在充電時運作，就不會動用行動網路的流量或電量。啟用後 App 會自動跟需要橋接的使用者配對，過程中雙方互不知道彼此的身分。

Tor Project 在 2026 年 8 月 3 日的[官方部落格文章](https://blog.torproject.org/snowflake-volunteer-standalone-app-to-help-people-bypass-censorship/)介紹了這支 App。4 月上架之後，透過它貢獻的不重複橋接 IP 從 5 月平均每天約 1,300 個，成長到 6 月約 1,700 個。

已經在用 Orbot 的 [Kindness Mode](https://orbot.app/en/kindness/) 的人，不必重複安裝。Snowflake Volunteer 適合只想貢獻橋接、不打算用 Orbot 上網的人，可以單獨設定只在 Wi-Fi、只在充電時運作，不必開著整個 Orbot。

- 安裝：一般使用者用 [Google Play](https://play.google.com/store/apps/details?id=io.bloco.snowflake)，偏好開源商店的人用 [F-Droid](https://f-droid.org/en/packages/io.bloco.snowflake/)
- 原始碼：開源在 [GitHub](https://github.com/blocoio/snowflake)，可以自行編譯，遇到問題可以[回報 issue](https://github.com/blocoio/snowflake/issues/new)
- iPhone：目前沒有 iOS 版，可以改用上面的瀏覽器版橋接點
- 語系：App 目前有 8 種語言，還沒有正體中文，想協助翻譯可以到 [Weblate 專案頁](https://hosted.weblate.org/projects/snowflake-volunteers/)

香港讀者用手機參與時，同樣先讀上面的風險提醒。

## 開啟前的注意事項

啟動 Snowflake 之前，了解以下幾點會比較安心：

- 受審查地區的使用者透過你連線後，網路請求經過 Tor 的多層加密後從出口節點離開，對外網站只記錄到出口節點的 IP。
- 流量在你的瀏覽器裡只是被中繼，內容已經過 Tor 加密，你無法得知別人在做什麼。
- 你的 IP 不會被列進公開的固定橋接清單，Snowflake 採用短暫配對，IP 流動性高。配對過程中，連線的使用者端仍會取得你的 IP，Snowflake 的設計重點是不進公開橋接清單，IP 並沒有完全隱藏。
- 頻寬影響很小，預設值對日常瀏覽幾乎沒有影響，擴充套件可以調整流量上限。
- 在公司或學校網路啟動 Snowflake，等於用該網路的 IP 轉發第三方流量，資訊政策嚴格的環境（金融、政府、研究單位）建議先問過資訊部門。

## 常見問題

??? question "要開多久才有用？"

    沒有最低時數，任何時間打開都會被分配連線。短暫開關幾次的效益遠不如連續開幾小時，建議在工作時段把分頁放在背景。

??? question "我自己也用 Tor，開 Snowflake 會跟我自己的流量混在一起嗎？"

    不會。Snowflake 負責轉出，把你的瀏覽器變成橋接點，轉發別人的流量。Tor Browser 負責連入，讓你連上 Tor 網路。兩者在你的電腦上是各自獨立的程序，互不影響。

??? question "手機可以開嗎？"

    瀏覽器分頁版的效果有限，手機網路的 IP 經常變動，分頁進入背景後系統也常中斷 WebRTC 連線。想用手機長期貢獻，改用 [Snowflake Volunteer App](#snowflake-volunteer)。

??? question "跟架設 Tor Relay 相比，貢獻有差別嗎？"

    兩者的貢獻量級與架設門檻都相差很多。Tor Relay 提供穩定的中繼，需要公網 IP 與長時間運轉的伺服器。Snowflake 提供短暫的橋接，分頁開著就在運作，門檻最低。有穩定的上行頻寬與維運能力的話，Relay 的貢獻量級更大，可參考 [Tor Relay 架設指南](/join/setup-tor-relay/)。一般家用的網路，適合從 Snowflake 開始。

??? question "開著 VPN 可以同時執行 Snowflake 嗎？"

    技術上可以。流量會經過 VPN 業者，替 Tor 提供橋接的會是 VPN 的 IP 與 ASN，本地網路不會出現在連線裡。想避免自己的 IP 在執行 Snowflake 時被觀察，VPN 是合理的選擇。想貢獻台灣的 ASN 多樣性與頻寬，建議用本地連線直接執行。

??? question "家裡是 IPv6-only 或 CGNAT，可以執行嗎？"

    Snowflake 使用 WebRTC，並透過 STUN、TURN 穿透 NAT，多數家用 NAT 環境可以正常運作。CGNAT 環境的穿透成功率較低，但不會完全失敗。IPv6-only 目前在 Snowflake 端有部分相容性限制，最新狀態見 [Snowflake 官方頁面](https://snowflake.torproject.org/zh-TW/)。

## 相關閱讀

- [Tor WebTunnel 橋接架設指南](/join/setup-tor-webtunnel/)：把 Tor 流量偽裝成一般 HTTPS 連線的橋接，需要一台 VPS
- [Tor Relay 架設指南](/join/setup-tor-relay/)：中繼、橋接與出口節點的差別，以及架設前要評估的事項
- [Tor Relay 校園建立](/join/relay-on-campus/)：在大專院校推動架設 Tor 中繼節點
- [網路自由的三個面向](/about/internet-freedom/)：社群對網路自由的看法與關注的區域脈絡
- [匿名網路](/about/anonymity-network/)：匿名、隱私與規避審查的關係
- [什麼是 Tor](docs:tools/what-is-tor/)：Tor 的運作方式與適用情境
- [中文化與文件翻譯](docs:community/i18n/)：參與 Tor 與文件站的翻譯
