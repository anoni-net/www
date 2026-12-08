---
title: 关于我们
description: 匿名网络社区 anoni.net 的组成、关注的地区、缘起、2026 三大主题与观测项目，以及治理与合作方式。
lead: 开源技术人员组成的社区，关注匿名网络、隐私与网络自由。
---

匿名网络社区 anoni.net 是一群开源技术人员，从公民科技的角度推动隐私与匿名技术的实际应用。我们推广 Tor、Tails、OONI 这些开源工具，架设 Tor 中继节点与社区自用的服务，也自行开发观测工具，追踪台湾与邻近地区的网络状况。

<!-- diagram-community -->

社区关注华语六地区（中国大陆、香港、澳门、新加坡、马来西亚、台湾），以及在各地之间移动的华语离散社区（diaspora）。台湾是我们唯一能以第一手经验发言的地方，其他地区通过公开数据与当地联系人追踪，依据二手材料的内容都会在页面上标明。

<!-- diagram-regions -->

多数英文隐私资源以西方的威胁模型为前提，华语地区之间的差异少有人整理。社区整理同一个工具在中国大陆与台湾的行为差异、当地法规如何改变威胁模型，并从区域内部取得观测数据。

## 社区的起点

社区从 OONI 开始，第一个项目调查台湾各 ASN（自治系统编号）在 OONI 数据库里的观测数据是否完整，也就是现在的 [OONI 观测覆盖率](/projects/asn-coverage/)。之后扩展到匿名网络工具的推广与开发。2025 年 8 月在国立台湾科技大学举办[匿名网络工作坊](/events/workshop-2025/)，招募到第一批社区伙伴，一起展开 2026 年的工作。

<!-- diagram-history -->

## 2026 三大主题

完整规划与各季的交付见 [2026 年度路线图](/join/roadmap-2026/)。

- **[个人隐私指引](/join/privacy-guide/)**：依日常、敏感工作、高风险三种情境，整理可以照着操作的工具与步骤。
- **[Tor Relay 校园建立](/join/relay-on-campus/)**：参与 EFF 的 Tor University Challenge，在大专院校推动架设 Tor 中继节点，台师大的节点已在运行。台师大的经验整理成[提案范本](/join/relay-on-campus/proposal/)、[架设 SOP](/join/relay-on-campus/sop/)、[校方 FAQ](/join/relay-on-campus/faq/) 三份范本，台湾专属的段落另外标记，其他地区的推动者替换那几段即可沿用。
- **[匿名支付](/join/payments-research/)**：研究现金以外的匿名支付，例如稳定币与区块链应用，包含法规与实践。目前在研究阶段，正在收集实际的使用场景，2026 年 9 月 6 日在葡萄牙 Estoril 的 [Global Gathering 2026](/updates/2026/08/2026-anoni-net-global-gathering/) 设展位时也以此为主题。

想加入其中一个主题，见[参与](/join/)。

## 观测项目

社区自行开发观测工具，源代码都以开源许可证发布在 GitHub。[Tor 中继节点观测](/projects/pulse/)每小时更新台湾与邻近共十五个地区的中继节点，[OONI 观测覆盖率](/projects/asn-coverage/)对照 OONI 的测量数与各网络的用户数，[AI 助手的 Tor 节点查询](/projects/onionoo-mcp/)让 AI 助手直接查询 Tor 中继的公开数据。每一季的数字整理成[观测季报](/projects/reports/)，全部项目见[项目](/projects/)。

2026 年 8 月 13 日的台湾北部移动网络降速演练，日期、时段、县市与运营商都事先公告，降速研究很少有这种已知条件。社区用 OONI 的数据整理了[8/13 台湾北部移动网络降速 30 分钟的 OONI 测量记录](/articles/ooni-mobile-throttle-results/)，文中每一则查询都不需要 API 密钥，任何人都能自行复验。

## 流量统计与隐私 {#privacy}

社区首页用自建的 Umami 统计浏览人数。每一笔记录包含看了哪一页与页面标题、从哪一页链接过来、浏览器的语言设置与屏幕尺寸的级距，Umami 的服务器再从连接的 IP 地址与浏览器识别字符串推算国家、浏览器与操作系统的大类。Umami 不使用 cookie，也不做跨站追踪。首页目前不发送点击或操作的事件。

每一笔数据发送前，网址只留四个活动来源参数（`utm_source`、`utm_medium`、`utm_campaign`、`utm_content`），其余的问号参数与 `#` 后面的片段都会清掉，来源页的网址同样处理。从搜索结果或其他网站带进来的参数因此不会进到数据库。屏幕尺寸舍去到百位，1440x900 发送出去是 1400x900。过滤的代码在 [templates/_analytics.html.j2](https://github.com/anoni-net/www/blob/main/templates/_analytics.html.j2)，少了过滤的版本无法通过构建前的检查。

浏览器开了 Do Not Track 或 Global Privacy Control 的话，一笔都不发送。文档站每一页的设置菜单都有一个不计入统计的开关，设置存在这台设备的浏览器里，对网址在 anoni.net 下的各站都有效，包含社区首页（其他做法见文档站的[不想被算进去](docs:utils/leaks/#不想被算进去)）。

网站经过 Cloudflare 传送，Cloudflare 会在传送页面时自动加入它的 Web Analytics，数据进到 Cloudflare 的服务器，不在社区自己的机器上。上述的开关只对 Umami 有效。onion 版不经过 Cloudflare，也不加载 Umami，两种统计都没有，onion 地址写在每一页的页脚。IPFS 镜像同样不加载 Umami。

2026-12-07 之前，社区首页只加载 Umami 本身，网址的查询参数原样发送，也不理会 Do Not Track。文档站与新闻导读早已有同样的过滤，首页到这天才补上（[anoni-net/www#123](https://github.com/anoni-net/www/issues/123)）。

## 社区的观点

<ul class="rows">
  <li><a class="row" href="/about/internet-freedom/"><span class="ic cat-community">ICON:web</span><span class="b"><span class="t">亚洲的网络自由</span><span class="d">从亚洲的语境理解网络审查、监控与平台压力，以及 OONI 观测与 Tor 能起到的作用。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/about/anonymity-network/"><span class="ic cat-community">ICON:chat-question</span><span class="b"><span class="t">匿名网络</span><span class="d">匿名、隐私与规避审查的关系，各类参与者的需求，以及工具的四个层次。</span></span><span class="go">ICON:arrow-right</span></a></li>
</ul>

## 治理、合作与品牌

<ul class="rows">
  <li><a class="row" href="/about/governance/"><span class="ic cat-community">ICON:scale-balance</span><span class="b"><span class="t">治理章程</span><span class="d">决策方式、成员角色、争议处理与行为准则。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/about/partners/"><span class="ic cat-community">ICON:handshake-outline</span><span class="b"><span class="t">组织合作</span><span class="d">给公民团体、倡议组织与新闻媒体的合作说明，社区能一起做的事与做不到的事。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/brand/"><span class="ic cat-community">ICON:palette-swatch-outline</span><span class="b"><span class="t">品牌素材</span><span class="d">logo、wordmark 与色票的下载和使用方式，制作活动文宣、简报与社交卡片时取用。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/about/zh-hant-naming/"><span class="ic cat-community">ICON:format-letter-case</span><span class="b"><span class="t">为什么用「正体中文」</span><span class="d">社区在自己撰写、翻译与贡献给上游的内容里，用「正体中文」称呼这套字系的理由。</span></span><span class="go">ICON:arrow-right</span></a></li>
</ul>

[持续关注](/contact/){ .btn }
