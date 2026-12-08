---
title: 後量子密碼概觀
description: NIST 後量子標準 ML-KEM、ML-DSA、SLH-DSA 的選型，「現在收集、未來解密」的威脅模型，2026 年底的格密碼研究與 NSA 聲明，以及瀏覽器、雲端服務、通訊協定、Tor、WireGuard、SSH 與各地金融監理的轉換進度。
date: 2026-05-01
---

後量子密碼（Post-Quantum Cryptography，PQC）要回答三個問題：現有的公鑰密碼學是否會在未來十年內被量子電腦攻破、何時發生、哪些演算法要先轉換。能實際攻破 RSA 與橢圓曲線的大型量子電腦還沒有出現，但攻擊者可以先把密文存起來，等量子電腦成熟再解密，轉換因此不能等到那一天。NIST 已經發布第一批後量子標準，瀏覽器、TLS 函式庫與 Signal Protocol 都已陸續導入。

AI 模型找到的格密碼新結果與美國國家安全局（NSA）隨後的聲明，讓「AI 能破解加密」的說法在 2026 年底廣為流傳。公開資料裡沒有任何在用的加密被實際破解的紀錄，這兩件事讓轉換的時程提前，也讓混合方案更受重視（見 [2026 年 11 月的格密碼研究與 NSA 聲明](#lattice-2026)）。

## Harvest Now, Decrypt Later 威脅模型

「現在收集、未來解密」（Harvest Now, Decrypt Later，HNDL）是後量子轉換的主要動機。攻擊者今天錄下加密通訊並存檔，等日後取得大型量子電腦，再用 Shor 演算法（在量子電腦上能有效率地分解大數與計算離散對數）破解當時的金鑰交換，還原所有錄下的密文。

以下幾種情況的風險最高：

- **資料的長期價值高**：政府機密、醫療紀錄、商業情報、長期有效的身分資料（身分證號、護照號碼）。
- **攻擊者有儲存能力**：國家級情報機構（NSA 的 Bluffdale 資料中心、中國的情報單位）長期被外界推測在收集這類資料。
- **密文無法回收**：今天傳出去的密文一旦被錄下，就無法重新加密，未來被解密的風險會一直存在。

個人的即時聊天與短效的 session token 很快就失去價值，HNDL 風險低。銀行的 KYC 文件、醫療影像、人權工作者的訪談紀錄，風險高。

NIST IR 8547 在 2024-11 公開初稿，2026-10-27 發布定稿，訂出舊的公鑰演算法 2030 年後棄用、2035 年後禁用的時程[^1]。歐盟成員國在 2025-06 發布的協調路線圖要求高風險用途在 2030 年底前完成轉換、其餘在 2035 年底前完成[^2]，NSA 的 CNSA 2.0 依系統類型訂出 2030 與 2033 年的期限，國家安全系統整體在 2035 年前完成[^3]。英國國家網路安全中心（NCSC）的時程是 2028 年前完成盤點、2031 年前完成最優先的遷移、2035 年前全面完成，2026-12 再次要求企業以 2031 年為目標加快腳步[^4][^5]。新部署從現在起就應該規劃 PQC 的轉換路徑。

<ol class="tl" aria-label="後量子密碼的轉換時程">
  <li><span class="tl-when">2022-10</span><span class="tl-b"><span class="tl-t">Cloudflare</span><span class="tl-d">經由 Cloudflare 提供的網站預設支援混合後量子金鑰交換，當時用 Kyber 草案</span></span></li>
  <li><span class="tl-when">2023</span><span class="tl-b"><span class="tl-t">Signal PQXDH</span><span class="tl-d">建立對話的金鑰協商加入後量子金鑰封裝</span></span></li>
  <li><span class="tl-when">2024-03</span><span class="tl-b"><span class="tl-t">iMessage PQ3</span><span class="tl-d">iOS 17.4 的訊息金鑰交換加入後量子演算法</span></span></li>
  <li><span class="tl-when">2024-08</span><span class="tl-b"><span class="tl-t">NIST FIPS 203、204、205</span><span class="tl-d">ML-KEM、ML-DSA、SLH-DSA 成為正式標準</span></span></li>
  <li><span class="tl-when">2024-11</span><span class="tl-b"><span class="tl-t">Chrome 131</span><span class="tl-d">改用正式標準的 X25519MLKEM768</span></span></li>
  <li><span class="tl-when">2025-04</span><span class="tl-b"><span class="tl-t">OpenSSH 10.0</span><span class="tl-d">mlkem768x25519-sha256 成為預設</span></span></li>
  <li><span class="tl-when">2025-09</span><span class="tl-b"><span class="tl-t">Apple 26 系列</span><span class="tl-d">TLS 1.3 預設提出 X25519MLKEM768，Safari 隨之導入</span></span></li>
  <li><span class="tl-when">2025-10</span><span class="tl-b"><span class="tl-t">Signal SPQR</span><span class="tl-d">對話進行中的金鑰更新也具備抗量子能力</span></span></li>
  <li><span class="tl-when">2026-06</span><span class="tl-b"><span class="tl-t">金管會指引</span><span class="tl-d">《金融業後量子密碼遷移參考指引》分三階段推動</span></span></li>
  <li><span class="tl-when">2026-10</span><span class="tl-b"><span class="tl-t">NIST IR 8547 定稿</span><span class="tl-d">舊的公鑰演算法 2030 年後棄用、2035 年後禁用</span></span></li>
  <li><span class="tl-when">2026-11</span><span class="tl-b"><span class="tl-t">格密碼新結果</span><span class="tl-d">Anthropic 公開 AI 模型找到的四篇格密碼論文，評估對 ML-KEM 與 ML-DSA 沒有實際影響</span></span></li>
  <li><span class="tl-when">2026-12</span><span class="tl-b"><span class="tl-t">NSA 聲明</span><span class="tl-d">要求國安系統立即加速轉換，Cloudflare 把全面後量子的目標提前到 2027 年，Tailscale 1.106 加入混合握手，Chrome 公告 2027-03-15 起不再信任 P-256 的 CA 金鑰</span></span></li>
  <li><span class="tl-when">2030</span><span class="tl-b"><span class="tl-t">棄用舊演算法</span><span class="tl-d">NIST IR 8547 訂出的棄用年份，香港金管局也以 2030 年為銀行業準備的目標</span></span></li>
  <li><span class="tl-when">2035</span><span class="tl-b"><span class="tl-t">全面禁用</span><span class="tl-d">NIST IR 8547 的禁用年份，也是金管會指引中長期階段的終點，高風險系統優先遷移</span></span></li>
</ol>

## NIST 2024 年的三項標準

NIST 在 2016 年啟動 PQC 標準化徵選，2022 年選出第一批演算法，2024 年 8 月發布 FIPS 203、204、205 三份正式標準。

### ML-KEM（FIPS 203），金鑰封裝

- 全名 Module-Lattice-based Key Encapsulation Mechanism，以格密碼（lattice）為基礎，量子電腦同樣難以求解這類數學問題。
- 源自 CRYSTALS-Kyber。
- 用途：取代 RSA-OAEP 與 ECDH，在 TLS、SSH 與加密通訊中負責金鑰交換。
- 公鑰大小依安全等級而定，ML-KEM-512 為 800 bytes、ML-KEM-768 為 1,184 bytes、ML-KEM-1024 為 1,568 bytes，都比 X25519 的 32 bytes 大。封包略為變大，對一般連線速度沒有明顯影響，運算速度快，也容易用硬體加速。

### ML-DSA（FIPS 204），數位簽章

- 全名 Module-Lattice-based Digital Signature Algorithm，源自 CRYSTALS-Dilithium。
- 用途：取代 RSA-PSS 與 ECDSA，用在憑證、軟體簽章與區塊鏈。
- 簽章大小約 2.4–4.6 KB（依安全等級而定），ECDSA 只有 64 bytes。

### SLH-DSA（FIPS 205），雜湊簽章

- 全名 Stateless Hash-based Digital Signature Algorithm，源自 SPHINCS+。
- 用途：作為 ML-DSA 的備援，安全性只仰賴雜湊函數的抗碰撞性，數學假設最保守。
- 缺點是簽章大（約 8–50 KB，依參數集而定）、簽署速度慢，適合長效憑證，不適合高頻率簽章。

NIST 第四輪持續評估以編碼理論（code-based）為基礎的演算法，2025 年 3 月選定 HQC 作為 ML-KEM 的備援 KEM，正式標準預計 2027 年發布[^6][^7]。唯一以同源映射（isogeny）為基礎的候選 SIKE 已在 2022 年被破解而退出。短期內業界部署的主流仍是 ML-KEM 搭配 ML-DSA。

## 2026 年 11 月的格密碼研究與 NSA 聲明 { #lattice-2026 }

ML-KEM 與 ML-DSA 都建立在結構化格（module lattice）的數學問題上，這類問題在 2026 年 11 月出現新的理論結果，對已部署的系統沒有實際影響，但讓混合方案的理由更具體。

2026-11-30，Anthropic 公開四篇格密碼論文，結果由內部研究用的 Claude 模型找到，證明附有 Lean 的形式化驗證[^8]。其中一篇提出一個針對結構化格的量子演算法，在漸近意義上比已知方法快。事先收到結果的密碼學家以 Cryptography Incident Review Group（CIRG）的名義發表評估，結論是這個攻擊需要的運算量遠高於已知的最佳攻擊，連最小的參數組 ML-KEM-512 與 ML-DSA-44 也遠在實務可行的範圍之外[^9]。ML-KEM 與 ML-DSA 的多項式次數固定為 256，靠提高秩來加強安全等級，不在新演算法的加速範圍內。另外三篇證明了不同格問題之間的新關聯，提高了對非結構化格（unstructured lattice）的信心。

CIRG 的建議有四點：繼續轉換到後量子密碼，採用 NIST 標準時選擇應用能負擔的最高安全等級，鼓勵組合不同數學基礎的混合方案，以及把系統設計成能快速替換個別演算法。Cloudflare 的評估也是這項研究純屬理論，不影響已部署密碼系統的安全[^10]。

2026-12-02，NSA 要求國家安全系統的擁有者、營運者與供應商立即加速轉換到後量子密碼，理由是前沿 AI 公司私下揭露了影響部分在用密碼的發現，加上原本對量子電腦的疑慮[^11]。聲明裡沒有點名受影響的演算法，NSA、CISA 與白宮國家網路總監辦公室（ONCD）的聯合聲明則寫明這些進展「並非立即且廣泛的威脅」[^12]。2026-12-05，Anthropic 與 OpenAI 的聯合聲明寫明，NSA 提到的發現是研究人員測試未發布的模型時另外找到的弱點，與上述格密碼論文無關，也不影響後量子標準[^13]。

密碼學家 Filippo Valsorda 依 NSA 附帶的盤點清單（要求標出 P-384、P-521 以外的橢圓曲線）推論，256 位元的橢圓曲線（P-256 與 X25519、Ed25519）很可能已被傳統攻擊破解，或比原先認為的弱，建議盡快停用 256 位元橢圓曲線的金鑰交換[^14]。Bitsight 對同一份清單的讀法不同，認為它只是盤點的項目，不代表其中的曲線已被破解[^15]。NSA 沒有證實任何一種解讀。如果 Valsorda 的推論成立，受影響最大的是 Tor、WireGuard 這類以 Curve25519 為核心的協定，混合金鑰交換裡的 ML-KEM 與 WireGuard 的預先共享金鑰在這種情況下仍能保護機密性。

Cloudflare 在 2026-12-03 把全面後量子（包含後量子身分驗證）的目標從 2029 年提前到 2027 年，Cloudflare 連到來源伺服器的連線也已經支援後量子加密[^16]。

Chrome 在 2026-12-03 公告，2027-03-15 起不再信任使用 ECDSA P-256 金鑰的憑證機構（CA），憑證鏈接到這類 CA 的網站要換發新憑證，之後 Chrome 會對這類網站顯示整頁警告[^17]。Chrome 也建議網站自己的金鑰離開 P-256、採用 X25519MLKEM768，後量子的身分驗證則規劃以 Merkle Tree Certificates（MTC）達成，預計 2027 年初與 CA 一起提供。公告寫的理由是因應新出現的攻擊，沒有說明 P-256 是否已被削弱。

## 2022–2026 年主要系統的部署進度

本節各項的狀態在 2026-10 依各專案的官方文件與公告查核，Tor 與 WireGuard 兩節在 2026-12 補上。

### 瀏覽器與 TLS

- **Chrome**：Chrome 124（2024-04）預設啟用 Kyber 草案版本的混合金鑰交換 X25519Kyber768Draft00，Chrome 131（2024-11）改用正式標準的 X25519MLKEM768[^18]。兩者在 TLS 的代碼點不同、彼此不相容，讀 2024 年以前的報導時要留意。2026-12 另外公告 2027-03-15 起不再信任 ECDSA P-256 的 CA 金鑰（見[上一節](#lattice-2026)）[^17]。
- **Firefox**：Firefox 132（2024-10）加入 X25519MLKEM768（Firefox 稱為 mlkem768x25519），桌面版預設啟用，Android 版從 Firefox 145 起預設啟用[^19]。
- **Safari**：iOS 26、iPadOS 26、macOS Tahoe 26 與 visionOS 26（2025-09）的 TLS 1.3 連線預設提出 X25519MLKEM768，伺服器支援時就協商出混合金鑰交換，Safari 等內建 App 也隨這一版導入[^20][^21]。

混合（hybrid）指同時做傳統 ECDH 與 ML-KEM 兩次金鑰交換，再把兩個結果合併。萬一 ML-KEM 日後被發現有漏洞，傳統 ECDH 仍能提供保護，業界普遍採取這種保險做法。2026 年 11 月的格密碼研究讓這個保險更具體，兩種數學基礎只要有一種還成立，連線的金鑰就無法被還原。

### 雲端服務

- Cloudflare 從 2022-10 起讓所有經由它提供的網站與 API 預設支援混合後量子金鑰協議，當時用的是 Kyber 草案版本[^22]，現在改用 X25519MLKEM768[^19]。
- AWS 在 2025-04 讓 KMS、ACM、Secrets Manager 的 TLS 端點支援 ML-KEM，用戶端需要在 SDK 另外開啟[^23]。
- Google Cloud 在 2026-07 讓 Cloud KMS 的 ML-KEM 金鑰封裝與 ML-DSA、SLH-DSA 簽章正式上線[^24]。

### Signal Protocol

Signal 在 2023 年發布 PQXDH（Post-Quantum Extended Diffie-Hellman），在建立對話的金鑰協商中加入後量子金鑰封裝（初期用 CRYSTALS-Kyber，後升級至 ML-KEM），直接回應 HNDL 威脅。PQXDH 只保護對話建立時的金鑰協商，Signal 在 2025-10 再加入 SPQR（Sparse Post-Quantum Ratchet），與既有的 Double Ratchet 合成 Triple Ratchet。對話進行中的前向保密（forward secrecy）與入侵後安全性（post-compromise security）因此也具備抗量子能力[^25]。既有對話會逐步改用新協定，使用者不需要操作。Double Ratchet 的運作方式見[端對端加密的協定機制](/articles/e2ee-protocols/)。

### iMessage PQ3

Apple 在 iOS 17.4（2024-03）為 iMessage 導入 PQ3 協定，在訊息的金鑰交換中加入後量子演算法[^21]。

### SSH 與 PGP

- OpenSSH 9.0（2022-04）把 sntrup761x25519 混合金鑰交換設為預設，9.9（2024-09）加入以 ML-KEM 為基礎的 mlkem768x25519-sha256，10.0（2025-04）改以它為預設，10.1（2025-10）在協商到非後量子演算法時顯示警告[^26]。
- age 在 2025-12 的 1.3.0 版加入以 ML-KEM-768 為基礎的混合後量子收件者，2026-12 的 1.4.0 起 `age-keygen` 預設產生後量子金鑰，加密給傳統金鑰時顯示警告[^27]。
- OpenPGP 的後量子擴充在 2026-06 發布為 RFC 9980[^28]，Sequoia PGP 從 2026-07 的 sequoia-openpgp 2.4.0 起支援[^29]。GnuPG 在 2024-07 的 2.5.0 就加入 Kyber 加密，2.5 系列已可用於正式環境，還不支援後量子簽章[^30][^31]。GnuPG 依循的是 LibrePGP 規格，演算法編號等細節跟 IETF 的版本不同[^32]。

### Tor

Tor 的加密分成兩層，目前只有最外層開始轉換。最外層是用戶端與 guard、relay 與 relay 之間的 TLS 連線，tor 從 0.4.8.17 起在這一層支援 X25519MLKEM768，條件是 tor 連結的 OpenSSL 為 3.5.0 以上。Tor Browser 已經用 OpenSSL 3.5 以上建置，guard 也支援時就會用上[^33]。2026-06 一位 Tor 開發者掃描的結果，約 45%（9,707 個中的 4,326 個）relay 已經支援。截至 2026-08 論壇上的討論，連結 LibreSSL 的 relay 因為 tor 本身的問題還用不上，Tor 預計在之後的版本修正。

內層的電路金鑰仍以 ntor v3 握手協商，用的是 X25519。Tor 的設計提案 proposal 355（2025-03，狀態為 Informational）比較了幾種後量子電路握手的做法，還沒有選定方案，提案裡也寫到完整的後量子安全需要 relay 換用後量子的身分金鑰，這部分不在提案範圍內[^34]。洋蔥服務的 v3 位址本身就是一把 Ed25519 公鑰，proposal 355 不涵蓋洋蔥服務，截至 2026-12 的設計提案清單裡也沒有洋蔥服務的後量子提案。

TLS 層的保護只涵蓋兩端都支援的那一段連線。依 Tor 規格，第一跳的電路握手（CREATE2）直接在用戶端與 guard 的連線上傳送，之後每一跳的握手由前一個 relay 在它自己的連線上送出[^35]。社群依此推論，電路經過的任何一段 TLS 若仍是傳統密碼，錄下那一段的人日後取得量子電腦，可以先解開 TLS，再從那一段上的握手還原後面各跳的電路金鑰。relay 與橋接的營運者現在能做的是把 tor 連結的 OpenSSL 升到 3.5 以上（Debian 需要 Trixie 以上），使用者則保持 Tor Browser 更新。

### WireGuard 與 VPN

WireGuard 的金鑰交換用 X25519，協定另外留了一個選用的預先共享金鑰（preshared key，PSK）。兩端事先共有的 32 bytes 秘密會混進握手，只要這把 PSK 沒有經過傳統密碼保護的通道傳遞，量子電腦解開 X25519 也還原不了流量。Mullvad 與 Rosenpass 都用後量子金鑰封裝來產生這把 PSK，Tailscale 則在握手裡另外加入 ML-KEM：

- Mullvad 的 app 原本用 ML-KEM 與 Classic McEliece 協商 PSK，2025 年起桌面版預設開啟[^36]。2026-12-07 的說明寫明目前組合 ML-KEM-1024 與 HQC-256，所有平台都預設開啟[^37]。
- Rosenpass 是搭配 WireGuard 使用的開源後量子金鑰交換協定，使用 Classic McEliece 與 Kyber，可以用在所有支援 PSK 的軟體[^38]。
- Tailscale 在 2026-12 的 1.106 版，於兩台裝置之間建立隧道時加入 ML-KEM-768 的混合步驟，兩端都是 1.106 以上才會啟用，其中一端是舊版就退回原本的握手[^39]。

自架 WireGuard 時，可以手動為每個 peer 設定 PSK，同時確認產生與傳遞 PSK 的每一段連線都有後量子保護。

### 區塊鏈與加密貨幣

- 比特幣的 ECDSA 與 Schnorr 簽章在大型量子電腦面前不安全，實際威脅取決於量子電腦出現的時間。
- 以太坊已有提案討論後量子簽章選項，短期內的優先順序不高。
- Zcash、Monero 等隱私幣的零知識證明系統同樣面臨後量子轉換的挑戰。

## 個人與組織的轉換規劃

Signal 與主流瀏覽器的轉換隨軟體更新自動完成，一般使用者需要知道的部分整理在文件站的[端對端加密的保護範圍](docs:basics/e2ee/)。Matrix 的 Olm 與 Megolm 截至 2026-12 還沒有後量子機制，規格的討論仍未結案[^40]。

需要主動規劃的項目：

- **企業 PKI 與憑證**：用於簽章、認證與長期存證的憑證，需要規劃 ML-DSA 或 SLH-DSA 的轉換路徑。CA/Browser Forum 的伺服器憑證工作小組正在討論允許 ML-DSA 憑證的提案，2026-05 的會議紀錄裡草案仍在修訂[^41]。
- **DNSSEC**：DNSSEC 只做簽章、不加密，沒有 HNDL 的問題，風險在於簽章被偽造。目前廣泛使用的演算法 13 用 ECDSA P-256，Cloudflare 也以它為首選[^42]。IANA 的演算法登記表已經為 ML-DSA-44 與 MTL 模式的 ML-DSA-44 分配編號 18 與 19，依據仍是草案，推薦等級只到 MAY[^43]，解析器與註冊局普遍支援之前無法取代演算法 13。關閉 DNSSEC 只會讓偽造更容易，網域維持現有設定，等 DNS 服務商公布轉換做法。
- **軟體與 App 的簽章**：Android 的 APK 簽章可以用 RSA、ECDSA 或 DSA[^44]，Debian 套件庫的簽章金鑰是 RSA 4096[^45]。簽章同樣沒有 HNDL 的問題，曲線的弱點或量子電腦真的出現時，風險是攻擊者能偽造更新檔。使用者能做的是只從官方管道安裝、保持自動更新，換成後量子簽章要等作業系統與發行版公布做法。
- **Wi-Fi**：WPA3 的 SAE 握手規定必須支援 group 19，也就是 P-256 橢圓曲線[^46]，截至 2026-12 沒有查到 Wi-Fi 聯盟的後量子公告。家用與辦公室網路維持 WPA3，網頁與 App 的連線另外有 TLS 保護。
- **VPN 與 IPsec**：商用 VPN 對 PQC 的支援程度不一，企業網路規劃時要納入評估，WireGuard 的做法見上方的 WireGuard 一節。
- **自己管理的伺服器**：SSH 用戶端要確認實際協商到後量子金鑰交換，`ssh -v` 輸出的 `kex: algorithm` 就是結果。以 2026-12 的 macOS 為例，內建 ssh 的預設順序把 `ecdh-sha2-nistp256` 排在後量子演算法前面，需要在 `~/.ssh/config` 用 `KexAlgorithms` 指定順序。伺服器的 OpenSSH 要 8.5 以上才有 sntrup761x25519，TLS 若用 OpenSSL，要 3.5 以上才能提供 X25519MLKEM768。網站憑證要確認憑證鏈裡沒有 ECDSA P-256 的 CA，用 `openssl s_client -showcerts` 取出每一層，再以 `openssl x509 -noout -text` 看金鑰類型，在 2027-03-15 之前換發。
- **長期文件加密**：法務文件、醫療紀錄與研究資料要先確認十年後是否仍須保密，需要的話就改用 PQC 加密。
- **硬體安全模組（HSM）**：金融與醫療領域的 HSM 需要供應商提供 PQC 演算法，更新週期長。

個人與一般組織現在不需要急著手動部署 PQC，可以先做的有三件：

- 採用會自動更新到 PQC 的工具，例如主流瀏覽器、Signal 與 Cloudflare。
- 盤點需要長期保密的資料，HNDL 風險高的先處理。
- 採購硬體與 SaaS 服務時，把 PQC 路線圖納入評估。

## 台灣、香港與新加坡的合規時程

各地的監理時程大致跟隨 NIST 與歐盟。以下狀態在 2026-10 依主管機關的公告查核，台灣的政府憑證與網站兩項在 2026-12 補上。

台灣的情況分三個領域：

- **政府與產業**：數位發展部數位產業署在 2025-04 發布《後量子密碼遷移指引》1.0 版，給產業參考的遷移步驟是擬定量子準備計畫、盤點密碼資產、與技術供應商討論、確認供應鏈的準備程度[^47]。政府機關內部系統的轉換，資安署計畫在 2026 年底發布推動策略與實務參考手冊[^48]。
- **政府憑證**：自然人憑證的憑證機構使用 RSA 2048 金鑰[^49]，不在這次 P-256 的範圍內。政府機關公開金鑰基礎建設的憑證政策在 2026-06 的 2.0.3 版新增後量子密碼的規範，列出 ML-DSA 與 ML-KEM，沒有查到啟用時程[^50]。數位憑證皮夾的 App 以 P-256（ES256）產生持有者的金鑰[^51]。
- **政府網站的憑證鏈**：2026-12-08 以 openssl 檢查，www.gov.tw 與 wallet.gov.tw 的憑證鏈經過 P-256 的中繼憑證（Google Trust Services 的 WE1），依 Chrome 的公告，2027-03-15 之前要改由其他中繼憑證簽發，才不會出現整頁警告[^17]。數位發展部、金管會等網站走 RSA 的憑證鏈，不受影響。
- **金融**：金融監督管理委員會在 2026-06 發布《金融業後量子密碼遷移參考指引》，作為金融機構辦理遷移的參考。指引分三個階段，2026–2027 年建立治理架構、密碼技術清冊與加密敏捷性的基礎，2027–2029 年推動試辦驗證與共同測試，至 2035 年優先完成高風險與高關鍵系統的遷移[^52]。
- **醫療**：電子病歷與醫療影像需要長期保存（《醫療法》規定病歷至少保存 7 年，部分影像與追蹤資料保存更久），HNDL 風險高，可能是台灣最早需要主動規劃 PQC 的領域。

香港金融管理局（HKMA）在 2026-07 發布銀行業量子準備白皮書與第一期量子準備指數（Quantum Preparedness Index），第一期分數是 2.3 分（滿分 10 分），目標是 2030 年全行業達到 10 分[^53]。證券及期貨事務監察委員會（SFC）是另一個相關的監管機關，病歷等長期資料的保存規範也與台灣不同。

新加坡金融管理局（MAS）在 2024-02 向金融機構發布量子相關資安風險的建議（advisory），重點是提升加密敏捷性，屬建議性質，沒有訂出遷移期限[^54]。

跨地區通用的判斷仍是依循 NIST 與歐盟的時程，先處理 HNDL 風險高的長期資料。

## 相關閱讀

- [AI 破解加密的傳言與各方的後量子應對](/articles/ai-encryption-rumours/)
- [端對端加密的協定機制](/articles/e2ee-protocols/)
- [零知識身分驗證與支付](/articles/zk-identity-payments/)
- [去中心化網站發布](/articles/dweb-ipfs-onion/)
- [威脅模型如何建立](docs:basics/threat-model/)
- [記者保護消息來源](docs:scenarios/journalist/)
- [架設 Tor WebTunnel 橋接](/join/setup-tor-webtunnel/)

[^1]: [NIST IR 8547: Transition to Post-Quantum Cryptography Standards](https://csrc.nist.gov/pubs/ir/8547/final) - NIST
[^2]: [A Coordinated Implementation Roadmap for the Transition to Post-Quantum Cryptography](https://digital-strategy.ec.europa.eu/en/library/coordinated-implementation-roadmap-transition-post-quantum-cryptography) - 歐盟執委會
[^3]: [The Commercial National Security Algorithm Suite 2.0 and Quantum Computing FAQ](https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0_FAQ_.PDF) - 美國國家安全局
[^4]: [Timelines for migration to post-quantum cryptography](https://www.ncsc.gov.uk/guidance/pqc-migration-timelines) - 英國國家網路安全中心
[^5]: [NCSC advises urgent action on migration to post-quantum cryptography](https://www.ncsc.gov.uk/news/ncsc-advises-urgent-action-on-migration-to-post-quantum-cryptography) - 英國國家網路安全中心
[^6]: [NIST IR 8545: Status Report on the Fourth Round of the PQC Standardization Process](https://nvlpubs.nist.gov/nistpubs/ir/2025/NIST.IR.8545.pdf) - NIST
[^7]: [NIST Selects HQC as Fifth Algorithm for Post-Quantum Encryption](https://www.nist.gov/news-events/news/2025/03/nist-selects-hqc-fifth-algorithm-post-quantum-encryption) - NIST
[^8]: [anthropics/formal-math: lattices](https://github.com/anthropics/formal-math/tree/main/lattices) - Anthropic
[^9]: [Initial Assessment of Anthropic's Findings on Lattice Cryptography](https://cirg.org/statements/1/) - Cryptography Incident Review Group
[^10]: [Post-quantum cryptography is still safe](https://blog.cloudflare.com/pq-is-still-safe/) - Cloudflare
[^11]: [NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security Systems](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/) - 美國國家安全局
[^12]: [Joint Statement from ONCD, NSA, and CISA](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/) - 美國國家安全局
[^13]: [Joint statement from Anthropic and OpenAI on recent advances in cryptography](https://www.anthropic.com/news/joint-statement-cryptography) - Anthropic
[^14]: [What to Make of the NSA Advisory](https://words.filippo.io/nsa-advisory/) - Filippo Valsorda
[^15]: [The Post-Quantum Push: What the NSA Advisory Means, and What It Doesn't](https://www.bitsight.com/blog/what-the-nsa-post-quantum-pqc-advisory-means-for-security-teams) - Bitsight
[^16]: [Cloudflare will be fully post-quantum in 2027](https://blog.cloudflare.com/project-quantum-leap/) - Cloudflare
[^17]: [Keeping HTTPS connections safe in Chrome](https://blog.google/security/keeping-https-connections-safe-in-chrome/) - Google
[^18]: [A new path for Kyber on the web](https://security.googleblog.com/2024/09/a-new-path-for-kyber-on-web.html) - Google Security Blog
[^19]: [Post-quantum cryptography support](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-support/) - Cloudflare
[^20]: [Prepare your network for quantum-secure encryption in TLS](https://support.apple.com/en-us/122756) - Apple
[^21]: [Get ahead with quantum-secure cryptography](https://developer.apple.com/videos/play/wwdc2025/314/) - Apple WWDC25
[^22]: [Post-quantum cryptography for all](https://blog.cloudflare.com/post-quantum-for-all/) - Cloudflare
[^23]: [ML-KEM post-quantum TLS now supported in AWS KMS, ACM, and Secrets Manager](https://aws.amazon.com/blogs/security/ml-kem-post-quantum-tls-now-supported-in-aws-kms-acm-and-secrets-manager/) - AWS
[^24]: [Future-proofing data integrity: Quantum-safe digital signatures in Cloud KMS](https://cloud.google.com/blog/products/identity-security/future-proofing-data-integrity-quantum-safe-digital-signatures-in-cloud-kms) - Google Cloud
[^25]: [Signal Protocol and Post-Quantum Ratchets](https://signal.org/blog/spqr/) - Signal
[^26]: [OpenSSH Release Notes](https://www.openssh.org/releasenotes.html) - OpenSSH
[^27]: [age v1.3.0](https://github.com/FiloSottile/age/releases/tag/v1.3.0)、[age v1.4.0](https://github.com/FiloSottile/age/releases/tag/v1.4.0) - age
[^28]: [RFC 9980: Post-Quantum Cryptography in OpenPGP](https://www.rfc-editor.org/info/rfc9980/) - IETF / RFC Editor
[^29]: [sequoia-openpgp NEWS](https://gitlab.com/sequoia-pgp/sequoia/-/blob/main/openpgp/NEWS) - Sequoia PGP
[^30]: [GnuPG 2.5.0 released for public testing](https://lists.gnupg.org/pipermail/gnupg-announce/2024q3/000484.html)、[GnuPG 2.5.13 released](https://lists.gnupg.org/pipermail/gnupg-announce/2025q4/000498.html) - GnuPG
[^31]: [Plans for Post-Quantum Cryptography in GnuPG](https://lists.gnupg.org/pipermail/gnupg-users/2026-April/068249.html) - gnupg-users
[^32]: [Specification for Kyber in GnuPG](https://lists.gnupg.org/pipermail/gnupg-devel/2024-May/035558.html) - gnupg-devel
[^33]: [Post-Quantum Cryptography in Tor's TLS Layer: Help needed!](https://forum.torproject.org/t/tor-relays-post-quantum-cryptography-in-tors-tls-layer-help-needed/21288) - Tor Project Forum
[^34]: [Proposal 355: Options for postquantum circuit extension handshakes](https://spec.torproject.org/proposals/355-revisiting-pq.html) - Tor Project
[^35]: [Creating and extending circuits](https://spec.torproject.org/tor-spec/create-created-cells.html) - Tor Specifications
[^36]: [Quantum-resistant tunnels are now the default on desktop](https://mullvad.net/en/blog/quantum-resistant-tunnels-are-now-the-default-on-desktop) - Mullvad
[^37]: [The new post-quantum guidance](https://mullvad.net/en/blog/the-new-post-quantum-guidance) - Mullvad
[^38]: [Rosenpass](https://rosenpass.eu/) - Rosenpass
[^39]: [Post-quantum key exchange in Tailscale v1.106](https://tailscale.com/blog/pqc-key-exchange) - Tailscale
[^40]: [Quantum-resistant crypto（matrix-org/matrix-spec#975）](https://github.com/matrix-org/matrix-spec/issues/975) - Matrix
[^41]: [2026-05-21 Minutes of the Server Certificate Working Group](https://cabforum.org/2026/05/21/2026-05-21-minutes-of-the-server-certificate-working-group/) - CA/Browser Forum
[^42]: [DNSSEC](https://developers.cloudflare.com/dns/dnssec/) - Cloudflare
[^43]: [Domain Name System Security (DNSSEC) Algorithm Numbers](https://www.iana.org/assignments/dns-sec-alg-numbers/dns-sec-alg-numbers.xhtml) - IANA
[^44]: [APK signature scheme v2](https://source.android.com/docs/security/features/apksigning/v2) - Android Open Source Project
[^45]: [Archive Signing Keys](https://ftp-master.debian.org/keys.html) - Debian
[^46]: [hostapd.conf](https://git.w1.fi/cgit/hostap/plain/hostapd/hostapd.conf) - hostap
[^47]: [數產署攜手後量子資安產業聯盟發布「後量子密碼遷移指引」](https://moda.gov.tw/ADI/news/latest-news/16090) - 數位發展部數位產業署
[^48]: [資安署規劃年底公布量子遷移政策　籲公部門及早部署](https://www.informationsecurity.com.tw/article/article_detail.aspx?aid=13220) - 資安人
[^49]: [內政部憑證管理中心憑證實務作業基準 v2.1](https://moica.nat.gov.tw/moica//upload/law/18e8906dc57000004f9d.pdf) - 內政部憑證管理中心
[^50]: [政府機關公開金鑰基礎建設憑證政策 v2.0.3](https://grca.nat.gov.tw/download/gpki_CP_v2.0.3.pdf) - 政府憑證總管理中心
[^51]: [TWDIW-official-app](https://github.com/moda-gov-tw/TWDIW-official-app) - 數位發展部
[^52]: [金管會發布「金融業後量子密碼遷移參考指引」 引導金融機構強化量子風險整備](https://www.fsc.gov.tw/ch/home.jsp?id=96&parentpath=0%2C2&mcustomize=news_view.jsp&dataserno=202606180001&dtable=News) - 金融監督管理委員會
[^53]: [HKMA launches quantum preparedness whitepaper and index to support banking sector's readiness for quantum era](https://www.hkma.gov.hk/eng/news-and-media/press-releases/2026/07/20260727-3/) - 香港金融管理局
[^54]: [Advisory on Addressing the Cybersecurity Risks Associated with Quantum](https://www.mas.gov.sg/regulation/circulars/advisory-on-addressing-the-cybersecurity-risks-associated-with-quantum) - 新加坡金融管理局
