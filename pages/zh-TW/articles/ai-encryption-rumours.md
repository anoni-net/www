---
title: AI 破解加密的傳言與各方的後量子應對
description: 到 2026 年 12 月 8 日，NSA 與 AI 公司都沒有公開受影響的演算法。整理各方說明、混合金鑰交換、BN254 警告與加密貨幣的量子風險，以及一般使用者可以做的事。
date: 2026-12-08
---

12 月初，「AI 破解了加密」的說法跟著 Anthropic 的格密碼論文、NSA 要求加速改用後量子密碼這兩則新聞流傳開來，各國機關與科技公司也在同一週加快換上能抵禦量子電腦的加密。到 12 月 8 日，NSA 與 AI 公司都沒有公開受影響的演算法，公開資料裡也沒有在用的加密被實際破解的紀錄，多數人不需要停用任何加密工具。

## 目前的狀況

- **受影響的演算法**：NSA 與 AI 公司都沒有公開是哪些演算法，公開資料裡也沒有在用的加密被實際破解的紀錄
- **論文與 NSA 的發現是兩件事**：Anthropic 公開的格密碼（後量子加密使用的數學）論文，攻擊需要遠超過現有規模的量子電腦，離攻破已標準化的後量子演算法還很遠。NSA 要求加速遷移時提到的，是 AI 公司向美國政府通報、影響部分在用密碼的發現。依 Anthropic 與 OpenAI 的聯合聲明，那是研究人員測試未發布的模型時另外找到的弱點，與論文無關
- **後量子標準**：NIST 表示對已發布的後量子標準仍有信心，兩家 AI 公司的聲明也寫明後量子標準不受影響
- **暫停研究的報導**：路透社報導 Google、OpenAI 與 Anthropic 應 NSA 要求暫停用 AI 做密碼學研究，當事方還沒有回應
- **遷移時程**：NSA 與 Cloudflare 加快改用後量子密碼。Chrome 與 Edge 計畫在 2027 年 3 月 15 日前停止信任金鑰為 P-256 的憑證機構，沒有換發憑證的網站會出現警告。台灣的金管會對金融業的指引與資安署對政府機關的規劃（資安署的部分依媒體報導），都以 2035 年為改用後量子密碼的目標
- **一般使用者**：保持 Signal 與瀏覽器更新即可，不必換工具
- **Tor 與 VPN**：Tor Project 還沒有發布正式說明，核心開發者表示 Tor 更換金鑰演算法的時程已經加快。WireGuard 的作者建議使用者加上預先共享金鑰（兩端事先設好、混進金鑰交換的額外金鑰），並開始規劃 WireGuard v2，見 [Tor、Tails 與 VPN 的應對](#tor-vpn)
- **加密貨幣**：以太坊基金會另外發布 BN254 曲線的安全警告，與 AI 的消息無關。基金會建議匿名支付工具 Tornado Cash 的使用者在接下來幾週內，把存在裡面的資金提領到自己的錢包，見[加密貨幣與匿名支付](#crypto)

## 各方的說明

11 月 30 日，Anthropic 公開四篇格密碼的數學論文，結果由內部研究用的 AI 模型找到[^1]。格密碼是後量子加密的數學基礎，論文的攻擊需要遠超過現有規模的量子電腦，事先審閱的密碼學家也初步評估離攻破已標準化的演算法還很遠，但預期攻擊還會再改進[^2]。

12 月 2 日，美國國家安全局（NSA）要求國安系統立即加速改用後量子密碼，理由是 AI 公司向美國政府通報了影響部分在用密碼的發現[^3]。NSA 與其他機關的聯合聲明同時寫明，新的進展還不構成立即且廣泛的威脅[^4]。

12 月 5 日 Anthropic 與 OpenAI 的聯合聲明寫明，NSA 提到的發現是研究人員測試未發布的模型時另外找到的弱點，與格密碼論文無關，也不影響後量子標準[^5]。英國國家網路安全中心（NCSC）的技術長也證實這項發現是新的而且成立[^6]。

NSA 與兩家公司都沒有指名受影響的演算法。NSA 公告的第一步是請各機關盤點自己用到的演算法，特別標出 NSA 的 CNSA 2.0 與 CNSA 1.0 核准清單以外的演算法，例子包含 EdDSA，以及 P-384、P-521 以外的橢圓曲線[^7]。

密碼學家 Filippo Valsorda 依這份清單推測，瀏覽器與 SSH 常用的橢圓曲線很可能已被破解或大幅削弱[^8]，資安公司 Bitsight 則認為這份清單只是盤點用的檢查表[^9]，NSA 沒有證實任何一種讀法。Let's Encrypt、Tor 與 WireGuard 隨後也都表示會往更長的曲線或後量子演算法移動[^10][^11][^12]。

接著，美國國家標準與技術研究院（NIST）表示對後量子標準仍有信心，很快會發布修訂後、更積極的舊演算法汰換時程[^13]。路透社 12 月 6 日引述知情人士，Google、OpenAI 與 Anthropic 已應 NSA 的要求暫停用 AI 做密碼學研究，三家公司與 NSA 都沒有立即回應置評請求[^14]。

業者的時程也跟著提前。Cloudflare 把全面改用後量子加密的目標從 2029 年提前到 2027 年[^15]。Chrome 與 Edge 都計畫最晚在 2027 年 3 月 15 日停止信任使用 P-256 金鑰的憑證機構，屆時沒換憑證的網站會出現整頁警告[^16][^17]。

Mozilla 12 月 3 日的說明寫明沒有被告知發現的內容，但假設至少一種廣泛部署的公鑰密碼已在國家級攻擊者的能力範圍內，對高價值目標是「立即但範圍窄」的威脅[^18]。

台灣的數位發展部資安署預計在今年底前發布政府機關的後量子密碼遷移政策，並擬訂實務參考手冊[^19]，依 12 月 4 日的媒體報導，目標是 2035 年完成整體政府機關的遷移[^20]。金管會 6 月的指引也建議金融業在 2035 年前完成遷移，實際期程會依國際標準滾動調整[^21]。兩者針對機關與業者，一般使用者不需要因此做什麼。

## 對一般使用者的影響

一般使用者要留意的風險稱為「現在收集、未來解密」（harvest now, decrypt later）。有人今天錄下加密的連線，存起來等日後有能力時再解開，現在看起來安全的訊息，幾年後可能被讀到。

影響的大小取決於內容要保密多久。日常的瀏覽與聊天，過幾年多半已經不重要。病歷、法律文件、消息來源的身分，或在高風險地區的通訊，十年後被解開仍會傷害當事人，這類內容最需要優先用上後量子的保護。

不必因此刪除帳號或停用加密工具。Signal 已經用上後量子的保護，主流瀏覽器連到支援的網站時也會用上，多數人保持軟體更新即可。

## 混合金鑰交換 { #hybrid }

各方這次的應對，多半是在原本的演算法旁邊再加上一個能抵禦量子電腦的演算法，稱為混合（hybrid）做法。以瀏覽器用的 X25519MLKEM768 為例，連線時同時用傳統的 X25519 與後量子的 ML-KEM 各算出一份金鑰，再合成實際加密用的那一把。

攻擊者要兩種都破解，才能解開錄下的連線。NSA 提到的弱點如果落在 X25519 這類橢圓曲線，ML-KEM 那一半仍然擋著。

保留傳統演算法，是因為後量子演算法受密碼學界檢驗的時間還短，2022 年就有一個 NIST 評選中的候選演算法 SIKE 被人用一般電腦破解[^22]。混合之後，就算後量子那一半出了問題，安全性也不會低於只用傳統演算法的時候。Signal、Tor 中繼節點之間的連線、age 1.4.0 與 Tailscale 1.106 都採用混合設計[^23][^24][^25]。

混合做法目前主要用在金鑰交換，保護的是連線與檔案的內容。網站憑證用來證明網站身分的簽章仍用傳統演算法，Chrome 與 Edge 會先淘汰 P-256 金鑰的憑證機構，後量子的憑證預計 2027 年初開始提供[^16]。

## Tor、Tails 與 VPN 的應對 { #tor-vpn }

Tor 電路的金鑰握手與 WireGuard 的金鑰交換都用 X25519，屬於 Valsorda 推測可能被削弱的 256 位元橢圓曲線，NSA 沒有證實這個推測。到 12 月 8 日，Tor Project 與 Tails 都還沒有發布正式說明。Tor 與 Tails 的使用者沒有需要自行調整的設定，Tor Project 推出後量子的版本後，使用者更新軟體就能用上。

Tor 的核心開發者 Nick Mathewson 12 月 4 日在中繼營運者的郵件論壇回覆，Tor 更換金鑰演算法的時程「確實已經加快」，X448 曲線看來是可能的替代選項[^11]。目前 Tor 只有最外層的 TLS 換上混合的 X25519MLKEM768，電路金鑰的握手與洋蔥服務的位址還沒有後量子版本（各層的現況見[後量子密碼概觀](/articles/post-quantum/)）。

中繼與橋接的營運者可以先把 tor 連結的 OpenSSL 升到 3.5 以上，讓最外層用上後量子。使用者保持 Tor Browser 與 Tails 更新即可。

WireGuard 的作者 Jason Donenfeld 12 月 2 日在郵件論壇建議，擔心這次進展的人可以使用 WireGuard 原本就有的預先共享金鑰（兩端事先設好、混進金鑰交換的額外金鑰），也可以在隧道裡另外執行後量子金鑰交換，再把結果放進預先共享金鑰。他也表示已開始規劃 WireGuard v2[^12]。

Mullvad 用的是在隧道裡另外執行後量子金鑰交換的做法，12 月 7 日的說明寫明 app 預設開啟後量子隧道[^26]。這份說明把原因寫成橢圓曲線已被一般電腦破解，依據是 Valsorda 等人的文章，其他一手來源都沒有這樣寫。

OpenVPN 12 月 4 日公布的計畫，是兩端的 OpenSSL 都在 3.5 以上時協商混合的 X25519MLKEM768[^27]。

用 VPN 的人可以在 app 的設定裡確認後量子選項有開啟（Mullvad 稱為 Quantum-resistant tunnel），自行匯入 WireGuard 設定檔的人要另外設定預先共享金鑰。服務商沒有提供後量子選項時，VPN 連線就只有傳統橢圓曲線的保護，需要長期保密的內容，建議改用已有後量子保護的 Signal 傳送。社群的 VPN 服務 Vessel 已替每台裝置設好預先共享金鑰（見[社群服務的檢查](#services)）。

## 加密貨幣與匿名支付 { #crypto }

用過 Tornado Cash 這類以太坊匿名支付工具的人，現在就有一件與量子電腦無關的事要處理。以太坊基金會 12 月 6 日發布安全警告，零知識證明常用的 BN254 曲線應視為不安全，沒有量子電腦的攻擊者也包含在內[^28]。Tornado Cash、RAILGUN 與 Privacy Pools 都依賴這條曲線，一般錢包裡的 ETH 與代幣不受這項警告影響。

基金會建議 Tornado Cash 使用者在接下來幾週內，把資金逐筆提領到自己控制的錢包，過程中要提防假冒的網站與救援服務。RAILGUN 與 Privacy Pools 的使用者請看各自專案的說明。公告沒有說明 BN254 為何不安全，也沒有提到 NSA 或 AI 公司的發現。

量子電腦的風險在更遠的未來，但區塊鏈上的交易永久公開、任何人都能保存，等於已經被「現在收集」。比特幣、以太坊與 Monero 的簽章都建立在橢圓曲線上（與 BN254 是不同的曲線），曲線一旦被量子電腦破解，鏈上公開過的公鑰可能被算出私鑰、資金被轉走。隱私幣還多一層風險，過去交易的匿名性可能被回溯揭露。

各專案的轉換多半在這次事件之前就已開始規劃，都還沒上線。比特幣的 BIP-360 草案提出新的位址類型，避免公鑰長期公開在鏈上，後量子簽章留待之後的提案[^29]。Zcash 已定案的 ZIP 2005 規劃新的遮蔽池（Zcash 存放匿名資金的地方），曲線被破解、舊協定停用之後，持有人仍能取回裡面的資金[^30]。舊遮蔽池的資金要先移進新的遮蔽池，才受這項保護。

Monero 研究實驗室的討論寫明，即將採用的新位址格式還擋不住量子攻擊者，只要知道一個錢包位址，就能還原該錢包大部分的收款與金額[^31]。公開張貼捐款位址的組織要特別留意，能擋住量子攻擊的後量子加密要等再之後的位址格式。隱私幣、混幣器與其他匿名支付方式的差異與法律風險，整理在文件站的[加密貨幣的隱私光譜](docs:tools/crypto-privacy-spectrum/)與[匿名支付研究專題](/join/payments-research/)。

## 你可以怎麼做

- **保持更新**：Signal 與主流瀏覽器都已加入後量子的混合金鑰交換（同時用傳統與後量子演算法產生加密金鑰），保護隨軟體更新自動啟用，瀏覽器要連到也支援的網站才會用上。Signal 與瀏覽器各自保護到哪裡，見文件站的[端對端加密的保護範圍](docs:basics/e2ee/)
- **不必換工具**：已經在用 Signal 的人維持原狀，換到還沒支援後量子的工具，保護反而變少。Matrix 的加密到 12 月還沒有後量子機制，需要長期保密的內容建議用 Signal
- **硬體金鑰與 passkey**：繼續使用，防釣魚的效果仍遠高於密碼。YubiKey 的韌體寫入後無法更新[^32]，手上的金鑰不會因為更新變成後量子。目前也還沒有可以正式使用的後量子硬體金鑰（Yubico 的版本還在測試階段，官方寫明不適合正式使用[^33]），手上的金鑰不必提早汰換。各種硬體金鑰功能用的演算法與過渡做法，可以參考 Viktor Petersson 的整理[^34]
- **長期保存的檔案**：十年後仍需保密的檔案，可以用後量子金鑰加密。文件站的 [age 檔案加密工具](docs:utils/age/)預設產生後量子金鑰，在瀏覽器裡就能加密。命令列的 age 從 12 月 1 日發布的 1.4.0 版起也是如此
- **自己管理伺服器**：確認 SSH 與 TLS 實際協商到後量子金鑰交換。網站憑證若由 P-256 金鑰的憑證機構簽發，要在 2027 年 3 月 15 日前換發。要換哪些演算法、換成什麼，整理在下方的[演算法的替換清單](#replace)

## 演算法的替換清單 { #replace }

下表給自己管理網站、伺服器或 VPN 的人，也可以直接轉給負責的 IT 人員。NSA 沒有點名受影響的演算法，所以每一列都寫出依據，可能是有期限的瀏覽器政策、現在就能做的升級，或後量子版本還沒普及前的過渡做法。

| 用在哪裡 | 目前常見的演算法 | 換成 | 期限與依據 |
|---|---|---|---|
| 網站憑證鏈裡的憑證機構（中繼與根憑證） | ECDSA P-256 | 請憑證機構或託管業者換發，改由不使用 P-256 的憑證機構簽發，Chrome 建議選符合 CNSA 1.0 的憑證機構 | 2027 年 3 月 15 日前，之後 Chrome 與 Edge 會顯示整頁警告[^16][^17] |
| 網站自己的憑證金鑰 | ECDSA P-256 | ECDSA P-384 或 RSA 3072，後量子的 Merkle Tree Certificates（MTC）預計 2027 年初開始提供 | Chrome 與 Edge 建議，沒有期限[^16][^17]。Let's Encrypt 也建議申請時預設 P-384 或 RSA 3072[^10] |
| 網站連線（TLS）的金鑰交換 | X25519、P-256 | 混合的 X25519MLKEM768 | 現在就能升級，OpenSSL 3.5 起預設提供[^35] |
| SSH 連線的金鑰交換 | curve25519-sha256、ecdh-sha2-nistp256 | 混合的 mlkem768x25519-sha256 | OpenSSH 10.0 起預設，兩端都要支援[^36] |
| SSH 的主機與登入金鑰 | ssh-ed25519、ecdsa-sha2-nistp256 | 混合簽章 ssh-mldsa44-ed25519。需要把金鑰留在硬體金鑰裡時，暫時改用 YubiKey PIV 的 P-384，或韌體 5.7.4 起的 RSA 3072、4096[^37] | OpenSSH 10.5 起可用，兩端都要升級[^36]。NSA 的盤點清單把 EdDSA 與 P-384、P-521 以外的曲線列為要標出的項目[^7] |
| 內部自建的憑證系統（VPN、內網、裝置） | ECDSA P-256、RSA 2048 | 後量子簽章 ML-DSA，暫時做不到時根憑證用 RSA 3072 或 P-384 | NSA 公告建議根憑證用 RSA 3072 或 P-384[^7] |
| VPN | WireGuard 與 IPsec 的橢圓曲線金鑰交換 | WireGuard 加上以後量子演算法產生的預先共享金鑰，IPsec 加上 ML-KEM | 防範現在收集、未來解密，各家的做法見 [Tor、Tails 與 VPN 的應對](#tor-vpn) |
| 檔案與郵件加密 | age 的 X25519 金鑰、PGP 的 RSA 或 Curve25519 金鑰 | age 1.4.0 的後量子金鑰，PGP 的後量子支援各軟體還不一致 | 需要長期保密的先換[^24] |
| 軟體與韌體簽章 | RSA、ECDSA、EdDSA | 後量子簽章 ML-DSA 或 SLH-DSA | NIST 的時程，所有會被量子電腦破解的公鑰演算法 2030 年後不建議使用，2035 年後禁止使用[^38] |
| 對稱加密與雜湊 | AES、SHA-256、SHA-1 | AES 與 SHA-256 以上不必更換，SHA-1 換成 SHA-256 以上 | NIST 評估 AES-128 與 SHA-256 以上仍符合後量子的安全等級，SHA-1 在 2030 年後禁用[^38] |

上表 NIST 的 2035 年是 10 月定案的時程，NIST 在 12 月的聲明寫明很快會發布更積極的修訂版[^13]，期限可能再提前。

網站的憑證鏈可以用 `openssl s_client -showcerts` 取出每一層，再用 `openssl x509 -noout -text` 檢查，憑證機構那幾層的 `ASN1 OID` 出現 `prime256v1` 就是 P-256。網站放在 Cloudflare 或其他託管服務後面時，憑證機構由業者選擇，請直接詢問業者的換發計畫。

金鑰交換多半升級軟體即可，關鍵在系統的 OpenSSL。OpenSSL 要 3.5 以上才內建 ML-KEM，3.5 也是長期支援版本[^35]。nginx、Apache、Postfix、curl 與 Python 的 ssl 這類用系統 OpenSSL 的程式，要等系統的 OpenSSL 升到 3.5，才能用 X25519MLKEM768 做金鑰交換。常見發行版附的版本如下，2026-12-08 依各發行版的套件庫查詢[^39][^40][^41]：

| 發行版 | 附的 OpenSSL | 內建 ML-KEM |
|---|---|---|
| Ubuntu 22.04 LTS | 3.0.2 | 沒有 |
| Ubuntu 24.04 LTS | 3.0.13 | 沒有 |
| Ubuntu 25.04 | 3.4.1 | 沒有 |
| Ubuntu 25.10 | 3.5.3 | 有 |
| Ubuntu 26.04 LTS | 3.5.5 | 有 |
| Debian 12（bookworm） | 3.0.20 | 沒有 |
| Debian 13（trixie） | 3.5.9 | 有 |
| Alpine 3.20、3.21 | 3.3.7 | 沒有 |
| Alpine 3.22 以上 | 3.5.10 | 有 |

升到 3.5 之後，nginx 不必改設定就會提供 X25519MLKEM768，但設定裡寫死的金鑰交換清單仍會擋掉後量子。例如 `ssl_ecdh_curve X25519:prime256v1:secp384r1` 裡沒有 X25519MLKEM768，就不會協商後量子，升級時要把它加進清單，或移除這一行改用 OpenSSL 的預設值[^42]。

容器映像的 OpenSSL 取決於映像的基底發行版，以 Debian 13 或 Alpine 3.22 以上為基底的映像，就算在 Ubuntu 24.04 的主機上執行，內建的也是 3.5。瀏覽器與 Go 寫的程式不用系統的 OpenSSL，不受上表影響。

SSH 用 `ssh -v` 看輸出的 `kex: algorithm`，其餘檢查方法見[後量子密碼概觀](/articles/post-quantum/)。

## 社群服務的檢查 { #services }

我們也盤點了社群自己的服務。社群網站由 Cloudflare 代為接收連線，瀏覽器到 Cloudflare 的這一段已經支援後量子金鑰交換，Cloudflare 連回社群主機的那一段也已經支援。

社群主機之間的管理連線已經改用後量子金鑰交換。Vessel 裝置檢測的報告與研究資料，這週也改用 age 的後量子金鑰加密。

社群主機還沒完成的有兩項。網站主機已經完成，其餘主機的 TLS 會隨作業系統升級陸續換上後量子金鑰交換。社群網站的憑證目前由 P-256 金鑰的憑證機構簽發，會在 2027 年 3 月 15 日前換掉。

協作與通訊工具有一部分要等各自的開發團隊。CryptPad 分享文件與確認編輯者身分用的是 X25519 與 Ed25519，後量子的版本要等 CryptPad 推出。Matrix 的加密還沒有後量子機制，需要長期保密的內容建議改用 Signal。電子報的 PGP 簽章（讓收件人確認信件出自社群）用 Ed25519 金鑰，GnuPG 還不支援後量子簽章，暫時維持原狀。

Vessel 替每台裝置另外設了一把預先共享金鑰，防範有人先錄下連線、日後再解密。

## 相關閱讀

- [後量子密碼概觀](/articles/post-quantum/)
- [AI 找到的格密碼攻擊與 NSA 加速後量子轉換的要求](news:2026/12/nsa-pqc-lattice/)
- [端對端加密的保護範圍](docs:basics/e2ee/)
- [加密貨幣的隱私光譜](docs:tools/crypto-privacy-spectrum/)

[^1]: [anthropics/formal-math: lattices](https://github.com/anthropics/formal-math/tree/main/lattices) - Anthropic
[^2]: [Initial Assessment of Anthropic's Findings on Lattice Cryptography](https://cirg.org/statements/1/) - Cryptography Incident Review Group
[^3]: [NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security Systems](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-national-security-systems/) - 美國國家安全局
[^4]: [Joint Statement from ONCD, NSA, and CISA](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/) - 美國國家安全局
[^5]: [Joint statement from Anthropic and OpenAI on recent advances in cryptography](https://www.anthropic.com/news/joint-statement-cryptography) - Anthropic
[^6]: [UK cyber agency confirms new encryption threat, separate from Anthropic research](https://therecord.media/uk-cryptography-cyber-encryption) - The Record
[^7]: [Immediate Actions to Push Toward Post-Quantum (PP-26-4956)](https://www.aha.org/system/files/media/file/2026/12/national-security-agency-cybersecurity-advisory-immediate-actions-to-push-toward-post-quantum-december-2026.pdf) - 美國國家安全局（美國醫院協會轉載）
[^8]: [What to Make of the NSA Advisory](https://words.filippo.io/nsa-advisory/) - Filippo Valsorda
[^9]: [The Post-Quantum Push: What the NSA Advisory Means, and What It Doesn't](https://www.bitsight.com/blog/what-the-nsa-post-quantum-pqc-advisory-means-for-security-teams) - Bitsight
[^10]: [Cryptographic Algorithm Plans and Recommendations](https://letsencrypt.org/2026/12/03/crypto-algorithms) - Let's Encrypt
[^11]: [On the emergency deprecation of 256-bit elliptic curve cryptography](https://lists.torproject.org/mailman3/hyperkitty/list/tor-relays@lists.torproject.org/thread/SXHMBMGZ5EYKBY5WAEUMDM4MDP2DU27H/) - tor-relays 郵件論壇
[^12]: [Post Quantum WireGuard, WireGuard v2, ongoing AI discoveries, and so forth](https://lists.zx2c4.com/pipermail/wireguard/2026-December/009817.html) - Jason A. Donenfeld
[^13]: [NIST Statement on Implications of Recent Research on Cryptographic Security](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security) - NIST
[^14]: [NSA is weighing restrictions on AI-powered cryptography work: Reuters](https://www.cnbc.com/2026/12/06/nsa-ai-restrictions-cryptography.html) - CNBC（轉載路透社）
[^15]: [Cloudflare will be fully post-quantum in 2027](https://blog.cloudflare.com/project-quantum-leap/) - Cloudflare
[^16]: [Keeping HTTPS connections safe in Chrome](https://blog.google/security/keeping-https-connections-safe-in-chrome/) - Google
[^17]: [Post-quantum certificate changes coming to Microsoft Edge](https://blogs.windows.com/msedgedev/2026/12/04/post-quantum-certificate-changes-coming-to-microsoft-edge/) - Microsoft Edge Blog
[^18]: [Accelerating our post-quantum transition](https://blog.mozilla.org/en/mozilla/post-quantum-transition/) - Mozilla
[^19]: [資通安全網路月報（115年7月）](https://moda.gov.tw/ACS/press/report/20430) - 數位發展部資通安全署
[^20]: [資安署：拚年底發布政府後量子密碼遷移策略　助盤點評估](https://www.cna.com.tw/news/afe/202612040272.aspx) - 中央社
[^21]: [金管會發布「金融業後量子密碼遷移參考指引」 引導金融機構強化量子風險整備](https://www.fsc.gov.tw/ch/home.jsp?id=96&parentpath=0%2C2&mcustomize=news_view.jsp&dataserno=202606180001&dtable=News) - 金融監督管理委員會
[^22]: [An efficient key recovery attack on SIDH](https://eprint.iacr.org/2022/975) - Wouter Castryck、Thomas Decru
[^23]: [Signal Protocol and Post-Quantum Ratchets](https://signal.org/blog/spqr/) - Signal
[^24]: [age v1.4.0](https://github.com/FiloSottile/age/releases/tag/v1.4.0) - age
[^25]: [Post-quantum key exchange in Tailscale v1.106](https://tailscale.com/blog/pqc-key-exchange) - Tailscale
[^26]: [The new post-quantum guidance](https://mullvad.net/en/blog/the-new-post-quantum-guidance) - Mullvad VPN
[^27]: [Migrating to Post-Quantum Cryptography: OpenVPN's Plan](https://blog.openvpn.net/ai-threat-to-encryption-post-quantum) - OpenVPN
[^28]: [A security warning about the BN254 curve](https://blog.ethereum.org/2026/12/06/bn254-security-warning) - Ethereum Foundation
[^29]: [BIP-360: Pay-to-Merkle-Root (P2MR)](https://github.com/bitcoin/bips/blob/master/bip-0360.mediawiki) - Bitcoin BIPs
[^30]: [ZIP 2005: Ironwood Quantum Recoverability](https://zips.z.cash/zip-2005) - Zcash
[^31]: [Post-quantum encryption（monero-project/research-lab#151）](https://github.com/monero-project/research-lab/issues/151) - Monero Research Lab
[^32]: [YubiKey 5 Series Firmware Overview](https://docs.yubico.com/hardware/yubikey/yk-tech-manual/yk5-firmware-overview.html) - Yubico
[^33]: [PQC Beta Program](https://www.yubico.com/pqc-beta-program/) - Yubico
[^34]: [Are Your Hardware Keys Still Safe? Steelmanning the NSA Panic](https://vpetersson.com/2026/12/05/are-your-hardware-keys-still-safe/) - Viktor Petersson
[^35]: [OpenSSL 3.5 Series Release Notes](https://openssl-library.org/news/openssl-3.5-notes/) - OpenSSL
[^36]: [OpenSSH Release Notes](https://www.openssh.org/releasenotes.html) - OpenSSH
[^37]: [PIV](https://docs.yubico.com/hardware/yubikey/yk-tech-manual/yk5-apps-piv.html) - Yubico
[^38]: [IR 8547, Transition to Post-Quantum Cryptography Standards](https://csrc.nist.gov/pubs/ir/8547/final) - NIST
[^39]: [openssl package in Ubuntu](https://launchpad.net/ubuntu/+source/openssl) - Launchpad
[^40]: [openssl](https://sources.debian.org/src/openssl/) - Debian Sources
[^41]: [openssl](https://pkgs.alpinelinux.org/packages?name=openssl) - Alpine Linux packages
[^42]: [Post-Quantum Cryptography (PQC) support in NGINX](https://blog.nginx.org/blog/pqc-nginx) - NGINX
