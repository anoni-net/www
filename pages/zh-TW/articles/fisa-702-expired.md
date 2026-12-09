---
title: FISA 702 條款的暫時到期與台灣使用者
description: FISA Section 702 讓美國情報機構不需令狀就能蒐集境外人士的通訊，2013 年史諾登揭露的 PRISM 與 Upstream 都以它為法源，2026 年 6 月 12 日暫時到期。本文整理這項授權的範圍、與史諾登事件的關聯、EFF 視為勝利的理由，以及台灣使用者作為境外監控合法對象的處境。
date: 2026-07-23
---

!!! info ""

    本文編譯自 EFF Deeplinks 的 [Victory! 702 has Expired!](https://www.eff.org/deeplinks/2026/06/victory-702-has-expired)（India McKinney，2026-06-12）。Section 702 的背景、與史諾登事件的關聯，以及「台灣讀者的處境」一節由 anoni.net 補充。

<figure markdown="span">
    <a href="https://assets.anoni.net/blog/2026-victory-702-has-expired.png" target="_blank">
        <img src="https://assets.anoni.net/blog/2026-victory-702-has-expired.png"
            alt="EFF 的 NSA eagle 圖，把 NSA 標誌改畫成一隻老鷹用爪子接上電信線路，象徵無令狀的大規模監控" class="shot">
    </a>
    <figcaption markdown="span">圖片為 EFF 設計師 Hugh D'Andrade 繪製的「NSA eagle」，把 NSA 標誌改畫成老鷹用爪子接上電信線路，象徵無令狀的大規模監控。出自 [EFF 的 NSA 監控專題](https://www.eff.org/nsa-spying)，授權為 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)[^img]。</figcaption>
</figure>

你寄一封信到 Gmail、用 iMessage 跟在美國的朋友聊天、用 WhatsApp 聯絡海外的家人，這些通訊只要有一端落在美國的服務或網路上，原本就可能被美國情報機構在不需令狀的情況下蒐集。提供授權的法律叫 FISA Section 702（《外國情報監控法》第 702 條）。2026 年 6 月 12 日午夜，該授權在美國國會的僵局中到期[^1]。

EFF（電子前線基金會）把 702 到期稱為一場勝利。702 的授權範圍、它與 2013 年史諾登（Edward Snowden）揭露的監控計畫的關係，以及台灣使用者為什麼長期就是這套監控的合法對象，決定了「暫時失效」對台灣讀者有多少意義。

## Section 702 是什麼

Section 702 由美國 2008 年的《FISA Amendments Act》（外國情報監控法修正案）設立[^3]。它允許美國情報機構在認定某位境外人士握有外國情報價值時，不經個別令狀就蒐集這個人的通訊，包含電子郵件、訊息與通話。

關鍵在「境外人士」這四個字，702 的設計對象是美國境外的所有人，所以美國境外的每一個人，包含台灣使用者，在法律上原本就是合法的蒐集目標。美國公民受美國憲法第四修正案保護，需要令狀，境外人士沒有同一層保護。

實務上，702 還會大量「附帶蒐集」（incidental collection）到美國人的通訊。只要美國人跟被鎖定的境外目標有來往，他的郵件、訊息、通話就會一併被收進資料庫，後面的爭議就從這裡開始。

702 授權之下有兩種具體的蒐集方式，名字許多人聽過：

- **下游蒐集（Downstream，舊稱 PRISM）**：政府要求 Google、Microsoft、Apple、Facebook、Yahoo 等科技公司，交出符合條件的使用者通訊[^2]。
- **上游蒐集（Upstream）**：NSA（國家安全局）直接從網際網路骨幹的纜線與交換器上擷取流量[^2]。

PRISM 與 Upstream 是 702 這條法律授權底下實際運作的兩個計畫。

## 跟史諾登事件的關聯

史諾登在 2013 年揭露的監控計畫，法律基礎正是 Section 702。當年 6 月，這位前 NSA 約聘人員把一批內部簡報交給記者，PRISM 與 Upstream 兩個名字就是從那批文件流入公眾視野的[^2]。全世界第一次看到「原來美國可以這樣蒐集全球的網路通訊」，看到的就是 702 在運作的樣子。

史諾登揭露的是「如何蒐集」，Section 702 則是「憑什麼能蒐集」的法律授權。

從立法到暫時失效，這套授權的幾個主要時間點：

- `2008` 年：《FISA Amendments Act》通過，設立 Section 702，讓原本游走在灰色地帶的無令狀蒐集有了明文授權。
- `2013` 年：史諾登揭露 PRISM 與 Upstream，702 第一次成為全球公共議題，各國才意識到自己是這套蒐集的對象。
- 之後十多年：702 經 `2012`、`2017`、`2024` 多次重新授權，每一次都伴隨改革派與情報機構的拉鋸，EFF 等團體持續要求加上令狀門檻。`2024` 年的 RISAA 把授權延到 `2026` 年 4 月，之後再以臨時延長延續到 6 月。
- `2026` 年 6 月 12 日：在一場國會僵局中暫時到期。

史諾登當年揭露的計畫，過了十三年，它的法律授權第一次出現空窗。

## 爭議核心的後門搜尋

702 名義上鎖定境外人士，真正在美國國內引發憲法爭議的是後門搜尋（backdoor searches），官方稱為「美國人查詢」（US person queries）。

702 蒐集進來的龐大通訊資料庫裡，因為附帶蒐集而塞滿了美國人的通訊。FBI（美國聯邦調查局）、CIA（中央情報局）、NSA 之後可以用美國人的姓名、電子郵件、電話等識別碼去查詢資料庫，不需要另外申請令狀，等於繞過第四修正案對美國人的保護，從後門取得資料。

後門搜尋的規模與違規紀錄：

- FBI 在 `2019` 到 `2022` 年間，對美國人做了將近 `500` 萬次查詢，這些查詢程序上多屬合法，爭議在於大多缺乏個案的合理說明[^4]。
- 政府在 `2022` 年 3 月通報，光是對 Section 702 資料庫的搜尋，就有超過 `278,000` 次不符規定[^4]。
- 2024 年國會通過《Reforming Intelligence and Securing America Act》（RISAA，情報改革與保障美國法），加了一些改革，但沒有解決無令狀查詢這個根本問題。到 `2024` 年 8 月，已經有報導指出 FBI 用了一個查詢工具繞過 RISAA 的限制[^4]。

EFF 長期主張，FBI 要查詢美國人在 702 之下被蒐集的通訊，應該先取得令狀。如果做不到這個門檻，那就讓整個方案到期，不要再續[^1]。

## 2026 年 6 月的到期經過

702 這次到期，導火線跟一樁人事任命有關。川普提名 Bill Pulte（時任聯邦住房金融局局長）暫代國家情報總監（DNI），接替宣布請辭的 Tulsi Gabbard[^1][^5]。DNI 監督的正是執行 702 的情報機構，把位子交給一位沒有情報資歷、又曾以房貸詐欺名義追查川普政敵的人選，讓參議院民主黨不願在此時放行。他們以 Pulte 缺乏情報、軍事與國會經歷為由，拒絕推進自家版本的重新授權法案，眾議院則否決了短期續延[^1][^5]。國會幾次靠臨時延長把期限往後推，最後在 6 月 12 日午夜停在到期[^1]。

到期不等於監控當天就停。依現有報導，外國情報監控法院（FISC）對既有方案的重新認證效力延續到 2027 年 3 月，為這段期間的蒐集留下法律依據。有法律專家直言「702 不會就此停擺（go dark），那是迷思」[^5]。這次到期更接近法律與政治上的轉折點，監控並沒有在當天停止。

## EFF 視暫時失效為勝利的理由

EFF 的文章寫到，這套權力的濫用風險從來不繫於某一個人或某一屆政府。如果國會擔心的是「某個人可能取得美國人的敏感資訊」，負責任的做法是強化制度層面的透明、究責與監督機制，換掉某個人選解決不了問題[^1]。

2026 年一整年，國會兩黨對改革的胃口都在變大，愈來愈多人反對在沒有令狀門檻的前提下重新授權 702[^1]。一條運作了十多年、史諾登揭露過、改革多次受阻的監控授權，能走到暫時失效這一步，顯示持續倡議有實際的效果。

## 台灣讀者的處境

702 的失效對美國的倡議者是一場勝利，對台灣讀者能保護到的範圍卻很有限。702 這幾年的爭議重點是保護美國人，後門搜尋爭的是美國人受第四修正案保護、卻被繞過去查。台灣人本來就不在第四修正案的保護範圍內，要查詢台灣人在 702 之下被蒐集的通訊，美國政府走的本來就是正門。

### 境外人士的合法蒐集

很多人因為台美關係友好，覺得被美國蒐集總比被別人蒐集好，因此對 702 無感。隱私防護要防的是對方的能力，當下的善意隨時會變。一個機構今天友好，它握有的蒐集能力也不會因此縮減，蒐集的對象與用途則會隨政治情勢改變。把任何握有大規模蒐集能力的行為者放進同一套[威脅模型](docs:basics/threat-model/)，比依賴「現在是盟友」可靠。

就算 702 真的消失，蒐集境外人士的手段也不只這一條。NSA 海外訊號情報的主要法源是第 12333 號行政命令（Executive Order 12333，EO 12333，1981 年簽署），它沒有 FISC 的司法監督，國會監督也有限，而且完全不受 702 到期影響[^6]。對台灣人這類境外人士的蒐集，702 在不在都能繼續。所以 702 到期對台灣讀者該慶祝的成分有限，隱私還是需仰賴自己用加密守住，不能寄望某一條法律。

### 端對端加密與 Tor 的防護

台灣社會大量依賴美國的雲端與通訊服務，Google Workspace、Microsoft 365、iCloud、AWS、Meta 旗下的 WhatsApp 與 Instagram 都在其中。很多人以為資料放在台灣機房就安全，但只要服務商總部在美國，美國的 CLOUD Act（2018 年通過）就能要求它交出所掌控的資料，伺服器放哪裡不影響[^7]。歐盟為了同樣的問題跟美國周旋多年、打過好幾輪官司，台灣連對等的資料保護協定都沒有，處境更被動。真正有效的防線是端對端加密（E2EE），金鑰不在服務商手上，就算資料被交出、或在傳輸途中被擷取，沒有金鑰也讀不到內容，附帶蒐集與後門搜尋都無法取得通訊內容。

端對端加密保護的是通訊內容，Tor 進一步遮住連線本身。Upstream 從網路骨幹擷取流量，取得的是你連去哪、跟誰往來這類連線資訊。台灣是海島，對外連線高度依賴國際海纜[^8]，通往美西、美東的跨太平洋纜線是重要幹道之一，連線只要目的地或路由經過美國骨幹，封包就落在 Upstream 的擷取範圍內。Tor 把流量加密後經多個中繼轉送，骨幹上只看得到一段加密的 Tor 流量，業者那邊也對不出真正的使用者，等於打斷 PRISM 與 Upstream 所仰賴的連線對應關係。Tor 能擋下這種大規模被動蒐集，但無法防範針對個人的主動入侵，例如利用瀏覽器漏洞去匿名化。史諾登揭露的 NSA「Tor Stinks」簡報裡也寫著，NSA 只能去匿名化一小部分使用者[^9]。運作原理見[什麼是 Tor](docs:tools/what-is-tor/)。

### 風險較高的角色與社群的做法

需要跟海外編輯室、國際組織、消息來源往來的記者與公民團體，跨境通訊本來就多，被附帶蒐集的機率比一般人高。這些角色適合拉高防護等級，敏感協作走 Tor，也不要把消息來源名單放在美國企業的雲端（延伸的角色指南見[記者保護消息來源](docs:scenarios/journalist/)與[社運行動者的數位準備](docs:scenarios/activist/)）。702 到期當天蒐集照常進行，EO 12333 也不受影響，所以匿名網路社群 anoni.net 把力氣放在去中心、自架與加密這些可以自行掌握的能力上。同樣的令狀門檻問題在台灣也有自己的版本，通訊保障及監察法、科技偵查相關立法都有類似的爭議（相關討論見[台灣個資法 2025 修法](/join/privacy-guide/pdpa/)與[揭弊者保護法的技術觀察](/join/privacy-guide/whistleblower/)）。

702 暫時失效不會讓監控立刻消失，跨境通訊的隱私風險也不會因此歸零。對每一個身在美國境外的人，真正要盯緊的是授權監控的法律結構，先確認自己在這套結構裡的位置。今天就能做的第一步，是把日常聯絡換成預設端對端加密的工具，敏感的對外連線走 Tor。

## 相關閱讀

- [端對端加密的保護範圍](docs:basics/e2ee/)：為什麼加密過的內容就算被擷取也讀不到
- [什麼是 Tor](docs:tools/what-is-tor/)：多重中繼轉送如何打斷大規模被動蒐集所仰賴的連線對應
- [匿名通訊工具比較](docs:tools/messaging-comparison/)：哪些通訊工具預設端對端加密、各自的取捨
- [Metadata 是什麼，為什麼重要](docs:basics/metadata/)：就算讀不到內容，「誰跟誰、何時何地」本身就足以下決定
- [威脅模型如何建立](docs:basics/threat-model/)：把國家級監控放進自己的威脅模型
- [台灣個資法 2025 修法](/join/privacy-guide/pdpa/)：在地的資料保護制度脈絡


[^1]: [Victory! 702 has Expired!](https://www.eff.org/deeplinks/2026/06/victory-702-has-expired) - EFF Deeplinks（作者 India McKinney，2026-06-12）
[^2]: [Upstream vs. PRISM](https://www.eff.org/pages/upstream-prism) - EFF（說明 702 之下 Upstream 與 PRISM 兩種蒐集方式，及其與 2013 年史諾登揭露的關係）
[^3]: [The 702 Ultimatum: Warrant Requirement or Bust](https://www.eff.org/deeplinks/2026/06/702-ultimatum-warrant-requirement-or-bust) - EFF Deeplinks（EFF 對本次到期前的主張：加上令狀門檻，否則就讓它到期）
[^4]: [Section 702 of the Foreign Intelligence Surveillance Act, Explained](https://www.brennancenter.org/our-work/research-reports/section-702-foreign-intelligence-surveillance-act) - Brennan Center for Justice（backdoor searches 次數、違規通報、RISAA 2024 背景）
[^5]: [A key spy authority, Section 702, expired due to inaction in Congress. Here's what happens next.](https://www.cbsnews.com/news/fisa-section-702-expiring-congress-what-that-means/) - CBS News（到期時間線、Pulte 任命、既有認證延續至 2027 年 3 月）
[^6]: [Foreign Intelligence Surveillance (FISA Section 702, Executive Order 12333, and Section 215 of the Patriot Act)：A Resource Page](https://www.brennancenter.org/our-work/research-reports/foreign-intelligence-surveillance-fisa-section-702-executive-order-12333) - Brennan Center for Justice（EO 12333 為 NSA 海外監控的主要法源，無 FISC 司法監督，不受 702 到期影響）
[^7]: [Cross-Border Data Sharing Under the CLOUD Act](https://www.congress.gov/crs-product/R45173) - Congressional Research Service（CLOUD Act 可要求美國服務商交出其掌控的資料，與伺服器所在地無關）
[^8]: [海底電纜：藏在台灣深海的網路護國神山](https://www.bnext.com.tw/article/60585/taiwan-submarine-cable) - 數位時代（台灣國際海纜主幹道走向）
[^9]: [NSA and GCHQ target Tor network that protects anonymity of web users](https://www.schneier.com/essays/archives/2013/10/nsa_and_gchq_target.html) - Bruce Schneier（原載 The Guardian，說明 Tor Stinks 與 EgotisticalGiraffe 文件內容）
[^img]: 題圖 [NSA-eagle-2_0.png](https://www.eff.org/files/banner_library/NSA-eagle-2_0.png)，出自 [EFF 的 NSA 監控專題](https://www.eff.org/nsa-spying)，作者為 EFF 設計師 Hugh D'Andrade，授權 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。
