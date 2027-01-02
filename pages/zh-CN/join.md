---
title: 参与
description: 加入社区讨论、认领 2026 三大主题、提供敏感资料与组织合作的方式。随时都可以参与，不需要先具备技术背景。
lead: 随时都可以参与，不需要先具备技术背景。
---

!!! tip "2027 年方向的意见收集，到 1 月底"

    2027 年要做哪些事还没有定案，[讨论稿](https://github.com/anoni-net/www/issues/121)列了四条主线与四个探索的方向，每一项都附上想问大家的问题，只回答其中一题也欢迎。可以在 GitHub 留言，或填写[年末意见问卷](https://form.anoni.net/s/cmxr5kv28000901nxw4h7ags4?from=join)，问卷不需要账号，也可以匿名。两者都以正体中文撰写。

## 不需要账号的参与方式

很多事不需要账号就能开始：订阅[电子报](/contact/)跟上社区动态、用[服务](/services/)里的 SearXNG 搜索与 Send 传文件、读文档站[指南](docs:guides/)里的隐私文章。想进一步参与讨论，再来信申请 Matrix 账号。

## 加入讨论

到 Matrix 说明自己对哪一个主题有兴趣，在对应主题的房间留言就可以。方便后续分组与协作，也让其他伙伴知道谁在做什么。

建议先加入社区的 Public Space，一次取得所有相关房间的入口。

[加入 Public Space](https://matrix.anoni.net/#/room/%23community:im.anoni.net){ .btn .solid }

!!! note "还没有 Matrix 账号？"

    `im.anoni.net` 采申请制，先来信 <whisper@anoni.net> 取得账号。已经有 `matrix.org` 或其他服务器的账号，就用原本的账号[从 matrix.to 加入](https://matrix.to/#/#community:im.anoni.net)，上面的按钮只能用 `im.anoni.net` 的账号登录。等待回复的期间，可以先订阅电子报、读下面三大主题的介绍，想好自己想投入哪个方向。

## 2026 三大主题

<!-- topics -->

完整说明与背景见[延续 2025，走向 2026](/updates/2026/01/2025to2026/)，各季的交付见 [2026 工作蓝图](/join/roadmap-2026/)。

## 平时如何参与

- **日常讨论**：以 Matrix 房间为主，各主题可按需要创建或使用对应的房间。
- **共笔协作**：用 CryptPad 撰写共笔、活动记录或敏感内容。
- **在线视频**：定期或主题讨论时用 Jitsi 开会，链接会在 Matrix 公布。

这几个工具的账号申请与入口见[服务](/services/)。

## 依手上的资源参与

四条路线彼此独立，挑一条开始即可。想先知道自己对 Tor、Tails、OONI 熟悉到什么程度，可以用[自我技能评估表](/join/skill-level/)定位，每一级都列了补齐用的文章。

### 长期开机的机器与稳定带宽

从 [Tor 中继节点](/join/setup-tor-relay/)开始，带宽不足或 IP 会变动的话改架 [WebTunnel 网桥](/join/setup-tor-webtunnel/)，各篇的步骤在下方「架设与运营」。门槛最低的是 [Snowflake](/join/tor-snowflake/)，浏览器开着那一页就在协助受审查地区的用户连上 Tor。架设之前可以先看 [Tor 中继节点观测](/projects/pulse/)，了解台湾现在有多少节点、分布在哪些 ASN。

### 程序与数据

观测数据缺的是能读懂原始测量、写成分析的人。[OONI 观测覆盖率](/projects/asn-coverage/)底下整理了 OONI 测量数据的结构、封锁的判定方式、社区采集程序的用法，以及台湾目前的观测缺口。[AI 助手的 Tor 节点查询](/projects/onionoo-mcp/)是社区架设的 Tor 中继查询服务（onionoo MCP），接口还可以延伸。要改程序的话，从[参与开发的环境准备](/join/dev-setup/)开始。

### 校内或组织内的影响力

校园中继节点需要能跟行政与法务沟通的人，技术反而是容易的部分。[Tor Relay 校园建立研究专题](/join/relay-on-campus/)附有提案范本、架设 SOP 与给校方的 FAQ。

### 文档与翻译

动笔前先读[写作风格规范](/join/writing-style/)。文档站的文件名、链接格式与 PR 流程写在[贡献者百科](/join/contributor-handbook/)，三个语系的翻译流程与社区参与过的上游翻译写在[中文化与文件翻译](/join/i18n/)。习惯用 AI 助手起草的话，把 [BECOME_ANONI](/join/become-anoni/) 粘贴给它，产出的草稿就会套用同一套规则。

## 架设与运营

架起一个 Tor 中继节点或网桥，受审查地区的用户就多一个连上 Tor 的入口。各篇从安装写到上线之后的运维，也说明在台湾架设时要留意的法规与网络环境。在学校架设中继节点的提案与沟通，见 [Tor Relay 校园建立研究专题](/join/relay-on-campus/)。

<ul class="rows">
  <li><a class="row" href="/join/tor-snowflake/"><span class="ic cat-relay">ICON:snowflake</span><span class="b"><span class="t">Tor Snowflake 网桥</span><span class="d">开着浏览器标签页或手机 App，为无法直接连上 Tor 的用户提供临时网桥，不需要服务器。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/setup-tor-relay/"><span class="ic cat-relay">ICON:server-network</span><span class="b"><span class="t">Tor Relay 架设指南</span><span class="d">中继、网桥与出口节点的区别，安装、配置与监控，以及架设前要评估的法律与行政事项。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/setup-tor-webtunnel/"><span class="ic cat-relay">ICON:tunnel-outline</span><span class="b"><span class="t">Tor WebTunnel 网桥架设指南</span><span class="d">把 Tor 流量伪装成一般的 HTTPS 连接，从域名、TLS、nginx 反向代理到 Docker 的步骤。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/setup-signal-proxy/"><span class="ic cat-relay">ICON:chat-processing-outline</span><span class="b"><span class="t">Signal Proxy 架设指南</span><span class="d">用 Signal 官方的 Docker 套件架一台转接服务器，让被封锁地区的人连回 Signal。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/setup-onion-service/"><span class="ic cat-relay">ICON:web-box</span><span class="b"><span class="t">.onion 服务架设指南</span><span class="d">用 Tor 官方的方式架设 v3 onion 服务，接上 nginx 与子域名，以及上线之后的运维。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/allow-tor-readers/"><span class="ic cat-relay">ICON:shield-search</span><span class="b"><span class="t">网站开放 Tor 读者的设置指南</span><span class="d">给负责网站的人，检查网站有没有挡下 Tor 读者，开放阅读并保留登录、后台与评论的防护。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/pin-ipfs-mirror/"><span class="ic cat-dev">ICON:server-network-outline</span><span class="b"><span class="t">文档站 IPFS 镜像的 pin 节点</span><span class="d">用常驻的 IPFS 节点加定时脚本，替文档站的 IPFS 镜像多保存一份副本。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/self-hosted-vpn/"><span class="ic cat-secure">ICON:lock-outline</span><span class="b"><span class="t">自架 VPN 的取舍</span><span class="d">WireGuard、Algo VPN、Outline 三种常见工具，以及把信任从 VPN 业者移到自己手上之前要想清楚的事。</span></span><span class="go">ICON:arrow-right</span></a></li>
</ul>

## 其他参与方式

<ul class="rows">
  <li><a class="row" href="/join/upload-sensitive/"><span class="ic cat-secure">ICON:upload-outline</span><span class="b"><span class="t">提供敏感资料</span><span class="d">受害记录、未公开的研究或个人信息，走社区自架的 Send，链接设成一次下载。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/tlp/"><span class="ic cat-secure">ICON:eye-outline</span><span class="b"><span class="t">TLP 标签的含义与用法</span><span class="d">文件或邮件标着 TLP:RED、AMBER、GREEN、CLEAR 时可以转给谁看，以及自己标注时的写法。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/tor-project/"><span class="ic cat-relay">ICON:simple-torproject</span><span class="b"><span class="t">参与 Tor Project</span><span class="d">从翻译、运营中继、举办 meetup 到报告问题，参与 Tor 上游的方式与官方沟通渠道。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/ooni-test-list/"><span class="ic cat-observe">ICON:list-status</span><span class="b"><span class="t">OONI 网站检测清单的维护</span><span class="d">OONI Probe 检测网站时依据的清单如何分类、排定频率，台湾的 tw.csv 如何参与维护。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/dev-setup/"><span class="ic cat-dev">ICON:octicons-mark-github-24</span><span class="b"><span class="t">参与开发的环境准备</span><span class="d">参与文档站、Pulse 与 ASN Coverage 开发前需要的账号、工具与 Pull Request 流程。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/org-website-vulnerability/"><span class="ic cat-secure">ICON:shield-search</span><span class="b"><span class="t">组织网站遇到重大漏洞时的确认与应对</span><span class="d">给负责协会、NGO 网站的非工程师，网站各层由谁更新、要问主机服务商的问题与修补后的检查。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/about/partners/"><span class="ic cat-community">ICON:handshake-outline</span><span class="b"><span class="t">组织合作</span><span class="d">给公民团体、倡议组织与新闻媒体的合作说明。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/writing-style/"><span class="ic cat-content">ICON:format-letter-case</span><span class="b"><span class="t">写作风格规范</span><span class="d">社区首页、文档站与新闻导读共用的句型、标点、用词与译名规则。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/contributor-handbook/"><span class="ic cat-content">ICON:folder-open-outline</span><span class="b"><span class="t">贡献者百科</span><span class="d">文档站的文件命名、链接与文章格式、PR 流程与 Issue 分类，以及新贡献者第一周会遇到的疑问。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/i18n/"><span class="ic cat-content">ICON:web</span><span class="b"><span class="t">中文化与文件翻译</span><span class="d">文档站三个语系的翻译流程、把外部文章翻成文档站文章的做法，以及社区参与过的上游翻译。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/become-anoni/"><span class="ic cat-content">ICON:note-edit-outline</span><span class="b"><span class="t">BECOME_ANONI</span><span class="d">粘贴给 AI 助手的加载协议，让它按照社区的写作与安全标准协助起草、翻译与校对。</span></span><span class="go">ICON:arrow-right</span></a></li>
  <li><a class="row" href="/join/skill-level/"><span class="ic cat-content">ICON:checkbox-marked-circle-outline</span><span class="b"><span class="t">自我技能评估表</span><span class="d">Tor、Tails、OONI 三个工具各分了解、实践、贡献三级，每一级列出补齐用的文章。</span></span><span class="go">ICON:arrow-right</span></a></li>
</ul>
