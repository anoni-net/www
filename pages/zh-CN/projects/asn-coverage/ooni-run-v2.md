---
title: OONI Run v2 操作说明
description: 建立可以动态更新的 OONI Probe 检测名单，分享给协助者，观察特定网站是否被审查或封锁。
---

![OONI RUN v2 Header](https://assets.anoni.net/docs/ooni-run-v2-header.png){ .shot }

想追踪一批网站是否在特定地区被封锁，又无法亲自到当地测试时，可以用 OONI Run v2 建立一个移动设备链接，把要测的网站列进去、分享给当地协助者。协助者用 [OONI Probe](https://ooni.org/install/mobile) 打开链接就能执行测试，结果即时上传到 [OONI](/projects/asn-coverage/what-is-ooni/) 的公开数据库。

[OONI Run](https://run.ooni.org/) 是这个流程的入口。委内瑞拉、马来西亚、印度等地的社区长期[用它进行审查测量活动](https://ooni.org/support/ooni-censorship-measurement-campaigns#examples-of-ooni-censorship-measurement-campaigns)，即时记录当地的封锁事件。OONI 团队根据 2020 年[可用性研究](https://ooni.org/post/2020-06-09-ooni-run-usability-study-findings/)的社区反馈，在 [2024 年 10 月推出 v2](https://ooni.org/post/2024-launch-ooni-run-v2/)，链接变短、可以动态更新，协助者安装过之后会自动同步新加入的网站，不必重发链接。测量结果可以在 [OONI Explorer](https://explorer.ooni.org/zh-Hans) 用链接 ID 搜索。

## OONI Run v2 的适用对象

OONI Run 适合需要追踪特定网站封锁状况的人，例如针对个案做纵向观察的研究员、为其他国家的封锁事件取证的记者，以及组织社区检测活动的倡议者。你可以**分享一个移动设备链接，让协助者用 OONI Probe 测试你选定的网站是否被审查**，测试结果即时上传到 OONI 的公开数据库。

跟 v1 比，v2 的链接更短、更容易分享，也可以自定义链接呈现给协助者的信息。建立链接后，登录 OONI Run v2 平台就能编辑，把想加入的网站直接更新到既有链接，**不必另发一条新链接**。协助者在 OONI Probe 移动 App 里安装过你的链接之后，后续的更新会自动同步，链接里的网站会持续被测试，覆盖量随时间累积。所有测量结果即时公开在 OONI Explorer 上。

!!! tip "两种读者的读法"

    - **只想帮忙执行测试**：看下面的「anoni.net 的链接」，在移动设备装好 [OONI Probe](https://ooni.org/install/mobile)、点一下链接即可，不必读建立流程。
    - **想自行建立一份观测名单**：先读「建立前的风险前提」，再照「建立与分享链接」一步步建立、分享。

## 建立前的风险前提

建立或分享 OONI Run 链接之前，先了解以下几点：

- **建立者的 email 会跟链接绑定**。协助者根据建立者的 email 判断链接的来源，你的 email 会显示在链接卡片上，OONI 的后端也会储存。
- **测试结果完全公开**。所有测量都会出现在 [OONI Explorer](https://explorer.ooni.org/)，包含协助者所在的 ASN 与时间戳。OONI 不公开个人 IP，但 ASN 加上时间已经可以推断协助者的大致位置。
- **不要随意把链接传给高审查地区的协助者**。在某些地区执行 OONI Probe 可能违法或引起 ISP 注意，请先评估当地能否安全执行。
- **开着 VPN 或 Tor 测不到当地的结果**。OONI 测量的是测试设备实际走的网络，VPN 开着时测到的是 VPN 服务商所在地的网络，反映不出协助者本地的封锁状况。
- **链接到期后数据仍保留**。OONI Run 链接是分发的机制，到期后协助者无法再加入测试，已收集的测量数据仍永久保存在 OONI 的公开数据库。

要更系统地评估这些风险，可以参考[威胁模型如何建立](docs:basics/threat-model/)。

## anoni.net 的链接

社区维护的 OONI Run 链接 ID 是 `10328`，网址是 [run.ooni.org/v2/10328](https://run.ooni.org/v2/10328)，清单目前有 10 个网址，涵盖社区首页、Etherpad、CryptPad、SearXNG、Send、Matrix、Cinny、电子报表单与静态资源站。协助者用 OONI Probe 安装链接之后，每次执行测试都会把这些自建服务的可达性回传到 OONI 的公开数据库。社区用这个方式，以很低的成本长期确认自建服务在台湾各家电信运营商的网络上是否都能连线。

安装之后让它留在后台持续执行，效果比偶尔手动测一轮好得多。社区做过的[全站普查](/articles/ooni-run-v2-usage-patterns/)显示，336 条 Run v2 清单里有 112 条累计检测量是零，193 条不到 100 笔，真正产出数据的清单，背后都有一台持续运行的设备。

[OONI 网站检测清单的维护](/join/ooni-test-list/)整理了台湾脉络下值得长期观测的网站，[ASN 多样性与台湾的观测缺口](/projects/asn-coverage/asn-diversity/)把 OONI 的全部结果按 ASN 分开，比较不同电信运营商连到各个国际服务的状况。想协助执行这条链接的测试，在移动设备安装 OONI Probe 后点上面的网址即可。

## 建立与分享链接

先到 [OONI Run 网站](https://run.ooni.org/)，照以下步骤建立和分享 OONI Run v2 链接。

![OONI Run 的登录画面](https://assets.anoni.net/docs/ooni-run-v2-1.png){ .shot }

* **步骤 1.** 点击「**Log In To Create OONI Run Link**」按钮。
* **步骤 2.** 在电子邮件字段填入你的电子邮件地址。
* **步骤 3.** 点击「**传送链接给我**」按钮。

!!! info "关于电子邮件地址"

    登录时 OONI 网站不会储存电子邮件地址，建立 OONI Run 链接时才会储存。储存的用意是让收到链接的 OONI Probe 用户可以根据你的电子邮件地址判断是否信任该链接（地址会显示在你建立的 OONI Run 链接里），降低执行恶意链接的风险。

送出后，到邮箱找 OONI 团队寄来的信：

``` txt
寄件人：admin@ooni.org
收件人：me
标题：OONI Account activation email

Welcome to OONI

**Please login here**

The link can be used on multiple devices and will expire in 24 hours.
```

* **步骤 4.** 点击信里的「**Please login here**」链接，登录 OONI Run v2 平台。登录后，在「**Create OONI Run Link**」页面开始建立 OONI Run v2 链接。

![Create OONI Run Link 页面](https://assets.anoni.net/docs/ooni-run-v2-2.png){ .shot }

你可以挑选图标与颜色来自定义链接的外观，并填写页面上的必要字段。

![填写标题、说明文字](https://assets.anoni.net/docs/ooni-run-v2-4.png){ .shot .shot-narrow }

* **步骤 5.** 为 OONI Run 链接取一个标题，也可以加上标题的翻译。标题会显示在测试者 OONI Probe 移动 App 里的链接卡片上，建议用简短、能清楚传达测试类型的标题。范例的标题是「**匿名网络社区 anoni.net**」，因为链接要测试社区搭建的服务网站。
* **步骤 6.** 为链接加上简短的描述，也可以加上多语言的翻译。范例里写明了要加入链接的服务网站，并请 OONI Probe 移动 App 的用户协助测试。建议具体写出测试的平台或其他有用的信息，鼓励更多人测试。
* **步骤 7.** 为链接加上较长的描述，详细说明测试内容，以及这些测试为什么重要。同样可以加上翻译。

![新增到期日期、检测网址](https://assets.anoni.net/docs/ooni-run-v2-5.png){ .shot .shot-narrow }

* **步骤 8.** 设置链接的到期日期（Expiration Date），根据你希望 OONI Probe 用户执行这条链接的时间长度决定。
* **步骤 9.** 点击「Add URL+」开始把网址加入链接。加入之前，确认每个网址都输入正确，输入错误的话 OONI Probe 会测不到预期的网站，测试结果也会不准确。

    ??? warning "网址格式"

        有几点需要注意：

        * 网站使用 **HTTP** 还是 **HTTPS**？如果是后者，在 `http` 后面加一个 `s`。
        * 域名是否包含 `www`？如果有，请一并加上。
        * 网站使用 HTTPS 时（例如 `https://www.hrw.org/`），不需要指定网页（例如 `https://www.hrw.org/publications`）。网站以 HTTPS 提供时，互联网服务提供商（ISP）通常无法只封锁特定网页，只能封锁整个网站。

        为了确保每个网址都正确，**请从浏览器复制粘贴**。

        也可以**先在文本编辑器建立网站清单**，每个网址写一行，不需要用逗号或其他符号分隔。全选复制后粘贴到第一个网址字段，表单会自动把网址依序分到多个字段。

* **步骤 10.** 点击「**Create link**」按钮建立链接。接着会看到 OONI Run 链接页面，包含你填的标题和描述、链接的到期日期，以及要测试的网址清单。

![建立完成的 OONI Run 链接页面](https://assets.anoni.net/docs/ooni-run-v2-6.png){ .shot }

* **步骤 11.** 要编辑链接时，点击右上角的「Edit」按钮，或点击到期日期旁的「**Update Now**」按钮，两种方式都能编辑链接里的数据。
* **步骤 12.** 要**分享**链接时，在「**Share this link**」区块点击链接旁的「**<i data-icon="content-copy"></i> 复制图标**」，再把复制的链接分享给要协助测试的 OONI Probe 用户。

## 链接的使用

![分享、安装页面](https://assets.anoni.net/docs/ooni-run-v2-7.png){ .shot }

建立完成后取得的链接（例如 <https://run.ooni.org/v2/10328>）可以直接分享给协助者，打开后会看到一个简单的介绍页面。协助者还没安装 OONI Probe 的话，页面会引导他们到应用商店下载安装。

已经安装 OONI Probe 的协助者打开链接时，会进到 OONI Probe 询问是否加入这个检测项目的画面，按下「Install Link」确认安装。安装前，请先确认检测名单的建立者是否正确。

![移动设备上的 Install Link 征询画面](https://assets.anoni.net/docs/ooni-run-v2-m1.png){ .shot .shot-phone }

安装完成后，在 OONI Probe 的「仪表板」可以找到标题为「**匿名网络社区 anoni.net**」的检测卡片。进入卡片，按下上方的「**执行 <i data-icon="timer-outline"></i>**」按钮，再滚到最下方按下「**Run 1 tests**」开始检测。

![OONI Probe 仪表板上的检测卡片与执行按钮](https://assets.anoni.net/docs/ooni-run-v2-m2.png){ .shot .shot-phone }

要在服务器、研究脚本或定时任务里用命令行运行清单，见 [miniooni 与 OONI Run v2 清单](/projects/asn-coverage/howto/#miniooni)。

## 检测结果的查询

所有检测数据最后都会上传到 OONI 的公开数据库。在 [OONI Explorer](https://explorer.ooni.org/zh-Hans/chart/mat?test_name=web_connectivity&axis_x=measurement_start_day&since=2025-09-01&until=2025-10-16&time_grain=day&ooni_run_link_id=10328) 的搜索界面，在「OONI Run Link ID」字段输入链接的编号，就能查到协助者的检测结果。以 `https://run.ooni.org/v2/10328` 为例，编号是 `10328`。

![OONI Explorer 用 OONI Run Link ID 搜索的结果](https://assets.anoni.net/docs/ooni-run-v2-8.png){ .shot }

点图表上的「[检视测量数据 >](https://explorer.ooni.org/search?since=2025-09-15&until=2026-04-16&test_name=web_connectivity&failure=true&ooni_run_link_id=10328)」，输入 `10328` 之后可以看到每一笔检测结果的详细数据。

![OONI Explorer 列出每一笔检测结果的详细数据](https://assets.anoni.net/docs/ooni-run-v2-9.png){ .shot }

## 常见问题

??? question "名单更新后，需要重新发布吗？"

    不需要。已经安装的用户不必重新安装，打开 OONI Probe 时会检查 OONI Run 的名单并完成更新。

??? question "可以开着 VPN 执行 OONI Probe 吗？"

    不建议。开着 VPN 测试时，测到的是 VPN 服务商的网络环境，反映不出协助者本地的封锁状况。执行 OONI Probe 之前，请先关闭 VPN 或其他翻墙软件。

??? question "如果检测发现网站有问题，我还可以做什么？"

    可以依序做以下几件事：

    1. 确认问题：用 [OONI Explorer](https://explorer.ooni.org/zh-Hans) 查询具体的测量结果，了解该网站是否已确认被封锁或出现异常。
    2. 分析结果：根据测量结果判断问题类型，是暂时性的网络问题，还是内容审查造成的。
    3. 分享测试结果：把测试结果分享给 [OONI 社区](https://slack.ooni.org/)与其他关注网络自由的组织（例如[匿名网络社区 anoni.net](/about/)），让更多人了解问题的范围与严重程度。
    4. 报告问题：确认是网络封锁的话，可以向相关监督机关或法律顾问反映，评估进一步的法律行动。
    5. 访问网站内容：需要连上该网站时，可以用 VPN 切换地区、改用 Tor Browser，或其他绕过审查的方法（做法见文档站的[网络封锁的手法与绕过方式](docs:basics/network-censorship/)）。

## 相关阅读

- [什么是 OONI](/projects/asn-coverage/what-is-ooni/)：OONI 的工具与数据集，以及它适合做什么
- [OONI 网站检测清单的维护](/join/ooni-test-list/)：OONI Probe 使用的网站检测清单与维护方式
- [ASN 多样性与台湾的观测缺口](/projects/asn-coverage/asn-diversity/)：台湾各 ASN 的 OONI 观测覆盖率分析
- [OONI 测项速查表](/projects/asn-coverage/ooni-nettests-map/)：各个测项测什么、哪些还在产出数据
- [OONI 测量数据的结构](/projects/asn-coverage/ooni-data-format/)：一笔测量由哪些字段组成
- [OONI Run v2 使用样态普查](/articles/ooni-run-v2-usage-patterns/)：全站 Run v2 清单的检测量分布
- [Tor Snowflake](/join/tor-snowflake/)：打开浏览器标签页，协助受审查地区的用户连上 Tor
- [亚洲的网络自由](/about/internet-freedom/)：社区对网络自由的观点
