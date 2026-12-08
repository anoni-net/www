---
title: 自我技能评估表
description: 评估自己对 Tor、Tails、OONI 的理解程度，搭配学习路径指引。给刚接触匿名网络的华语志愿者，作为加入社区协作前的参考量表。
---

量表用来确认你对 Tor、Tails、OONI 熟悉到什么程度。Tor 是匿名上网的基础，Tails 是给安全需求更高的情境用的操作系统，OONI 用来观测网络审查。三个工具不必都评估，挑跟你想参与的主题相关的即可。每个分级下都有「从这里开始」，列了对应的入门文章，读完就能往上一级走。

!!! info "如何使用评估表"

    | 层级 | 你能做到的事 | 适合对象 |
    |------|------------|---------|
    | **了解** | 阅读文件、理解概念 | 任何想了解网络自由议题的人 |
    | **实践** | 安装工具并在日常使用 | 记者、公民社会工作者、任何需要保护通信安全的人 |
    | **贡献** | 技术建置、数据分析、社区参与 | 具备基本命令行操作或数据分析能力的开源社区成员 |

<figure markdown="span">
    <img class="diagram-tall" src="https://assets.anoni.net/diagrams/skill-level-matrix-v4.zh-CN.svg"
        alt="三栏三行的对照表。三栏是 Tor、Tails、OONI，三行是认识、实作、贡献三个层级。认识层适合任何想了解的人，在 Tor 是说得出洋葱路由与三层中继，在 Tails 是说得出跟一般操作系统差在哪，在 OONI 是说得出它在测什么。实作层适合记者与公民社会工作者，在 Tor 是装好浏览器并会用网桥，在 Tails 是做出开机U盘并从 USB 进系统，在 OONI 是执行 Probe 产出检测报告。贡献层适合开源社区成员，在 Tor 是架 Relay、Bridge 或 WebTunnel，在 Tails 是备份 Persistent Storage 与用 GnuPG 管理密钥，在 OONI 是用命令行执行指定测试、整理观测名单与分析原始数据。三栏各自独立，不必依序点满。">
    <figcaption>同一个层级在三个工具上的意思。三栏各自独立，挑跟你想参与的主题相关的栏位，从目前所在的格子往上走。每一格在页面上都有对应的自我评估清单，还没到的话，该级的「从这里开始」列了要补的文章。</figcaption>
</figure>

下面三节各自展开一个工具的三个层级。同样是「贡献」，在 Tor 是架设中继，在 Tails 是管理密钥与持久性加密磁区，在 OONI 是命令行测试与数据分析。

## Tor 技能分级

=== "了解"

    **自我评估**（勾选你已能做到的项目）：

    - [ ] 我能够说明 Tor 的运作原理（洋葱路由、三层中继节点）。
    - [ ] 我能够解释网络自由为何重要，以及匿名网络的用途。
    - [ ] 我能够描述自己所在地区的网络自由现况。
    - [ ] 我能够说明不同地区在网络自由上的差异，并举出具体事例。

    ??? tip "还没到这个程度？从这里开始"
        1. 阅读「[什么是 Tor？](docs:tools/what-is-tor/)」（约 5–10 分钟）
        2. 阅读「[什么是匿名网络？](docs:tools/what-is-anonymity-network/)」
        3. 阅读「[网络自由为什么重要？](docs:basics/internet-freedom/)」
        4. 完成后回来勾选清单，确认自己的理解。

    !!! abstract "参考说明"

        ??? question "Tor 的运作原理"

            可以先从「[什么是 Tor？](docs:tools/what-is-tor/)」章节开始了解。

            Tor 是「洋葱路由（The Onion Router）」的缩写，网络连接会随机经过三台中继节点，再连到目的地。「Tor 浏览器」是 Tor Project 以开源的 Firefox ESR 为基础开发的浏览器，也可以打开 `.onion` 结尾的网站。

            <i data-icon="octicons-question-24"></i> **补充说明**

            1. **Tor 的背景**：Tor 最初由美国海军研究实验室开发，用来保护政府的通信，后来开放给大众使用，支持言论自由与隐私保护。
            2. **运作方式**：Tor 把你的网络流量加密，随机经过多个中继节点转送，旁人难以追查流量的来源。
            3. **隐私与安全**：网络运营商与监控者只看得到你连上 Tor，看不到你浏览的网站。Tor 也能绕过地理封锁与网络审查。
            4. **限制**：速度通常比一般连接慢。用户自己透露身份信息（例如登录账号）时，仍可能被认出。
            5. **法律考量**：部分国家或地区限制使用 Tor，使用前先了解当地的规定。

        ??? question "网络自由为何重要？匿名网络是什么？"

            可以先从「[网络自由为什么重要？](docs:basics/internet-freedom/)」章节开始了解。

            <i data-icon="octicons-question-24"></i> **补充说明**

            1. **网络自由的重要性**：网络自由涉及言论自由、信息流通与隐私权。网络自由的地方，人们可以交流想法、取得信息，不必担心被封锁或监控。在部分国家，政府会封锁网站、限制社交媒体，甚至监控个人的网络流量。
            2. **匿名网络是什么**：匿名网络让用户在隐藏身份的情况下浏览网络。匿名网络靠多层加密与路由技术（例如 Tor 的洋葱路由），让旁人难以追查流量的来源。
            3. **优点与风险**：匿名网络可以保护隐私、绕过网络审查，也有人拿来从事非法活动。使用之前，先了解匿名能保护到哪里、保护不到哪里。

        ??? question "你所在地区的网络自由现况如何？"

            网络自由的现况因地而异，可以从以下几个角度来理解自己所在地区的状况：

            <i data-icon="octicons-question-24"></i> **补充说明**

            1. **国际排名与报告**：「自由之家」（Freedom House）每年发布《网络自由》年度报告，评估各国的连网限制、内容管制与用户权利保障，可以从这份报告开始看。
            2. **台湾的状况**：台湾在多份国际评估里的网络自由度名列前茅，民众可以自由浏览大多数国际网站，也能公开表达不同的政治观点，假消息与网络霸凌则是仍待处理的问题。
            3. **香港、马来西亚的参照**：香港在《国家安全法》实施后，网络自由度下降。马来西亚在政治敏感时期也封锁过部分内容。从这两个例子可以看到，网络自由的状况可能在短时间内改变。

        ??? question "网络自由在不同地区的差异"

            不同地区的状况差异很大，建议自行搜索。以下是几个起点：

            **关键字**

            1. **网络自由报告**：搜索「Freedom House Internet Freedom Report」了解各国排名。
            2. **防火长城（Great Firewall）**：中国大陆的网络审查机制。
            3. **国家安全法（National Security Law）**：香港影响网络自由的法律。
            4. **网络中断（Internet Shutdowns）**：与缅甸、伊朗等地相关的事件。
            5. **网络监控法规（Internet Surveillance Laws）**：各国的监控措施与影响。

            **值得关注的事件**

            1. **2021 年缅甸军事政变**：对该国网络自由的冲击。
            2. **新加坡防止网络谣言法案（POFMA）**：假消息法案的实施效果。
            3. **泰国街头示威与王室批评**：政府对网络言论的压制。
            4. **越南的内容封锁措施**：具体的网络使用控制案例。

=== "实践"

    **自我评估**（勾选你已能做到的项目）：

    - [ ] 我能够下载并安装 Tor 浏览器。
    - [ ] 我能够说明 Bridge、Snowflake、WebTunnel 各自的使用场景。
    - [ ] 我能够判断是否应搭配 VPN 使用 Tor，以及两者的差异。
    - [ ] 我能够通过直接连接与网桥两种方式连上 Tor 网络，并已实际使用至少一周。
    - [ ] 我能够切换目前的连接路径（New Tor Circuit）。
    - [ ] 我能够连接到 `.onion` 网域。

    ??? tip "还没到这个程度？从这里开始"
        1. 前往 [Tor Project 官方网站](https://www.torproject.org/zh-TW/download/) 下载 Tor 浏览器。
        2. 安装后，用 Tor 浏览器日常上网至少一周，熟悉界面与特性。
        3. 试着连上社区的 `.onion` 网站，也试试通过网桥连接。

    !!! abstract "参考说明"

        ??? question "Tor 浏览器的连接方式"

            「[Tor 浏览器](https://www.torproject.org/zh-TW/download/)」是 Tor Project 以开源的 [Firefox ESR](https://www.mozilla.org/zh-TW/firefox/enterprise/)（长期支持版）为基础开发的浏览器，也可以打开 `.onion` 结尾的网站。[Brave](https://brave.com/zh-tw/) 与 [Mullvad](https://mullvad.net/zh-hant/browser) 浏览器也能打开 `.onion` 网站。

            Tor 浏览器用起来跟一般浏览器相似，默认设置偏重隐私保护，也会阻挡广告追踪。连接到一般网站时，数据会随机经过三台 Tor 中继。连接到 `.onion` 网站时，流量不会离开 Tor 网络，你与网站各自经过三台中继，在中间的会合点（rendezvous point）接上。

            <i data-icon="octicons-question-24"></i> **补充说明**

            1. **匿名浏览**：流量经过随机选择的中继服务器，层层加密，旁人难以追查来源。
            2. **规避审查**：网络运营商只看得到你连到 Tor 的入口，看不到你要去的网站，因此难以针对特定网站过滤。
            3. **临时使用设计**：关闭 Tor 浏览器后，浏览历史、Cookies、登录信息等临时数据会自动清除。
            4. **开放原代码**：Tor 的原代码公开，开发人员与安全专家都可以查看、回报与修正。

        ??? question "Tor 网桥（Bridge）类型：Bridge、Snowflake、WebTunnel"

            网桥（Bridge）是给 Tor 被封锁的用户用的入口，常见的类型有三种：

            1. **Bridge**：最基本的类型（通常是 obfs4）。网桥不列在公开的中继清单里，封锁者难以全部找出来。用户可以手动索取网桥地址来连上 Tor（取得方式见 [Tor Bridges](https://bridges.torproject.org/)）。
            2. **Snowflake**：由志愿者的浏览器或程序担任临时代理，通过 WebRTC 协议转送到 Tor。代理数量多、地址一直变动，封锁难度较高（安装方式见 [Snowflake](https://snowflake.torproject.org/)）。
            3. **WebTunnel**：用 HTTPS 服务器当入口，流量难以与一般 HTTPS 流量区分，适合封锁手法更复杂的环境（架设方式见 [WebTunnel](https://community.torproject.org/relay/setup/webtunnel/)）。

        ??? question "各网桥类型的使用场景与时机"

            1. **Bridge**：适合只做基本封锁的环境（例如某些学校、职场），可以应付大多数依 IP 地址的封锁。
            2. **Snowflake**：在中国、伊朗这类使用深度封包检测（DPI，逐笔分析连接、判断要不要放行的技术）的环境，Snowflake 比较容易连上。
            3. **WebTunnel**：其他类型都无法连接时再试。WebTunnel 的流量外观跟一般 HTTPS 网站相同，较难被辨识。

        ??? question "是否可以通过 VPN 连接 Tor？"

            VPN 与 Tor 可以搭配使用，连接顺序有两种：

            1. **Tor-over-VPN**：先连上 VPN，再从 VPN 连到 Tor，是比较常见的做法。网络运营商只看得到你连到 VPN，看不到你在使用 Tor，VPN 也能绕过对 Tor 入口的封锁。代价是 VPN 服务商会知道你在使用 Tor。
            2. **VPN-over-Tor**：先连上 Tor，再通过 Tor 使用 VPN。这种设置较少见，需要 VPN 服务商允许从 Tor 连接，对隐藏 IP 地址也不一定有额外的帮助。

        ??? question "安装 Tor 浏览器并实际使用至少一周"

            1. 前往 [Tor Project 官方网站](https://www.torproject.org/zh-TW/)，下载适用于你的操作系统的 Tor 浏览器。
            2. 下载后依指示安装并启动。
            3. 接下来一周，日常上网都用 Tor 浏览器，熟悉界面与特性，也记下哪些网站打不开、变慢或要求额外验证。

        ??? question "通过直接连接与网桥方式连接到 Tor 网络"

            1. 启动 Tor 浏览器时会先出现连接画面，按「连接」就会直接连上 Tor 网络。
            2. 连上之后输入网址即可浏览。直接连接适合没有封锁 Tor 的地区。
            3. 点网址列左侧第一个图标（Tor Circuit，类似 <i data-icon="map-marker-path"></i> 的图标），可以查看目前的路径与连接方式。
            4. 如果你的网络封锁了 Tor，到「设置（Settings）」、「连接（Connection）」、「网桥（Bridges）」，选一种内置的网桥，或输入从其他管道取得的网桥地址。

        ??? question "操作切换目前的连接路径"

            1. 点网址列左侧第一个图标（Tor Circuit），查看目前的路径与连接方式。
            2. 点最后一行「New Tor circuit for this site」，Tor 浏览器会为这个网站重新创建路径。网站挡下目前的出口节点时，可以用这个方法换一条路径，出口通常也会换到另一个国家。

        ??? question "连接至 .onion 域名"

            1. 用 Tor 浏览器打开[文档站](https://anoni.net/docs/)，网址列右侧会出现紫色按钮「.onion available」，按下后就会转到 `.onion` 网址。有这个按钮，代表网站有提供自己的 `.onion` 地址。
            2. DuckDuckGo 也有 `.onion` 地址：<https://duckduckgogg42xjoc72x3sjasowoarfbgcmvfimaftt6twagswzczad.onion/>

=== "贡献"

    **自我评估**（勾选你已能做到的项目）：

    - [ ] 我能够清楚区分 Tor（洋葱路由协议）、Onion 网络、Tor 浏览器三者各自所指的技术。
    - [ ] 我能够使用 Snowflake 浏览器扩展套件建立 Tor 网桥。
    - [ ] 我能够启动 Tor 服务并通过 SOCKS v5 方式让其他程序使用。
    - [ ] 我能够在 [metrics.torproject.org](https://metrics.torproject.org) 查询特定地区的中继点状态。
    - [ ] 我能够建立并维护 Tor Relay 中继点。
    - [ ] 我能够建立 Tor Bridge 网桥或 WebTunnel 中继点。
    - [ ] 我能够建立 `.onion` 网站。

    ??? tip "还没到这个程度？从这里开始"
        1. 先完成「实践」层的所有项目。
        2. 阅读「[Tor Relay 架设指南](/join/setup-tor-relay/)」，了解中继站的安装与设置流程。
        3. 参考「[Tor 中继节点观测](/projects/pulse/)」，了解如何观察中继站的运作状况。
        4. 参考「[Tor Snowflake](docs:tools/tor-snowflake/)」，了解如何通过浏览器或独立程序提供 Snowflake 网桥。

    !!! abstract "参考说明"

        ??? question "Tor、Onion 网络、Tor 浏览器的区别"

            - **Tor（洋葱路由协议）**：底层的匿名路由技术，通过多层加密与中继节点传递流量，让旁人难以追查流量的来源。
            - **Onion 网络**：以 `.onion` 结尾的洋葱服务（onion service，旧称隐藏服务），只能通过 Tor 连接。
            - **Tor 浏览器**：以 Firefox ESR 为基础、内置 Tor 的浏览器，一般用户不必另外设置就能连上 Tor 网络与 `.onion` 网站。

        ??? question "使用 Snowflake 浏览器扩展创建网桥"

            Snowflake 让你用浏览器成为一个临时的 Tor 网桥，协助受审查地区的用户连接。

            1. 在 Chrome 或 Firefox 安装 [Snowflake 扩展套件](https://snowflake.torproject.org/)。
            2. 安装后会自动运作，扩展图标上会显示目前转送的连接数量。
            3. 详细说明见「[Tor Snowflake](docs:tools/tor-snowflake/)」。

        ??? question "启动 Tor 服务并通过 SOCKS v5 方式连接"

            除了 Tor 浏览器之外，也可以在系统中直接安装并启动 Tor 服务，让其他程序通过 SOCKS v5 使用 Tor 网络。

            1. 在 Debian/Ubuntu 安装：`apt install tor`
            2. 默认 SOCKS v5 端口号为 `9050`。
            3. 在支持 SOCKS v5 代理的程序中，设置代理服务器为 `127.0.0.1:9050` 即可使用 Tor 网络。
            4. 用 `curl --socks5-hostname 127.0.0.1:9050 https://check.torproject.org/api/ip` 确认是否已通过 Tor 连接。

        ??? question "在 metrics.torproject.org 查询中继点状态"

            [Tor Metrics](https://metrics.torproject.org) 有 Tor 网络的各种统计数据，包括中继点数量、带宽使用与地区分布。

            1. 前往 [Relay Search](https://metrics.torproject.org/rs.html)，可依国家、名称或 Fingerprint 搜索中继点。
            2. 以台湾为例，在搜索框输入 `country:tw`，就会列出目前在台湾运作的中继站。
            3. 「[Tor 中继节点观测](/projects/pulse/)」有社区整理的可视化观测数据。

        ??? question "创建并维护 Tor Relay 中继点"

            架设 Tor Relay 需要 Linux 的基本操作能力，以及一台有固定 IP 与稳定带宽的服务器。

            完整的安装与设置步骤见「[Tor Relay 架设指南](/join/setup-tor-relay/)」，内容包括：

            - Middle Relay 的安装与设置（`/etc/tor/torrc`）
            - Bridge 网桥的建立
            - WebTunnel 中继点的建立
            - 安装后的维护注意事项

        ??? question "创建 .onion 网站"

            `.onion` 网站是只能通过 Tor 网络连上的洋葱服务。创建时要在服务器上设置 Tor，指定洋葱服务要转送到本机的哪个端口号。

            官方文档见 [Tor Project | Set up Your Onion Service](https://community.torproject.org/onion-services/setup/)。

## Tails 技能分级

=== "了解"

    **自我评估**（勾选你已能做到的项目）：

    - [ ] 我能够说明 Tails 是什么，以及它与一般操作系统的主要差异。
    - [ ] 我能够说明 Tails 适合在什么情境下使用，以及它的主要限制。
    - [ ] 我能够解释网络自由为何重要，以及匿名网络的用途。（与 Tor 了解层相同）
    - [ ] 我能够描述自己所在地区的网络自由现况。（与 Tor 了解层相同）

    ??? tip "还没到这个程度？从这里开始"
        1. 阅读「[什么是 Tails？](docs:tools/what-is-tails/)」（约 5–10 分钟）
        2. 「网络自由」与「匿名网络」的背景知识与 Tor 了解层相同，可先完成「[Tor 了解](#Tor-技能分级)」再回来继续。
        3. 完成后回来勾选清单，确认自己的理解。

    !!! abstract "参考说明"

        ??? question "Tails 是什么，以及它的运作原理"

            可以先从「[什么是 Tails？](docs:tools/what-is-tails/)」章节开始了解。

            Tails 是以安全为设计核心的便携式操作系统，从 U 盘开机后在内存中运行，关机后不在电脑上留下使用纪录。所有对外的网络连接都经过 Tor。

        ??? question "网络自由为何重要？匿名网络是什么？"

            背景知识与 Tor 了解层相同，请参考「[Tor 了解](#Tor-技能分级)」中的对应说明，以及「[网络自由为什么重要？](docs:basics/internet-freedom/)」章节。

        ??? question "你所在地区的网络自由现况如何？"

            背景知识与 Tor 了解层相同，请参考「[Tor 了解](#Tor-技能分级)」中的对应说明。

=== "实践"

    **自我评估**（勾选你已能做到的项目）：

    - [ ] 我能够制作 Tails 开机随身碟，并从 USB 开机进入 Tails。
    - [ ] 我知道哪些 Mac 机型无法使用 Tails，原因为何。
    - [ ] 我了解 Tails 的主要使用情境与限制。
    - [ ] 我能够建立持久性加密磁区（Persistent Storage）。
    - [ ] 我能够设置 Bridge 网桥，调整 Tails 的 Tor 连接方式。
    - [ ] 我能够使用 OnionShare 通过 Tor 网络分享文件，并已实际使用 Tails 至少一周。

    ??? tip "还没到这个程度？从这里开始"
        1. 到 [Tails 官方网站](https://tails.net/) 下载 Tails 镜像文件。
        2. 准备一个至少 8GB 的 USB 随身碟，使用 [Balena Etcher](https://etcher.balena.io/) 制作开机碟。
        3. 照 [Tails 官方安装指南](https://tails.net/install/index.en.html) 制作开机碟，并从 USB 开机。
        4. 用 Tails 日常操作一周，熟悉功能与设置。

    !!! abstract "参考说明"

        ??? question "如何制作 Tails 开机 U 盘"

            - **下载 Tails**：前往 [Tails 官方网站](https://tails.net/)，下载 Tails ISO 镜像文件。
            - **准备工具**：需要一个至少 8GB 的 USB 随身碟，以及 [Balena Etcher](https://etcher.balena.io/) 或 [Rufus](https://rufus.ie/zh_TW/) 等工具来制作开机碟。
            - **安装与制作**：依你目前使用的操作系统，照[官网的制作流程](https://tails.net/install/index.en.html)操作。

        ??? question "设置电脑从 U 盘开机"

            - **进入 BIOS/UEFI 设置**：重新启动电脑，开机时按下对应的按键（例如 F2、F12、Delete）进入 BIOS 或 UEFI 设置。
            - **调整开机顺序**：把 U 盘调到开机顺序的第一位，保存后重新启动，电脑就会从 USB 开机。

        ??? question "哪些 Mac 机型无法使用 Tails？"

            - **完全不支持**：搭载 Apple Silicon（M 系列芯片）的 Mac 无法运行 Tails，因为 Tails 只支持 x86-64 架构。
            - **可能受限**：较旧的 Intel Mac 若有 Apple T2 安全芯片，可能要先在「启动安全工具」放宽安全启动设置才能从 USB 开机，部分机型仍有已知问题。实际支持情形以 [Tails 官方系统需求](https://tails.net/doc/about/requirements/) 为准。

        ??? question "Tails 的使用情境与限制"

            - **使用情境**：Tails 适合需要高度隐私保护的人，例如记者、人权工作者，或任何想匿名上网的人。Tails 在内存中运行，关机后不会在电脑上留下数据。
            - **限制**：
                1. **硬件兼容性**：部分较新的无线网卡没有可用的驱动程序。
                2. **操作习惯**：Tails 以 Linux（Debian）与 GNOME 桌面环境为基础，不熟悉 Linux 的人需要一段时间适应。
                3. **永久保存**：Tails 默认不保留数据，持久性加密磁区以外的文件关机后都会消失。
                4. **频繁更新**：Tails 为了修补安全问题经常发布新版，要记得持续更新。

        ??? question "创建持久性加密磁区（Persistent Storage）"

            - 进入 Tails 后，依序选择「Apps」、「Tails」、「Persistent Storage」。
            - 依指示设置持久性加密磁区。配置文件、电子邮件等个人数据可以存在这里，内容会加密保存。
            - 之后重新启动 Tails，在欢迎画面输入密码即可解锁这个磁区。

        ??? question "使用 Bridge 设置 Tails 的 Tor 连接"

            - 进入 Tails 后，会出现连接到 Tor 的设置画面。
            - 如果你所在的网络封锁了 Tor，选择用网桥（Bridge）连接。
            - 可以选内置的网桥，或手动输入已取得的网桥地址。

        ??? question "使用 OnionShare 分享文件"

            - OnionShare 通过 Tor 网络分享文件，完整介绍见 [OnionShare](docs:tools/onionshare/)。
            - 在 Tails 的「Apps」菜单找到并启动 OnionShare。
            - 用拖放或选取的方式，把要分享的文件加进 OnionShare。
            - 开始分享后，OnionShare 会产生一个 `.onion` 网址。把网址交给信任的人，对方用 Tor 浏览器就能下载。

=== "贡献"

    **自我评估**（勾选你已能做到的项目）：

    - [ ] 我能够通过 Thunderbird 设置 Gmail 信箱的接收与传送（IMAP 协议）。
    - [ ] 我能够把 Tails 更新到最新版本。
    - [ ] 我理解 MAC 地址匿名化（MAC Address Anonymization）的作用。
    - [ ] 我能够备份持久性加密磁区（Persistent Storage）到另一个 USB。
    - [ ] 我能够使用 GNOME Secrets 管理密码。
    - [ ] 我能够使用 GnuPG 与 Kleopatra 建立加密密钥并加密文件。
    - [ ] 我能够通过 Thunderbird 寄送加密邮件。

    ??? tip "还没到这个程度？从这里开始"
        1. 先完成「实践」层的所有项目。
        2. 在 Tails 启动 Thunderbird，依提示设置 IMAP 账号。
        3. 读 [Tails 官方文档](https://tails.net/doc/index.en.html) 里 GNOME Secrets 与 GnuPG 的操作说明。

    !!! abstract "参考说明"

        ??? question "通过 Thunderbird 设置 Gmail（IMAP 协议）"

            1. 在 Tails 中开启 Thunderbird。
            2. 照设置精灵输入 Gmail 账号，选择 IMAP 协议。
            3. Thunderbird 通过 Google 的 OAuth2 流程登录 Gmail，设置时会打开浏览器窗口让你授权。Google 官方说明[不建议使用应用程序密码（App Password）](https://support.google.com/accounts/answer/185833)，Thunderbird 也用不到，只有客户端不支持 OAuth2 时才需要退回这个做法。
            4. 设置完成后，收发邮件都会经过 Tor。

        ??? question "更新 Tails 到最新版本"

            - Tails 会自动检查更新，连上网络后若有新版本，桌面会跳出通知。
            - 多数版本可以依提示自动更新。无法自动更新时要手动更新，需要另一支 Tails U 盘或另一台电脑。
            - 详细步骤可参考 [Tails 官方更新说明](https://tails.net/doc/upgrade/index.en.html)。

        ??? question "MAC 地址匿名化（MAC Address Anonymization）"

            - MAC 地址是网卡的硬件识别码，同一个局域网里的其他设备看得到。
            - Tails 默认启用 MAC 地址匿名化，每次启动都换一个随机的 MAC 地址，在同一个 Wi-Fi 环境里较难认出是你的设备。
            - 如果网络要求固定的 MAC 地址才能连接（例如企业网络），可以在欢迎画面暂时关闭这个功能。

        ??? question "备份持久性加密磁区"

            - Tails 可以把持久性加密磁区复制到另一支 Tails U 盘当备份。
            - 到「Apps」、「Tails」、「Tails Cloner」，依步骤复制，并勾选一并复制持久性加密磁区。
            - 建议定期备份，U 盘损坏时数据才不会跟着遗失。

        ??? question "使用 GNOME Secrets 管理密码"

            - GNOME Secrets 是 Tails 7.6 起取代 KeePassXC 的内建密码管理工具，与 GNOME 桌面环境整合更紧密。
            - 启动后创建新的密码数据库，设置一组主密码。
            - 各账号的密码存在数据库里，之后只要记住主密码。
            - GNOME Secrets 与 KeePassXC 使用相同的数据库格式，原本的 KeePassXC 数据库可以直接打开。
            - 数据库文件存在持久性加密磁区，下次进入 Tails 才找得到。

        ??? question "使用 GnuPG 与 Kleopatra 创建加密密钥并加密文件"

            1. 在 Tails 打开 Kleopatra（位于「Apps」、「Accessories」）。
            2. 建立一组新的 OpenPGP 密钥对（包含公钥与私钥）。
            3. 公钥可以交给别人，对方用它加密要给你的文件或邮件。
            4. 私钥存在持久性加密磁区。
            5. Kleopatra 可以加密或解密文件，Thunderbird 可以寄送加密邮件。

        ??? question "通过 Thunderbird 寄送加密邮件"

            - 建好 OpenPGP 密钥、设置好 Thunderbird 之后，可以试着寄一封加密邮件到社区的 `whisper@anoni.net`。
            - `whisper@anoni.net` 的公钥在「[持续关注](/contact/)」页面。
            - 在 Thunderbird 撰写邮件，选择加密后寄出，收件方用自己的私钥解密。

## OONI 技能分级

=== "了解"

    **自我评估**（勾选你已能做到的项目）：

    - [ ] 我能够说明 OONI 是什么，以及它的用途。
    - [ ] 我能够区分网络监视（surveillance）与网络审查（censorship）的差异。
    - [ ] 我能够说明 OONI 的检测运作方式。
    - [ ] 我能够描述不同地区在网络监视与审查上的差异。

    ??? tip "还没到这个程度？从这里开始"
        1. 阅读「[什么是 OONI？](docs:tools/what-is-ooni/)」（约 5–10 分钟）
        2. 阅读「[网络自由为什么重要？](docs:basics/internet-freedom/)」
        3. 完成后回来勾选清单，确认自己的理解。

    !!! abstract "参考说明"

        ??? question "OONI 是什么"

            可以先从「[什么是 OONI？](docs:tools/what-is-ooni/)」章节开始了解。

        ??? question "网络监视（surveillance）与网络审查（censorship）的差异"

            - **网络监视（surveillance）**：政府、组织或个人监看与记录用户的网络活动，例如电子邮件、搜索纪录、浏览的网站与通话，常用深度封包检测这类技术取得流量内容。
            - **网络审查（censorship）**：限制用户取得网络上的特定信息，包括封锁网站、过滤内容、禁止搜索特定关键字。审查多半由政府执行，也可能来自企业或其他机构。

        ??? question "OONI 的检测运作方式"

            - OONI 提供免费的开源工具 OONI Probe，用户在自己的网络环境运行，检测网络有没有被审查。
            - OONI Probe 会连接到多个网站与服务，确认 [OONI 网站检测清单](/join/ooni-test-list/)上的网站能否正常打开。
            - 测试结果会匿名上传到 OONI 的服务器，公开在 [OONI Explorer](https://explorer.ooni.org/zh-Hant)，研究者与一般大众都可以查询。

        ??? question "不同地区在网络监视与审查上的差异"

            - **台湾**：网络环境相对自由，政府没有大规模实施网络审查或监控。
            - **中国大陆**：实施严格的网络封锁与审查，通称「防火长城（Great Firewall）」，许多外国网站与服务都连不上。
            - **北韩**：一般民众几乎无法连上国际网络。
            - **俄罗斯、伊朗**：都有不同程度的网络监控与网站封锁。
            - 延伸阅读见「[网络自由为什么重要？](docs:basics/internet-freedom/)」。

=== "实践"

    **自我评估**（勾选你已能做到的项目）：

    - [ ] 我能够安装并使用 OONI Probe 产生检测报告。
    - [ ] 我能够说明为何不建议在 VPN 下使用 OONI Probe 进行检测。
    - [ ] 我了解 OONI Probe 在网络审查严格地区使用时的风险。
    - [ ] 我能够说明 ASN（自治系统编号）代表什么。
    - [ ] 我能够在 OONI Explorer 整理特定国家近期的观测数据。
    - [ ] 我能够通过 OONI Explorer 比较不同国家的观测数据。
    - [ ] 我能够建立 OONI Run 检测链接，并找到该链接的线上报告。

    ??? tip "还没到这个程度？从这里开始"
        1. 到 [OONI 官方网站](https://ooni.org/install/) 下载并安装 OONI Probe。
        2. 运行一次完整的网站检测，看看结果。
        3. 到 [OONI Explorer](https://explorer.ooni.org/zh-Hant) 找到你的测试结果。

    !!! abstract "参考说明"

        ??? question "安装并使用 OONI Probe 产生检测报告"

            - **安装 OONI Probe**：通过 [OONI 官方网站](https://ooni.org/install/) 下载 OONI Probe 应用程序。
            - **使用 OONI Probe**：
                - 启动后选择测试类型，例如网站封锁、即时通讯软件的连接状况，或中间盒（middlebox）的干扰。
                - 按下开始后，OONI Probe 会自动检测并产生结果。
                - 结果会上传到 OONI 的服务器，在 OONI Explorer 可以看到更详细的报告。

        ??? question "为何不建议在 VPN 下使用 OONI Probe？"

            - VPN 会改变流量的路径与 IP 地址，OONI Probe 测到的会是 VPN 那一端的网络，而非你所在地的审查状况。
            - 要测出本地网络的审查情形，检测时要关闭 VPN。

        ??? question "使用 OONI Probe 时的风险"

            - 在网络审查较严格的地区，运行 OONI Probe 可能引起网络管理者的注意。使用前先了解当地的网络政策，衡量可能的风险。
            - OONI Probe 测试时会连到许多网站与服务，可能被网络监控系统记录下来。

        ??? question "ASN 自治网络的运作"

            - ASN 是自治网络（AS）的编号，每个 AS 一个。
            - 自治网络是由同一个网络运营商（ISP）或机构管理的一组 IP 地址区块。AS 之间用 BGP 交换路由信息，ASN 就是各自在 BGP 里的代号。
            - 介绍见「[ASN 多样性与台湾的观测缺口](/projects/asn-coverage/asn-diversity/)」。

        ??? question "通过 OONI Explorer 整理特定国家近期的观测数据"

            - 打开 [OONI Explorer](https://explorer.ooni.org/zh-Hant/)。
            - 在国家栏中选择要查看的地区。
            - 设置要查看的日期范围。
            - 查看不同类型的测试结果，例如网站封锁、即时通讯软件的连接状况。
            - 把这段期间的数据与事件下载或记录下来，再进一步分析。

        ??? question "通过 OONI Explorer 比较不同国家的观测数据"

            - 在 OONI Explorer 页面上，纵轴（Rows）选择「国家」，使用筛选器（Filters）分别选择要比较的国家。（[参考设置](https://explorer.ooni.org/zh-Hant/chart/mat?test_name=web_connectivity&axis_x=measurement_start_day&since=2025-05-01&until=2025-05-30&time_grain=day&axis_y=probe_cc)）
            - 比较这些国家在各种测试的结果，例如网站封锁、中间盒检测。
            - 也可以导出 CSV 再进一步比较。

        ??? question "查看目前网络封锁的报告"

            - OONI Explorer 的首页有全球网络审查与封锁的最新报告与趋势。
            - 用「[搜索](https://explorer.ooni.org/zh-Hant/search)」查询特定服务或网站的连接状况。
            - 「[网络审查](https://explorer.ooni.org/zh-Hant/social-media)」底下依类型整理，例如社交网站、新闻媒体。

        ??? question "创建 OONI Run 检测链接并找到在线报告"

            - 在 [OONI Run](https://run.ooni.org/) 页面输入电子邮件，收取登录链接。
            - 用链接登录后，填完表单的必填字段。
            - 在「Add URL+」加入要检测的网址，再按「Create Link」创建链接。
            - 把网址分享出去，对方点开后依引导打开 OONI Probe 开始检测。（[参考检测](https://run.ooni.org/v2/10182)）
            - 网址最后的数字（例如 `https://run.ooni.org/v2/10182` 的 `10182`）是 OONI Run Link ID，在 OONI Explorer 输入这个 ID 就能找到检测结果。（[参考结果](https://explorer.ooni.org/search?since=2025-04-29&until=2026-07-01&failure=false&ooni_run_link_id=10182)）

=== "贡献"

    **自我评估**（勾选你已能做到的项目）：

    - [ ] 我能够用命令行启动 OONI Probe 并运行指定的测试。
    - [ ] 我理解网站观测名单（test lists）的收录方式与分类标准。
    - [ ] 我能够检查现有名单中的网址状况，标记需要更新或弃用的项目。
    - [ ] 我能够送出 Pull Request 更新 Citizen Lab 的网站观测名单。
    - [ ] 我能够通过原始观测数据（Raw Data）进行数据整理与分析。

    ??? tip "还没到这个程度？从这里开始"
        1. 先完成「实践」层的所有项目。
        2. 阅读「[OONI 网站检测清单的维护](/join/ooni-test-list/)」，了解名单的收录方式与现况。
        3. 阅读「[ASN 多样性与台湾的观测缺口](/projects/asn-coverage/asn-diversity/)」，了解原始数据的分析方式。
        4. 到 GitHub 的 [citizenlab/test-lists](https://github.com/citizenlab/test-lists) 看各国名单的格式。

    !!! abstract "参考说明"

        ??? question "使用命令行启动 OONI Probe"

            OONI Probe 除了图形界面版本，也有命令行工具（OONI Probe CLI）：

            1. 到 [OONI Probe CLI 说明页面](https://ooni.org/install/cli) 下载适用的版本。
            2. 安装后用 `ooniprobe run` 运行全部测试，或用 `ooniprobe run websites` 只运行网站检测。
            3. 命令行版本适合放在服务器上定期运行，持续观测特定地区的网络状况。

        ??? question "网站观测名单的收录方式"

            OONI Probe 做网站检测时，依据 [Citizen Lab](https://citizenlab.ca/) 维护的 [test-lists](https://github.com/citizenlab/test-lists) 项目的名单检测网址。

            名单分为两种：

            - **全球（global）名单**：全球热门网站，以英语网站为主。
            - **本地（local）名单**：各地区自己的名单，收录当地语言的网站，在有网络审查的国家也会收录已遭封锁的网站。

            网站依内容分成四大类：政治、社会、冲突与安全、互联网工具。

            详见「[OONI 网站检测清单的维护](/join/ooni-test-list/)」。

        ??? question "如何协助整理与更新名单"

            贡献的步骤如下：

            1. 在 [citizenlab/test-lists](https://github.com/citizenlab/test-lists) 找到对应地区的 CSV 文件（例如 `lists/tw.csv`）。
            2. 检查名单中的网址，标记需要更新（网址失效、更换域名）或可以弃用（网站已停止营运）的项目。
            3. 修改完成后送出 Pull Request。
            4. 详细流程见「[OONI 网站检测清单的维护](/join/ooni-test-list/)」。

        ??? question "通过原始观测数据进行分析"

            OONI 在 AWS S3 公开原始观测数据，可以做更深入的分析：

            1. 数据存放于 S3 bucket `ooni-data-eu-fra`（eu-central-1 区域）。
            2. 格式为 `raw/{date}/{hour}/{country}/webconnectivity/*.jsonl.gz`。
            3. 社区的 [OONI 观测覆盖率](/projects/asn-coverage/) 用命令行工具 ASN Coverage 下载与分析这批数据，范例见 [`anoni-net/asn-coverage`](https://github.com/anoni-net/asn-coverage) 的 `ooni.py`。
            4. 原始数据可以用来分析特定 ASN 的观测覆盖率、追踪特定网站在不同时间的封锁状态，或做跨地区比较。

## 评估完之后

量表只供自我参照，勾选结果不必回报，照结果挑下一步即可：

- **了解层**：先订阅[电子报](/contact/)追踪社区动态，或到[指南](docs:guides/)把概念补齐。
- **实践层**：照各工具分级下的「从这里开始」安装工具、日常使用，遇到问题到 Matrix 发问。
- **贡献层**：到参与页的[依手上的资源参与](/join/)选一个方向，在 Matrix 对应的 room 说明自己的程度与想做的事，社区会协助你开始。账号申请与服务入口见[社区自架服务](/services/)。
