---
title: 自我技能評估表
description: 評估自己對 Tor、Tails、OONI 的理解程度，搭配學習路徑指引。給剛接觸匿名網路、想加入社群協作的正體中文使用者參考。
---

量表用來確認你對 Tor、Tails、OONI 熟悉到什麼程度。Tor 是匿名上網的基礎，Tails 是給安全需求更高的情境用的作業系統，OONI 用來觀測網路審查。三個工具不必都評估，挑跟你想參與的主題相關的即可。每個分級下都有「從這裡開始」，列了對應的入門文章，讀完就能往上一級走。

!!! info "如何使用評估表"

    | 層級 | 你能做到的事 | 適合對象 |
    |------|------------|---------|
    | **認識** | 閱讀文件、理解概念 | 任何想了解網路自由議題的人 |
    | **實作** | 安裝工具並在日常使用 | 記者、公民社會工作者、任何需要保護通訊安全的人 |
    | **貢獻** | 技術建置、資料分析、社群參與 | 具備基本命令列操作或資料分析能力的開源社群成員 |

<figure markdown="span">
    <img class="diagram-tall" src="https://assets.anoni.net/diagrams/skill-level-matrix-v4.zh-TW.svg"
        alt="三欄三列的對照表。三欄是 Tor、Tails、OONI，三列是認識、實作、貢獻三個層級。認識層適合任何想了解的人，在 Tor 是說得出洋蔥路由與三層中繼，在 Tails 是說得出跟一般作業系統差在哪，在 OONI 是說得出它在測什麼。實作層適合記者與公民社會工作者，在 Tor 是裝好瀏覽器並會用橋接，在 Tails 是做出開機隨身碟並從 USB 進系統，在 OONI 是執行 Probe 產出檢測報告。貢獻層適合開源社群成員，在 Tor 是架 Relay、Bridge 或 WebTunnel，在 Tails 是備份 Persistent Storage 與用 GnuPG 管理金鑰，在 OONI 是用命令列執行指定測試、整理觀測名單與分析原始資料。三欄各自獨立，不必依序點滿。">
    <figcaption>同一個層級在三個工具上的意思。三欄各自獨立，挑跟你想參與的主題相關的欄位，從目前所在的格子往上走。每一格在頁面上都有對應的自我評估清單，還沒到的話，該級的「從這裡開始」列了要補的文章。</figcaption>
</figure>

下面三節各自展開一個工具的三個層級。同樣是「貢獻」，在 Tor 是架設中繼，在 Tails 是管理金鑰與持久性加密磁區，在 OONI 是命令列測試與資料分析。

## Tor 技能分級

=== "認識"

    **自我評估**（勾選你已能做到的項目）：

    - [ ] 我能夠說明 Tor 的運作原理（洋蔥路由、三層中繼節點）。
    - [ ] 我能夠解釋網路自由為何重要，以及匿名網路的用途。
    - [ ] 我能夠描述自己所在地區的網路自由現況。
    - [ ] 我能夠說明不同地區在網路自由上的差異，並舉出具體事例。

    ??? tip "還沒到這個程度？從這裡開始"
        1. 閱讀「[什麼是 Tor？](docs:tools/what-is-tor/)」（約 5–10 分鐘）
        2. 閱讀「[什麼是匿名網路？](docs:tools/what-is-anonymity-network/)」
        3. 閱讀「[網路自由為什麼重要？](docs:basics/internet-freedom/)」
        4. 完成後回來勾選清單，確認自己的理解。

    !!! abstract "參考說明"

        ??? question "Tor 的運作原理"

            可以先從「[什麼是 Tor？](docs:tools/what-is-tor/)」章節開始了解。

            Tor 是「洋蔥路由（The Onion Router）」的縮寫，網路連線會隨機經過三台中繼節點，再連到目的地。「Tor 瀏覽器」是 Tor Project 以開源的 Firefox ESR 為基礎開發的瀏覽器，也可以開啟 `.onion` 結尾的網站。

            <i data-icon="octicons-question-24"></i> **補充說明**

            1. **Tor 的背景**：Tor 最初由美國海軍研究實驗室開發，用來保護政府的通訊，後來開放給大眾使用，支持言論自由與隱私保護。
            2. **運作方式**：Tor 把你的網路流量加密，隨機經過多個中繼節點轉送，旁人難以追查流量的來源。
            3. **隱私與安全**：網路業者與監控者只看得到你連上 Tor，看不到你瀏覽的網站。Tor 也能繞過地理封鎖與網路審查。
            4. **限制**：速度通常比一般連線慢。使用者自己透露身分資訊（例如登入帳號）時，仍可能被認出。
            5. **法律考量**：部分國家或地區限制使用 Tor，使用前先了解當地的規定。

        ??? question "網路自由為何重要？匿名網路是什麼？"

            可以先從「[網路自由為什麼重要？](docs:basics/internet-freedom/)」章節開始了解。

            <i data-icon="octicons-question-24"></i> **補充說明**

            1. **網路自由的重要性**：網路自由涉及言論自由、資訊流通與隱私權。網路自由的地方，人們可以交流想法、取得資訊，不必擔心被封鎖或監控。在部分國家，政府會封鎖網站、限制社群媒體，甚至監控個人的網路流量。
            2. **匿名網路是什麼**：匿名網路讓使用者在隱藏身分的情況下瀏覽網路。匿名網路靠多層加密與路由技術（例如 Tor 的洋蔥路由），讓旁人難以追查流量的來源。
            3. **優點與風險**：匿名網路可以保護隱私、繞過網路審查，也有人拿來從事非法活動。使用之前，先了解匿名能保護到哪裡、保護不到哪裡。

        ??? question "你所在地區的網路自由現況如何？"

            網路自由的現況因地而異，可以從以下幾個角度來理解自己所在地區的狀況：

            <i data-icon="octicons-question-24"></i> **補充說明**

            1. **國際排名與報告**：「自由之家」（Freedom House）每年發布《網路自由》年度報告，評估各國的連網限制、內容管制與使用者權利保障，可以從這份報告開始看。
            2. **台灣的狀況**：台灣在多份國際評估裡的網路自由度名列前茅，民眾可以自由瀏覽大多數國際網站，也能公開表達不同的政治觀點，假消息與網路霸凌則是仍待處理的問題。
            3. **香港、馬來西亞的參照**：香港在《國家安全法》實施後，網路自由度下降。馬來西亞在政治敏感時期也封鎖過部分內容。從這兩個例子可以看到，網路自由的狀況可能在短時間內改變。

        ??? question "網路自由在不同地區的差異"

            不同地區的狀況差異很大，建議自行搜尋。以下是幾個起點：

            **關鍵字**

            1. **網路自由報告**：搜尋「Freedom House Internet Freedom Report」了解各國排名。
            2. **防火長城（Great Firewall）**：中國大陸的網路審查機制。
            3. **國家安全法（National Security Law）**：香港影響網路自由的法律。
            4. **網路中斷（Internet Shutdowns）**：與緬甸、伊朗等地相關的事件。
            5. **網路監控法規（Internet Surveillance Laws）**：各國的監控措施與影響。

            **值得關注的事件**

            1. **2021 年緬甸軍事政變**：對該國網路自由的衝擊。
            2. **新加坡防止網絡謠言法案（POFMA）**：假訊息法案的實施效果。
            3. **泰國街頭示威與王室批評**：政府對網路言論的壓制。
            4. **越南的內容封鎖措施**：具體的網路使用控制案例。

=== "實作"

    **自我評估**（勾選你已能做到的項目）：

    - [ ] 我能夠下載並安裝 Tor 瀏覽器。
    - [ ] 我能夠說明 Bridge、Snowflake、WebTunnel 各自的使用場景。
    - [ ] 我能夠判斷是否應搭配 VPN 使用 Tor，以及兩者的差異。
    - [ ] 我能夠透過直接連線與橋接兩種方式連上 Tor 網路，並已實際使用至少一週。
    - [ ] 我能夠切換目前的連線路徑（New Tor Circuit）。
    - [ ] 我能夠連線到 `.onion` 網域。

    ??? tip "還沒到這個程度？從這裡開始"
        1. 前往 [Tor Project 官方網站](https://www.torproject.org/zh-TW/download/) 下載 Tor 瀏覽器。
        2. 安裝後，用 Tor 瀏覽器日常上網至少一週，熟悉介面與特性。
        3. 試著連上社群的 `.onion` 網站，也試試透過橋接連線。

    !!! abstract "參考說明"

        ??? question "Tor 瀏覽器的連線方式"

            「[Tor 瀏覽器](https://www.torproject.org/zh-TW/download/)」是 Tor Project 以開源的 [Firefox ESR](https://www.mozilla.org/zh-TW/firefox/enterprise/)（長期支援版）為基礎開發的瀏覽器，也可以開啟 `.onion` 結尾的網站。[Brave](https://brave.com/zh-tw/) 與 [Mullvad](https://mullvad.net/zh-hant/browser) 瀏覽器也能開啟 `.onion` 網站。

            Tor 瀏覽器用起來跟一般瀏覽器相似，預設設定偏重隱私保護，也會阻擋廣告追蹤。連線到一般網站時，資料會隨機經過三台 Tor 中繼。連線到 `.onion` 網站時，流量不會離開 Tor 網路，你與網站各自經過三台中繼，在中間的會合點（rendezvous point）接上。

            <i data-icon="octicons-question-24"></i> **補充說明**

            1. **匿名瀏覽**：流量經過隨機選擇的中繼伺服器，層層加密，旁人難以追查來源。
            2. **規避審查**：網路業者只看得到你連到 Tor 的入口，看不到你要去的網站，因此難以針對特定網站過濾。
            3. **臨時使用設計**：關閉 Tor 瀏覽器後，瀏覽歷史、Cookies、登入資訊等臨時資料會自動清除。
            4. **開放原始碼**：Tor 的原始碼公開，開發人員與資安專家都可以檢視、回報與修正。

        ??? question "Tor 橋接（Bridge）類型：Bridge、Snowflake、WebTunnel"

            橋接（Bridge）是給 Tor 被封鎖的使用者用的入口，常見的類型有三種：

            1. **Bridge**：最基本的類型（通常是 obfs4）。橋接不列在公開的中繼清單裡，封鎖者難以全部找出來。使用者可以手動索取橋接位址來連上 Tor（取得方式見 [Tor Bridges](https://bridges.torproject.org/)）。
            2. **Snowflake**：由志工的瀏覽器或程式擔任臨時代理，透過 WebRTC 協定轉送到 Tor。代理數量多、位址一直變動，封鎖難度較高（安裝方式見 [Snowflake](https://snowflake.torproject.org/)）。
            3. **WebTunnel**：用 HTTPS 伺服器當入口，流量難以與一般 HTTPS 流量區分，適合封鎖手法更複雜的環境（架設方式見 [WebTunnel](https://community.torproject.org/relay/setup/webtunnel/)）。

        ??? question "各橋接類型的使用場景與時機"

            1. **Bridge**：適合只做基本封鎖的環境（例如某些學校、職場），可以應付大多數依 IP 位址的封鎖。
            2. **Snowflake**：在中國、伊朗這類使用深度封包檢測（DPI，逐筆分析連線、判斷要不要放行的技術）的環境，Snowflake 比較容易連上。
            3. **WebTunnel**：其他類型都無法連線時再試。WebTunnel 的流量外觀跟一般 HTTPS 網站相同，較難被辨識。

        ??? question "是否可以透過 VPN 連線 Tor？"

            VPN 與 Tor 可以搭配使用，連線順序有兩種：

            1. **Tor-over-VPN**：先連上 VPN，再從 VPN 連到 Tor，是比較常見的做法。網路業者只看得到你連到 VPN，看不到你在使用 Tor，VPN 也能繞過對 Tor 入口的封鎖。代價是 VPN 業者會知道你在使用 Tor。
            2. **VPN-over-Tor**：先連上 Tor，再透過 Tor 使用 VPN。這種設定較少見，需要 VPN 業者允許從 Tor 連線，對隱藏 IP 位址也不一定有額外的幫助。

        ??? question "安裝 Tor 瀏覽器並實際使用至少一週"

            1. 前往 [Tor Project 官方網站](https://www.torproject.org/zh-TW/)，下載適用於你的作業系統的 Tor 瀏覽器。
            2. 下載後依指示安裝並啟動。
            3. 接下來一週，日常上網都用 Tor 瀏覽器，熟悉介面與特性，也記下哪些網站打不開、變慢或要求額外驗證。

        ??? question "透過直接連線與橋接方式連線到 Tor 網路"

            1. 啟動 Tor 瀏覽器時會先出現連線畫面，按「連線」就會直接連上 Tor 網路。
            2. 連上之後輸入網址即可瀏覽。直接連線適合沒有封鎖 Tor 的地區。
            3. 點網址列左側第一個圖示（Tor Circuit，類似 <i data-icon="map-marker-path"></i> 的圖示），可以查看目前的路徑與連線方式。
            4. 如果你的網路封鎖了 Tor，到「設定（Settings）」、「連線（Connection）」、「橋接（Bridges）」，選一種內建的橋接，或輸入從其他管道取得的橋接位址。

        ??? question "操作切換目前的連線路徑"

            1. 點網址列左側第一個圖示（Tor Circuit），查看目前的路徑與連線方式。
            2. 點最後一行「New Tor circuit for this site」，Tor 瀏覽器會為這個網站重新建立路徑。網站擋下目前的出口節點時，可以用這個方法換一條路徑，出口通常也會換到另一個國家。

        ??? question "連線至 .onion 網域"

            1. 用 Tor 瀏覽器開啟[文件站](https://anoni.net/docs/)，網址列右側會出現紫色按鈕「.onion available」，按下後就會轉到 `.onion` 網址。有這個按鈕，代表網站有提供自己的 `.onion` 位址。
            2. DuckDuckGo 也有 `.onion` 位址：<https://duckduckgogg42xjoc72x3sjasowoarfbgcmvfimaftt6twagswzczad.onion/>

=== "貢獻"

    **自我評估**（勾選你已能做到的項目）：

    - [ ] 我能夠清楚區分 Tor（洋蔥路由協定）、Onion 網路、Tor 瀏覽器三者各自所指的技術。
    - [ ] 我能夠使用 Snowflake 瀏覽器擴充套件建立 Tor 橋接。
    - [ ] 我能夠啟動 Tor 服務並透過 SOCKS v5 方式讓其他程式使用。
    - [ ] 我能夠在 [metrics.torproject.org](https://metrics.torproject.org) 查詢特定地區的中繼點狀態。
    - [ ] 我能夠建立並維護 Tor Relay 中繼點。
    - [ ] 我能夠建立 Tor Bridge 橋接點或 WebTunnel 中繼點。
    - [ ] 我能夠建立 `.onion` 網站。

    ??? tip "還沒到這個程度？從這裡開始"
        1. 先完成「實作」層的所有項目。
        2. 閱讀「[Tor Relay 架設指南](/join/setup-tor-relay/)」，了解中繼站的安裝與設定流程。
        3. 參考「[Tor 中繼節點觀測](/projects/pulse/)」，了解如何觀察中繼站的運作狀況。
        4. 參考「[Tor Snowflake](docs:tools/tor-snowflake/)」，了解如何透過瀏覽器或獨立程式提供 Snowflake 橋接。

    !!! abstract "參考說明"

        ??? question "Tor、Onion 網路、Tor 瀏覽器的區別"

            - **Tor（洋蔥路由協定）**：底層的匿名路由技術，透過多層加密與中繼節點傳遞流量，讓旁人難以追查流量的來源。
            - **Onion 網路**：以 `.onion` 結尾的洋蔥服務（onion service，舊稱隱藏服務），只能透過 Tor 連線。
            - **Tor 瀏覽器**：以 Firefox ESR 為基礎、內建 Tor 的瀏覽器，一般使用者不必另外設定就能連上 Tor 網路與 `.onion` 網站。

        ??? question "使用 Snowflake 瀏覽器擴充套件建立橋接"

            Snowflake 讓你用瀏覽器成為一個臨時的 Tor 橋接，協助受審查地區的使用者連線。

            1. 在 Chrome 或 Firefox 安裝 [Snowflake 擴充套件](https://snowflake.torproject.org/)。
            2. 安裝後會自動運作，擴充套件圖示上會顯示目前轉送的連線數量。
            3. 詳細說明見「[Tor Snowflake](docs:tools/tor-snowflake/)」。

        ??? question "啟動 Tor 服務並透過 SOCKS v5 方式連線"

            除了 Tor 瀏覽器之外，也可以在系統中直接安裝並啟動 Tor 服務，讓其他程式透過 SOCKS v5 使用 Tor 網路。

            1. 在 Debian/Ubuntu 安裝：`apt install tor`
            2. 預設 SOCKS v5 埠號為 `9050`。
            3. 在支援 SOCKS v5 代理的程式中，設定代理伺服器為 `127.0.0.1:9050` 即可使用 Tor 網路。
            4. 用 `curl --socks5-hostname 127.0.0.1:9050 https://check.torproject.org/api/ip` 確認是否已透過 Tor 連線。

        ??? question "在 metrics.torproject.org 查詢中繼點狀態"

            [Tor Metrics](https://metrics.torproject.org) 有 Tor 網路的各種統計資料，包括中繼點數量、頻寬使用與地區分布。

            1. 前往 [Relay Search](https://metrics.torproject.org/rs.html)，可依國家、名稱或 Fingerprint 搜尋中繼點。
            2. 以台灣為例，在搜尋框輸入 `country:tw`，就會列出目前在台灣運作的中繼站。
            3. 「[Tor 中繼節點觀測](/projects/pulse/)」有社群整理的視覺化觀測資料。

        ??? question "建立並維護 Tor Relay 中繼點"

            架設 Tor Relay 需要 Linux 的基本操作能力，以及一台有固定 IP 與穩定頻寬的伺服器。

            完整的安裝與設定步驟見「[Tor Relay 架設指南](/join/setup-tor-relay/)」，內容包括：

            - Middle Relay 的安裝與設定（`/etc/tor/torrc`）
            - Bridge 橋接點的建立
            - WebTunnel 中繼點的建立
            - 安裝後的維護注意事項

        ??? question "建立 .onion 網站"

            `.onion` 網站是只能透過 Tor 網路連上的洋蔥服務。建立時要在伺服器上設定 Tor，指定洋蔥服務要轉送到本機的哪個埠號。

            官方文件見 [Tor Project | Set up Your Onion Service](https://community.torproject.org/onion-services/setup/)。

## Tails 技能分級

=== "認識"

    **自我評估**（勾選你已能做到的項目）：

    - [ ] 我能夠說明 Tails 是什麼，以及它與一般作業系統的主要差異。
    - [ ] 我能夠說明 Tails 適合在什麼情境下使用，以及它的主要限制。
    - [ ] 我能夠解釋網路自由為何重要，以及匿名網路的用途。（與 Tor 認識層相同）
    - [ ] 我能夠描述自己所在地區的網路自由現況。（與 Tor 認識層相同）

    ??? tip "還沒到這個程度？從這裡開始"
        1. 閱讀「[什麼是 Tails？](docs:tools/what-is-tails/)」（約 5–10 分鐘）
        2. 「網路自由」與「匿名網路」的背景知識與 Tor 認識層相同，可先完成「[Tor 認識](#Tor-技能分級)」再回來繼續。
        3. 完成後回來勾選清單，確認自己的理解。

    !!! abstract "參考說明"

        ??? question "Tails 是什麼，以及它的運作原理"

            可以先從「[什麼是 Tails？](docs:tools/what-is-tails/)」章節開始了解。

            Tails 是以安全為設計核心的可攜式作業系統，從 USB 隨身碟開機後在記憶體中執行，關機後不在電腦上留下使用紀錄。所有對外的網路連線都經過 Tor。

        ??? question "網路自由為何重要？匿名網路是什麼？"

            背景知識與 Tor 認識層相同，請參考「[Tor 認識](#Tor-技能分級)」中的對應說明，以及「[網路自由為什麼重要？](docs:basics/internet-freedom/)」章節。

        ??? question "你所在地區的網路自由現況如何？"

            背景知識與 Tor 認識層相同，請參考「[Tor 認識](#Tor-技能分級)」中的對應說明。

=== "實作"

    **自我評估**（勾選你已能做到的項目）：

    - [ ] 我能夠製作 Tails 開機隨身碟，並從 USB 開機進入 Tails。
    - [ ] 我知道哪些 Mac 機型無法使用 Tails，原因為何。
    - [ ] 我了解 Tails 的主要使用情境與限制。
    - [ ] 我能夠建立持久性加密磁區（Persistent Storage）。
    - [ ] 我能夠設定 Bridge 橋接，調整 Tails 的 Tor 連線方式。
    - [ ] 我能夠使用 [OnionShare](docs:tools/onionshare/) 透過 Tor 網路分享檔案，並已實際使用 Tails 至少一週。

    ??? tip "還沒到這個程度？從這裡開始"
        1. 到 [Tails 官方網站](https://tails.net/) 下載 Tails 映像檔。
        2. 準備一個至少 8GB 的 USB 隨身碟，使用 [Balena Etcher](https://etcher.balena.io/) 製作開機碟。
        3. 照 [Tails 官方安裝指南](https://tails.net/install/index.en.html) 製作開機碟，並從 USB 開機。
        4. 用 Tails 日常操作一週，熟悉功能與設定。

    !!! abstract "參考說明"

        ??? question "如何製作 Tails 開機隨身碟"

            - **下載 Tails**：前往 [Tails 官方網站](https://tails.net/)，下載 Tails ISO 映像檔。
            - **準備工具**：需要一個至少 8GB 的 USB 隨身碟，以及 [Balena Etcher](https://etcher.balena.io/) 或 [Rufus](https://rufus.ie/zh_TW/) 等工具來製作開機碟。
            - **安裝與製作**：依你目前使用的作業系統，照[官網的製作流程](https://tails.net/install/index.en.html)操作。

        ??? question "設定電腦從 USB 隨身碟開機"

            - **進入 BIOS/UEFI 設定**：重新啟動電腦，開機時按下對應的按鍵（例如 F2、F12、Delete）進入 BIOS 或 UEFI 設定。
            - **調整開機順序**：把 USB 隨身碟調到開機順序的第一位，儲存後重新啟動，電腦就會從 USB 開機。

        ??? question "哪些 Mac 機型無法使用 Tails？"

            - **完全不支援**：搭載 Apple Silicon（M 系列晶片）的 Mac 無法執行 Tails，因為 Tails 只支援 x86-64 架構。
            - **可能受限**：較舊的 Intel Mac 若有 Apple T2 安全晶片，可能要先在「開機安全性工具程式」放寬安全啟動設定才能從 USB 開機，部分機型仍有已知問題。實際支援情形以 [Tails 官方系統需求](https://tails.net/doc/about/requirements/) 為準。

        ??? question "Tails 的使用情境與限制"

            - **使用情境**：Tails 適合需要高度隱私保護的人，例如記者、人權工作者，或任何想匿名上網的人。Tails 在記憶體中執行，關機後不會在電腦上留下資料。
            - **限制**：
                1. **硬體相容性**：部分較新的無線網卡沒有可用的驅動程式。
                2. **操作習慣**：Tails 以 Linux（Debian）與 GNOME 桌面環境為基礎，不熟悉 Linux 的人需要一段時間適應。
                3. **永久儲存**：Tails 預設不保留資料，持久性加密磁區以外的檔案關機後都會消失。
                4. **頻繁更新**：Tails 為了修補安全問題經常發布新版，要記得持續更新。

        ??? question "建立持久性加密磁區（Persistent Storage）"

            - 進入 Tails 後，依序選擇「Apps」、「Tails」、「Persistent Storage」。
            - 依指示設定持久性加密磁區。設定檔、電子郵件等個人資料可以存在這裡，內容會加密保存。
            - 之後重新啟動 Tails，在歡迎畫面輸入密碼即可解鎖這個磁區。

        ??? question "使用 Bridge 設定 Tails 的 Tor 連線"

            - 進入 Tails 後，會出現連線到 Tor 的設定畫面。
            - 如果你所在的網路封鎖了 Tor，選擇用橋接（Bridge）連線。
            - 可以選內建的橋接，或手動輸入已取得的橋接位址。

        ??? question "使用 OnionShare 分享檔案"

            - OnionShare 透過 Tor 網路分享檔案，完整介紹見 [OnionShare](docs:tools/onionshare/)。
            - 在 Tails 的「Apps」選單找到並啟動 OnionShare。
            - 用拖放或選取的方式，把要分享的檔案加進 OnionShare。
            - 開始分享後，OnionShare 會產生一個 `.onion` 網址。把網址交給信任的人，對方用 Tor 瀏覽器就能下載。

=== "貢獻"

    **自我評估**（勾選你已能做到的項目）：

    - [ ] 我能夠透過 Thunderbird 設定 Gmail 信箱的接收與傳送（IMAP 協定）。
    - [ ] 我能夠把 Tails 更新到最新版本。
    - [ ] 我理解 MAC 位址匿名化（MAC Address Anonymization）的作用。
    - [ ] 我能夠備份持久性加密磁區（Persistent Storage）到另一個 USB。
    - [ ] 我能夠使用 GNOME Secrets 管理密碼。
    - [ ] 我能夠使用 GnuPG 與 Kleopatra 建立加密金鑰並加密檔案。
    - [ ] 我能夠透過 Thunderbird 寄送加密郵件。

    ??? tip "還沒到這個程度？從這裡開始"
        1. 先完成「實作」層的所有項目。
        2. 在 Tails 啟動 Thunderbird，依提示設定 IMAP 帳號。
        3. 讀 [Tails 官方文件](https://tails.net/doc/index.en.html) 裡 GNOME Secrets 與 GnuPG 的操作說明。

    !!! abstract "參考說明"

        ??? question "透過 Thunderbird 設定 Gmail（IMAP 協定）"

            1. 在 Tails 中開啟 Thunderbird。
            2. 照設定精靈輸入 Gmail 帳號，選擇 IMAP 協定。
            3. Thunderbird 透過 Google 的 OAuth2 流程登入 Gmail，設定時會開啟瀏覽器視窗讓你授權。Google 官方說明[不建議使用應用程式密碼（App Password）](https://support.google.com/accounts/answer/185833)，Thunderbird 也用不到，只有用戶端不支援 OAuth2 時才需要退回這個做法。
            4. 設定完成後，收發郵件都會經過 Tor。

        ??? question "更新 Tails 到最新版本"

            - Tails 會自動檢查更新，連上網路後若有新版本，桌面會跳出通知。
            - 多數版本可以依提示自動更新。無法自動更新時要手動更新，需要另一支 Tails 隨身碟或另一台電腦。
            - 詳細步驟可參考 [Tails 官方更新說明](https://tails.net/doc/upgrade/index.en.html)。

        ??? question "MAC 位址匿名化（MAC Address Anonymization）"

            - MAC 位址是網路卡的硬體識別碼，同一個區域網路裡的其他裝置看得到。
            - Tails 預設啟用 MAC 位址匿名化，每次啟動都換一個隨機的 MAC 位址，在同一個 Wi-Fi 環境裡較難認出是你的裝置。
            - 如果網路要求固定的 MAC 位址才能連線（例如企業網路），可以在歡迎畫面暫時關閉這個功能。

        ??? question "備份持久性加密磁區"

            - Tails 可以把持久性加密磁區複製到另一支 Tails 隨身碟當備份。
            - 到「Apps」、「Tails」、「Tails Cloner」，依步驟複製，並勾選一併複製持久性加密磁區。
            - 建議定期備份，隨身碟損壞時資料才不會跟著遺失。

        ??? question "使用 GNOME Secrets 管理密碼"

            - GNOME Secrets 是 Tails 7.6 起取代 KeePassXC 的內建密碼管理工具，與 GNOME 桌面環境整合更緊密。
            - 啟動後建立新的密碼資料庫，設定一組主密碼。
            - 各帳號的密碼存在資料庫裡，之後只要記住主密碼。
            - GNOME Secrets 與 KeePassXC 使用相同的資料庫格式，原本的 KeePassXC 資料庫可以直接開啟。
            - 資料庫檔案存在持久性加密磁區，下次進入 Tails 才找得到。

        ??? question "使用 GnuPG 與 Kleopatra 建立加密金鑰並加密檔案"

            1. 在 Tails 開啟 Kleopatra（位於「Apps」、「Accessories」）。
            2. 建立一組新的 OpenPGP 金鑰對（包含公鑰與私鑰）。
            3. 公鑰可以交給別人，對方用它加密要給你的檔案或郵件。
            4. 私鑰存在持久性加密磁區。
            5. Kleopatra 可以加密或解密檔案，Thunderbird 可以寄送加密郵件。

        ??? question "透過 Thunderbird 寄送加密郵件"

            - 建好 OpenPGP 金鑰、設定好 Thunderbird 之後，可以試著寄一封加密郵件到社群的 `whisper@anoni.net`。
            - `whisper@anoni.net` 的公鑰在「[持續關注](/contact/)」頁面。
            - 在 Thunderbird 撰寫郵件，選擇加密後寄出，收件方用自己的私鑰解密。

## OONI 技能分級

=== "認識"

    **自我評估**（勾選你已能做到的項目）：

    - [ ] 我能夠說明 OONI 是什麼，以及它的用途。
    - [ ] 我能夠區分網路監視（surveillance）與網路審查（censorship）的差異。
    - [ ] 我能夠說明 OONI 的檢測運作方式。
    - [ ] 我能夠描述不同地區在網路監視與審查上的差異。

    ??? tip "還沒到這個程度？從這裡開始"
        1. 閱讀「[什麼是 OONI？](docs:tools/what-is-ooni/)」（約 5–10 分鐘）
        2. 閱讀「[網路自由為什麼重要？](docs:basics/internet-freedom/)」
        3. 完成後回來勾選清單，確認自己的理解。

    !!! abstract "參考說明"

        ??? question "OONI 是什麼"

            可以先從「[什麼是 OONI？](docs:tools/what-is-ooni/)」章節開始了解。

        ??? question "網路監視（surveillance）與網路審查（censorship）的差異"

            - **網路監視（surveillance）**：政府、組織或個人監看與記錄使用者的網路活動，例如電子郵件、搜尋紀錄、瀏覽的網站與通話，常用深度封包檢測這類技術取得流量內容。
            - **網路審查（censorship）**：限制使用者取得網路上的特定資訊，包括封鎖網站、過濾內容、禁止搜尋特定關鍵字。審查多半由政府執行，也可能來自企業或其他機構。

        ??? question "OONI 的檢測運作方式"

            - OONI 提供免費的開源工具 OONI Probe，使用者在自己的網路環境執行，檢測網路有沒有被審查。
            - OONI Probe 會連線到多個網站與服務，確認 [OONI 網站檢測清單](/join/ooni-test-list/)上的網站能否正常開啟。
            - 測試結果會匿名上傳到 OONI 的伺服器，公開在 [OONI Explorer](https://explorer.ooni.org/zh-Hant)，研究者與一般大眾都可以查詢。

        ??? question "不同地區在網路監視與審查上的差異"

            - **台灣**：網路環境相對自由，政府沒有大規模實施網路審查或監控。
            - **中國大陸**：實施嚴格的網路封鎖與審查，通稱「防火長城（Great Firewall）」，許多外國網站與服務都連不上。
            - **北韓**：一般民眾幾乎無法連上國際網路。
            - **俄羅斯、伊朗**：都有不同程度的網路監控與網站封鎖。
            - 延伸閱讀見「[網路自由為什麼重要？](docs:basics/internet-freedom/)」。

=== "實作"

    **自我評估**（勾選你已能做到的項目）：

    - [ ] 我能夠安裝並使用 OONI Probe 產生檢測報告。
    - [ ] 我能夠說明為何不建議在 VPN 下使用 OONI Probe 進行檢測。
    - [ ] 我了解 OONI Probe 在網路審查嚴格地區使用時的風險。
    - [ ] 我能夠說明 ASN（自治系統編號）代表什麼。
    - [ ] 我能夠在 OONI Explorer 整理特定國家近期的觀測資料。
    - [ ] 我能夠透過 OONI Explorer 比較不同國家的觀測資料。
    - [ ] 我能夠建立 OONI Run 檢測連結，並找到該連結的線上報告。

    ??? tip "還沒到這個程度？從這裡開始"
        1. 到 [OONI 官方網站](https://ooni.org/install/) 下載並安裝 OONI Probe。
        2. 執行一次完整的網站檢測，看看結果。
        3. 到 [OONI Explorer](https://explorer.ooni.org/zh-Hant) 找到你的測試結果。

    !!! abstract "參考說明"

        ??? question "安裝並使用 OONI Probe 產生檢測報告"

            - **安裝 OONI Probe**：透過 [OONI 官方網站](https://ooni.org/install/) 下載 OONI Probe 應用程式。
            - **使用 OONI Probe**：
                - 啟動後選擇測試類型，例如網站封鎖、即時通訊軟體的連線狀況，或中間盒（middlebox）的干擾。
                - 按下開始後，OONI Probe 會自動檢測並產生結果。
                - 結果會上傳到 OONI 的伺服器，在 OONI Explorer 可以看到更詳細的報告。

        ??? question "為何不建議在 VPN 下使用 OONI Probe？"

            - VPN 會改變流量的路徑與 IP 位址，OONI Probe 測到的會是 VPN 那一端的網路，而非你所在地的審查狀況。
            - 要測出本地網路的審查情形，檢測時要關閉 VPN。

        ??? question "使用 OONI Probe 時的風險"

            - 在網路審查較嚴格的地區，執行 OONI Probe 可能引起網路管理者的注意。使用前先了解當地的網路政策，衡量可能的風險。
            - OONI Probe 測試時會連到許多網站與服務，可能被網路監控系統記錄下來。

        ??? question "ASN 自治網路的運作"

            - ASN 是自治網路（AS）的編號，每個 AS 一個。
            - 自治網路是由同一個網路業者（ISP）或機構管理的一組 IP 位址區塊。AS 之間用 BGP 交換路由資訊，ASN 就是各自在 BGP 裡的代號。
            - 介紹見「[ASN 多樣性與台灣的觀測缺口](/projects/asn-coverage/asn-diversity/)」。

        ??? question "透過 OONI Explorer 整理特定國家近期的觀測資料"

            - 開啟 [OONI Explorer](https://explorer.ooni.org/zh-Hant/)。
            - 在國家欄中選擇要查看的地區。
            - 設定要查看的日期範圍。
            - 查看不同類型的測試結果，例如網站封鎖、即時通訊軟體的連線狀況。
            - 把這段期間的資料與事件下載或記錄下來，再進一步分析。

        ??? question "透過 OONI Explorer 比較不同國家的觀測資料"

            - 在 OONI Explorer 頁面上，縱軸（Rows）選擇「國家」，使用篩選器（Filters）分別選擇要比較的國家。（[參考設定](https://explorer.ooni.org/zh-Hant/chart/mat?test_name=web_connectivity&axis_x=measurement_start_day&since=2025-05-01&until=2025-05-30&time_grain=day&axis_y=probe_cc)）
            - 比較這些國家在各種測試的結果，例如網站封鎖、中間盒檢測。
            - 也可以匯出 CSV 再進一步比較。

        ??? question "檢視目前網路封鎖的報告"

            - OONI Explorer 的首頁有全球網路審查與封鎖的最新報告與趨勢。
            - 用「[搜尋](https://explorer.ooni.org/zh-Hant/search)」查詢特定服務或網站的連線狀況。
            - 「[網路審查](https://explorer.ooni.org/zh-Hant/social-media)」底下依類型整理，例如社群網站、新聞媒體。

        ??? question "建立 OONI Run 檢測連結並找到線上報告"

            - 在 [OONI Run](https://run.ooni.org/) 頁面輸入電子郵件，收取登入連結。
            - 用連結登入後，填完表單的必填欄位。
            - 在「Add URL+」加入要檢測的網址，再按「Create Link」建立連結。
            - 把網址分享出去，對方點開後依引導開啟 OONI Probe 開始檢測。（[參考檢測](https://run.ooni.org/v2/10182)）
            - 網址最後的數字（例如 `https://run.ooni.org/v2/10182` 的 `10182`）是 OONI Run Link ID，在 OONI Explorer 輸入這個 ID 就能找到檢測結果。（[參考結果](https://explorer.ooni.org/search?since=2025-04-29&until=2026-07-01&failure=false&ooni_run_link_id=10182)）

=== "貢獻"

    **自我評估**（勾選你已能做到的項目）：

    - [ ] 我能夠用命令列啟動 OONI Probe 並執行指定的測試。
    - [ ] 我理解網站觀測名單（test lists）的收錄方式與分類標準。
    - [ ] 我能夠檢查現有名單中的網址狀況，標記需要更新或棄用的項目。
    - [ ] 我能夠送出 Pull Request 更新 Citizen Lab 的網站觀測名單。
    - [ ] 我能夠透過原始觀測資料（Raw Data）進行資料整理與分析。

    ??? tip "還沒到這個程度？從這裡開始"
        1. 先完成「實作」層的所有項目。
        2. 閱讀「[OONI 網站檢測清單的維護](/join/ooni-test-list/)」，了解名單的收錄方式與現況。
        3. 閱讀「[ASN 多樣性與台灣的觀測缺口](/projects/asn-coverage/asn-diversity/)」，了解原始資料的分析方式。
        4. 到 GitHub 的 [citizenlab/test-lists](https://github.com/citizenlab/test-lists) 看各國名單的格式。

    !!! abstract "參考說明"

        ??? question "使用命令列啟動 OONI Probe"

            OONI Probe 除了圖形介面版本，也有命令列工具（OONI Probe CLI）：

            1. 到 [OONI Probe CLI 說明頁面](https://ooni.org/install/cli) 下載適用的版本。
            2. 安裝後用 `ooniprobe run` 執行全部測試，或用 `ooniprobe run websites` 只執行網站檢測。
            3. 命令列版本適合放在伺服器上定期排程執行，持續觀測特定地區的網路狀況。

        ??? question "網站觀測名單的收錄方式"

            OONI Probe 做網站檢測時，依據 [Citizen Lab](https://citizenlab.ca/) 維護的 [test-lists](https://github.com/citizenlab/test-lists) 專案的名單檢測網址。

            名單分為兩種：

            - **全球（global）名單**：全球熱門網站，以英語網站為主。
            - **本地（local）名單**：各地區自己的名單，收錄當地語言的網站，在有網路審查的國家也會收錄已遭封鎖的網站。

            網站依內容分成四大類：政治、社會、衝突與安全、網際網路工具。

            詳見「[OONI 網站檢測清單的維護](/join/ooni-test-list/)」。

        ??? question "如何協助整理與更新名單"

            台灣名單（`tw.csv`）大部分建立於 2017 年，不少網址已失效或需要更新。貢獻的步驟如下：

            1. 在 [citizenlab/test-lists](https://github.com/citizenlab/test-lists) 找到 `lists/tw.csv`。
            2. 檢查名單中的網址，標記需要更新（網址失效、更換網域）或可以棄用（網站已停止營運）的項目。
            3. 修改完成後送出 Pull Request。
            4. 詳細流程見「[OONI 網站檢測清單的維護](/join/ooni-test-list/)」。

        ??? question "透過原始觀測資料進行分析"

            OONI 在 AWS S3 公開原始觀測資料，可以做更深入的分析：

            1. 資料存放於 S3 bucket `ooni-data-eu-fra`（eu-central-1 區域）。
            2. 格式為 `raw/{date}/{hour}/{country}/webconnectivity/*.jsonl.gz`。
            3. 社群的 [OONI 觀測涵蓋率](/projects/asn-coverage/) 用命令列工具 ASN Coverage 下載與分析這批資料，範例見 [`anoni-net/asn-coverage`](https://github.com/anoni-net/asn-coverage) 的 `ooni.py`。
            4. 原始資料可以用來分析特定 ASN 的觀測涵蓋率、追蹤特定網站在不同時間的封鎖狀態，或做跨地區比較。

## 評估完之後

量表只供自我參照，勾選結果不必回報，照結果挑下一步即可：

- **認識層**：先訂閱[電子報](/contact/)追蹤社群動態，或到[指南](docs:guides/)把概念補齊。
- **實作層**：照各工具分級下的「從這裡開始」安裝工具、日常使用，遇到問題到 Matrix 發問。
- **貢獻層**：到參與頁的[依手上的資源參與](/join/)選一個方向，在 Matrix 對應的 room 說明自己的程度與想做的事，社群會協助你開始。帳號申請與服務入口見[社群自架服務](/services/)。
