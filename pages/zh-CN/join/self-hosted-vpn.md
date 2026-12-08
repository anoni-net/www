---
title: 自架 VPN 的取舍
description: 自架 VPN 把信任从 VPN 业者移到 VPS 供应商与自己的运维能力。整理 WireGuard、Algo VPN、Outline 三种常见工具，以及自架之前要想清楚的取舍。
---

自架 VPN 适合有技术人力的组织，用在内部的安全连接或绕过封锁。商业 VPN 业者看得到你的全部流量，自架之后这份信任改交给你租用的 VPS 供应商，以及你自己的运维能力。挑选商业服务的准则、VPN 与 Tor 的差别，见文档站的[VPN 的风险与选择](docs:tools/vpn-guide/)。

## 常见的工具

- **WireGuard**：现代、精简的 VPN 协议，自己在一台 VPS 上执行。
- **Algo VPN**：Trail of Bits 维护的一套 Ansible 脚本，几分钟在云端主机架好 WireGuard，刻意缩小安装范围（攻击面）以降低供应链风险[^algo]。
- **Outline**：Google Jigsaw 为记者与新闻编辑室开发的抗审查自架方案，以 Shadowsocks 为基础，2026 年 1 月起由独立的 Outline Foundation 主导运维，Jigsaw 仍以贡献伙伴参与[^outline]。

## 自架之前要想清楚的取舍

- 你不再信任 VPN 业者，改成信任 VPS 供应商（它一样看得到服务器的流量），以及你自己的运维能力（设定有误时没有厂商可以协助排除）。
- 自架 VPN 的出口 IP 通常是你独享，反而更容易被溯源到个人。它提供的匿名保护有限，适合组织内部的安全连接、个人绕过封锁，不适合需要隐匿身份的高敏感场景，要匿名仍是用 [Tor](docs:tools/what-is-tor/)。
- 对抗审查时，Outline 这类 Shadowsocks 方案的混淆能力，常比商业 VPN 的标准协议更耐封。

适合的对象是有技术人力的组织，以及想完全掌控基础设施、不信任商业业者的记者与技术工作者。要替受审查地区的用户提供连上 Tor 的入口，见 [Tor WebTunnel 网桥架设指南](/join/setup-tor-webtunnel/)。

[^algo]: [trailofbits/algo](https://github.com/trailofbits/algo) - Trail of Bits（GitHub）
[^outline]: [Introducing the Outline Foundation: An Independent Home for Outline](https://medium.com/jigsaw/introducing-the-outline-foundation-an-independent-home-for-outline-39fba2ab4e25) - Jigsaw。记者应用案例见 [Google has a new tool to outsmart authoritarian internet censorship](https://www.technologyreview.com/2023/09/13/1079381/google-jigsaw-outline-vpn-internet-censorship/) - MIT Technology Review
