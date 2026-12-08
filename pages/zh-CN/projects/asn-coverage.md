---
title: OONI 观测覆盖率
description: 台湾与邻近地区的 OONI 测量来自哪些网络、覆盖多少用户，以及哪些网络还没有任何测量。
lead: 网络审查的观测只覆盖有人运行 OONI Probe 的网络。
---

OONI 的网络审查测量来自志愿者在自己的网络上运行 OONI Probe。同一个地区里，不同的电信商与网络（ASN，自治系统编号）可能各自封锁不同的网站，只有一两家电信商的测量时，其他网络上的封锁不会被记录下来。页面把 OONI 的测量数跟 APNIC 估计的各网络用户人数放在一起，看测量覆盖多少用户、集中在哪几个网络，以及有哪些网络还没有任何测量。

页面每小时重新生成，OONI 的测量每六小时读取一次。默认显示台湾，其他地区作为参照，从下方的地区列表切换。页面上的字段，意思整理在页尾的[名词说明](#glossary)。每一季的变化整理在[观测季报](/projects/reports/)。

<!-- asn-coverage -->

## 名词说明 {#glossary}

- **OONI Probe**：OONI 开发的开源 App，在手机或电脑上测试网站与服务能否连接，结果公开在 OONI 的数据库
- **测量**：OONI Probe 测试一个网站或一项服务的一次结果算一笔。运行一次网站测试就会产生上百笔，所以测量数多，不代表运行测试的人多
- **自治网络（ASN）**：由同一个单位管理、对外用同一套路由策略的一群网络，例如一家电信商、一所大学或一家云服务商，每个都有一个 AS 编号。同一家电信商的固网与移动网络常是不同的 ASN
- **网络名称**：照录 APNIC 与 RIPE NCC 的登记资料，常是英文缩写，例如 HINET 是中华电信的固网、EMOME-NET 是中华电信的移动网络
- **APNIC**：亚太网络信息中心，负责亚太地区 IP 地址与 ASN 的分配，也从网页广告的抽样测量推估各网络的用户人数
- **用户、测量（%）**：用户是该网络占当地网络用户的比例，测量是该网络占当地所有测量的比例。两个比例差得越多，代表测量量跟用户人数越不相称
- **天数**：最近 30 天里有测量的天数
- **覆盖的用户**：有测量的网络合计占这个地区多少网络用户，一个网络只要有一笔测量就算在内
- **稳定覆盖的用户**：只算最近 30 天里至少 15 天有测量的网络
- **前两大网络占比**：测量最多的两个网络占所有测量的比例，越低代表测量越分散
- **pp（百分点）**：两个百分比之间的差。覆盖率从 94.6% 变成 93.9%，写成 −0.7 pp
- **正常、异常、确认封锁、测量失败**：正常是结果跟对照一致。异常是不一致，可能是封锁，也可能是网络不稳。确认封锁是异常里符合已知封锁特征的。测量失败是测试没有完成
- **异常比例（通讯 App）**：这个 App 的测量里异常的比例，接近 100% 时通常代表当地封锁了那个 App
- **参照地区**：没有自己的页面，只放在比较表里对照的地区

## 数据的计算方式

- 测量数来自 [OONI 的汇总 API](https://api.ooni.io/)，包含所有测试项目，依测量开始的日期（UTC）分天
- 各网络的用户人数是 [APNIC 的估计](https://stats.labs.apnic.net/aspop/)，从网页广告的抽样测量推算，每周更新
- 网络名称来自 APNIC 与 RIPE NCC 的 ASN 名称表
- 一个网络只要有一笔测量就算有测量，测得够不够多要另外看测量占比与天数
- 稳定覆盖率只算最近 30 天里至少 15 天有测量的网络
- 通讯 App 的测试结果一样来自 OONI 的汇总 API，依地区分开计算，表格最后的参照地区没有自己的页面
- 没有测量的日子在图上留下缺口，不补值

## 参与测量的方式

- 安装 [OONI Probe](https://ooni.org/install/)，在自己的网络上运行测试，手机与电脑都可以。移动网络与家用宽带通常是不同的 ASN，两边都测更好
- 社区维护的 OONI Run 链接 `10328` 点一次就完成设置，安装前的风险前提与列表内容见 [OONI Run v2 操作说明](/projects/asn-coverage/ooni-run-v2/)
- [OONI 网站检测清单的维护](/join/ooni-test-list/)：测哪些网站由这份清单决定，欢迎一起整理台湾的 tw.csv
- [ASN Coverage](https://github.com/anoni-net/asn-coverage)：下载原始测量、分析网络类型与封锁方式的命令行工具

## 读懂观测数据

<ul class="rows">
  <li><a class="row" href="/projects/asn-coverage/what-is-ooni/"><span class="ic cat-observe">ICON:chat-question</span><span class="b"><span class="t">什么是 OONI</span><span class="d">OONI Probe、OONI Explorer 与公开数据集各自的用途，以及 OONI 适合与不适合回答的问题。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/projects/asn-coverage/ooni-run-v2/"><span class="ic cat-observe">ICON:list-status</span><span class="b"><span class="t">OONI Run v2 操作说明</span><span class="d">建立可以动态更新的检测名单，分享给协助者，社区维护的链接 `10328` 的内容与风险前提。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/projects/asn-coverage/asn-diversity/"><span class="ic cat-observe">ICON:access-point-network</span><span class="b"><span class="t">ASN 多样性与台湾的观测缺口</span><span class="d">台湾的测量集中在哪几个网络、2023 与 2026 的数字，以及单笔测量的读法。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/projects/asn-coverage/ooni-data-format/"><span class="ic cat-observe">ICON:code-json</span><span class="b"><span class="t">OONI 测量数据的结构</span><span class="d">一笔测量由哪些字段组成，如何从中读出在哪里测、测出什么结果。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/projects/asn-coverage/ooni-blocking-determination/"><span class="ic cat-observe">ICON:shield-search</span><span class="b"><span class="t">OONI 的封锁判定方式</span><span class="d">网络连接测试的四种判定各自对应的证据，以及判定有值不等于确认封锁的原因。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/projects/asn-coverage/ooni-nettests-map/"><span class="ic cat-observe">ICON:table-search</span><span class="b"><span class="t">OONI 测项速查表</span><span class="d">41 个测项各测什么、哪些还在产出数据、台湾实际测到哪几个。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/projects/asn-coverage/howto/"><span class="ic cat-observe">ICON:database-search</span><span class="b"><span class="t">ASN 观测数据的提取与分析</span><span class="d">ASN Coverage 命令行工具的设置、S3 公开数据集的路径与输出的 CSV 字段。</span></span><span class="go">ICON:arrow-right</span></a></li>
</ul>
