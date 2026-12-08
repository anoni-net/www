---
title: 自架 VPN 的取捨
description: 自架 VPN 把信任從 VPN 業者移到 VPS 供應商與自己的維運能力。整理 WireGuard、Algo VPN、Outline 三種常見工具，以及自架之前要想清楚的取捨。
---

自架 VPN 適合有技術人力的組織，用在內部的安全連線或繞過封鎖。商業 VPN 業者看得到你的全部流量，自架之後這份信任改交給你租用的 VPS 供應商，以及你自己的維運能力。挑選商業服務的準則、VPN 與 Tor 的差別，見文件站的[VPN 的風險與選擇](docs:tools/vpn-guide/)。

## 常見的工具

- **WireGuard**：現代、精簡的 VPN 協定，自己在一台 VPS 上執行。
- **Algo VPN**：Trail of Bits 維護的一套 Ansible 腳本，幾分鐘在雲端主機架好 WireGuard，刻意縮小安裝範圍（攻擊面）以降低供應鏈風險[^algo]。
- **Outline**：Google Jigsaw 為記者與新聞編輯室開發的抗審查自架方案，以 Shadowsocks 為基礎，2026 年 1 月起由獨立的 Outline Foundation 主導維運，Jigsaw 仍以貢獻夥伴參與[^outline]。

## 自架之前要想清楚的取捨

- 你不再信任 VPN 業者，改成信任 VPS 供應商（它一樣看得到伺服器的流量），以及你自己的維運能力（設定有誤時沒有廠商可以協助排除）。
- 自架 VPN 的出口 IP 通常是你獨享，反而更容易被溯源到個人。它提供的匿名保護有限，適合組織內部的安全連線、個人繞過封鎖，不適合需要隱匿身分的高敏感場景，要匿名仍是用 [Tor](docs:tools/what-is-tor/)。
- 對抗審查時，Outline 這類 Shadowsocks 方案的混淆能力，常比商業 VPN 的標準協定更耐封。

適合的對象是有技術人力的組織，以及想完全掌控基礎設施、不信任商業業者的記者與技術工作者。要替受審查地區的使用者提供連上 Tor 的入口，見 [Tor WebTunnel 橋接架設指南](/join/setup-tor-webtunnel/)。

[^algo]: [trailofbits/algo](https://github.com/trailofbits/algo) - Trail of Bits（GitHub）
[^outline]: [Introducing the Outline Foundation: An Independent Home for Outline](https://medium.com/jigsaw/introducing-the-outline-foundation-an-independent-home-for-outline-39fba2ab4e25) - Jigsaw。記者應用案例見 [Google has a new tool to outsmart authoritarian internet censorship](https://www.technologyreview.com/2023/09/13/1079381/google-jigsaw-outline-vpn-internet-censorship/) - MIT Technology Review
