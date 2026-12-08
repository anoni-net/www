---
title: 后量子密码概观
description: NIST 后量子标准 ML-KEM、ML-DSA、SLH-DSA 的选型，「现在收集、未来解密」的威胁模型，2026 年底的格密码研究与 NSA 声明，以及浏览器、云服务、通信协议、Tor、WireGuard、SSH 与各地金融监管的迁移进度。
date: 2026-05-01
---

后量子密码（Post-Quantum Cryptography，PQC）要回答三个问题：现有的公钥密码学是否会在未来十年内被量子计算机攻破、何时发生、哪些算法要先迁移。能实际攻破 RSA 与椭圆曲线的大型量子计算机还没有出现，但攻击者可以先把密文存起来，等量子计算机成熟再解密，迁移因此不能等到那一天。NIST 已经发布第一批后量子标准，浏览器、TLS 库与 Signal Protocol 都已陆续导入。

AI 模型找到的格密码新结果与美国国家安全局（NSA）随后的声明，让「AI 能破解加密」的说法在 2026 年底广为流传。公开资料里没有任何在用的加密被实际破解的记录，这两件事让迁移的时间表提前，也让混合方案更受重视（见 [2026 年 11 月的格密码研究与 NSA 声明](#lattice-2026)）。

## Harvest Now, Decrypt Later 威胁模型

「现在收集、未来解密」（Harvest Now, Decrypt Later，HNDL）是后量子迁移的主要动机。攻击者今天录下加密通信并存档，等日后取得大型量子计算机，再用 Shor 算法（在量子计算机上能高效地分解大数与计算离散对数）破解当时的密钥交换，还原所有录下的密文。

以下几种情况的风险最高：

- **数据的长期价值高**：政府机密、医疗记录、商业情报、长期有效的身份数据（身份证号、护照号码）。
- **攻击者有存储能力**：国家级情报机构（NSA 的 Bluffdale 数据中心、中国的情报单位）长期被外界推测在收集这类数据。
- **密文无法收回**：今天传出去的密文一旦被录下，就无法重新加密，未来被解密的风险会一直存在。

个人的即时聊天与短期的 session token 很快就失去价值，HNDL 风险低。银行的 KYC 文件、医疗影像、人权工作者的访谈记录，风险高。

NIST IR 8547 在 2024-11 公开初稿，2026-10-27 发布定稿，定出旧的公钥算法 2030 年后弃用、2035 年后禁用的时间表[^1]。欧盟成员国在 2025-06 发布的协调路线图要求高风险用途在 2030 年底前完成迁移、其余在 2035 年底前完成[^2]，NSA 的 CNSA 2.0 依系统类型订出 2030 与 2033 年的期限，国家安全系统整体在 2035 年前完成[^3]。英国国家网络安全中心（NCSC）的时间表是 2028 年前完成盘点、2031 年前完成最优先的迁移、2035 年前全面完成，2026-12 再次要求企业以 2031 年为目标加快脚步[^4][^5]。新部署从现在起就应该规划 PQC 的迁移路径。

<ol class="tl" aria-label="后量子密码的转换时程">
  <li><span class="tl-when">2022-10</span><span class="tl-b"><span class="tl-t">Cloudflare</span><span class="tl-d">经由 Cloudflare 提供的网站默认支持混合后量子密钥交换，当时用 Kyber 草案</span></span></li>
  <li><span class="tl-when">2023</span><span class="tl-b"><span class="tl-t">Signal PQXDH</span><span class="tl-d">建立对话的密钥协商加入后量子密钥封装</span></span></li>
  <li><span class="tl-when">2024-03</span><span class="tl-b"><span class="tl-t">iMessage PQ3</span><span class="tl-d">iOS 17.4 的消息密钥交换加入后量子算法</span></span></li>
  <li><span class="tl-when">2024-08</span><span class="tl-b"><span class="tl-t">NIST FIPS 203、204、205</span><span class="tl-d">ML-KEM、ML-DSA、SLH-DSA 成为正式标准</span></span></li>
  <li><span class="tl-when">2024-11</span><span class="tl-b"><span class="tl-t">Chrome 131</span><span class="tl-d">改用正式标准的 X25519MLKEM768</span></span></li>
  <li><span class="tl-when">2025-04</span><span class="tl-b"><span class="tl-t">OpenSSH 10.0</span><span class="tl-d">mlkem768x25519-sha256 成为默认</span></span></li>
  <li><span class="tl-when">2025-09</span><span class="tl-b"><span class="tl-t">Apple 26 系列</span><span class="tl-d">TLS 1.3 默认提出 X25519MLKEM768，Safari 随之导入</span></span></li>
  <li><span class="tl-when">2025-10</span><span class="tl-b"><span class="tl-t">Signal SPQR</span><span class="tl-d">对话进行中的密钥更新也具备抗量子能力</span></span></li>
  <li><span class="tl-when">2026-06</span><span class="tl-b"><span class="tl-t">台湾金管会指引</span><span class="tl-d">《金融业后量子密码迁移参考指引》分三个阶段推动</span></span></li>
  <li><span class="tl-when">2026-10</span><span class="tl-b"><span class="tl-t">NIST IR 8547 定稿</span><span class="tl-d">旧的公钥算法 2030 年后弃用、2035 年后禁用</span></span></li>
  <li><span class="tl-when">2026-11</span><span class="tl-b"><span class="tl-t">格密码新结果</span><span class="tl-d">Anthropic 公开 AI 模型找到的四篇格密码论文，评估对 ML-KEM 与 ML-DSA 没有实际影响</span></span></li>
  <li><span class="tl-when">2026-12</span><span class="tl-b"><span class="tl-t">NSA 声明</span><span class="tl-d">要求国家安全系统立即加速迁移，Cloudflare 把全面后量子的目标提前到 2027 年，Tailscale 1.106 加入混合握手，Chrome 公告 2027-03-15 起不再信任 P-256 的 CA 密钥</span></span></li>
  <li><span class="tl-when">2030</span><span class="tl-b"><span class="tl-t">弃用旧算法</span><span class="tl-d">NIST IR 8547 定出的弃用年份，香港金管局也以 2030 年为银行业准备的目标</span></span></li>
  <li><span class="tl-when">2035</span><span class="tl-b"><span class="tl-t">全面禁用</span><span class="tl-d">NIST IR 8547 的禁用年份，也是台湾金管会指引中长期阶段的终点，高风险系统优先迁移</span></span></li>
</ol>

## NIST 2024 年的三项标准

NIST 在 2016 年启动 PQC 标准化征集，2022 年选出第一批算法，2024 年 8 月发布 FIPS 203、204、205 三份正式标准。

### ML-KEM（FIPS 203），密钥封装

- 全称 Module-Lattice-based Key Encapsulation Mechanism，以格密码（lattice）为基础，量子计算机同样难以求解这类数学问题。
- 源自 CRYSTALS-Kyber。
- 用途：取代 RSA-OAEP 与 ECDH，在 TLS、SSH 与加密通信中负责密钥交换。
- 公钥大小依安全等级而定，ML-KEM-512 为 800 bytes、ML-KEM-768 为 1,184 bytes、ML-KEM-1024 为 1,568 bytes，都比 X25519 的 32 bytes 大。数据包略为变大，对一般连接速度没有明显影响，运算速度快，也容易用硬件加速。

### ML-DSA（FIPS 204），数字签名

- 全称 Module-Lattice-based Digital Signature Algorithm，源自 CRYSTALS-Dilithium。
- 用途：取代 RSA-PSS 与 ECDSA，用在证书、软件签名与区块链。
- 签名大小约 2.4–4.6 KB（依安全等级而定），ECDSA 只有 64 bytes。

### SLH-DSA（FIPS 205），哈希签名

- 全称 Stateless Hash-based Digital Signature Algorithm，源自 SPHINCS+。
- 用途：作为 ML-DSA 的备用方案，安全性只依赖哈希函数的抗碰撞性，数学假设最保守。
- 缺点是签名大（约 8–50 KB，依参数集而定）、签名速度慢，适合长期证书，不适合高频率签名。

NIST 第四轮继续评估以编码理论（code-based）为基础的算法，2025 年 3 月选定 HQC 作为 ML-KEM 的备用 KEM，正式标准预计 2027 年发布[^6][^7]。唯一以同源映射（isogeny）为基础的候选 SIKE 已在 2022 年被破解而退出。短期内业界部署的主流仍是 ML-KEM 搭配 ML-DSA。

## 2026 年 11 月的格密码研究与 NSA 声明 { #lattice-2026 }

ML-KEM 与 ML-DSA 都建立在结构化格（module lattice）的数学问题上，这类问题在 2026 年 11 月出现新的理论结果，对已部署的系统没有实际影响，但让混合方案的理由更具体。

2026-11-30，Anthropic 公开四篇格密码论文，结果由内部研究用的 Claude 模型找到，证明附有 Lean 的形式化验证[^8]。其中一篇提出一个针对结构化格的量子算法，在渐近意义上比已知方法快。事先收到结果的密码学家以 Cryptography Incident Review Group（CIRG）的名义发表评估，结论是这个攻击需要的运算量远高于已知的最佳攻击，连最小的参数组 ML-KEM-512 与 ML-DSA-44 也远在实际可行的范围之外[^9]。ML-KEM 与 ML-DSA 的多项式次数固定为 256，靠提高秩来加强安全等级，不在新算法的加速范围内。另外三篇证明了不同格问题之间的新关联，提高了对非结构化格（unstructured lattice）的信心。

CIRG 的建议有四点：继续迁移到后量子密码，采用 NIST 标准时选择应用能负担的最高安全等级，鼓励组合不同数学基础的混合方案，以及把系统设计成能快速替换个别算法。Cloudflare 的评估也是这项研究纯属理论，不影响已部署密码系统的安全[^10]。

2026-12-02，NSA 要求国家安全系统的所有者、运营者与供应商立即加速迁移到后量子密码，理由是前沿 AI 公司私下披露了影响部分在用密码的发现，加上原本对量子计算机的疑虑[^11]。声明里没有点名受影响的算法，NSA、CISA 与白宫国家网络总监办公室（ONCD）的联合声明则写明这些进展「并非立即且广泛的威胁」[^12]。2026-12-05，Anthropic 与 OpenAI 的联合声明写明，NSA 提到的发现是研究人员测试未发布的模型时另外找到的弱点，与上述格密码论文无关，也不影响后量子标准[^13]。

密码学家 Filippo Valsorda 依 NSA 附带的盘点清单（要求标出 P-384、P-521 以外的椭圆曲线）推论，256 位的椭圆曲线（P-256 与 X25519、Ed25519）很可能已被传统攻击破解，或比原先认为的弱，建议尽快停用 256 位椭圆曲线的密钥交换[^14]。Bitsight 对同一份清单的读法不同，认为它只是盘点的项目，不代表其中的曲线已被破解[^15]。NSA 没有证实任何一种解读。如果 Valsorda 的推论成立，受影响最大的是 Tor、WireGuard 这类以 Curve25519 为核心的协议，混合密钥交换里的 ML-KEM 与 WireGuard 的预共享密钥在这种情况下仍能保护机密性。

Cloudflare 在 2026-12-03 把全面后量子（包含后量子身份验证）的目标从 2029 年提前到 2027 年，Cloudflare 连到源服务器的连接也已经支持后量子加密[^16]。

Chrome 在 2026-12-03 公告，2027-03-15 起不再信任使用 ECDSA P-256 密钥的证书颁发机构（CA），证书链接到这类 CA 的网站要换发新证书，之后 Chrome 会对这类网站显示整页警告[^17]。Chrome 也建议网站自己的密钥离开 P-256、采用 X25519MLKEM768，后量子的身份验证则规划以 Merkle Tree Certificates（MTC）实现，预计 2027 年初与 CA 一起提供。公告写的理由是应对新出现的攻击，没有说明 P-256 是否已被削弱。

## 2022–2026 年主要系统的部署进度

本节各项的状态在 2026-10 依各项目的官方文档与公告核查，Tor 与 WireGuard 两节在 2026-12 补上。

### 浏览器与 TLS

- **Chrome**：Chrome 124（2024-04）默认启用 Kyber 草案版本的混合密钥交换 X25519Kyber768Draft00，Chrome 131（2024-11）改用正式标准的 X25519MLKEM768[^18]。两者在 TLS 的码点不同、彼此不兼容，读 2024 年以前的报道时要留意。2026-12 另外公告 2027-03-15 起不再信任 ECDSA P-256 的 CA 密钥（见[上一节](#lattice-2026)）[^17]。
- **Firefox**：Firefox 132（2024-10）加入 X25519MLKEM768（Firefox 称为 mlkem768x25519），桌面版默认启用，Android 版从 Firefox 145 起默认启用[^19]。
- **Safari**：iOS 26、iPadOS 26、macOS Tahoe 26 与 visionOS 26（2025-09）的 TLS 1.3 连接默认提出 X25519MLKEM768，服务器支持时就协商出混合密钥交换，Safari 等内置 App 也随这一版导入[^20][^21]。

混合（hybrid）指同时做传统 ECDH 与 ML-KEM 两次密钥交换，再把两个结果合并。万一 ML-KEM 日后被发现有漏洞，传统 ECDH 仍能提供保护，业界普遍采取这种保险做法。2026 年 11 月的格密码研究让这个保险更具体，两种数学基础只要有一种还成立，连接的密钥就无法被还原。

### 云服务

- Cloudflare 从 2022-10 起让所有经由它提供的网站与 API 默认支持混合后量子密钥协商，当时用的是 Kyber 草案版本[^22]，现在改用 X25519MLKEM768[^19]。
- AWS 在 2025-04 让 KMS、ACM、Secrets Manager 的 TLS 端点支持 ML-KEM，客户端需要在 SDK 另外开启[^23]。
- Google Cloud 在 2026-07 让 Cloud KMS 的 ML-KEM 密钥封装与 ML-DSA、SLH-DSA 签名正式上线[^24]。

### Signal Protocol

Signal 在 2023 年发布 PQXDH（Post-Quantum Extended Diffie-Hellman），在建立会话的密钥协商中加入后量子密钥封装（初期用 CRYSTALS-Kyber，后升级至 ML-KEM），直接回应 HNDL 威胁。PQXDH 只保护会话建立时的密钥协商，Signal 在 2025-10 再加入 SPQR（Sparse Post-Quantum Ratchet），与既有的 Double Ratchet 合成 Triple Ratchet。会话进行中的前向保密（forward secrecy）与入侵后安全性（post-compromise security）因此也具备抗量子能力[^25]。既有会话会逐步改用新协议，用户不需要操作。Double Ratchet 的运作方式见[端对端加密的协议机制](/articles/e2ee-protocols/)。

### iMessage PQ3

Apple 在 iOS 17.4（2024-03）为 iMessage 导入 PQ3 协议，在消息的密钥交换中加入后量子算法[^21]。

### SSH 与 PGP

- OpenSSH 9.0（2022-04）把 sntrup761x25519 混合密钥交换设为默认，9.9（2024-09）加入以 ML-KEM 为基础的 mlkem768x25519-sha256，10.0（2025-04）改以它为默认，10.1（2025-10）在协商到非后量子算法时显示警告[^26]。
- age 在 2025-12 的 1.3.0 版加入以 ML-KEM-768 为基础的混合后量子收件人，2026-12 的 1.4.0 起 `age-keygen` 默认生成后量子密钥，加密给传统密钥时显示警告[^27]。
- OpenPGP 的后量子扩展在 2026-06 发布为 RFC 9980[^28]，Sequoia PGP 从 2026-07 的 sequoia-openpgp 2.4.0 起支持[^29]。GnuPG 在 2024-07 的 2.5.0 就加入 Kyber 加密，2.5 系列已可用于生产环境，还不支持后量子签名[^30][^31]。GnuPG 依循的是 LibrePGP 规范，算法编号等细节跟 IETF 的版本不同[^32]。

### Tor

Tor 的加密分成两层，目前只有最外层开始迁移。最外层是客户端与 guard、relay 与 relay 之间的 TLS 连接，tor 从 0.4.8.17 起在这一层支持 X25519MLKEM768，条件是 tor 链接的 OpenSSL 为 3.5.0 以上。Tor Browser 已经用 OpenSSL 3.5 以上构建，guard 也支持时就会用上[^33]。2026-06 一位 Tor 开发者扫描的结果，约 45%（9,707 个中的 4,326 个）relay 已经支持。截至 2026-08 论坛上的讨论，链接 LibreSSL 的 relay 因为 tor 本身的问题还用不上，Tor 预计在之后的版本修正。

内层的电路密钥仍以 ntor v3 握手协商，用的是 X25519。Tor 的设计提案 proposal 355（2025-03，状态为 Informational）比较了几种后量子电路握手的做法，还没有选定方案，提案里也写到完整的后量子安全需要 relay 换用后量子的身份密钥，这部分不在提案范围内[^34]。洋葱服务的 v3 地址本身就是一把 Ed25519 公钥，proposal 355 不涵盖洋葱服务，截至 2026-12 的设计提案清单里也没有洋葱服务的后量子提案。

TLS 层的保护只涵盖两端都支持的那一段连接。依 Tor 规范，第一跳的电路握手（CREATE2）直接在客户端与 guard 的连接上传送，之后每一跳的握手由前一个 relay 在它自己的连接上送出[^35]。社区依此推论，电路经过的任何一段 TLS 若仍是传统密码，录下那一段的人日后取得量子计算机，可以先解开 TLS，再从那一段上的握手还原后面各跳的电路密钥。relay 与网桥的运营者现在能做的是把 tor 链接的 OpenSSL 升到 3.5 以上（Debian 需要 Trixie 以上），用户则保持 Tor Browser 更新。

### WireGuard 与 VPN

WireGuard 的密钥交换用 X25519，协议另外留了一个可选的预共享密钥（preshared key，PSK）。两端事先共有的 32 bytes 秘密会混进握手，只要这把 PSK 没有经过传统密码保护的通道传递，量子计算机解开 X25519 也还原不了流量。Mullvad 与 Rosenpass 都用后量子密钥封装来生成这把 PSK，Tailscale 则在握手里另外加入 ML-KEM：

- Mullvad 的 app 原本用 ML-KEM 与 Classic McEliece 协商 PSK，2025 年起桌面版默认开启[^36]。2026-12-07 的说明写明目前组合 ML-KEM-1024 与 HQC-256，所有平台都默认开启[^37]。
- Rosenpass 是搭配 WireGuard 使用的开源后量子密钥交换协议，使用 Classic McEliece 与 Kyber，可以用在所有支持 PSK 的软件[^38]。
- Tailscale 在 2026-12 的 1.106 版，于两台设备之间建立隧道时加入 ML-KEM-768 的混合步骤，两端都是 1.106 以上才会启用，其中一端是旧版就退回原本的握手[^39]。

自建 WireGuard 时，可以手动为每个 peer 设置 PSK，同时确认生成与传递 PSK 的每一段连接都有后量子保护。

### 区块链与加密货币

- 比特币的 ECDSA 与 Schnorr 签名在大型量子计算机面前不安全，实际威胁取决于量子计算机出现的时间。
- 以太坊已有提案讨论后量子签名选项，短期内的优先级不高。
- Zcash、Monero 等隐私币的零知识证明系统同样面临后量子迁移的挑战。

## 个人与组织的迁移规划

Signal 与主流浏览器的迁移随软件更新自动完成，一般用户需要知道的部分整理在文档站的[端对端加密的保护范围](docs:basics/e2ee/)。Matrix 的 Olm 与 Megolm 截至 2026-12 还没有后量子机制，规范的讨论仍未结案[^40]。

需要主动规划的项目：

- **企业 PKI 与证书**：用于签名、认证与长期存证的证书，需要规划 ML-DSA 或 SLH-DSA 的迁移路径。CA/Browser Forum 的服务器证书工作组正在讨论允许 ML-DSA 证书的提案，2026-05 的会议纪要里草案仍在修订[^41]。
- **DNSSEC**：DNSSEC 只做签名、不加密，没有 HNDL 的问题，风险在于签名被伪造。目前广泛使用的算法 13 用 ECDSA P-256，Cloudflare 也以它为首选[^42]。IANA 的算法登记表已经为 ML-DSA-44 与 MTL 模式的 ML-DSA-44 分配编号 18 与 19，依据仍是草案，推荐等级只到 MAY[^43]，解析器与注册局普遍支持之前无法取代算法 13。关闭 DNSSEC 只会让伪造更容易，域名维持现有设置，等 DNS 服务商公布迁移做法。
- **软件与 App 的签名**：Android 的 APK 签名可以用 RSA、ECDSA 或 DSA[^44]，Debian 软件源的签名密钥是 RSA 4096[^45]。签名同样没有 HNDL 的问题，曲线的弱点或量子计算机真的出现时，风险是攻击者能伪造更新文件。用户能做的是只从官方渠道安装、保持自动更新，换成后量子签名要等操作系统与发行版公布做法。
- **Wi-Fi**：WPA3 的 SAE 握手规定必须支持 group 19，也就是 P-256 椭圆曲线[^46]，截至 2026-12 没有查到 Wi-Fi 联盟的后量子公告。家用与办公室网络维持 WPA3，网页与 App 的连接另外有 TLS 保护。
- **VPN 与 IPsec**：商用 VPN 对 PQC 的支持程度不一，企业网络规划时要纳入评估，WireGuard 的做法见上方的 WireGuard 一节。
- **自己管理的服务器**：SSH 客户端要确认实际协商到后量子密钥交换，`ssh -v` 输出的 `kex: algorithm` 就是结果。以 2026-12 的 macOS 为例，内置 ssh 的默认顺序把 `ecdh-sha2-nistp256` 排在后量子算法前面，需要在 `~/.ssh/config` 用 `KexAlgorithms` 指定顺序。服务器的 OpenSSH 要 8.5 以上才有 sntrup761x25519，TLS 若用 OpenSSL，要 3.5 以上才能提供 X25519MLKEM768。网站证书要确认证书链里没有 ECDSA P-256 的 CA，用 `openssl s_client -showcerts` 取出每一层，再以 `openssl x509 -noout -text` 看密钥类型，在 2027-03-15 之前换发。
- **长期文件加密**：法务文件、医疗记录与研究数据要先确认十年后是否仍须保密，需要的话就改用 PQC 加密。
- **硬件安全模块（HSM）**：金融与医疗领域的 HSM 需要供应商提供 PQC 算法，更新周期长。

个人与一般组织现在不需要急着手动部署 PQC，可以先做的有三件：

- 采用会自动更新到 PQC 的工具，例如主流浏览器、Signal 与 Cloudflare。
- 盘点需要长期保密的数据，HNDL 风险高的先处理。
- 采购硬件与 SaaS 服务时，把 PQC 路线图纳入评估。

## 台湾、香港与新加坡的合规时间表

各地的监管时间表大致跟随 NIST 与欧盟。以下状态在 2026-10 依主管机关的公告核查，台湾的政府证书与网站两项在 2026-12 补上。

台湾的情况分三个领域：

- **政府与产业**：台湾数位发展部数位产业署在 2025-04 发布《后量子密码迁移指引》1.0 版，给产业参考的迁移步骤是拟定量子准备计划、盘点密码资产、与技术供应商讨论、确认供应链的准备程度[^47]。政府机关内部系统的迁移，台湾资安署计划在 2026 年底发布推动策略与实务参考手册[^48]。
- **政府证书**：台湾自然人凭证的证书颁发机构使用 RSA 2048 密钥[^49]，不在这次 P-256 的范围内。台湾政府机关公开密钥基础设施的证书政策在 2026-06 的 2.0.3 版新增后量子密码的规范，列出 ML-DSA 与 ML-KEM，没有查到启用时间表[^50]。数位凭证皮夹的 App 以 P-256（ES256）生成持有者的密钥[^51]。
- **政府网站的证书链**：2026-12-08 以 openssl 检查，www.gov.tw 与 wallet.gov.tw 的证书链经过 P-256 的中间证书（Google Trust Services 的 WE1），依 Chrome 的公告，2027-03-15 之前要改由其他中间证书签发，才不会出现整页警告[^17]。台湾数位发展部、金管会等网站走 RSA 的证书链，不受影响。
- **金融**：台湾金融监督管理委员会在 2026-06 发布《金融业后量子密码迁移参考指引》，作为金融机构办理迁移的参考。指引分三个阶段，2026–2027 年建立治理架构、密码技术清册与加密敏捷性的基础，2027–2029 年推动试点验证与共同测试，至 2035 年优先完成高风险与高关键系统的迁移[^52]。
- **医疗**：电子病历与医疗影像需要长期保存（台湾《医疗法》规定病历至少保存 7 年，部分影像与追踪数据保存更久），HNDL 风险高，可能是台湾最早需要主动规划 PQC 的领域。

香港金融管理局（HKMA）在 2026-07 发布银行业量子准备白皮书与第一期量子准备指数（Quantum Preparedness Index），第一期分数是 2.3 分（满分 10 分），目标是 2030 年全行业达到 10 分[^53]。证券及期货事务监察委员会（SFC）是另一个相关的监管机关，病历等长期数据的保存规范也与台湾不同。

新加坡金融管理局（MAS）在 2024-02 向金融机构发布量子相关网络安全风险的建议（advisory），重点是提升加密敏捷性，属建议性质，没有订出迁移期限[^54]。

跨地区通用的判断仍是依循 NIST 与欧盟的时间表，先处理 HNDL 风险高的长期数据。

## 相关阅读

- [AI 破解加密的传言与各方的后量子应对](/articles/ai-encryption-rumours/)
- [端对端加密的协议机制](/articles/e2ee-protocols/)
- [零知识身份验证与支付](/articles/zk-identity-payments/)
- [去中心化网站发布](/articles/dweb-ipfs-onion/)
- [威胁模型如何建立](docs:basics/threat-model/)
- [记者保护消息来源](docs:scenarios/journalist/)
- [架设 Tor WebTunnel 网桥](/join/setup-tor-webtunnel/)

[^1]: [NIST IR 8547: Transition to Post-Quantum Cryptography Standards](https://csrc.nist.gov/pubs/ir/8547/final) - NIST
[^2]: [A Coordinated Implementation Roadmap for the Transition to Post-Quantum Cryptography](https://digital-strategy.ec.europa.eu/en/library/coordinated-implementation-roadmap-transition-post-quantum-cryptography) - 欧盟委员会
[^3]: [The Commercial National Security Algorithm Suite 2.0 and Quantum Computing FAQ](https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0_FAQ_.PDF) - 美国国家安全局
[^4]: [Timelines for migration to post-quantum cryptography](https://www.ncsc.gov.uk/guidance/pqc-migration-timelines) - 英国国家网络安全中心
[^5]: [NCSC advises urgent action on migration to post-quantum cryptography](https://www.ncsc.gov.uk/news/ncsc-advises-urgent-action-on-migration-to-post-quantum-cryptography) - 英国国家网络安全中心
[^6]: [NIST IR 8545: Status Report on the Fourth Round of the PQC Standardization Process](https://nvlpubs.nist.gov/nistpubs/ir/2025/NIST.IR.8545.pdf) - NIST
[^7]: [NIST Selects HQC as Fifth Algorithm for Post-Quantum Encryption](https://www.nist.gov/news-events/news/2025/03/nist-selects-hqc-fifth-algorithm-post-quantum-encryption) - NIST
[^8]: [anthropics/formal-math: lattices](https://github.com/anthropics/formal-math/tree/main/lattices) - Anthropic
[^9]: [Initial Assessment of Anthropic's Findings on Lattice Cryptography](https://cirg.org/statements/1/) - Cryptography Incident Review Group
[^10]: [Post-quantum cryptography is still safe](https://blog.cloudflare.com/pq-is-still-safe/) - Cloudflare
[^11]: [NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security Systems](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/) - 美国国家安全局
[^12]: [Joint Statement from ONCD, NSA, and CISA](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/) - 美国国家安全局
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
[^47]: [數產署攜手後量子資安產業聯盟發布「後量子密碼遷移指引」](https://moda.gov.tw/ADI/news/latest-news/16090) - 台湾数位发展部数位产业署
[^48]: [資安署規劃年底公布量子遷移政策　籲公部門及早部署](https://www.informationsecurity.com.tw/article/article_detail.aspx?aid=13220) - 资安人
[^49]: [內政部憑證管理中心憑證實務作業基準 v2.1](https://moica.nat.gov.tw/moica//upload/law/18e8906dc57000004f9d.pdf) - 台湾内政部凭证管理中心
[^50]: [政府機關公開金鑰基礎建設憑證政策 v2.0.3](https://grca.nat.gov.tw/download/gpki_CP_v2.0.3.pdf) - 台湾政府凭证总管理中心
[^51]: [TWDIW-official-app](https://github.com/moda-gov-tw/TWDIW-official-app) - 台湾数位发展部
[^52]: [金管會發布「金融業後量子密碼遷移參考指引」 引導金融機構強化量子風險整備](https://www.fsc.gov.tw/ch/home.jsp?id=96&parentpath=0%2C2&mcustomize=news_view.jsp&dataserno=202606180001&dtable=News) - 台湾金融监督管理委员会
[^53]: [HKMA launches quantum preparedness whitepaper and index to support banking sector's readiness for quantum era](https://www.hkma.gov.hk/eng/news-and-media/press-releases/2026/07/20260727-3/) - 香港金融管理局
[^54]: [Advisory on Addressing the Cybersecurity Risks Associated with Quantum](https://www.mas.gov.sg/regulation/circulars/advisory-on-addressing-the-cybersecurity-risks-associated-with-quantum) - 新加坡金融管理局
