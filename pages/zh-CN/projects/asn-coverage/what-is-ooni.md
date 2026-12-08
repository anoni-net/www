---
title: 什么是 OONI
description: OONI 是让网络审查可被观测的开源工具与公开数据集，把「连不上」、「跑很慢」这些感受，变成时间、地点、ASN 都对得上的可引用记录。
---

连不上某个网站时，第一个直觉通常是「是我网络有问题吗？」OONI（Open Observatory of Network Interference，网络干扰开放观测）把这种感受转成可验证的数据。它提供开源检测工具 [OONI Probe](https://ooni.org/install/) 与公开数据平台 [OONI Explorer](https://explorer.ooni.org/)，任何人都能执行检测、查阅记录，让封锁、监控、降速留下时间、地点、ASN 都对得上的观测痕迹。

社区、媒体、研究者要佐证一次连线异常时，OONI 提供可引用、可重现的记录，讨论可以从数据出发，不必停在「有没有被封锁」的猜测。观测点越多元，记录的代表性越强，所以 [ASN 多样性与台湾的观测缺口](/projects/asn-coverage/asn-diversity/)在各地区都值得长期关注。

只想确认自己的连线是否被封锁，做法见文档站的[封锁的确认方式](docs:basics/network-censorship/#封锁的确认方式)。

## OONI 计划的四项工作

OONI 的工作可以分成四块。核心是 [OONI Probe](https://ooni.org/install/) 这个检测应用程序，用来检查特定网站或在线服务是否被封锁。检测结果[公开成数据集](https://ooni.org/data/)，任何人都能[在线查阅与分析](https://explorer.ooni.org/)，了解[各地网络](https://explorer.ooni.org/countries)的审查状况。OONI 也跟研究人员、倡议者合作分析这些数据，追踪全球与区域网络干扰的[趋势与影响](https://ooni.org/post/)，并跟[各地组织](https://ooni.org/partners/)与在地社区合作，把检测扩展到更多网络。

参与 OONI 的检测，等于把你所在网络的观测数据留进公开数据集。其他人需要佐证封锁事件、追踪跨境差异，或对照不同 ASN 的状况时，就有更多元的记录可以引用。

## 运作方式

![OONI 如何运作，透过比对网页呈现来推测是否内容被干预](https://assets.anoni.net/www/docs-moved/how-ooni-works.svg){ .shot }

一次检测涉及四个角色。Probe 在使用者的网络上连线，结果再跟外部网络的连线结果比对，从网页呈现的差异推测内容是否遭到干预。

- **Probe**：OONI 的检测程序，检测对象包含网站、通讯软件连线、VPN 连线、连线效能等。
- **Censor**：数据传输过程中的监控者，可能是公司的 IT 网络、电信公司或国家级的网络架构。干预的方式有以下几种，目的都是让使用者无法查看网站内容：
    1. DNS 篡改（DNS tampering、DNS 异常）
    2. IP 封锁（TCP/IP 异常）
    3. HTTP 封锁（HTTP blocking，例如封锁页面）
    4. 基于 TLS 的干扰，例如 TLS 握手期间 ClientHello 信息后出现连线重置或连线超时（timeout）
- **Tor**：[洋葱路由网络](https://zh.wikipedia.org/zh-cn/%E6%B4%8B%E8%91%B1%E8%B7%AF%E7%94%B1)，连线请求经过三层节点转送。
- **Helper**：OONI 架设在外部网络的测量服务器（test helper）。Probe 测完一个网址后，helper 从未受干预的网络对同一个网址再测一次，两边结果的差异才是判定依据。完整的判定机制见 [OONI 的封锁判定方式](/projects/asn-coverage/ooni-blocking-determination/)。

!!! info "anoni.net 是台湾的社区"

    下面这段反映 anoni.net 在台湾观察到的善意阻挡与刻意阻挡的边界，其他简体中文读者可以对照当地情境参考。

    台湾读者比较熟悉的类似阻挡，例如中华电信的「[色情守门员](https://hicare.hinet.net/CHT/hicare/)」，通过 DNS 阻挡广告与恶意网站的 [AdGuard](https://adguard.com/)、[Pi-Hole](https://pi-hole.net/)，以及数位发展部与财团法人台湾网络资讯中心（TWNIC）为[打击诈骗](https://moda.gov.tw/press/press-releases/6303)进行的域名阻挡，都属于阻挡网页浏览。

    这些例子多半是针对恶意网站、网络广告、钓鱼诈骗的善意阻挡（例如 [DNS RPZ](https://blog.twnic.tw/2020/09/23/15311/)）。如果是刻意阻挡某些内容，或阻挡发生在还没有观测记录的 ASN 呢？目前的观测数据没有显示大规模阻挡，但数据多样性不足，台湾的[观测数据](https://explorer.ooni.org/chart/mat?probe_cc=TW&since=2024-10-01&until=2024-12-31&time_grain=month&axis_x=measurement_start_day&axis_y=probe_asn&test_name=web_connectivity)集中在中华电信（[AS3462](https://radar.cloudflare.com/as3462)）。[OONI 观测覆盖率](/projects/asn-coverage/)就在比对台湾还有多少 ASN 没有被观测到。

## OONI 的适用范围

OONI 的定位跟 [Tor](docs:tools/what-is-tor/)、[Tails](docs:tools/what-is-tails/) 不同，Tor 与 Tails 让使用者保护自己，OONI 让社区、媒体、研究者观测网络环境。使用之前，可以先读[威胁模型如何建立](docs:basics/threat-model/)，确认需求是否对应到 OONI 处理的问题。

**适合**：

- 佐证封锁事件。某个网站在某个时段、某个 ASN 连不上，执行过 OONI Probe 就会留下可引用的记录。
- 长期观测单一地区的网络环境变化。把 OONI Probe 设成 cronjob，几个月下来可以看出趋势。
- 跨 ASN、跨地区比较。OONI Explorer 上不同 ASN 的观测结果可以互相对照，找出差异出在哪一段网络。
- 媒体、研究与倡议。需要外部可验证的数据时，公开数据集是可靠的引用来源。

**不适合**：

- 即时警报。OONI Explorer 的数据通过 fastpath 接近即时，但不是为秒级告警设计的。S3 原始数据集另有约一小时的批次延迟。
- 判断单一设备中毒或本地 DNS 设置错误。OONI 看的是网络层的可及性，不涵盖终端安全。
- 辨识深度包检测（DPI）的细节。OONI 记录的是连线结果（能否连上、响应内容是否异常），不记录过程中的数据包细节。
- 取代 Tor 或 VPN。OONI 不会把你的连线匿名化，只让你知道网络有没有受到干预。

## OONI Probe 的安装

OONI Probe 有[移动设备版本](https://ooni.org/install/)（Android、iOS）、[桌面版本](https://ooni.org/install/)（Windows 64bit、macOS），以及没有图形界面的[命令行版本](https://ooni.org/install/cli)。

![OONI 桌面程序操作页面](https://assets.anoni.net/www/docs-moved/ooni_screen_desktop.png){ .shot }

命令行版本用 `ooniprobe run` 执行所有检测项目，也可以设置 cronjob，在空闲时间执行检测：

``` bash
# 在第 4、10 和 22 小时的第 10 分钟执行。
10 4,10,22 * * * ooniprobe run > /dev/null 2>&1 &
```

!!! warning "自动执行"

    `ooniprobe autorun` 指令目前只在 macOS 有效。在 Debian/Ubuntu Linux 上安装 CLI 后，后台定期测试默认就会启用，不必另设 cronjob。上面的 cronjob 范例适用于没有自动执行的环境。

## OONI Explorer 观测数据

![OONI Explorer 观测数据网站（延迟一小时）](https://assets.anoni.net/www/docs-moved/ooni_explorer.png){ .shot }

检测结果会即时回传到 OONI 的数据库，可以在 [OONI Explorer](https://explorer.ooni.org/) 在线分析各地区的状况与不同检测项目的结果。要做更深入的交叉分析时，可以直接访问 [S3 存储空间（Registry of Open Data on AWS）](https://registry.opendata.aws/ooni/)，下载延迟一小时的原始观测数据。

!!! info "按 ASN 分开查看"

    在 OONI Explorer 的图表把「纵轴」选成 ASN，就能分开查看各 ASN 的观测数据。

    ![OONI Explorer 可将「纵轴」项目选成 ASN 筛选分离各 ASN 观测数据状况。](https://assets.anoni.net/www/docs-moved/ooni_explorer_asn.png){ .shot }

## 常见问题

??? question "我在家里执行 OONI Probe，会不会被 ISP 标记？"

    OONI Probe 的测试行为是连到一份公开测试清单上的网站、记录响应，跟一般使用者浏览网页差别不大。以台湾为例，anoni.net 目前没有观察到 ISP 因为使用者执行 OONI 而封锁或警告的案例，但这是特定地区的观察，不能直接套用到其他地方。默认清单（[Test List](https://github.com/citizenlab/test-lists)）已经排除多数高敏感类型的网站。香港在 2020 年《国安法》后监控与寒蝉效应升高，执行检测前建议先读 [VPN 的风险与选择](docs:tools/vpn-guide/)，评估自身处境。在审查严格的国家（例如中国、伊朗）情况又不同，OONI 官方文件有额外的风险说明，启用前建议查阅。

??? question "OONI 检测会不会误判？"

    会。OONI 记录的是连线结果与一般情况不同，不会自动断定原因。常见的误判来源有对方网站本身故障、CDN 负载均衡造成 IP 变动、本地 DNS 设置错误，以及企业或校园网络的合规过滤。OONI Explorer 公开了判断逻辑（DNS、TCP、TLS、HTTP 各层的观察结果），误判可以追查与修正。要下严谨的结论之前，建议交叉比对多个 ASN、多个时段的记录。

??? question "善意的 DNS 阻挡（防钓鱼、防恶意网站）算审查吗？"

    OONI 的角色是观测与记录，不做判定。它会如实记下某个 ASN、某个时段、某个网站的 DNS 解析异常，是否构成审查、是否合理，需要由人来诠释。观测数据的价值就在于公开、可重现，任何人都能拿同一份数据检验别人的说法。

??? question "可以同时执行 OONI Probe 跟 Tor 吗？"

    可以，但要分清楚目的。OONI Probe 是观测工具，执行检测时走你本地的 ISP 连线，才能观测到当地的网络环境。让 OONI 走 Tor 的话，观测到的是 Tor 出口节点的网络环境，失去观测本地网络的意义。Tor Browser 与 OONI Probe 可以在同一台电脑上共存，各自运作。

??? question "最简单的贡献方式是什么？"

    在手机安装 [OONI Probe](https://ooni.org/install/)，每天让它自动检测一次就是有效的贡献。家里有 Linux 主机的话，照上方「OONI Probe 的安装」一节的 cronjob 范例设置，就能持续累积数据。想再进一步，可以参与 [OONI 网站检测清单的维护](/join/ooni-test-list/)，补充本地关注的网站，或读 [ASN 多样性与台湾的观测缺口](/projects/asn-coverage/asn-diversity/)，了解哪些 ASN 还缺观测点。

## 相关阅读

- [OONI Run v2 操作说明](/projects/asn-coverage/ooni-run-v2/)：把一批要检测的网址做成链接，分享给协助检测的人
- [OONI 网站检测清单的维护](/join/ooni-test-list/)：OONI Probe 使用的网站检测清单与维护方式
- [ASN 多样性与台湾的观测缺口](/projects/asn-coverage/asn-diversity/)：台湾各 ASN 的 OONI 观测覆盖率分析
- [OONI 测量数据的结构](/projects/asn-coverage/ooni-data-format/)：一笔测量由哪些字段组成
- [OONI 的封锁判定方式](/projects/asn-coverage/ooni-blocking-determination/)：判定字段的计算方式
- [OONI 测项速查表](/projects/asn-coverage/ooni-nettests-map/)：各个测项测什么、哪些还在产出数据
- [ASN 观测数据的提取与分析](/projects/asn-coverage/howto/)：从公开数据集批量提取测量数据的做法
- [Tor 中继节点观测](/projects/pulse/)：台湾与邻近地区中继节点的数量、带宽与版本变化
- [威胁模型如何建立](docs:basics/threat-model/)：评估要保护什么、防范谁
- [亚洲的网络自由](/about/internet-freedom/)：社区对网络自由的观点
