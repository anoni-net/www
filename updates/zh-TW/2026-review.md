---
title: 匿名網路社群 2026 年度回顧
description: 寫給這一年陪著匿名網路社群 anoni.net 的每一位。回顧我們在 2026 年看到的困擾、試著做的事，以及還沒做好的地方。
date: 2026-12-02
kind: update
---

![Global Gathering 2026 攤位上發的紙本小報封套，兩面攤平並排，左邊是封面「THIS STILL WORKS WITH THE NETWORK OFF」，右邊是用字元排出、以台北為中心的世界地圖，中央有一個實心方塊標出台灣](https://assets.anoni.net/blog/gg2026-anoni-net-wrapper-2up.png){ .shot }

2026 年只剩下最後一個月，回頭看這一年，最強烈的感受是感謝。謝謝訂閱電子報、來參加活動、寫信給我們，以及一起翻譯、架設節點的每一位。匿名網路社群 anoni.net 能走完這一年，靠的是很多人願意花自己的時間。

我們是一群志工，從台灣出發，把 Tor、Tails、OONI 這些匿名與反審查的開源工具，整理成正體中文的指南、翻譯與可以直接使用的工具。原始檔都公開在 [GitHub](https://github.com/anoni-net)，寫錯了就公開更正。

這篇想跟正在讀的你分享，這一年我們看到了哪些困擾、試著做了什麼，以及還沒做好的地方。不論你在台灣、香港、澳門或其他地方，希望裡面有一兩件事跟你有關。

## 沒有網路也能開啟的文件站

9 月我們到葡萄牙參加 [Global Gathering 2026](/events/gg2026/)，在會場分享文件站的隱私保護內容。聽到的回饋多半是斷線與限速，有的因為戰爭，有的因為政府干預，也有地方的網路本來就時有時無。我們花了很多力氣寫的指南，到了最需要的時候，可能正好打不開。

文件站 6 月起就能安裝成 App、離線閱讀，當時我們把它當成給旅行者的便利功能。GG2026 的回饋讓我們重新看待它，離線閱讀從那之後成了文件站最重要的工作。

現在讀文件站的時候，讀過的頁面會自動留在裝置上。出發前按一次，就能把整個文件站存進手機或電腦，搭飛機、跨境移動的路上都能繼續讀。清除照片拍攝位置、產生密語這些[小工具](docs:utils/)，存進裝置之後同樣不需要網路，也不必安裝任何 App。整個站還能加到手機主畫面，從自己的圖示打開，不經過 App 商店（操作方式見[離線閱讀](docs:offline/)）。

記者、家暴、LGBTQ 這幾類情境的頁面，我們刻意不自動存下，讀者自己點開過才會留在裝置上。我們也加上了一次清除的按鈕，過海關或裝置可能被檢查的時候，手機裡留著一整份匿名與隱私指引，本身就需要解釋。

年初文件站的正體中文只有 61 頁，現在有 164 頁，簡體中文與英文也從幾十頁補到 150 多頁，讀不了正體中文的朋友，也能讀到大部分的指南。5 月我們把文件重新排成概念、工具、場景三層，讓讀者可以從自己遇到的情境找到入口。

整站的離線閱讀還在實驗階段（設計見[文件站離線閱讀與本機加密的技術設計](/articles/offline-first-docs/)）。如果你所在的地方有其他斷線的情境需要考慮，很希望聽你說。

## 封網八十多天之後

2026 年 2 月底，伊朗切斷了對外的網路，前後八十多天，那裡的人幾乎連不上外面的世界。

一個國家把通往外面的路封起來的時候，人們需要一個不容易被擋下的入口，Tor 的橋接就是這樣的入口。我們在台灣架設的是 [WebTunnel](/join/setup-tor-webtunnel/) 這種橋接，把 Tor 的連線偽裝成一般瀏覽網頁的連線，比較不容易被認出來。

5 月下旬伊朗的連線恢復時，橋接突然湧進大量連線，來源網路的前五名全是伊朗的電信業者（經過見[伊朗封網 80 多天後重新開放](/updates/2026/05/iran-blackout-webtunnel/)）。

<figure markdown="span">
    <a href="https://assets.anoni.net/blog/iran-blackout-webtunnel-cf.png" target="_blank">
        <img src="https://assets.anoni.net/blog/iran-blackout-webtunnel-cf.png"
            alt="社群架設的 Tor WebTunnel 橋接在伊朗重新開放後的流量圖，連線量比平常明顯跳升"
            title="伊朗重新開放後，社群 WebTunnel 橋接的流量"
            class="brand-frame">
    </a>
    <figcaption>伊朗重新開放後，經過社群橋接的連線明顯跳升。</figcaption>
</figure>

現在我們在台北與新加坡營運三個橋接。到了 11 月中旬，三個橋接一天合計仍有約五千個位址連進來，其中看得出國家的那一個，約八成來自伊朗，其次是俄羅斯。這些人我們一個也不認識，也不會知道他們用 Tor 做什麼，能確定的是每天都有人需要這條路。

## 校園裡的 Tor 中繼

學術網路的頻寬穩定，在全球的 Tor 網路裡一直是重要的支柱。台灣第一個校園的 Tor 中繼，2025 年 11 月在臺師大資工系上線，由社群夥伴 NZ 跟學校溝通、走完行政流程架設起來。架設的過程裡，技術設定反而單純，最花時間的是跟學校溝通，讓學校能向上交代。

2026 年 3 月，Tor Project 的部落格刊出我們對 NZ 的訪談（[Setting Up a Tor Relay at National Taiwan Normal University](https://blog.torproject.org/setting-up-tor-university-relay-taiwan/)）。

我們不希望每一所學校的學生都從零開始摸索，5 月和 NZ 一起把當時的計畫書、溝通信件、技術設定與校方常問的問題，整理成提案、架設 SOP 與給校方的 FAQ 三份範本，其他學校可以改寫後沿用（見 [Tor Relay 校園建立](/join/relay-on-campus/)）。8 月的 COSCUP，NZ 也把這段經驗分享給更多人，從為什麼校園適合架設 Tor 中繼、跟學校溝通的行政流程，談到上線之後的迴響（[錄影](https://drive.google.com/file/d/1bAzgU6rSNg9hXSrDhDIXYd4PM-P8Dxte/view?usp=sharing)約 40 分鐘，另有[簡報（PDF）](https://assets.anoni.net/event/coscup-2026/nz-tor-relay-on-campus.pdf)）。

<figure markdown="span">
    <a href="https://drive.google.com/file/d/1bAzgU6rSNg9hXSrDhDIXYd4PM-P8Dxte/view?usp=sharing" target="_blank">
        <img src="https://assets.anoni.net/updates/coscup-2026-nz-tor-relay-83567d0d.webp"
            alt="COSCUP 2026 匿名網路社群議程軌的錄影畫面，左邊是簡報封面「在學校種洋蔥？臺師大 Tor 節點建立實務與 EFF Tor University Challenge 經驗談」，右邊是 NZ 笑著開場的視訊畫面" class="shot">
    </a>
    <figcaption>COSCUP 2026 上 NZ 那一場，開場時我們先聊了一下才進入正題，點圖可以觀看錄影。</figcaption>
</figure>

## 連不上的 VPN

在學校、旅館或國外，常用的 VPN 不一定連得上，遇到問題也不容易找到人問。10 月底我們開始營運社群的 VPN 服務 [Vessel](https://vessel.anoni.net/)，給身邊需要的人使用。連線經過偽裝，比較不容易被擋，有問題也找得到人。偽裝能降低被辨識的機率，不保證在所有網路都連得上，在網路管制嚴格的地方，請先想清楚風險再使用。

帳號是一組隨機的號碼，不用留 email，也不收費。裝置的金鑰在你的瀏覽器裡產生，私鑰不會送到我們的伺服器。我們也照實寫明，節點看得到你連往哪些網站，Vessel 不提供匿名，需要匿名的時候請用 [Tor Browser](https://www.torproject.org/download/)。

<figure markdown="span">
    <a href="https://vessel.anoni.net/" target="_blank">
        <img src="https://assets.anoni.net/newsletter/newsletter-vessel-overview-zh-tw-orig-59490d4a.png"
            alt="等角投影的藍圖樣式示意圖。你和身邊的人的裝置避開流量檢查，直接或經台北入口連到台北、東京與新加坡的節點，再經過列有詐騙網站的過濾名單，連到網際網路" class="shot">
    </a>
</figure>

社群營運的服務不容易找到願意支持的主機商，我們找了一段時間都沒有合適的台灣主機，後來 [Greenhost](https://greenhost.net/) 同意讓我們試行，協助開通了台北機房。Vessel 目前以邀請制開放，邀請碼會透過電子報寄給訂閱的朋友，還沒訂閱的話，也可以寫信告訴我們你的需要（介紹見[社群 VPN 服務發布 Vessel](/updates/2026/11/2026-vessel-launch/)）。

入境時手機被要求交出十幾分鐘，或是分手之後，前任似乎總是知道你去了哪裡。遇到這類情況，都值得檢查一次手機。

11 月 Vessel 加上了裝置流量檢測，比對手機連過的網站與已知的跟蹤軟體名單，也留意像是半夜仍大量上傳資料這類異常的規律。檢測為期 7 天，[報告](https://vessel.anoni.net/sample-report/)只有你自己能打開，社群也無法讀取。市售的跟蹤軟體多半能發現，賣給政府的間諜軟體則多半無法發現，需要專業人員檢查手機。

<figure markdown="span">
    <a href="https://vessel.anoni.net/sample-report/" target="_blank">
        <img src="https://assets.anoni.net/newsletter/newsletter-vessel-inspect-verdict-zh-5c47856d.png"
            alt="Vessel 檢測報告的判斷區塊，標示需要檢查，說明名單上的網站在 4 天出現共 7 個時段，比較像某個 App 在固定連線，下方列出接下來可以做的三個步驟，以及每天有連線的時間" class="shot shot-narrow">
    </a>
    <figcaption>檢測報告的判斷與接下來可以做的步驟，報告只有你自己能打開。</figcaption>
</figure>

公民團體與新聞團隊裡，同仁常各自用私人手機聯絡消息來源，有人出國採訪、有人的手機曾在現場被扣押，過去沒有人能統一處理。[團體帳號](https://vessel.anoni.net/for-groups/)讓一位同仁擔任負責人，不需要 email 或姓名就能替大家發放帳號，手機遺失或遭扣押時，可以立刻撤銷那台裝置。

負責人也可以請同仁在出國前後檢測手機，同仁可以拒絕，同意之後負責人也只看得到判斷結果，看不到同仁連過哪些網站。團體帳號跟個人帳號一樣不收費，目前正在招募首輪試用的團體。

<figure markdown="span">
    <a href="https://vessel.anoni.net/for-groups/" target="_blank">
        <img src="https://assets.anoni.net/newsletter/newsletter-vessel-group-needs-zh-c6903f48.png"
            alt="團體帳號負責人頁面的需要處理清單，列出擋下的惡意網站偏多、建立之後還沒連上過、設定需要更新的裝置，每一列旁邊有複製訊息的按鈕" class="shot shot-narrow">
    </a>
    <figcaption>負責人頁面的「需要處理」清單，可以直接複製說明給同仁。</figcaption>
</figure>

## 不必交出去的檔案，Gears 檔案工作台

寄照片給記者之前，要先清掉照片裡的拍攝位置與手機型號。網路上的清除工具幾乎都要先上傳檔案，為了保護一張照片，反而要先把它交給一台不認識的伺服器。要查證、要遮蔽的檔案，往往是手上最敏感的資料，例如受訪者的錄音、帶著電話號碼的截圖，這些檔案不應該離開你的裝置。

所以我們做了 [Gears 檔案工作台](https://anoni.net/gears/)，替它定下兩層目標。第一層是每個工具在你自己的瀏覽器裡就能完成，不必安裝、不必註冊，檔案不會上傳到伺服器，第一次開啟之後沒有網路也能使用。

交出檔案之前，可以清除照片、Office 文件、PDF、影片與壓縮檔裡的拍攝位置、作者與裝置資訊，遮蔽截圖上的名字與電話。收到可疑的檔案時，可以先檢查它打開時會連到哪裡，下載的 Tor Browser 也能直接驗證有沒有被改過。

第二層是用這台裝置的算力執行開源模型，把過去只有雲端服務才做得到的事，也留在你的手邊。錄音可以轉成逐字稿，華語、台語與粵語都支援，截圖上的人臉與名字也能自動找出來。

模型只負責加強，每個工具不靠模型也能完成基本的功能，模型找到的結果都要由你確認之後才會套用，加密這類需要確定結果的工具則完全不用模型。

在社群用 118 段測試文字做的評測裡，只靠固定的規則能找出 22% 的個資，在裝置上加上開源模型之後可以找出 85%。剩下的仍要靠你自己檢查，你的檔案也不一定有同樣的結果。

Gears 能讓檔案不離開你的裝置，但裝置或瀏覽器本身如果已經被入侵，檔案留在手邊也不安全。

<figure markdown="span">
    <a href="https://anoni.net/gears/" target="_blank">
        <img src="https://assets.anoni.net/www/articles/gears-local-first-1.zh-TW-0a4cfd98.webp"
            alt="Gears 的桌面，左側是暫存區與選擇檔案的按鈕，右側的工具分成交出去之前、安全地傳送、檢查收到的三組" class="shot">
    </a>
    <figcaption>Gears 的桌面，工具依處境分成交出去之前、安全地傳送、檢查收到的三組。</figcaption>
</figure>

坦白說，Gears 已經開發了一段時間，網站也可以直接使用，我們卻一直還沒有正式發布。我想先聽到更多人實際用過的感想。

也想請你幫忙測試開源本機模型的效果。這些模型在電腦上約 15 秒就能載入，但在手機上能不能載入、要花多久，我們手上還沒有足夠的數字，各種記憶體大小的 iPhone 與 Android 手機都需要（測試的步驟見[協助測試](https://anoni.net/gears/testing/)）。

## 記不住的隱私清單

保護隱私的建議常寫成「不要做什麼」的清單，讀起來容易，卻很難記住每一項的理由。

所以我們做了[隱私推理遊戲](https://anoni.net/mystery/)，讓玩家換到另一邊，當一名調查員，從委託人帶來的照片、信件與檔案裡找出破綻。目前有內部員工匿名爆料的夜鷺事件，以及一封扣款通知信引出帳號盜用的藍鵲事件，三個語系都有互動版、不需要 JavaScript 的靜態版與可以列印的 PDF 版。

查過別人留下的線索之後，比較容易發現自己也留下了哪些。

<figure markdown="span">
    <a href="https://anoni.net/mystery/" target="_blank">
        <img src="https://assets.anoni.net/newsletter/newsletter-travel-mystery-lobby-zh-d16744a4.png"
            alt="隱私推理遊戲的委託板，藍鵲事件的卡片寫著「信裡沒有連結，我才以為是真的。」，列出郵件標頭、假網域、搜尋廣告、QR code、已連結裝置、陷阱資料等主題，下方有開始調查、資深模式、靜態版與 PDF 版四個按鈕，再下面是準備中的第三份委託" class="shot shot-narrow">
    </a>
    <figcaption>委託板上的藍鵲事件，下方是準備中的第三份委託。</figcaption>
</figure>

上線之後，有玩家回饋前兩個案件太簡單。11 月我們加上了資深模式，沒有提示、誤判三次案件就結束。兩個案件都可以一個人玩，也可以兩到四人合作，一個案件約 45 到 90 分鐘，可以排進一堂課、讀書會或新聞編輯室的內部訓練。第三個案件還在準備中。

## 很少人在測的行動網路

台灣有 45% 的人用手機的行動網路上網，記錄網路封鎖的測量卻只有 4% 來自手機。如果哪天行動網路上發生封鎖，幾乎不會留下紀錄。這是我們在第一期觀測季報裡看到、一直放在心上的數字。

這個缺口靠一般人的手機就能補上。8 月 13 日北部行動網路降速演練那天，我們號召大家用手機記錄，有 47 支手機參與（結果見[行動網路降速演練的 OONI 量測結果](/articles/ooni-mobile-throttle-results/)）。社群的 [OONI Run 連結](https://run.ooni.org/v2/10328)在第三季送出的測量，也是上一季的 2.2 倍。

我們也希望台灣發生的封鎖，能被國際的研究者看見。所以我們把 74 個台灣網站補進國際上用來檢測封鎖的[清單](https://github.com/citizenlab/test-lists/pull/2267)，也把台灣封鎖網站時留下的[特徵](https://github.com/ooni/blocking-fingerprints/pull/23)送到上游，特徵這一份目前還在等待審查。在那之前，OONI 上還看不到任何一筆台灣國家層級的確認封鎖。

2023 年我們發過一期網路觀察報告，之後就停在那一期。資料要持續累積才看得出變化，2026 年 10 月起，我們改成每三個月一期的[觀測季報](/projects/reports/)，範圍也從台灣擴大到香港、澳門、日本、南韓、東南亞與南亞，第四季的季報預計 2027 年 1 月中發布。

第一期季報也看到，台灣運作中的 11 個 Tor 中繼，有 8 個在同一家電信業者，是我們比較的十個地區裡最集中的。網路一旦出事，能撐住的節點很少。每一期的原始數字都公開在 [GitHub](https://github.com/anoni-net/www/tree/main/data/reports)，歡迎研究者與記者引用，也歡迎指出我們算錯的地方。

<figure markdown="span">
    <a href="/projects/reports/2026-q3/" target="_blank">
        <img src="https://assets.anoni.net/reports/2026-q3-og-zh-tw-75c2d8bb.png"
            alt="anoni.net 觀測季報 2026 Q3 的分享卡，深色底上大字寫著 2026 Q3，副標題是臺灣與亞洲 7 個地區的 Tor 中繼節點與 OONI 觀測，右側是觀測地區的地圖" class="shot">
    </a>
    <figcaption>第一期觀測季報，整理 2026 年第三季台灣與鄰近地區的觀測資料。</figcaption>
</figure>

## 停在開頭的新聞

9 月中，Signal 開放不用電話號碼註冊的測試版，消息傳開的那幾天，我們最常聽到的疑問是付款紀錄會不會把身分帶回來。隱私與審查的新聞多半是英文，主角與情境也多在歐美，華語地區的讀者看到之後，常常要自行判斷跟自己有沒有關係、手上的 App 需不需要調整。

9 月底我們開了[新聞導讀](https://anoni.net/news/)，每天整理一兩則新聞，三個語系同時上線。每篇從背後的技術寫到讀者現在能做的第一步，以及要花多少力氣、能不能信任。每篇導讀的事實都附上出處，讀者可以自己點進去對照，寫錯了就三個語系一起修正。

<figure markdown="span">
    <a href="https://anoni.net/news/" target="_blank">
        <img src="https://anoni.net/news/og.png"
            alt="深藍底的 anoni.net 新聞導讀橫幅，大字寫著「新聞導讀」，下方一行「從科技與開源的角度，導讀國際隱私、匿名網路與審查新聞」" class="shot">
    </a>
</figure>

報導也常停在事情的開頭，法案後來有沒有通過、功能有沒有正式推出，常常沒人再寫。所以我們在發布時就記下回頭查證的日期，例如涉及加密通訊的[加拿大 C-22 合法存取法案](https://anoni.net/news/2026/10/canada-c22-lawful-access/)，就排定在 10 月底回頭查審議的進度，後來也接著寫了[參議院二讀](https://anoni.net/news/2026/10/canada-c22-senate-debate/)與[委員會審查](https://anoni.net/news/2026/11/canada-c22-senate-committee/)兩篇後續。

網站上另有[導讀歷史](https://anoni.net/news/history/)，每天回看同一天發生過的一件隱私事件。每年到了同一天，我們會在同一頁再補上一段，幾年之後，就能看到一件事跟現在的距離如何變化。

一般的導讀整理各方的說法，不評判誰對。有時好幾則新聞指向同一個變化，一篇導讀寫不完，也需要有人寫出自己的看法，所以 11 月我們開始刊登由作者署名的專欄。

第一篇〈[AI 時代開源專案收緊的外部貢獻入口](https://anoni.net/news/2026/11/open-source-contributions-ai/)〉，從 AI 讓修改變得容易、維護者的待審清單被大量投稿塞滿寫起，談到我們每天按下 Tor Browser 或 Signal 的更新時，背後是哪些人在維護。專欄也歡迎你投稿，不必是技術專家，可以用筆名，三種語言都可以寫（題目與投稿方式見[投稿專欄](https://anoni.net/news/contribute/)）。

<figure markdown="span">
    <a href="https://theinitium.com/20260917-international-anthropic-threat-intelligence-report/" target="_blank">
        <img src="https://assets.anoni.net/updates/initium-anthropic-report-71b6ecc9.webp"
            alt="端傳媒的報導頁面，標題是解讀：監控、殺豬盤、非法蒸餾，如何理解 Anthropic 的 AI 濫用報告？副標題寫著 Anthropic 同時是事件的調查者、資料的持有者，以及有相關商業利益的 AI 公司" class="shot">
    </a>
    <figcaption>端傳媒 2026 年 9 月 17 日的報導，點圖可以閱讀全文。</figcaption>
</figure>

9 月，Anthropic 發布的 AI 濫用報告寫到台灣，我們整理了[報告裡與台灣有關的段落](/articles/anthropic-threat-report-taiwan/)。端傳媒的記者也來訪問我們，在〈[監控、殺豬盤、非法蒸餾：如何理解 Anthropic 的 AI 濫用報告？](https://theinitium.com/20260917-international-anthropic-threat-intelligence-report/)〉裡，我們談到這份報告更像是案例分享，也談到一個更根本的問題，誰來監督掌握大量用戶資料的 AI 公司。

端傳媒也把這個題目做成了一集 [Podcast](https://podcasts.apple.com/tw/podcast/%E6%97%A2%E6%98%AF%E9%81%B8%E6%89%8B%E5%8F%88%E6%98%AF%E8%A3%81%E5%88%A4-%E8%A7%A3%E8%AE%80anthropic%E7%9A%84ai%E6%BF%AB%E7%94%A8%E5%A0%B1%E5%91%8A/id1572879315?i=1000793624248)。

## 有了正體中文的工具

有一套好工具，介面卻沒有自己讀得懂的語言，很多人就不會用。CryptPad 是少數連伺服器都看不到內容的線上協作工具，過去介面只有英文與簡體中文。社群從 2023 年底開始在上游翻譯，花了兩年半，CryptPad 2026.5.0 終於內建正體中文（見 [CryptPad 2026.5.0 上線](/updates/2026/05/2026-cryptpad-zh-hant/)）。

<figure markdown="span">
    <a href="https://cryptpad.anoni.net/" target="_blank">
        <img src="https://assets.anoni.net/docs/cryptpad-drive-zh-hant.png"
            alt="CryptPad Drive 首頁切換為正體中文後的介面，左側為檔案分類，頂端的新增按鈕列出 Rich Text、文件、試算表、簡報、看板、白板、繪圖、表單、行事曆等應用" class="shot">
    </a>
    <figcaption>社群自架的 cryptpad.anoni.net，介面切換成正體中文的 Drive 首頁。</figcaption>
</figure>

現在打開 Tor Browser、Tails 或 OONI Probe，介面也多半已經是正體中文，由各地的譯者一起完成。我們也寫了一套小工具，在這些翻譯平台上同步字串、套用統一的術語表，並檢查漏掉的變數與壞掉的連結。

還沒補上的地方也不少，OONI Run 與 OONI 檢測清單編輯器還沒有正體中文，Tails 網站的文件也只翻了一成多。

## 我們自己犯的翻譯錯誤

這一年我們也翻譯了 [InterSecLab](https://interseclab.org/) 的報告，記錄中國的審查技術如何賣到其他國家。5 月的 [MADLink](/library/interseclab-madlink/) 寫到台灣上市公司凌華科技的設備出現在其中，7 月我們與台灣人權促進會、InterSecLab 一起辦了分享會，討論台灣企業在出口管制上的灰色地帶（見台權會的[側記](https://www.tahr.org.tw/news/20260814/)）。

10 月，我們回頭重新對照 2025 年釋出的[網路政變](/library/interseclab-network-coup/)譯文，才發現自己漏譯、誤譯了幾處會影響判斷的內容。讀舊版的人可能以為 Tor 已經被攻破，也不知道沒有加密的連線連密碼都會被攔截。

其中一處誤譯，就跟我們營運的 WebTunnel 有關，報告寫的是與 Geedge 關係密切的實驗室在研究如何封鎖 WebTunnel，舊譯文卻寫成研究證明 WebTunnel 有效。錯是我們自己犯的，所以八章全部重新翻譯，更正的地方也全部寫了出來（見網路政變導讀頁的[譯文的修訂](/library/interseclab-network-coup/#譯文的修訂)）。

<figure markdown="span">
    <a href="/library/interseclab-network-coup/" target="_blank">
        <img src="https://assets.anoni.net/the-internet-coup/The-Internet-Coup-InterSecLab-2048x986.png"
            alt="InterSecLab〈The Internet Coup〉報告封面" class="shot">
    </a>
    <figcaption>InterSecLab〈網路政變〉報告，八章在 2026 年 10 月全部重新翻譯。</figcaption>
</figure>

## 還沒有答案的匿名支付

一筆轉帳的時間、金額與收款人，幾乎能還原一個人的人際關係與活動範圍，現金又很難用在跨境、線上付款與組織收捐款。

匿名支付是我們 2026 年的三大主題之一，1 月在 [g0v 黑客松](/updates/2026/01/g0v-hackath71n/)提案討論，8 月與 [ETHTaipei](https://ethtaipei.org/) 在 [COSCUP](/events/coscup-2026/) 合辦匿名支付場次，9 月在 [Global Gathering 2026](/events/gg2026/) 以它為攤位主題。坦白說，這一年沒有大的突破，卻有很多人因為匿名支付認識我們，也讓我們確定它是很需要、也很困難的題目。

<figure markdown="span">
    <img src="https://assets.anoni.net/event/anoni-net-eth-taipei.webp"
        alt="插畫，一群人在戶外互相遞出硬幣與信封，其中幾位畫成半透明的剪影，硬幣沿著虛線在人與人之間跳躍，右上角有淡淡的以太坊菱形標誌" class="shot">
    <figcaption>社群與 ETHTaipei 合作匿名支付議程時繪製的插畫，也是 COSCUP 2026 議程軌的主視覺。</figcaption>
</figure>

研究的過程裡，我們一再碰到一個多數人沒聽過名字的國際組織。在銀行開戶要說明往來的目的、臨櫃提領大筆現金要留下身分資料、在交易所轉出虛擬資產要填寫收款人的資料，這些規定背後，有一部分來自防制洗錢金融行動工作組織（FATF）。

它沒有立法權，建議也沒有條約的效力，各國的洗錢防制法規卻多半依循它的建議。公民團體的帳戶被關閉、匯往災區的捐款被退回，部分原因也出在它公布的名單。

匿名支付或許還要更久才會有答案，我們想先回到原點，從規則的源頭慢慢找出關鍵的線索。

11 月我們開始寫 FATF 系列，先從大家在台灣的銀行櫃檯被問到的問題寫起（[台灣洗錢防制的起源與監理現況](/join/payments-research/fatf/taiwan/)），再延伸到 FATF 本身（[FATF，制定防制洗錢國際標準的組織](/join/payments-research/fatf/)）。接下來還會寫虛擬資產交易所上的規定、支付隱私的代價，以及 2030 年評鑑前公民團體能做的事。

這一年文件站也整理了一篇給倡議組織的[匿名捐款管道](/join/payments-research/nonprofit-donation/)，我們還追蹤了台灣的《[虛擬資產服務法](/join/payments-research/vasp/)》到 6 月 30 日三讀（研究的全貌見[匿名支付研究專題](/join/payments-research/)）。2027 年我們會繼續做下去。

## COSCUP 兩天的議程軌

2025 年 8 月的[匿名網路工作坊](/events/workshop-2025/)，有一群夥伴陪我們擔任工作人員與培訓小幫手。一年後的 COSCUP，這些夥伴站上了社群議程軌的舞台，把自己這一年投入的題目分享給更多人，台灣人權促進會與 ETHTaipei 的講者也一起加入。看著當時一起籌備工作坊的夥伴走到台前，是我這一年很開心的一件事。

提到隱私，很多人想到的是密碼與手機的設定，這兩天的選題，讓隱私多了好幾個面向。

第一天上午從威脅模型與 metadata 談起，就算通話內容沒有被監聽，誰在什麼時間聯繫了誰，往往就足以讓消息來源曝光。第二天有人帶大家看家裡的路由器還能做哪些設定，有人拆解瀏覽器如何靠指紋追蹤你，也有人用寄明信片比喻，說明連線的路上有哪些角色能偷看或竄改內容。

隱私的問題也不只在自己的裝置上，台權會的講者談健保資料庫案之後，民眾如何申請停止利用權，「隱私指南 2026」那一場談到 NGO 與媒體面對法律調取資料時要準備什麼。

第一天下午與 ETHTaipei 合辦的匿名支付場，從匿名的資格驗證、用零知識證明搭配自然人憑證證明身分，談到如何在鏈上收款而不留下能串起來的紀錄，最後還有一場實作工作坊。

兩天下來，隱私從手機裡的設定，延伸到家裡的網路、學校的機房、健保資料庫與銀行開戶。謝謝兩天站上舞台的每一位講者，讓來參加的朋友帶走了好幾種看待隱私的角度。講者提供的 11 份簡報與 1 段錄影，都附在 [COSCUP 2026 匿名網路社群議程軌](/events/coscup-2026/)的頁面上。

## 謝謝一起投入的夥伴

這一年的文件站、觀測工具、Vessel 與隱私推理遊戲，都是好幾位夥伴一起寫的，每個專案在 GitHub 上都留下了他們修改的紀錄，謝謝每一位。

謝謝 g0v 黑客松讓匿名支付有了第一次公開討論，也謝謝 ETHTaipei 一起合辦 COSCUP 的匿名支付場次，讓更多人開始認識這個題目。

謝謝台灣人權促進會與 InterSecLab 一起辦[分享會](https://www.tahr.org.tw/event/20260618/)，台灣企業在出口管制上的灰色地帶，有了公開討論的場合。

謝謝台灣新聞記者協會在[台灣媒體戰時應變計畫](https://www.journalistrights.org.tw/focus/%E6%89%93%E9%80%A0%E6%88%B0%E6%99%82%E7%A4%BE%E6%9C%83%E9%9F%8C%E6%80%A7-%E5%8F%B0%E7%81%A3%E6%96%B0%E8%81%9E%E8%A8%98%E8%80%85%E5%8D%94%E6%9C%83%E5%95%9F%E5%8B%95%E7%82%BA%E6%9C%9F%E4%B8%80%E5%B9%B4/)的[媒體韌性工作坊](https://www.accupass.com/event/2609030628141556419953)，邀請我們分享記者與消息來源的數位安全，也謝謝在田間學邀請我們主講[數位安全課](https://tian-jian.org/tj-field-school/event/digital-privacy/)。謝謝端傳媒的訪問，把 AI 公司由誰監督的問題帶給更多讀者。

謝謝臺師大資工系的教授與教職員，讓台灣第一個校園的 Tor 中繼得以上線，謝謝 NZ 把這段經驗整理成[範本](/join/relay-on-campus/)，也謝謝 Tor Project 刊出這篇[訪談](https://blog.torproject.org/setting-up-tor-university-relay-taiwan/)。

謝謝 Greenhost 協助 Vessel 開通台北機房，也謝謝 [`citizenlab/test-lists`](https://github.com/citizenlab/test-lists) 的維護者，合併了我們補進的台灣網站。

## 寫在最後

回頭看，攤位上聽到的斷線經驗、玩家說案件太簡單、讀者問付款紀錄會不會洩漏身分，這一年做的許多事都是從這些回饋開始的。也還有很多沒做好的地方，Gears 還沒正式發布，匿名支付還沒有答案，翻譯也會出錯。

2027 年想做的事，我們會另外寫一篇跟大家分享，[訂閱電子報](/contact/)就能收到。正式發布之前，[討論稿](https://github.com/anoni-net/www/issues/121)先公開收集意見到 1 月底，也可以填寫[年末意見問卷](https://form.anoni.net/s/cmxr5kv28000901nxw4h7ags4?from=review)，不需要帳號。新聞導讀每天更新，觀測季報每三個月一期。

如果你只有五分鐘，歡迎[寫信或到 Matrix](/contact/) 告訴我們，你或身邊的人最近遇過哪些網路或隱私上的困擾。

想投入更多的話，翻譯、架設橋接或校園的 Tor 中繼、投稿新聞導讀的專欄，都是可以開始的地方。如果你代表團體，想一起辦工作坊、做研究，或把在地的資料送到上游，也歡迎跟我們聯絡。

謝謝你讀到最後，也謝謝你這一年的陪伴。接下來的 2027 年，也請多多指教。

Toomore（匿名網路社群 anoni.net）
