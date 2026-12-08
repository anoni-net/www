---
title: Tails、Whonix、Qubes 的差別
description: 三套常見匿名作業系統的設計目標、適用情境與門檻比較，台灣的記者、社運參與者、IT 從業者的選擇，以及與單獨使用 Tor Browser 的差別。
date: 2026-05-01
---

多數匿名瀏覽的需求，安裝 [Tor Browser](docs:tools/what-is-tor/) 即可。有些工作會讓整台電腦的安全前提一起失效，例如審閱外來的機敏檔案、長期維持一個跟日常身分切開的工作流、在不信任的硬體上做敏感任務，這時要連作業系統一起隔離。

最常被一起提到的三套匿名作業系統是 [Tails](https://tails.net/)、[Whonix](https://www.whonix.org/)、[Qubes OS](https://www.qubes-os.org/)，三者的設計目標與適合的情境都不同。挑工具之前，先依[威脅模型如何建立](docs:basics/threat-model/)釐清要防範誰、能投入多少。

!!! tip "簡短的選擇建議"

    - **短期的高敏感任務、不信任手邊的電腦**：Tails。從 USB 開機、關機後不留紀錄，約 1 小時可以上手。
    - **長期需要 Tor 工作流、希望保留設定與檔案**：Whonix。兩台虛擬機在日常的作業系統裡運作，跨平台。
    - **願意付出學習成本、要做嚴格的 compartmentalization（分艙隔離）**：Qubes OS。整台電腦切成多個隔離的 qube，適合 IT 從業者與長期的高敏感任務。

    細節見下方各節。

## 整機隔離與瀏覽器隔離

整機隔離跟瀏覽器隔離的差別在攻擊面的大小。Tor Browser 處理網頁連線與身分綁定那一層，電腦上其他的應用程式（Email 用戶端、雲端硬碟、IDE、輸入法、剪貼簿、字型快取）仍在主機上與 Tor 流量並行，留下交叉識別的機會。

Tails、Whonix、Qubes 處理這個問題的方向不同。Tails 採拋棄式的做法，整次工作階段在 USB 上運作，關機後全部消失。Whonix 在日常的作業系統裡架兩台虛擬機，Gateway 讓所有對外流量強制走 Tor，Workstation 用來工作，整套設定可以持久保留。Qubes 從更底層處理，用 Xen hypervisor（管理多台虛擬機的底層軟體）把電腦切成多個 qube（各自獨立的虛擬機），每個任務在自己的 qube 裡運作，攻擊更難跨越 qube 之間的界線。

<figure>
    <img class="shot-narrow" src="https://assets.anoni.net/diagrams/isolation-models-v4.zh-TW.svg"
        alt="三個系統的結構對照。Tails 從 USB 開機，一次工作階段全部在裡面，全部流量強制走 Tor，關機後整個消失。Whonix 在你原本的作業系統裡架兩台虛擬機，Workstation 給你做事，流量只能經過強制走 Tor 的 Gateway 出去。Qubes 用 Xen hypervisor 把一台電腦切成多個獨立的 qube，工作、個人、金融各自一個，要走 Tor 需另外安裝 Whonix qube。">
    <figcaption>三套系統把界線畫在不同的層</figcaption>
</figure>

速查表裡「雙 VM：Gateway + Workstation」那一格，對應上圖中間那一欄。三套系統的界線畫在不同的位置，Tails 畫在一次工作階段與其他所有時間之間，Whonix 畫在兩台虛擬機之間，Qubes 畫在硬體層。

## 五個比較軸

讀每一套時可以對照五個軸：

1. **隔離模型**：敏感任務與其他用途之間的界線如何劃分。
2. **持久性**：關機後清空，或保留工作的內容。
3. **硬體需求**：手邊的電腦能否使用。
4. **學習曲線**：第一次使用需要多久才熟悉。
5. **Tor 整合方式**：流量強制走 Tor，或需要手動處理。

## 速查表

| 軸度 | Tails | Whonix | Qubes OS |
|------|-------|--------|----------|
| 隔離模型 | 整機重置（amnesic） | 雙 VM：Gateway + Workstation | 多 VM compartmentalization |
| 持久性 | 預設遺忘，可選 Persistent Storage | 持久（VM 狀態保留） | 持久（template + qubes） |
| 硬體需求 | Intel x86-64，10 年內的機種多數可用 | 跨平台（Windows、macOS、Linux），有 VirtualBox 或 KVM 即可 | 對硬體挑剔，VT-d 必要、RAM 最低 6 GB（建議 16 GB 以上）、SSD |
| 學習曲線 | 約 1 小時上手 | 半天到一天理解雙 VM | 約一週適應 qube 的操作 |
| Tor 整合 | 強制全流量走 Tor | Gateway 強制 Workstation 走 Tor，主機 OS 不必走 | 預設不強制，需安裝 Whonix 模板才有 Tor |
| 對應角色 | 記者、社運短期任務、家暴倖存者準備離開 | 長期 Tor 工作流、IT 從業者、跨平台需求 | IT 從業者、高敏感的長期任務、嚴格的 compartmentalization |

## Tails

[Tails](docs:tools/what-is-tails/) 從 USB 隨身碟啟動，在電腦的記憶體裡運作，不寫入硬碟，所有流量強制走 Tor。關機時清空記憶體，不留使用紀錄。

**適合**：

- 記者採訪敏感議題，要保護消息來源、處理外來機敏檔案。
- 社運參與者在行動現場使用陌生網路、共用空間電腦。
- 家暴倖存者準備離開時，需要在加害者看不到的環境中聯繫支援機構（[家暴情境的數位準備](docs:scenarios/domestic-violence/)）。
- 與記者、爆料者初次接觸與交換檔案（搭配 [OnionShare](docs:tools/onionshare/)）。
- 不信任手邊電腦的單次任務（合作夥伴的筆電、出差住宿處提供的電腦）。

**限制**：

- 不適合當作日常的作業系統，每次開機都會重置，需要重設 Wi-Fi、書籤與各項設定。
- 不支援 Apple Silicon（M1 到 M4），需要使用 Intel 處理器的舊款 Mac 或 PC。
- 預設不保留狀態，長期工作需要開啟 Persistent Storage（加密區），密碼遺失時資料無法救回。
- 無法防禦韌體層的攻擊（BIOS、Intel ME）與硬體鍵盤側錄器。

## Whonix

[Whonix](https://www.whonix.org/) 把匿名作業系統拆成兩台虛擬機，在日常的電腦上運作：

- **Gateway**：唯一連網的 VM，所有對外流量強制走 Tor。
- **Workstation**：實際工作的 VM，網路只能經過 Gateway，沒有其他出口。

雙 VM 的架構讓 Workstation 上的任何應用程式（包含惡意軟體）都無法繞過 Tor 直接連網。Gateway 與 Workstation 都以 Debian 為基礎，與 Tails 同源，可以在 [VirtualBox](https://www.whonix.org/wiki/VirtualBox)、[KVM](https://www.whonix.org/wiki/KVM) 或下文的 Qubes OS 上執行。

**適合**：

- 長期維持一個跟主機切開的 Tor 工作流（每天開機都有同樣的書籤、設定、檔案）。
- 已經熟悉 VirtualBox 或 KVM 的 IT 從業者、開發者，導入成本低。
- 跨平台的需求，Windows、macOS、Linux 主機都能執行。
- 不方便取得 Intel x86-64 PC、手邊已有筆電的使用者，可以用 Whonix 作為整機隔離的折衷選項。

**限制**：

- 安全前提仰賴主機的作業系統，主機被入侵時，Whonix VM 內的工作也難以保護（Qubes 在這一層的隔離較好）。
- 兩台 VM 會占用 4 GB 以上的記憶體，舊電腦執行時會明顯變慢。
- Whonix 是持久的環境，關機不會像 Tails 一樣清空，使用紀錄會累積在 VM 內。
- Apple Silicon 的 Mac 沒有官方預先建置的 ARM64 映像，需要自行用 [UTM](https://mac.getutm.app/) 或 QEMU 從原始碼建置，官方標示僅供開發者使用、維護狀態不穩定。

## Qubes OS

[Qubes OS](https://www.qubes-os.org/) 處理整台電腦的隔離。Tails、Whonix 主要圍繞 Tor 流量設計，Qubes 預設不走 Tor，處理的是同一台電腦上工作、個人、銀行、敏感任務如何互不影響。Qubes 用 Xen hypervisor 把作業系統切成多個 qube，每個 qube 是一台獨立的 VM，以顏色標示（紅色是高敏感、黃色是工作、綠色是個人、藍色是銀行等）。

設計的重點：

- **Template VM**：一個基底（例如 Debian、Fedora），衍生的 qube 共用 template 的應用程式，各自有獨立的 home。修補 template 一次，所有衍生的 qube 一起更新。
- **Disposable VM**（dispVM）：開啟可疑檔案、瀏覽不信任網站時，建立一次性 qube，關閉時自動銷毀。
- **顏色與視窗邊框**：不同信任等級的 qube 在畫面上一眼可以分辨，避免把個人 qube 誤當成工作 qube。
- **sys-net、sys-firewall、sys-usb**：網路、防火牆、USB 三個系統 qube 各自隔離，惡意的 USB 裝置只能影響 sys-usb，無法跨到工作 qube。

Qubes 預設不強制流量走 Tor，官方支援[安裝 Whonix template](https://www.whonix.org/wiki/Qubes)，把 Whonix Gateway 與 Workstation 放進 Qubes 的 qube 架構。Qubes 加 Whonix 同時有最強的隔離與 Tor 整合，需要最高強度隔離的人多半採用這個組合。

**適合**：

- IT 從業者、安全研究員、長期處理高敏感任務的人。
- 願意付出學習成本，把工作、個人、銀行、高敏感、一次性五類任務嚴格分到不同 qube 的進階使用者。
- 已經有支援的硬體（VT-d 必要、RAM 建議 16 GB 以上、SSD），不需要為 Qubes 換電腦。

**限制**：

- 對硬體挑剔。CPU 必須支援 VT-x 與 VT-d（處理器的硬體虛擬化功能，讓多台虛擬機安全並行），記憶體建議 16 GB 以上，需要 SSD。購買電腦前務必查 [Hardware Compatibility List](https://www.qubes-os.org/hcl/)。
- 學習曲線陡，第一週多半在熟悉檔案要在哪個 qube 開啟、如何透過 USB 跨 qube 傳檔這類操作。
- 預設沒有 Tor 整合，需要 Tor 時必須另外安裝 Whonix template。
- 不支援 Apple Silicon。

## 依角色的選擇

依[威脅模型](docs:basics/threat-model/)裡的角色考量：

- **一般使用者**（沒有特別敏感工作）：通常不需要三套中的任何一套，[Tor Browser](docs:tools/what-is-tor/) 加上[密碼管理器](docs:tools/password-manager/)已經涵蓋多數情境。
- **記者**（保護消息來源）：預設用 Tails，工作流見[記者保護消息來源](docs:scenarios/journalist/)。長期進行大量採訪、累積大量檔案時，可以考慮改用 Whonix（搭配[提供機敏資料](/join/upload-sensitive/)的流程）。
- **社運參與者**：行動現場用 Tails（USB 隨身攜帶，遇到臨檢時拔出），長期協作回家用一般筆電加 Signal，情境見[社運行動者的數位準備](docs:scenarios/activist/)。
- **家暴倖存者**（準備離開）：在加害者看不到的環境（圖書館、咖啡店）使用 Tails，情境見[家暴受害者的數位準備](docs:scenarios/domestic-violence/)。
- **IT 從業者、安全研究員**：依硬體與能投入的時間選擇 Whonix（門檻低）或 Qubes（隔離強）。需要把工作、個人、銀行嚴格分開時選 Qubes。
- **macOS 使用者**：Apple Silicon 機型實際可選的只有在 UTM 上執行的 Whonix（仍屬實驗性質）。要認真做整機隔離，多數人會另外準備一台 Intel PC。

## 台灣的取得管道與社群經驗

- **取得管道**：在台灣可以直接連上 Tails、Whonix、Qubes 的官網，下載速度可以參考 [Tails 的鏡像清單](https://tails.net/install/index.en.html)。Tor Browser 不需要橋接就能下載，門檻比審查地區低得多。
- **硬體**：台灣常見的 Intel ThinkPad（X、T、P 系列）多數在 Qubes 的 HCL 上有相容紀錄。Apple Silicon 無法使用 Tails 與 Qubes，購買電腦前務必先查 [HCL 官方頁](https://www.qubes-os.org/hcl/)。Whonix 跨平台，現有的筆電多半可以執行。
- **社群的經驗**：anoni.net 長期舉辦 Tails 工作坊，2025 年 2 月與 Tails、Tor 團隊在台北辦過一場 [Pre-RightsCon 工作坊](/updates/2025/02/rightscon25-tor-tails-ooni/)。台灣社群使用 Whonix、Qubes 的經驗較少，長期使用其中一套的人，歡迎到 [Matrix 的公開房間](/services/)分享經驗。

## 常見問題

??? question "只想匿名瀏覽，也需要整機隔離嗎？"

    多數情境不需要。在日常的電腦上安裝 [Tor Browser](docs:tools/what-is-tor/)，就能做到不洩漏 IP 與瀏覽身分。需要整機隔離，通常是因為電腦上其他的應用程式與檔案會跟敏感任務交叉、不信任手邊的電腦，或要長期維持一個跟日常身分切開的工作流。只需要單次匿名瀏覽時，不必使用 Tails、Whonix、Qubes 任何一套。

??? question "Tails 上能否再執行 Whonix？"

    技術上可行，實務上不建議。Tails 已經讓整台電腦強制走 Tor、關機後不留紀錄，再疊一層 Whonix 的雙 VM 只是在足夠的隔離外多包一層，兩套的設計目標也不同。短期任務用 Tails 即可，長期的 Tor 工作流改用直接裝在主機上的 Whonix 較順暢，要做嚴格的 compartmentalization 就整套改用 Qubes（搭配 Whonix template）。混用沒有明顯的好處，還會增加維運的負擔。

??? question "Qubes 的硬體需求"

    Xen hypervisor 與多個 qube 同時運作，需要 CPU 支援 VT-d（許多消費級 CPU 沒有，購買前務必確認）、記憶體建議 16 GB 以上（每個 qube 占用 1 到 2 GB）、必須使用 SSD（用 HDD 執行多個 qube 會慢到無法使用）。沒有支援的硬體就無法啟動，是 Qubes 的硬性門檻。預算有限時，可以先用 Whonix 累積經驗，硬體升級後再改用 Qubes。

??? question "Apple Silicon 的 Mac 能執行哪一套？"

    - **Tails**：無法執行，Tails 不支援 Apple Silicon。
    - **Whonix**：沒有可以直接下載的預先建置映像，需要自行從原始碼建置 ARM64 版本，官方標示僅供開發者使用、維護狀態不穩定，不建議用在安全敏感的情境。
    - **Qubes**：無法執行，Qubes 需要 x86-64 加 VT-d，Apple Silicon 是 ARM 架構，沒有支援的計畫。

    多數 Apple Silicon 使用者要做整機隔離時，會另外準備一台 Intel PC（二手 ThinkPad 是常見的選擇）。

??? question "已經熟悉 Linux，可以略過 Tails 直接學 Qubes 嗎？"

    可以，先評估三件事：硬體成本（可能要另購與 Qubes 相容的電腦）、學習的投入（一週內無法熟悉）、實際的使用頻率（安裝後沒有使用就是浪費）。需求是短期的高敏感任務時，直接用 Qubes 超出所需。需求是長期而嚴格的 compartmentalization 時，略過 Tails 直接用 Qubes 是合理的選擇。介於兩者之間，可以先用 Whonix 過渡。

## 相關閱讀

Tails 的完整介紹與安裝步驟在文件站的[什麼是 Tails](docs:tools/what-is-tails/)。Whonix 從[官方下載頁](https://www.whonix.org/wiki/Download)開始，VirtualBox 的路徑最簡單。Qubes 的硬體門檻高，建議先到 [Hardware Compatibility List](https://www.qubes-os.org/hcl/) 確認手邊的機器能否執行，再下載[安裝映像](https://www.qubes-os.org/downloads/)。

整機隔離只是匿名實踐的一部分。連線層的 [Tor](docs:tools/what-is-tor/)、瀏覽器層的 [Tor Browser 進階設定](docs:tools/tor-browser-advanced/)、檔案傳輸的 [OnionShare](docs:tools/onionshare/) 都是配套，要依自己的威脅模型整體搭配。帳號層的分艙（哪些帳號屬於哪一層、彼此不共用什麼）見[如何維持多個網路身分](docs:basics/multiple-identities/)，Qubes 的 compartmentalization 是把同一個想法做到作業系統的層級。

- [威脅模型如何建立](docs:basics/threat-model/)：評估要保護什麼、防誰、付出多少成本
- [記者保護消息來源](docs:scenarios/journalist/)：採訪與收檔的工作流
- [社運行動者的數位準備](docs:scenarios/activist/)：行動現場與長期協作的準備
- [提供機敏資料](/join/upload-sensitive/)：受害紀錄、未公開的研究或個資交給社群的方式
