---
title: OONI Run v2 操作說明
description: 建立可以動態更新的 OONI Probe 檢測名單，分享給協助者，觀察特定網站是否被審查或封鎖。
---

![OONI RUN v2 Header](https://assets.anoni.net/docs/ooni-run-v2-header.png){ .shot }

想追蹤一批網站是否在特定地區被封鎖，又無法親自到當地測試時，可以用 OONI Run v2 建立一個行動裝置連結，把要測的網站列進去、分享給當地協助者。協助者用 [OONI Probe](https://ooni.org/install/mobile) 開啟連結就能執行測試，結果即時上傳到 [OONI](/projects/asn-coverage/what-is-ooni/) 的公開資料庫。

[OONI Run](https://run.ooni.org/) 是這個流程的入口。委內瑞拉、馬來西亞、印度等地的社群長期[用它進行審查測量活動](https://ooni.org/support/ooni-censorship-measurement-campaigns#examples-of-ooni-censorship-measurement-campaigns)，即時記錄當地的封鎖事件。OONI 團隊依 2020 年[可用性研究](https://ooni.org/post/2020-06-09-ooni-run-usability-study-findings/)的社群回饋，在 [2024 年 10 月推出 v2](https://ooni.org/post/2024-launch-ooni-run-v2/)，連結變短、可以動態更新，協助者安裝過之後會自動同步新加入的網站，不必重發連結。測量結果可以在 [OONI Explorer](https://explorer.ooni.org/zh-Hant) 用連結 ID 搜尋。

## OONI Run v2 的適用對象

OONI Run 適合需要追蹤特定網站封鎖狀況的人，例如針對個案做縱貫觀察的研究員、為其他國家的封鎖事件取證的記者，以及組織社群檢測活動的倡議者。你可以**分享一個行動裝置連結，讓協助者用 OONI Probe 測試你選定的網站是否被審查**，測試結果即時上傳到 OONI 的公開資料庫。

跟 v1 比，v2 的連結更短、更容易分享，也可以自訂連結呈現給協助者的資訊。建立連結後，登入 OONI Run v2 平台就能編輯，把想加入的網站直接更新到既有連結，**不必另發一條新連結**。協助者在 OONI Probe 行動 App 裡安裝過你的連結之後，後續的更新會自動同步，連結裡的網站會持續被測試，涵蓋量隨時間累積。所有測量結果即時公開在 OONI Explorer 上。

!!! tip "兩種讀者的讀法"

    - **只想幫忙執行測試**：看下面的「anoni.net 的連結」，在行動裝置裝好 [OONI Probe](https://ooni.org/install/mobile)、點一下連結即可，不必讀建立流程。
    - **想自行建立一份觀測名單**：先讀「建立前的風險前提」，再照「建立與分享連結」一步步建立、分享。

## 建立前的風險前提

建立或分享 OONI Run 連結之前，先了解以下幾點：

- **建立者的 email 會跟連結綁定**。協助者依建立者的 email 判斷連結的來源，你的 email 會顯示在連結卡片上，OONI 的後端也會儲存。
- **測試結果完全公開**。所有測量都會出現在 [OONI Explorer](https://explorer.ooni.org/)，包含協助者所在的 ASN 與時間戳。OONI 不公開個人 IP，但 ASN 加上時間已經可以推斷協助者的大致位置。
- **不要隨意把連結傳給高審查地區的協助者**。在某些地區執行 OONI Probe 可能違法或引起 ISP 注意，請先評估當地能否安全執行。
- **開著 VPN 或 Tor 測不到當地的結果**。OONI 測量的是測試裝置實際走的網路，VPN 開著時測到的是 VPN 業者所在地的網路，反映不出協助者本地的封鎖狀況。
- **連結到期後資料仍保留**。OONI Run 連結是分發的機制，到期後協助者無法再加入測試，已收集的測量資料仍永久保存在 OONI 的公開資料庫。

要更有系統地評估這些風險，可以參考[威脅模型如何建立](docs:basics/threat-model/)。

## anoni.net 的連結

社群維運的 OONI Run 連結 ID 是 `10328`，網址是 [run.ooni.org/v2/10328](https://run.ooni.org/v2/10328)，清單目前有 10 個網址，涵蓋社群首頁、Etherpad、CryptPad、SearXNG、Send、Matrix、Cinny、電子報表單與靜態資源站。協助者用 OONI Probe 安裝連結之後，每次執行測試都會把這些自架服務的可達性回傳到 OONI 的公開資料庫。社群用這個方式，以很低的成本長期確認自架服務在台灣各家電信業者的網路上是否都能連線。

安裝之後讓它留在背景持續執行，效果比偶爾手動測一輪好得多。社群做過的[全站普查](/articles/ooni-run-v2-usage-patterns/)顯示，336 條 Run v2 清單裡有 112 條累計檢測量是零，193 條不到 100 筆，真正產出資料的清單，背後都有一台持續執行的裝置。

[OONI 網站檢測清單的維護](/join/ooni-test-list/)整理了台灣脈絡下值得長期觀測的網站，[ASN 多樣性與台灣的觀測缺口](/projects/asn-coverage/asn-diversity/)把 OONI 的全部結果依 ASN 分開，比較不同電信業者連到各個國際服務的狀況。想協助執行這條連結的測試，在行動裝置安裝 OONI Probe 後點上面的網址即可。

## 建立與分享連結

先到 [OONI Run 網站](https://run.ooni.org/)，照以下步驟建立和分享 OONI Run v2 連結。

![OONI Run 的登入畫面](https://assets.anoni.net/docs/ooni-run-v2-1.png){ .shot }

* **步驟 1.** 點擊「**Log In To Create OONI Run Link**」按鈕。
* **步驟 2.** 在電子郵件欄位填入你的電子郵件地址。
* **步驟 3.** 點擊「**傳送連結給我**」按鈕。

!!! info "關於電子郵件地址"

    登入時 OONI 網站不會儲存電子郵件地址，建立 OONI Run 連結時才會儲存。儲存的用意是讓收到連結的 OONI Probe 使用者可以依你的電子郵件地址判斷是否信任該連結（地址會顯示在你建立的 OONI Run 連結裡），降低執行惡意連結的風險。

送出後，到信箱找 OONI 團隊寄來的信：

``` txt
寄件人：admin@ooni.org
收件人：me
標題：OONI Account activation email

Welcome to OONI

**Please login here**

The link can be used on multiple devices and will expire in 24 hours.
```

* **步驟 4.** 點擊信裡的「**Please login here**」連結，登入 OONI Run v2 平台。登入後，在「**Create OONI Run Link**」頁面開始建立 OONI Run v2 連結。

![Create OONI Run Link 頁面](https://assets.anoni.net/docs/ooni-run-v2-2.png){ .shot }

你可以挑選圖示與顏色來自訂連結的外觀，並填寫頁面上的必要欄位。

![填寫標題、說明文字](https://assets.anoni.net/docs/ooni-run-v2-4.png){ .shot .shot-narrow }

* **步驟 5.** 為 OONI Run 連結取一個標題，也可以加上標題的翻譯。標題會顯示在測試者 OONI Probe 行動 App 裡的連結卡片上，建議用簡短、能清楚傳達測試類型的標題。範例的標題是「**匿名網路社群 anoni.net**」，因為連結要測試社群架設的服務網站。
* **步驟 6.** 為連結加上簡短的描述，也可以加上多語言的翻譯。範例裡寫明了要加入連結的服務網站，並請 OONI Probe 行動 App 的使用者協助測試。建議具體寫出測試的平台或其他有用的資訊，鼓勵更多人測試。
* **步驟 7.** 為連結加上較長的描述，詳細說明測試內容，以及這些測試為什麼重要。同樣可以加上翻譯。

![新增到期日期、檢測網址](https://assets.anoni.net/docs/ooni-run-v2-5.png){ .shot .shot-narrow }

* **步驟 8.** 設定連結的到期日期（Expiration Date），依你希望 OONI Probe 使用者執行這條連結的時間長度決定。
* **步驟 9.** 點擊「Add URL+」開始把網址加入連結。加入之前，確認每個網址都輸入正確，輸入錯誤的話 OONI Probe 會測不到預期的網站，測試結果也會不準確。

    ??? warning "網址格式"

        有幾點需要注意：

        * 網站使用 **HTTP** 還是 **HTTPS**？如果是後者，在 `http` 後面加一個 `s`。
        * 網域是否包含 `www`？如果有，請一併加上。
        * 網站使用 HTTPS 時（例如 `https://www.hrw.org/`），不需要指定網頁（例如 `https://www.hrw.org/publications`）。網站以 HTTPS 提供時，網際網路服務提供者（ISP）通常無法只封鎖特定網頁，只能封鎖整個網站。

        為了確保每個網址都正確，**請從瀏覽器複製貼上**。

        也可以**先在文字編輯器建立網站清單**，每個網址寫一行，不需要用逗號或其他符號分隔。全選複製後貼到第一個網址欄位，表單會自動把網址依序分到多個欄位。

* **步驟 10.** 點擊「**Create link**」按鈕建立連結。接著會看到 OONI Run 連結頁面，包含你填的標題和描述、連結的到期日期，以及要測試的網址清單。

![建立完成的 OONI Run 連結頁面](https://assets.anoni.net/docs/ooni-run-v2-6.png){ .shot }

* **步驟 11.** 要編輯連結時，點擊右上角的「Edit」按鈕，或點擊到期日期旁的「**Update Now**」按鈕，兩種方式都能編輯連結裡的資料。
* **步驟 12.** 要**分享**連結時，在「**Share this link**」區塊點擊連結旁的「**<i data-icon="content-copy"></i> 複製圖示**」，再把複製的連結分享給要協助測試的 OONI Probe 使用者。

## 連結的使用

![分享、安裝頁面](https://assets.anoni.net/docs/ooni-run-v2-7.png){ .shot }

建立完成後取得的連結（例如 <https://run.ooni.org/v2/10328>）可以直接分享給協助者，打開後會看到一個簡單的介紹頁面。協助者還沒安裝 OONI Probe 的話，頁面會引導他們到應用程式商店下載安裝。

已經安裝 OONI Probe 的協助者打開連結時，會進到 OONI Probe 詢問是否加入這個檢測項目的畫面，按下「Install Link」確認安裝。安裝前，請先確認檢測名單的建立者是否正確。

![行動裝置上的 Install Link 徵詢畫面](https://assets.anoni.net/docs/ooni-run-v2-m1.png){ .shot .shot-phone }

安裝完成後，在 OONI Probe 的「儀表板」可以找到標題為「**匿名網路社群 anoni.net**」的檢測卡片。進入卡片，按下上方的「**執行 <i data-icon="timer-outline"></i>**」按鈕，再捲到最下方按下「**Run 1 tests**」開始檢測。

![OONI Probe 儀表板上的檢測卡片與執行按鈕](https://assets.anoni.net/docs/ooni-run-v2-m2.png){ .shot .shot-phone }

要在伺服器、研究腳本或排程裡用命令列執行清單，見 [miniooni 與 OONI Run v2 清單](/projects/asn-coverage/howto/#miniooni)。

## 檢測結果的查詢

所有檢測資料最後都會上傳到 OONI 的公開資料庫。在 [OONI Explorer](https://explorer.ooni.org/zh-Hant/chart/mat?test_name=web_connectivity&axis_x=measurement_start_day&since=2025-09-01&until=2025-10-16&time_grain=day&ooni_run_link_id=10328) 的搜尋介面，在「OONI Run Link ID」欄位輸入連結的編號，就能查到協助者的檢測結果。以 `https://run.ooni.org/v2/10328` 為例，編號是 `10328`。

![OONI Explorer 用 OONI Run Link ID 搜尋的結果](https://assets.anoni.net/docs/ooni-run-v2-8.png){ .shot }

點圖表上的「[檢視測量資料 >](https://explorer.ooni.org/search?since=2025-09-15&until=2026-04-16&test_name=web_connectivity&failure=true&ooni_run_link_id=10328)」，輸入 `10328` 之後可以看到每一筆檢測結果的詳細資料。

![OONI Explorer 列出每一筆檢測結果的詳細資料](https://assets.anoni.net/docs/ooni-run-v2-9.png){ .shot }

## 常見問題

??? question "名單更新後，需要重新發佈嗎？"

    不需要。已經安裝的使用者不必重新安裝，開啟 OONI Probe 時會檢查 OONI Run 的名單並完成更新。

??? question "可以開著 VPN 執行 OONI Probe 嗎？"

    不建議。開著 VPN 測試時，測到的是 VPN 業者所在地的網路環境，反映不出協助者本地的封鎖狀況。執行 OONI Probe 之前，請先關閉 VPN 或其他翻牆軟體。

??? question "如果檢測發現網站有問題，我還可以做什麼？"

    可以依序做以下幾件事：

    1. 確認問題：用 [OONI Explorer](https://explorer.ooni.org/zh-Hant) 查詢具體的測量結果，了解該網站是否已確認被封鎖或出現異常。
    2. 分析結果：依測量結果判斷問題類型，是暫時性的網路問題，還是內容審查造成的。
    3. 分享測試結果：把測試結果分享給 [OONI 社群](https://slack.ooni.org/)與其他關注網路自由的組織（例如[匿名網路社群 anoni.net](/about/)），讓更多人了解問題的範圍與嚴重程度。
    4. 報告問題：確認是網路封鎖的話，可以向相關監督機關或法律顧問反映，評估進一步的法律行動。
    5. 取得網站內容：需要連上該網站時，可以用 VPN 切換地區、改用 Tor Browser，或其他繞過審查的方法（做法見文件站的[網路封鎖的手法與繞過方式](docs:basics/network-censorship/)）。

## 相關閱讀

- [什麼是 OONI](/projects/asn-coverage/what-is-ooni/)：OONI 的工具與資料集，以及它適合做什麼
- [OONI 網站檢測清單的維護](/join/ooni-test-list/)：OONI Probe 在台灣使用的網站檢測清單與維護方式
- [ASN 多樣性與台灣的觀測缺口](/projects/asn-coverage/asn-diversity/)：台灣各 ASN 的 OONI 觀測涵蓋率分析
- [OONI 測項速查表](/projects/asn-coverage/ooni-nettests-map/)：各個測項測什麼、哪些還在產出資料
- [OONI 測量資料的結構](/projects/asn-coverage/ooni-data-format/)：一筆測量由哪些欄位組成
- [OONI Run v2 使用樣態普查](/articles/ooni-run-v2-usage-patterns/)：全站 Run v2 清單的檢測量分佈
- [Tor Snowflake](/join/tor-snowflake/)：開瀏覽器分頁，協助受審查地區的使用者連上 Tor
- [網路自由的三個面向](/about/internet-freedom/)：社群對網路自由的觀點
