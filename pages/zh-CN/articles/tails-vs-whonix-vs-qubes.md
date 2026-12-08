---
title: Tails、Whonix、Qubes 的差别
description: 三套常见匿名操作系统的设计目标、适用情境与门槛比较，记者、社运参与者、IT 从业者的选择，以及与单独使用 Tor Browser 的差别。
date: 2026-05-01
---

多数匿名浏览的需求，安装 [Tor Browser](docs:tools/what-is-tor/) 即可。有些工作会让整台电脑的安全前提一起失效，例如审阅外来的敏感文件、长期维持一个跟日常身份切开的工作流、在不信任的硬件上做敏感任务，这时要连操作系统一起隔离。

最常被一起提到的三套匿名操作系统是 [Tails](https://tails.net/)、[Whonix](https://www.whonix.org/)、[Qubes OS](https://www.qubes-os.org/)，三者的设计目标与适合的情境都不同。挑工具之前，先依[威胁模型如何建立](docs:basics/threat-model/)厘清要防范谁、能投入多少。

!!! tip "简短的选择建议"

    - **短期的高敏感任务、不信任手边的电脑**：Tails。从 U 盘启动、关机后不留记录，约 1 小时可以上手。
    - **长期需要 Tor 工作流、希望保留设置与文件**：Whonix。两台虚拟机在日常的操作系统里运行，跨平台。
    - **愿意付出学习成本、要做严格的 compartmentalization（分舱隔离）**：Qubes OS。整台电脑切成多个隔离的 qube，适合 IT 从业者与长期的高敏感任务。

    细节见下方各节。

## 整机隔离与浏览器隔离

整机隔离跟浏览器隔离的差别在攻击面的大小。Tor Browser 处理网页连接与身份绑定那一层，电脑上其他的应用程序（Email 客户端、云盘、IDE、输入法、剪贴板、字体缓存）仍在主机上与 Tor 流量并行，留下交叉识别的机会。

Tails、Whonix、Qubes 处理这个问题的方向不同。Tails 采用抛弃式的做法，整次会话在 U 盘上运行，关机后全部消失。Whonix 在日常的操作系统里架两台虚拟机，Gateway 让所有对外流量强制走 Tor，Workstation 用来工作，整套设置可以持久保留。Qubes 从更底层处理，用 Xen hypervisor 把电脑切成多个 qube，每个任务在自己的 qube 里运行，攻击更难跨越 qube 之间的界线。

<figure>
    <img class="shot-narrow" src="https://assets.anoni.net/diagrams/isolation-models-v4.zh-CN.svg"
        alt="三个系统的结构对照。Tails 从 USB 开机，一次工作阶段全部在里面，全部流量强制走 Tor，关机后整个消失。Whonix 在你原本的操作系统里架两台虚拟机，Workstation 给你做事，流量只能经过强制走 Tor 的 Gateway 出去。Qubes 用 Xen hypervisor 把一台电脑切成多个独立的 qube，工作、个人、金融各自一个，要走 Tor 需另外安装 Whonix qube。">
    <figcaption>三套系统把界线画在不同的层</figcaption>
</figure>

速查表里「双 VM：Gateway + Workstation」那一格，对应上图中间那一栏。三套系统的界线画在不同的位置，Tails 画在一次会话与其他所有时间之间，Whonix 画在两台虚拟机之间，Qubes 画在硬件层。

## 五个比较轴

读每一套时可以对照五个轴：

1. **隔离模型**：敏感任务与其他用途之间的界线如何划分。
2. **持久性**：关机后清空，或保留工作的内容。
3. **硬件需求**：手边的电脑能否使用。
4. **学习曲线**：第一次使用需要多久才熟悉。
5. **Tor 整合方式**：流量强制走 Tor，或需要手动处理。

## 速查表

| 比较轴 | Tails | Whonix | Qubes OS |
|------|-------|--------|----------|
| 隔离模型 | 整机重置（amnesic） | 双 VM：Gateway + Workstation | 多 VM compartmentalization |
| 持久性 | 默认遗忘，可选 Persistent Storage | 持久（VM 状态保留） | 持久（template + qubes） |
| 硬件需求 | Intel x86-64，10 年内的机型多数可用 | 跨平台（Windows、macOS、Linux），有 VirtualBox 或 KVM 即可 | 对硬件挑剔，VT-d 必要、RAM 最低 6 GB（建议 16 GB 以上）、SSD |
| 学习曲线 | 约 1 小时上手 | 半天到一天理解双 VM | 约一周适应 qube 的操作 |
| Tor 整合 | 强制全流量走 Tor | Gateway 强制 Workstation 走 Tor，主机 OS 不必走 | 默认不强制，需安装 Whonix 模板才有 Tor |
| 对应角色 | 记者、社运短期任务、家暴幸存者准备离开 | 长期 Tor 工作流、IT 从业者、跨平台需求 | IT 从业者、高敏感的长期任务、严格的 compartmentalization |

## Tails

[Tails](docs:tools/what-is-tails/) 从 U 盘启动，在电脑的内存里运行，不写入硬盘，所有流量强制走 Tor。关机时清空内存，不留使用记录。

**适合**：

- 记者采访敏感议题，要保护消息来源、处理外来的敏感文件。
- 社运参与者在行动现场使用陌生的网络、公共场所的电脑。
- 家暴幸存者准备离开时，需要在加害者看不到的环境中联系支援机构。
- 与记者、爆料者初次接触与交换文件（搭配 [OnionShare](docs:tools/onionshare/)）。
- 不信任手边电脑的单次任务（合作伙伴的笔记本、出差住宿处提供的电脑）。

**限制**：

- 不适合当作日常的操作系统，每次开机都会重置，需要重设 Wi-Fi、书签与各项设置。
- 不支持 Apple Silicon（M1 到 M4），需要使用 Intel 处理器的旧款 Mac 或 PC。
- 默认不保留状态，长期工作需要开启 Persistent Storage（加密区），密码遗失时数据无法找回。
- 无法防御固件层的攻击（BIOS、Intel ME）与硬件键盘记录器。

## Whonix

[Whonix](https://www.whonix.org/) 把匿名操作系统拆成两台虚拟机，在日常的电脑上运行：

- **Gateway**：唯一联网的 VM，所有对外流量强制走 Tor。
- **Workstation**：实际工作的 VM，网络只能经过 Gateway，没有其他出口。

双 VM 的架构让 Workstation 上的任何应用程序（包括恶意软件）都无法绕过 Tor 直接联网。Gateway 与 Workstation 都以 Debian 为基础，与 Tails 同源，可以在 [VirtualBox](https://www.whonix.org/wiki/VirtualBox)、[KVM](https://www.whonix.org/wiki/KVM) 或下文的 Qubes OS 上运行。

**适合**：

- 长期维持一个跟主机切开的 Tor 工作流（每天开机都有同样的书签、设置、文件）。
- 已经熟悉 VirtualBox 或 KVM 的 IT 从业者、开发者，导入成本低。
- 跨平台的需求，Windows、macOS、Linux 主机都能运行。
- 不方便取得 Intel x86-64 PC、手边已有笔记本的使用者，可以用 Whonix 作为整机隔离的折衷选项。

**限制**：

- 安全前提依赖主机的操作系统，主机被入侵时，Whonix VM 内的工作也无法保护（Qubes 处理了这一层）。
- 两台 VM 会占用 4 GB 以上的内存，旧电脑运行时会明显变慢。
- Whonix 是持久的环境，关机不会像 Tails 一样清空，使用记录会累积在 VM 内。
- Apple Silicon 上没有可以直接下载的预构建镜像，需要自行从源代码构建 ARM64 版本，官方标示仅供开发者使用、维护状态不稳定，不建议用在安全敏感的情境。

## Qubes OS

[Qubes OS](https://www.qubes-os.org/) 处理整台电脑的隔离。Tails、Whonix 主要围绕 Tor 流量设计，Qubes 默认不走 Tor，处理的是同一台电脑上工作、个人、银行、敏感任务如何互不影响。Qubes 用 Xen hypervisor 把操作系统切成多个 qube，每个 qube 是一台独立的 VM，以颜色标示（红色是高敏感、黄色是工作、绿色是个人、蓝色是银行等）。

设计的重点：

- **Template VM**：一个基底（例如 Debian、Fedora），衍生的 qube 共用 template 的应用程序，各自有独立的 home。修补 template 一次，所有衍生的 qube 一起更新。
- **Disposable VM**（dispVM）：打开可疑文件、浏览不信任的网站时，建立一次性的 qube，关闭时自动销毁。
- **颜色与窗口边框**：不同信任等级的 qube 在画面上一眼可以分辨，避免把个人 qube 误当成工作 qube。
- **sys-net、sys-firewall、sys-usb**：网络、防火墙、USB 三个系统 qube 各自隔离，恶意的 USB 设备只能影响 sys-usb，无法跨到工作 qube。

Qubes 默认不强制流量走 Tor，官方支持[安装 Whonix template](https://www.whonix.org/wiki/Qubes)，把 Whonix Gateway 与 Workstation 放进 Qubes 的 qube 架构。Qubes 加 Whonix 同时有最强的隔离与 Tor 整合，需要最高强度隔离的人多半采用这个组合。

**适合**：

- IT 从业者、安全研究员、长期处理高敏感任务的人。
- 愿意付出学习成本，把工作、个人、银行、高敏感、一次性五类任务严格分到不同 qube 的进阶使用者。
- 已经有支持的硬件（VT-d 必要、RAM 最低 6 GB、建议 16 GB 以上、SSD），不需要为 Qubes 换电脑。

**限制**：

- 对硬件挑剔。CPU 必须支持 VT-x 与 VT-d，内存建议 16 GB 以上，需要 SSD。购买电脑前务必查 [Hardware Compatibility List](https://www.qubes-os.org/hcl/)。
- 学习曲线陡，第一周多半在熟悉文件要在哪个 qube 打开、如何通过 USB 跨 qube 传文件这类操作。
- 默认没有 Tor 整合，需要 Tor 时必须另外安装 Whonix template。
- 不支持 Apple Silicon。

## 依角色的选择

依[威胁模型](docs:basics/threat-model/)里的角色考量：

- **一般使用者**（没有特别敏感的工作）：通常不需要三套中的任何一套，[Tor Browser](docs:tools/what-is-tor/) 加上[密码管理器](docs:tools/password-manager/)已经涵盖多数情境。
- **记者**（保护消息来源）：默认用 Tails，工作流见[记者保护消息来源](docs:scenarios/journalist/)。长期进行大量采访、累积大量文件时，可以考虑改用 Whonix（搭配[上传机敏信息流程](/join/upload-sensitive/)）。
- **社运参与者**：行动现场用 Tails（U 盘随身携带，遇到临检时拔出），长期协作回家用一般笔记本加 Signal，情境见[社运行动者的数字准备](docs:scenarios/activist/)。
- **家暴幸存者**（准备离开）：在加害者看不到的环境（图书馆、咖啡店）使用 Tails，避免在家庭网络与共用设备上留下痕迹。
- **IT 从业者、安全研究员**：依硬件与能投入的时间选择 Whonix（门槛低）或 Qubes（隔离强）。需要把工作、个人、银行严格分开时选 Qubes。
- **macOS 使用者**：Apple Silicon 机型实际可选的只有在 UTM 上运行的 Whonix（仍属实验性质）。要认真做整机隔离，多数人会另外准备一台 Intel PC。

## 台湾的获取渠道与社区经验

匿名网络社区 anoni.net 的基地在台湾，本节是台湾的社区实践与硬件获取情况，其他地区的读者可以对照当地的情境参考。

- **获取渠道**：在台湾可以直接连上 Tails、Whonix、Qubes 的官网，下载速度可以参考 [Tails 的镜像列表](https://tails.net/install/index.en.html)。Tor Browser 不需要网桥就能下载，门槛比审查地区低得多。
- **硬件**：台湾常见的 Intel ThinkPad（X、T、P 系列）多数在 Qubes 的 HCL 上有兼容记录。Apple Silicon 无法使用 Tails 与 Qubes，购买电脑前务必先查 [HCL 官方页](https://www.qubes-os.org/hcl/)。Whonix 跨平台，现有的笔记本多半可以运行。
- **社区的经验**：anoni.net 长期举办 Tails 工作坊，2025 年 2 月与 Tails、Tor 团队在台北办过一场 [Pre-RightsCon 工作坊](/updates/2025/02/rightscon25-tor-tails-ooni/)。台湾社区使用 Whonix、Qubes 的经验较少，长期使用其中一套的人，欢迎到 [Matrix 的公开房间](/services/)分享经验。

## 常见问题

??? question "只想匿名浏览，也需要整机隔离吗？"

    多数情境不需要。在日常的电脑上安装 [Tor Browser](docs:tools/what-is-tor/)，就能做到不泄露 IP 与浏览身份。需要整机隔离，通常是因为电脑上其他的应用程序与文件会跟敏感任务交叉、不信任手边的电脑，或要长期维持一个跟日常身份切开的工作流。只需要单次匿名浏览时，不必使用 Tails、Whonix、Qubes 任何一套。

??? question "Tails 上能否再运行 Whonix？"

    技术上可行，实务上不建议。Tails 已经让整台电脑强制走 Tor、关机后不留记录，再叠一层 Whonix 的双 VM 只是在足够的隔离外多包一层，两套的设计目标也不同。短期任务用 Tails 即可，长期的 Tor 工作流改用直接装在主机上的 Whonix 较顺畅，要做严格的 compartmentalization 就整套改用 Qubes（搭配 Whonix template）。混用没有明显的好处，还会增加维护的负担。

??? question "Qubes 的硬件需求"

    Xen hypervisor 与多个 qube 同时运行，需要 CPU 支持 VT-d（许多消费级 CPU 没有，购买前务必确认）、内存建议 16 GB 以上（每个 qube 占用 1 到 2 GB）、必须使用 SSD（用 HDD 运行多个 qube 会慢到无法使用）。没有支持的硬件就无法启动，是 Qubes 的硬性门槛。预算有限时，可以先用 Whonix 累积经验，硬件升级后再改用 Qubes。

??? question "Apple Silicon 的 Mac 能运行哪一套？"

    - **Tails**：无法运行，Tails 不支持 Apple Silicon。
    - **Whonix**：没有可以直接下载的预构建镜像，需要自行从源代码构建 ARM64 版本，官方标示仅供开发者使用、维护状态不稳定，不建议用在安全敏感的情境。
    - **Qubes**：无法运行，Qubes 需要 x86-64 加 VT-d，Apple Silicon 是 ARM 架构，没有支持的计划。

    多数 Apple Silicon 使用者要做整机隔离时，会另外准备一台 Intel PC（二手 ThinkPad 是常见的选择）。

??? question "已经熟悉 Linux，可以略过 Tails 直接学 Qubes 吗？"

    可以，先评估三件事：硬件成本（可能要另购与 Qubes 兼容的电脑）、学习的投入（一周内无法熟悉）、实际的使用频率（安装后没有使用就是浪费）。需求是短期的高敏感任务时，直接用 Qubes 超出所需。需求是长期而严格的 compartmentalization 时，略过 Tails 直接用 Qubes 是合理的选择。介于两者之间，可以先用 Whonix 过渡。

## 相关阅读

Tails 的完整介绍与安装步骤在文档站的[什么是 Tails](docs:tools/what-is-tails/)。Whonix 从[官方下载页](https://www.whonix.org/wiki/Download)开始，VirtualBox 的路径最简单。Qubes 的硬件门槛高，建议先到 [Hardware Compatibility List](https://www.qubes-os.org/hcl/) 确认手边的机器能否运行，再下载[安装镜像](https://www.qubes-os.org/downloads/)。

整机隔离只是匿名实践的一部分。连接层的 [Tor](docs:tools/what-is-tor/)、浏览器层的 [Tor Browser 进阶设置](docs:tools/tor-browser-advanced/)、文件传输的 [OnionShare](docs:tools/onionshare/) 都是配套，要依自己的威胁模型整体搭配。账号层的分舱（哪些账号属于哪一层、彼此不共用什么）见[如何维持多个网络身份](docs:basics/multiple-identities/)，Qubes 的 compartmentalization 是把同一个想法做到操作系统的层级。

- [威胁模型如何建立](docs:basics/threat-model/)：评估要保护什么、防谁、付出多少成本
- [记者保护消息来源](docs:scenarios/journalist/)：采访与收文件的工作流
- [社运行动者的数字准备](docs:scenarios/activist/)：行动现场与长期协作的准备
- [上传机敏信息流程](/join/upload-sensitive/)：受害记录、未公开的研究或个人信息交给社区的方式
