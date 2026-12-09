---
title: 网络政变
description: InterSecLab 报告 The Internet Coup 的导读。报告分析 Geedge Networks 如何把中国防火长城的技术做成产品，输出到其他国家，社区的正体中文全文译本共八章。
lead: InterSecLab 报告 The Internet Coup 的导读，全文译本只有正体中文。
date: 2025-10-01
source: InterSecLab
---

![The Internet Coup 报告封面](https://assets.anoni.net/the-internet-coup/The-Internet-Coup-InterSecLab-2048x986.png){ .shot }

InterSecLab 在 2025 年 9 月发布的报告分析了约 500GB 的泄漏文件，说明 Geedge Networks（积至公司，积至（海南）信息技术有限公司）如何把中国防火长城的技术做成整套产品，卖给哈萨克斯坦、埃塞俄比亚、巴基斯坦、缅甸等国的政府，也在新疆等中国省份部署。报告的内容包含深度包检测、实时监控移动网络用户、依地区设定的审查规则，以及封锁 Tor、VPN 与 Psiphon 的手法。

* 原报告：[The Internet Coup: A Technical Analysis on How a Chinese Company is Exporting The Great Firewall to Autocratic Regimes](https://interseclab.org/research/the-internet-coup/)
* 正体中文译文：[网络政变（正体中文）](zh-tw:/library/interseclab-network-coup/)

!!! info "译文只有正体中文版"

    长篇报告的译文只维护正体中文（台湾用语）一份，简繁的差异多半在地名与技术用词，不影响阅读。

## 章节

译文依照原报告的目录（INDEX）分成八章，链接到正体中文的章节页：

1. [摘要](zh-tw:/library/interseclab-network-coup/chapter-1/)：Geedge Networks 与中国科学院的 Mesalab 实验室，以及签约的客户国家
2. [主要发现](zh-tw:/library/interseclab-network-coup/chapter-2/)：防火长城模式的输出、监控能力、规避工具与数据主权
3. [引言](zh-tw:/library/interseclab-network-coup/chapter-3/)：报告的背景与架构
4. [研究方法](zh-tw:/library/interseclab-network-coup/chapter-4/)：如何索引、翻译并交叉核对超过 10 万份泄漏文件
5. [产品与服务](zh-tw:/library/interseclab-network-coup/chapter-5/)：Cyber Narrator、TSG 到 Network Zodiac 的功能
6. [Geedge 的营运与客户](zh-tw:/library/interseclab-network-coup/chapter-6/)：在哈萨克斯坦、埃塞俄比亚、巴基斯坦、缅甸与中国各地的部署
7. [封锁网络隐私与规避工具](zh-tw:/library/interseclab-network-coup/chapter-7/)：对 Tor、VPN 与 Psiphon 的封锁
8. [结论、反思与下一步](zh-tw:/library/interseclab-network-coup/chapter-8/)：国际社会、用户与技术社区各自面对的影响

## 译文的修订

2025 年 10 月发布的旧译文有几处漏译与误译，读过的人可能以为 Tor 已经被攻破，也不知道没有加密的连接连密码都会被拦截。社区在 2026 年 10 月把八章全部从原报告 PDF 重新翻译，补上主要发现的“对数据主权的重大影响”一节、第 7 章“对 Tor 的封锁”一节的最后一段，以及哈萨克斯坦、埃塞俄比亚、巴基斯坦、缅甸四节开头以图呈现的时间线。原报告用 appears、seems 推测的地方，新译文照原文的语气翻译。读过旧版的人，可以回头看下面四个地方（链接到正体中文的章节页）：

* **WebTunnel 的封锁研究**：数据泄漏时，Geedge 看来还没有能有效封锁 WebTunnel 的手段，Mesalab（与 Geedge 关系密切的中国科学院实验室）的学生正在研究封锁的方法。旧译文写成他们的研究证明 WebTunnel 很有效，也漏了研究团队先告知 Tor Project 再公开、没有找到 Geedge 利用 Tor 未知漏洞证据的那一段（见第 7 章的[对 Tor 的封锁](zh-tw:/library/interseclab-network-coup/chapter-7/#封鎖-Tor)）。
* **没有加密的连接**：连接没有加密时，天狗安全网关（TSG）能拦截密码、电子邮件地址、附件与邮件内容。旧译文漏了密码与邮件内容，附件也译成只有元数据（见第 5 章的[深度包检测](zh-tw:/library/interseclab-network-coup/chapter-5/#深度封包檢測)）。
* **各国数据的访问**：Geedge 在中国的员工似乎能访问各国网络用户的数据，数据看来也分享给 Mesalab 的学生。旧译文的主要发现漏了这整节，只读摘要与主要发现的人无从得知（见[主要发现](zh-tw:/library/interseclab-network-coup/chapter-2/)）。
* **公司回复信**：AppLogic Networks 代 Sandvine 回复的信里，原文写 Sandvine 的产品“过去或现在”都没有解密用户数据的能力，旧译文可以读成现在能够解密。给 ATOM 母公司的提问漏了缅甸运输与通讯部，读者无从得知监控是替谁做的。新译文逐句对照原信重译，不润饰公司的用语（见第 8 章的[附录](zh-tw:/library/interseclab-network-coup/chapter-8/#附錄)）。

章节的网址与旧的锚点都维持不变，书签与其他文章里的链接照样可用。

## 编辑立场声明

社区的译文忠实翻译 InterSecLab 的报告原文，所载信息与主张都是原报告的观点，不代表匿名网络社区 anoni.net 的立场。

## 相关阅读

* [MADLink：台湾在 Geedge 供应链中的遗留](/library/interseclab-madlink/)：同一系列的供应链调查
* [Geedge 外泄一年后的研究回顾](/articles/geedge-leak-one-year/)
