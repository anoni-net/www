---
title: Tor 中继节点观测
description: 社区维护的 Pulse 每小时收集台湾与邻近地区的 Tor 中继节点数据，画出中继数量、带宽、所在的自治网络、Tor 版本与角色的变化。
lead: 台湾与邻近地区有多少 Tor 中继，分散在哪些网络。
---

Tor 中继节点是志愿者架设、替全球 Tor 用户转送加密流量的服务器。一个地区运作中的中继越多、带宽越大，本地能提供的转送能量越强。中继分散在越多自治网络（ASN）也越好，全部集中在单一电信商的话，那家网络出问题或被施压时，整批节点会一起受影响。

页面的数据来自社区维护的 [Pulse](https://github.com/anoni-net/pulse)，每小时从 Tor Metrics 的 Onionoo 收集一次，页面也每小时重新生成。默认显示台湾，其他地区当作参照，从下方的地区列表切换。页面上的字段与标记，意思整理在页尾的[名词说明](#glossary)。每一季的变化整理在[观测季报](/projects/reports/)。

<!-- pulse -->

## 名词说明 {#glossary}

- **Tor 中继**：替 Tor 用户转发加密流量的服务器。一条 Tor 连接依序经过三个中继，入口（Guard）、中间（Middle）与出口（Exit），每个中继只知道前一个与下一个是谁
- **快照**：Pulse 每小时从 Onionoo 读一次所有中继的状态，读到的那一份就是一次快照。页面上的时间是 UTC，加 8 小时是台湾、香港与新加坡的时间
- **运作中、已停止**：运作中的中继列在最新一份 Tor 网络共识（consensus）里。已停止的中继过去一周出现过，这一份共识里没有
- **观测带宽**：中继回报过去几天能持续处理的最大流量，是转发能力的上限，实际转发的流量通常比较少。MB/s 是每秒兆字节，乘以 8 约等于 Mbps
- **自治网络（ASN）**：由同一个单位管理、对外用同一套路由策略的一群网络，例如一家电信商、一所大学或一家云服务商，每个都有一个 AS 编号
- **出口节点**：连接的最后一个中继，替用户连往一般网站。网站看到的是出口节点的 IP，所以出口节点的运营者要处理比较多的滥用投诉
- **中继的角色与标记**：角色图依 Onionoo 给的概率计算，概率大于 0 就算。标记是目录权威服务器给的，条件比较严格，所以同一个地区的 Guard 角色数与 Guard 标记数可能不同
- **目录权威服务器**：少数几台由 Tor Project 信任的人维护的服务器，每小时投票产生网络共识，列出所有中继与它们的标记
- **Tor 版本**：例如 `0.4.9.13`，前三段相同的属于同一个系列，最后一段是系列里的更新，多半包含安全修正
- **同时在线的用户**：Tor Metrics 推算的一天里平均同时连接的 Tor 客户端数。一个人可能有好几台设备，也可能一天只用几分钟，所以这个数字跟使用的人数不同
- **网桥（bridge）**：没有公开列在 Tor 目录里的入口中继。直接连上 Tor 被封锁时，用户改用网桥连接
- **用户占全球**：这个地区的用户（直接连接加上通过网桥）占全球 Tor 用户的比例
- **占全网络的权重**：Tor 依带宽测量给每个中继一个权重（consensus weight），客户端依权重挑选中继。一个地区所有中继的权重加总，大致是 Tor 流量经过这个地区的比例
- **参照地区**：没有自己的页面，只放在比较表里对照的地区

## 数据的计算方式

- 每一天取当天最后一次快照，不是整天出现过的所有中继
- 带宽是运作中中继的观测带宽（observed bandwidth）加总
- 中继占全网络的权重是运作中中继的共识权重比例（consensus weight fraction）加总，2026 年 10 月开始收集
- 用户估计来自 [Tor Metrics](https://metrics.torproject.org/userstats-relay-country.html)，每天更新、晚两三天，推算方法与限制见[台湾的 Tor 用户数](/projects/pulse/tor-users/)
- 中继的角色依 Onionoo 给的概率判断，guard、middle、exit 的概率大于 0 就算在该角色
- 收集中断的日子在图上留下缺口，不补值
- 2025 年有几段期间，Pulse 的收集程序出错，漏记了部分中继（台湾 2025-06-27 与 2025-10-29 到 2026-01-13、香港 2025-10-24 到 12-21、日本 2025-06-16 到 08-16 与 12-11 到 12-13）。2026 年 12 月用 Tor 网络共识补回这些日子最后一次快照里运作中的中继，原因与仍然不准确的地方见 Pulse 的[数据更正记录](https://github.com/anoni-net/pulse#-資料更正紀錄)
- 原始数据可以从 [Pulse 的 API](https://anoni.net/api/readme) 读取，这一页用的是 `/api/summary`

## 用户端的观测

<ul class="rows cat-observe">
  <li><a class="row" href="/projects/pulse/tor-users/"><span class="ic">ICON:account-group</span><span class="b"><span class="t">台湾的 Tor 用户数</span><span class="d">Tor Metrics 推算的台湾使用规模、四年趋势与跨地区对照，以及 2025 年十倍跳升背后的计数错误。</span></span><span class="go">ICON:arrow-right</span></a></li>
</ul>

## 架设 Tor 中继节点

- [Tor Relay 架设指南](/join/setup-tor-relay/)
- [Tor Relay 校园建设](/join/relay-on-campus/)：社区 2026 年的三大主题之一
- [AI 助手的 Tor 节点查询](/projects/onionoo-mcp/)
