---
title: AI 破解加密的传言与各方的后量子应对
description: 到 2026 年 12 月 8 日，NSA 与 AI 公司都没有公开受影响的算法。整理各方说明、混合密钥交换、BN254 警告与加密货币的量子风险，以及一般用户可以做的事。
date: 2026-12-08
---

12 月初，「AI 破解了加密」的说法跟着 Anthropic 的格密码论文、NSA 要求加速改用后量子密码这两则新闻流传开来，各国机关与科技公司也在同一周加快换上能抵御量子计算机的加密。到 12 月 8 日，NSA 与 AI 公司都没有公开受影响的算法，公开数据里也没有正在使用的加密被实际破解的记录，多数人不需要停用任何加密工具。

## 目前的状况

- **受影响的算法**：NSA 与 AI 公司都没有公开是哪些算法，公开数据里也没有正在使用的加密被实际破解的记录
- **论文与 NSA 的发现是两件事**：Anthropic 公开的格密码（后量子加密使用的数学）论文，攻击需要远超过现有规模的量子计算机，离攻破已标准化的后量子算法还很远。NSA 要求加速迁移时提到的，是 AI 公司向美国政府通报、影响部分在用密码的发现。依 Anthropic 与 OpenAI 的联合声明，那是研究人员测试未发布的模型时另外找到的弱点，与论文无关
- **后量子标准**：NIST 表示对已发布的后量子标准仍有信心，两家 AI 公司的声明也写明后量子标准不受影响
- **暂停研究的报道**：路透社报道 Google、OpenAI 与 Anthropic 应 NSA 要求暂停使用 AI 做密码学研究，当事方还没有回应
- **迁移时间表**：NSA 与 Cloudflare 加快改用后量子密码。Chrome 与 Edge 计划在 2027 年 3 月 15 日前停止信任密钥为 P-256 的证书颁发机构，没有换发证书的网站会出现警告。台湾的金管会对金融业的指引与资通安全署对政府机关的规划（资通安全署的部分依媒体报道），都以 2035 年为改用后量子密码的目标
- **一般用户**：保持 Signal 与浏览器更新即可，不必换工具
- **Tor 与 VPN**：Tor Project 还没有发布正式说明，核心开发者表示 Tor 更换密钥算法的时间表已经加快。WireGuard 的作者建议用户加上预先共享密钥（两端事先设好、混进密钥交换的额外密钥），并开始规划 WireGuard v2，见 [Tor、Tails 与 VPN 的应对](#tor-vpn)
- **加密货币**：以太坊基金会另外发布 BN254 曲线的安全警告，与 AI 的消息无关。基金会建议匿名支付工具 Tornado Cash 的用户在接下来几周内，把存在里面的资金提取到自己的钱包，见[加密货币与匿名支付](#crypto)

## 各方的说明

11 月 30 日，Anthropic 公开四篇格密码的数学论文，结果由内部研究用的 AI 模型找到[^1]。格密码是后量子加密的数学基础，论文的攻击需要远超过现有规模的量子计算机，事先审阅的密码学家也初步评估离攻破已标准化的算法还很远，但预期攻击还会再改进[^2]。

12 月 2 日，美国国家安全局（NSA）要求国安系统立即加速改用后量子密码，理由是 AI 公司向美国政府通报了影响部分正在使用的密码的发现[^3]。NSA 与其他机关的联合声明同时写明，新的进展还不构成立即且广泛的威胁[^4]。

12 月 5 日 Anthropic 与 OpenAI 的联合声明写明，NSA 提到的发现是研究人员测试未发布的模型时另外找到的弱点，与格密码论文无关，也不影响后量子标准[^5]。英国国家网络安全中心（NCSC）的首席技术官也证实这项发现是新的而且成立[^6]。

NSA 与两家公司都没有指名受影响的算法。NSA 公告的第一步是请各机关盘点自己用到的算法，特别标出 NSA 的 CNSA 2.0 与 CNSA 1.0 核准清单以外的算法，例子包含 EdDSA，以及 P-384、P-521 以外的椭圆曲线[^7]。

密码学家 Filippo Valsorda 依这份清单推测，浏览器与 SSH 常用的椭圆曲线很可能已被破解或大幅削弱[^8]，安全公司 Bitsight 则认为这份清单只是盘点用的检查表[^9]，NSA 没有证实任何一种读法。Let's Encrypt、Tor 与 WireGuard 随后也都表示会往更长的曲线或后量子算法移动[^10][^11][^12]。

接着，美国国家标准与技术研究院（NIST）表示对后量子标准仍有信心，很快会发布修订后、更积极的旧算法淘汰时间表[^13]。路透社 12 月 6 日引述知情人士，Google、OpenAI 与 Anthropic 已应 NSA 的要求暂停使用 AI 做密码学研究，三家公司与 NSA 都没有立即回应置评请求[^14]。

厂商的时间表也跟着提前。Cloudflare 把全面改用后量子加密的目标从 2029 年提前到 2027 年[^15]。Chrome 与 Edge 都计划最晚在 2027 年 3 月 15 日停止信任使用 P-256 密钥的证书颁发机构，届时没换证书的网站会出现整页警告[^16][^17]。

Mozilla 12 月 3 日的说明写明没有被告知发现的内容，但假设至少一种广泛部署的公钥密码已在国家级攻击者的能力范围内，对高价值目标是「立即但范围窄」的威胁[^18]。

台湾的数字发展部资通安全署预计在今年底前发布政府机关的后量子密码迁移政策，并拟订实务参考手册[^19]，依 12 月 4 日的媒体报道，目标是 2035 年完成整体政府机关的迁移[^20]。金管会 6 月的指引也建议金融业在 2035 年前完成迁移，实际时间表会依国际标准滚动调整[^21]。两者针对政府机关与金融机构，一般用户不需要因此做什么。

## 对一般用户的影响

一般用户要留意的风险称为「现在收集、未来解密」（harvest now, decrypt later）。有人今天录下加密的连接，存起来等日后有能力时再解开，现在看起来安全的消息，几年后可能被读到。

影响的大小取决于内容要保密多久。日常的浏览与聊天，过几年多半已经不重要。病历、法律文档、消息来源的身份，或在高风险地区的通信，十年后被解开仍会伤害当事人，这类内容最需要优先用上后量子的保护。

不必因此删除账号或停用加密工具。Signal 已经用上后量子的保护，主流浏览器连到支持的网站时也会用上，多数人保持软件更新即可。

## 混合密钥交换 { #hybrid }

各方这次的应对，多半是在原本的算法旁边再加上一个能抵御量子计算机的算法，称为混合（hybrid）做法。以浏览器用的 X25519MLKEM768 为例，连接时同时用传统的 X25519 与后量子的 ML-KEM 各算出一份密钥，再合成实际加密用的那一把。

攻击者要两种都破解，才能解开录下的连接。NSA 提到的弱点如果落在 X25519 这类椭圆曲线，ML-KEM 那一半仍然挡着。

保留传统算法，是因为后量子算法受密码学界检验的时间还短，2022 年就有一个 NIST 评选中的候选算法 SIKE 被人用普通计算机破解[^22]。混合之后，就算后量子那一半出了问题，安全性也不会低于只用传统算法的时候。Signal、Tor 中继节点之间的连接、age 1.4.0 与 Tailscale 1.106 都采用混合设计[^23][^24][^25]。

混合做法目前主要用在密钥交换，保护的是连接与文件的内容。网站证书用来证明网站身份的签名仍用传统算法，Chrome 与 Edge 会先淘汰 P-256 密钥的证书颁发机构，后量子证书预计 2027 年初开始提供[^16]。

## Tor、Tails 与 VPN 的应对 { #tor-vpn }

Tor 电路的密钥握手与 WireGuard 的密钥交换都用 X25519，属于 Valsorda 推测可能被削弱的 256 位椭圆曲线，NSA 没有证实这个推测。到 12 月 8 日，Tor Project 与 Tails 都还没有发布正式说明。Tor 与 Tails 的用户没有需要自行调整的设置，Tor Project 推出后量子的版本后，用户更新软件就能用上。

Tor 的核心开发者 Nick Mathewson 12 月 4 日在中继运营者的邮件论坛回复，Tor 更换密钥算法的时间表「确实已经加快」，X448 曲线看来是可能的替代选项[^11]。目前 Tor 只有最外层的 TLS 换上混合的 X25519MLKEM768，电路密钥的握手与洋葱服务的地址还没有后量子版本（各层的现状见[后量子密码概观](/articles/post-quantum/)）。

中继与网桥的运营者可以先把 tor 链接的 OpenSSL 升到 3.5 以上，让最外层用上后量子。用户保持 Tor Browser 与 Tails 更新即可。

WireGuard 的作者 Jason Donenfeld 12 月 2 日在邮件论坛建议，担心这次进展的人可以使用 WireGuard 原本就有的预先共享密钥（两端事先设好、混进密钥交换的额外密钥），也可以在隧道里另外运行后量子密钥交换，再把结果放进预先共享密钥。他也表示已开始规划 WireGuard v2[^12]。

Mullvad 用的是在隧道里另外执行后量子密钥交换的做法，12 月 7 日的说明写明 app 默认开启后量子隧道[^26]。这份说明把原因写成椭圆曲线已被普通计算机破解，依据是 Valsorda 等人的文章，其他一手来源都没有这样写。

OpenVPN 12 月 4 日公布的计划，是两端的 OpenSSL 都在 3.5 以上时协商混合的 X25519MLKEM768[^27]。

用 VPN 的人可以在 app 的设置里确认后量子选项已开启（Mullvad 称为 Quantum-resistant tunnel），自行导入 WireGuard 配置文件的人要另外设置预先共享密钥。服务商没有提供后量子选项时，VPN 连接就只有传统椭圆曲线的保护，需要长期保密的内容，建议改用已有后量子保护的 Signal 传送。社区的 VPN 服务 Vessel 已替每台设备设好预先共享密钥（见[社区服务的检查](#services)）。

## 加密货币与匿名支付 { #crypto }

用过 Tornado Cash 这类以太坊匿名支付工具的人，现在就有一件与量子计算机无关的事要处理。以太坊基金会 12 月 6 日发布安全警告，零知识证明常用的 BN254 曲线应视为不安全，没有量子计算机的攻击者也包含在内[^28]。Tornado Cash、RAILGUN 与 Privacy Pools 都依赖这条曲线，一般钱包里的 ETH 与代币不受这项警告影响。

基金会建议 Tornado Cash 用户在接下来几周内，把资金逐笔提取到自己控制的钱包，过程中要提防假冒的网站与救援服务。RAILGUN 与 Privacy Pools 的用户请看各自项目的说明。公告没有说明 BN254 为何不安全，也没有提到 NSA 或 AI 公司的发现。

量子计算机的风险在更远的未来，但区块链上的交易永久公开、任何人都能保存，等于已经被「现在收集」。比特币、以太坊与 Monero 的签名都建立在椭圆曲线上（与 BN254 是不同的曲线），曲线一旦被量子计算机破解，链上公开过的公钥可能被算出私钥、资金被转走。隐私币还多一层风险，过去交易的匿名性可能被回溯揭露。

各项目的转换多半在这次事件之前就已开始规划，都还没上线。比特币的 BIP-360 草案提出新的地址类型，避免公钥长期公开在链上，后量子签名留待之后的提案[^29]。Zcash 已定案的 ZIP 2005 规划新的遮蔽池（Zcash 存放匿名资金的地方），曲线被破解、旧协议停用之后，持有人仍能取回里面的资金[^30]。旧遮蔽池的资金要先移进新的遮蔽池，才受这项保护。

Monero 研究实验室的讨论写明，即将采用的新地址格式还挡不住量子攻击者，只要知道一个钱包地址，就能还原该钱包大部分的收款与金额[^31]。公开张贴捐款地址的组织要特别留意，能挡住量子攻击的后量子加密要等再之后的地址格式。隐私币、混币器与其他匿名支付方式的差异与法律风险，整理在文档站的[加密货币的隐私光谱](docs:tools/crypto-privacy-spectrum/)与[匿名支付研究专题](/join/payments-research/)。

## 你可以怎么做

- **保持更新**：Signal 与主流浏览器都已加入后量子的混合密钥交换（同时用传统与后量子算法产生加密密钥），保护随软件更新自动激活，浏览器要连到也支持的网站才会用上。Signal 与浏览器各自保护到哪里，见文档站的[端对端加密的保护范围](docs:basics/e2ee/)
- **不必换工具**：已经在用 Signal 的人维持原状，换到还没支持后量子的工具，保护反而变少。Matrix 的加密到 12 月还没有后量子机制，需要长期保密的内容建议用 Signal
- **硬件密钥与 passkey**：继续使用，防钓鱼的效果仍远高于密码。YubiKey 的固件写入后无法更新[^32]，手上的密钥不会因为更新变成后量子。目前也还没有可以正式使用的后量子硬件密钥（Yubico 的版本还在测试阶段，官方写明不适合正式使用[^33]），手上的密钥不必提早淘汰。各种硬件密钥功能用的算法与过渡做法，可以参考 Viktor Petersson 的整理[^34]
- **长期保存的文件**：十年后仍需保密的文件，可以用后量子密钥加密。文档站的 [age 文件加密工具](docs:utils/age/)默认产生后量子密钥，在浏览器里就能加密。命令行的 age 从 12 月 1 日发布的 1.4.0 版起也是如此
- **自己管理服务器**：确认 SSH 与 TLS 实际协商出后量子密钥交换。网站证书若由 P-256 密钥的证书颁发机构签发，要在 2027 年 3 月 15 日前换发。要换哪些算法、换成什么，整理在下方的[算法的替换清单](#replace)

## 算法的替换清单 { #replace }

下表给自己管理网站、服务器或 VPN 的人，也可以直接转给负责的 IT 人员。NSA 没有点名受影响的算法，所以每一列都写出依据，可能是有期限的浏览器政策、现在就能做的升级，或后量子版本还没普及前的过渡做法。

| 用在哪里 | 目前常见的算法 | 换成 | 期限与依据 |
|---|---|---|---|
| 网站证书链里的证书颁发机构（中间证书与根证书） | ECDSA P-256 | 请证书颁发机构或托管服务商换发，改由不使用 P-256 的证书颁发机构签发，Chrome 建议选符合 CNSA 1.0 的证书颁发机构 | 2027 年 3 月 15 日前，之后 Chrome 与 Edge 会显示整页警告[^16][^17] |
| 网站自己的证书密钥 | ECDSA P-256 | ECDSA P-384 或 RSA 3072，后量子的 Merkle Tree Certificates（MTC）预计 2027 年初开始提供 | Chrome 与 Edge 建议，没有期限[^16][^17]。Let's Encrypt 也建议申请时默认 P-384 或 RSA 3072[^10] |
| 网站连接（TLS）的密钥交换 | X25519、P-256 | 混合的 X25519MLKEM768 | 现在就能升级，OpenSSL 3.5 起默认提供[^35] |
| SSH 连接的密钥交换 | curve25519-sha256、ecdh-sha2-nistp256 | 混合的 mlkem768x25519-sha256 | OpenSSH 10.0 起默认，两端都要支持[^36] |
| SSH 的主机与登录密钥 | ssh-ed25519、ecdsa-sha2-nistp256 | 混合签名 ssh-mldsa44-ed25519。需要把密钥留在硬件密钥里时，暂时改用 YubiKey PIV 的 P-384，或固件 5.7.4 起的 RSA 3072、4096[^37] | OpenSSH 10.5 起可用，两端都要升级[^36]。NSA 的盘点清单把 EdDSA 与 P-384、P-521 以外的曲线列为要标出的项目[^7] |
| 内部自建的证书系统（VPN、内网、设备） | ECDSA P-256、RSA 2048 | 后量子签名 ML-DSA，暂时做不到时根证书用 RSA 3072 或 P-384 | NSA 公告建议根证书用 RSA 3072 或 P-384[^7] |
| VPN | WireGuard 与 IPsec 的椭圆曲线密钥交换 | WireGuard 加上以后量子算法产生的预先共享密钥，IPsec 加上 ML-KEM | 防范现在收集、未来解密，各家的做法见 [Tor、Tails 与 VPN 的应对](#tor-vpn) |
| 文件与邮件加密 | age 的 X25519 密钥、PGP 的 RSA 或 Curve25519 密钥 | age 1.4.0 的后量子密钥，PGP 的后量子支持各软件还不一致 | 需要长期保密的先换[^24] |
| 软件与固件签名 | RSA、ECDSA、EdDSA | 后量子签名 ML-DSA 或 SLH-DSA | NIST 的时间表，所有会被量子计算机破解的公钥算法 2030 年后不建议使用，2035 年后禁止使用[^38] |
| 对称加密与哈希 | AES、SHA-256、SHA-1 | AES 与 SHA-256 以上不必更换，SHA-1 换成 SHA-256 以上 | NIST 评估 AES-128 与 SHA-256 以上仍符合后量子的安全等级，SHA-1 在 2030 年后禁用[^38] |

上表 NIST 的 2035 年是 10 月定案的时间表，NIST 在 12 月的声明写明很快会发布更积极的修订版[^13]，期限可能再提前。

网站的证书链可以用 `openssl s_client -showcerts` 取出每一层，再用 `openssl x509 -noout -text` 检查，证书颁发机构那几层的 `ASN1 OID` 出现 `prime256v1` 就是 P-256。网站放在 Cloudflare 或其他托管服务后面时，证书颁发机构由服务商选择，请直接询问服务商的换发计划。

密钥交换多半升级软件即可，关键在系统的 OpenSSL。OpenSSL 要 3.5 以上才内置 ML-KEM，3.5 也是长期支持版本[^35]。nginx、Apache、Postfix、curl 与 Python 的 ssl 这类使用系统 OpenSSL 的程序，要等系统的 OpenSSL 升到 3.5，才能用 X25519MLKEM768 做密钥交换。常见发行版附带的版本如下，2026-12-08 依各发行版的软件源查询[^39][^40][^41]：

| 发行版 | 附带的 OpenSSL | 内置 ML-KEM |
|---|---|---|
| Ubuntu 22.04 LTS | 3.0.2 | 没有 |
| Ubuntu 24.04 LTS | 3.0.13 | 没有 |
| Ubuntu 25.04 | 3.4.1 | 没有 |
| Ubuntu 25.10 | 3.5.3 | 有 |
| Ubuntu 26.04 LTS | 3.5.5 | 有 |
| Debian 12（bookworm） | 3.0.20 | 没有 |
| Debian 13（trixie） | 3.5.9 | 有 |
| Alpine 3.20、3.21 | 3.3.7 | 没有 |
| Alpine 3.22 以上 | 3.5.10 | 有 |

升到 3.5 之后，nginx 不必改设置就会提供 X25519MLKEM768，但配置里写死的密钥交换清单仍会挡掉后量子。例如 `ssl_ecdh_curve X25519:prime256v1:secp384r1` 里没有 X25519MLKEM768，就不会协商后量子，升级时要把它加进清单，或移除这一行改用 OpenSSL 的默认值[^42]。

容器镜像的 OpenSSL 取决于镜像的基础发行版，以 Debian 13 或 Alpine 3.22 以上为基础的镜像，就算在 Ubuntu 24.04 的主机上运行，内置的也是 3.5。浏览器与 Go 写的程序不用系统的 OpenSSL，不受上表影响。

SSH 用 `ssh -v` 看输出的 `kex: algorithm`，其余检查方法见[后量子密码概观](/articles/post-quantum/)。

## 社区服务的检查 { #services }

我们也盘点了社区自己的服务。社区网站由 Cloudflare 代为接收连接，浏览器到 Cloudflare 的这一段已经支持后量子密钥交换，Cloudflare 连回社区主机的那一段也已经支持。

社区主机之间的管理连接已经改用后量子密钥交换。Vessel 设备检测的报告与研究数据，这周也改用 age 的后量子密钥加密。

社区主机还没完成的有两项。网站主机已经完成，其余主机的 TLS 会随操作系统升级陆续换上后量子密钥交换。社区网站的证书目前由 P-256 密钥的证书颁发机构签发，会在 2027 年 3 月 15 日前换掉。

协作与通讯工具有一部分要等各自的开发团队。CryptPad 分享文档与确认编辑者身份用的是 X25519 与 Ed25519，后量子的版本要等 CryptPad 推出。Matrix 的加密还没有后量子机制，需要长期保密的内容建议改用 Signal。电子报的 PGP 签名（让收件人确认邮件出自社区）用 Ed25519 密钥，GnuPG 还不支持后量子签名，暂时维持原状。

Vessel 替每台设备另外设了一把预先共享密钥，防范有人先录下连接、日后再解密。

## 相关阅读

- [后量子密码概观](/articles/post-quantum/)
- [AI 找到的格密码攻击与 NSA 加速后量子转换的要求](news:2026/12/nsa-pqc-lattice/)
- [端对端加密的保护范围](docs:basics/e2ee/)
- [加密货币的隐私光谱](docs:tools/crypto-privacy-spectrum/)

[^1]: [anthropics/formal-math: lattices](https://github.com/anthropics/formal-math/tree/main/lattices) - Anthropic
[^2]: [Initial Assessment of Anthropic's Findings on Lattice Cryptography](https://cirg.org/statements/1/) - Cryptography Incident Review Group
[^3]: [NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security Systems](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-national-security-systems/) - 美国国家安全局
[^4]: [Joint Statement from ONCD, NSA, and CISA](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/) - 美国国家安全局
[^5]: [Joint statement from Anthropic and OpenAI on recent advances in cryptography](https://www.anthropic.com/news/joint-statement-cryptography) - Anthropic
[^6]: [UK cyber agency confirms new encryption threat, separate from Anthropic research](https://therecord.media/uk-cryptography-cyber-encryption) - The Record
[^7]: [Immediate Actions to Push Toward Post-Quantum (PP-26-4956)](https://www.aha.org/system/files/media/file/2026/12/national-security-agency-cybersecurity-advisory-immediate-actions-to-push-toward-post-quantum-december-2026.pdf) - 美国国家安全局（美国医院协会转载）
[^8]: [What to Make of the NSA Advisory](https://words.filippo.io/nsa-advisory/) - Filippo Valsorda
[^9]: [The Post-Quantum Push: What the NSA Advisory Means, and What It Doesn't](https://www.bitsight.com/blog/what-the-nsa-post-quantum-pqc-advisory-means-for-security-teams) - Bitsight
[^10]: [Cryptographic Algorithm Plans and Recommendations](https://letsencrypt.org/2026/12/03/crypto-algorithms) - Let's Encrypt
[^11]: [On the emergency deprecation of 256-bit elliptic curve cryptography](https://lists.torproject.org/mailman3/hyperkitty/list/tor-relays@lists.torproject.org/thread/SXHMBMGZ5EYKBY5WAEUMDM4MDP2DU27H/) - tor-relays 邮件论坛
[^12]: [Post Quantum WireGuard, WireGuard v2, ongoing AI discoveries, and so forth](https://lists.zx2c4.com/pipermail/wireguard/2026-December/009817.html) - Jason A. Donenfeld
[^13]: [NIST Statement on Implications of Recent Research on Cryptographic Security](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security) - NIST
[^14]: [NSA is weighing restrictions on AI-powered cryptography work: Reuters](https://www.cnbc.com/2026/12/06/nsa-ai-restrictions-cryptography.html) - CNBC（转载路透社）
[^15]: [Cloudflare will be fully post-quantum in 2027](https://blog.cloudflare.com/project-quantum-leap/) - Cloudflare
[^16]: [Keeping HTTPS connections safe in Chrome](https://blog.google/security/keeping-https-connections-safe-in-chrome/) - Google
[^17]: [Post-quantum certificate changes coming to Microsoft Edge](https://blogs.windows.com/msedgedev/2026/12/04/post-quantum-certificate-changes-coming-to-microsoft-edge/) - Microsoft Edge Blog
[^18]: [Accelerating our post-quantum transition](https://blog.mozilla.org/en/mozilla/post-quantum-transition/) - Mozilla
[^19]: [資通安全網路月報（115年7月）](https://moda.gov.tw/ACS/press/report/20430) - 数字发展部资通安全署
[^20]: [資安署：拚年底發布政府後量子密碼遷移策略　助盤點評估](https://www.cna.com.tw/news/afe/202612040272.aspx) - 中央社
[^21]: [金管會發布「金融業後量子密碼遷移參考指引」 引導金融機構強化量子風險整備](https://www.fsc.gov.tw/ch/home.jsp?id=96&parentpath=0%2C2&mcustomize=news_view.jsp&dataserno=202606180001&dtable=News) - 金融监督管理委员会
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
