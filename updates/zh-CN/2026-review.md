---
title: 匿名网络社区 2026 年度回顾
description: 写给这一年陪伴匿名网络社区 anoni.net 的每一位，回顾我们在 2026 年看到的困扰、试着做的事，以及还没做好的地方。
date: 2026-12-02
kind: update
---

![Global Gathering 2026 展位上发放的纸本小报封套，两面摊平并排，左边是封面「THIS STILL WORKS WITH THE NETWORK OFF」，右边是用字符排出、以台北为中心的世界地图，中央有一个实心方块标出台湾](https://assets.anoni.net/blog/gg2026-anoni-net-wrapper-2up.png){ .shot }

2026 年只剩下最后一个月，回头看过去一年，最强烈的感受是感谢。谢谢订阅电子报、来参加活动、写信给我们，以及一起翻译、架设节点的每一位。匿名网络社区 anoni.net 能走完 2026 年，靠的是很多人愿意花自己的时间。

我们是一群志愿者，从台湾出发，把 Tor、Tails、OONI 等匿名与反审查的开源工具，整理成正体中文的指南、翻译与可以直接使用的工具。源文件都公开在 [GitHub](https://github.com/anoni-net)，写错了就公开更正。

想跟正在读的你分享，一年下来我们看到了哪些困扰、试着做了什么，以及还没做好的地方。无论你在中国大陆、香港、澳门、台湾、新马，还是其他地方，希望里面有一两件事跟你有关。

## 没有网络也能打开的文档站

9 月我们到葡萄牙参加 [Global Gathering 2026](/events/gg2026/)，在会场分享文档站的隐私保护内容。听到的反馈多半是断网与限速，有的因为战争，有的因为政府干预，也有地方的网络本来就时有时无。我们花了很多力气写的指南，到了最需要的时候，可能正好打不开。

文档站 6 月起就能安装成 App、离线阅读，当时我们把它当成给旅行者的便利功能。GG2026 的反馈让我们重新看待它，离线阅读从那之后成了文档站最重要的工作。

现在读文档站的时候，读过的页面会自动留在设备上。出发前按一次，就能把整个文档站存进手机或电脑，坐飞机、跨境移动的路上都能继续读。

清除照片拍摄位置、生成密语等[小工具](docs:utils/)，存进设备之后同样不需要网络，也不必安装任何 App。整个站还能添加到手机主屏幕，从自己的图标打开，不经过应用商店（操作方式见[离线阅读](docs:offline/)）。

记者、家暴、LGBTQ 几类情境的页面，我们刻意不自动保存，读者自己点开过才会留在设备上。我们也加上了一键清除的按钮，过海关或设备可能被检查的时候，手机里留着一整份匿名与隐私指引，本身就需要解释。

年初文档站的正体中文只有 61 页，现在有 164 页，简体中文与英文也从几十页补到 150 多页，读不了正体中文的朋友，也能用简体中文或英文读到大部分的指南。5 月我们把文档重新排成概念、工具、场景三层，让读者可以从自己遇到的情境找到入口。

整站的离线阅读还在实验阶段（设计见[文档站离线阅读与本机加密的技术设计](/articles/offline-first-docs/)）。如果你所在的地方有其他断网的情境需要考虑，很希望听你说。

## 封网八十多天之后

2026 年 2 月底，伊朗切断了对外的网络，前后八十多天，当地的人几乎连不上外面的世界。

一个国家把通往外面的路封起来的时候，人们需要一个不容易被挡下的入口，Tor 的网桥就是这样的入口。我们在台湾架设的是 [WebTunnel](/join/setup-tor-webtunnel/) 网桥，把 Tor 的连接伪装成一般浏览网页的连接，比较不容易被识别出来。

5 月下旬伊朗的连接恢复时，网桥突然涌进大量连接，来源网络的前五名全是伊朗的电信运营商（经过见[伊朗封网 80 多天后重新开放](/updates/2026/05/iran-blackout-webtunnel/)）。

<figure markdown="span">
    <a href="https://assets.anoni.net/blog/iran-blackout-webtunnel-cf.png" target="_blank">
        <img src="https://assets.anoni.net/blog/iran-blackout-webtunnel-cf.png"
            alt="社区架设的 Tor WebTunnel 网桥在伊朗重新开放后的流量图，连接量比平常明显跳升"
            title="伊朗重新开放后，社区 WebTunnel 网桥的流量"
            class="brand-frame">
    </a>
    <figcaption>伊朗重新开放后，经过社区网桥的连接明显跳升。</figcaption>
</figure>

现在我们在台北与新加坡运营三个网桥。到了 11 月中旬，三个网桥一天合计仍有约五千个地址连进来，其中看得出国家的那一个，约八成来自伊朗，其次是俄罗斯。

连进来的人我们一个也不认识，也不会知道他们用 Tor 做什么，能确定的是每天都有人需要这条路。

## 校园里的 Tor 中继

学术网络的带宽稳定，在全球的 Tor 网络里一直是重要的支柱。台湾第一个校园 Tor 中继，2025 年 11 月在台湾师范大学（台师大）资讯工程系上线，由社区伙伴 NZ 跟学校沟通、走完行政流程架设起来。

架设的过程里，技术设置反而单纯，最花时间的是跟学校沟通，让学校能向上级交代。

2026 年 3 月，Tor Project 的博客刊出我们对 NZ 的访谈（[Setting Up a Tor Relay at National Taiwan Normal University](https://blog.torproject.org/setting-up-tor-university-relay-taiwan/)）。

我们不希望每一所学校的学生都从零开始摸索，5 月和 NZ 一起把当时的计划书、沟通邮件、技术设置与校方常问的问题，整理成提案、架设 SOP 与给校方的 FAQ 三份范本，其他学校可以改写后沿用（见 [Tor Relay 校园建立](/join/relay-on-campus/)）。

8 月的 COSCUP（台湾的开源年会），NZ 也把这段经验分享给更多人，从为什么校园适合架设 Tor 中继、跟学校沟通的行政流程，谈到上线之后的反响（[录像](https://drive.google.com/file/d/1bAzgU6rSNg9hXSrDhDIXYd4PM-P8Dxte/view?usp=sharing)约 40 分钟，另有[幻灯片（PDF）](https://assets.anoni.net/event/coscup-2026/nz-tor-relay-on-campus.pdf)）。

<figure markdown="span">
    <a href="https://drive.google.com/file/d/1bAzgU6rSNg9hXSrDhDIXYd4PM-P8Dxte/view?usp=sharing" target="_blank">
        <img src="https://assets.anoni.net/updates/coscup-2026-nz-tor-relay-83567d0d.webp"
            alt="COSCUP 2026 匿名网络社区议程轨的录像画面，左边是幻灯片封面「在学校种洋葱？台师大 Tor 节点建立实务与 EFF Tor University Challenge 经验谈」，右边是 NZ 笑着开场的视频画面" class="shot">
    </a>
    <figcaption>COSCUP 2026 上 NZ 的那一场，开场时我们先聊了一下才进入正题，点击图片可以观看录像。</figcaption>
</figure>

## 连不上的 VPN

在学校、酒店或国外，常用的 VPN 不一定能连上，遇到问题也不容易找到人询问。10 月底我们开始运营社区的 VPN 服务 [Vessel](https://vessel.anoni.net/zh-cn/)，给身边需要的人使用。

连接经过伪装，比较不容易被挡下，有问题也找得到人。伪装能降低被识别的概率，不保证在所有网络都能连上，在网络管制严格的地方，请先想清楚风险再使用。

账号是一串随机号码，不用留 email，也不收费。设备的密钥在你的浏览器里生成，私钥不会发送到我们的服务器。我们也如实写明，节点看得到你连往哪些网站，Vessel 不提供匿名，需要匿名的时候请用 [Tor Browser](https://www.torproject.org/download/)。

<figure markdown="span">
    <a href="https://vessel.anoni.net/zh-cn/" target="_blank">
        <img src="https://assets.anoni.net/newsletter/newsletter-vessel-overview-zh-cn-2400-ac89732a.png"
            alt="等角投影的蓝图样式示意图。你和身边的人的设备避开流量检查，直接或经台北入口连到台北、东京与新加坡的节点，再经过列有诈骗网站的过滤名单，连到互联网" class="shot">
    </a>
</figure>

社区运营的服务不容易找到愿意支持的主机商，我们找了一段时间都没有合适的台湾主机，后来 [Greenhost](https://greenhost.net/) 同意让我们试行，协助开通了台北机房。

Vessel 目前以邀请制开放，邀请码会通过电子报寄给订阅的朋友，还没订阅的话，也可以写信告诉我们你的需要（介绍见[社区 VPN 服务发布 Vessel](/updates/2026/11/2026-vessel-launch/)）。

入境时手机被要求交出十几分钟，或是分手之后，前任似乎总是知道你去了哪里。遇到类似的情况，都值得检查一次手机。

11 月 Vessel 加上了设备流量检测，比对手机连过的网站与已知的跟踪软件名单，也留意像是半夜仍大量上传数据的异常规律。检测为期 7 天，[报告](https://vessel.anoni.net/zh-cn/sample-report/)只有你自己能打开，社区也无法读取。

市售的跟踪软件多半能发现，卖给政府的间谍软件则多半无法发现，需要专业人员检查手机。

<figure markdown="span">
    <a href="https://vessel.anoni.net/zh-cn/sample-report/" target="_blank">
        <img src="https://assets.anoni.net/newsletter/newsletter-vessel-inspect-verdict-zh-5c47856d.png"
            alt="Vessel 检测报告的判断区块，标示需要检查，说明名单上的网站在 4 天出现共 7 个时段，比较像某个 App 在固定连接，下方列出接下来可以做的三个步骤，以及每天有连接的时间" class="shot shot-narrow">
    </a>
    <figcaption>检测报告的判断与接下来可以做的步骤，报告只有你自己能打开。</figcaption>
</figure>

公民团体与新闻团队里，同事常各自用私人手机联系消息来源，有人出国采访、有人的手机曾在现场被扣押，过去没有人能统一处理。

[团体账号](https://vessel.anoni.net/zh-cn/for-groups/)让一位同事担任负责人，不需要 email 或姓名就能替大家发放账号，手机丢失或遭扣押时，可以立刻撤销那台设备。

负责人也可以请同事在出国前后检测手机，同事可以拒绝，同意之后负责人也只看得到判断结果，看不到同事连过哪些网站。团体账号跟个人账号一样不收费，目前正在招募首轮试用的团体。

<figure markdown="span">
    <a href="https://vessel.anoni.net/zh-cn/for-groups/" target="_blank">
        <img src="https://assets.anoni.net/newsletter/newsletter-vessel-group-needs-zh-c6903f48.png"
            alt="团体账号负责人页面的需要处理清单，列出拦截的恶意网站偏多、创建之后还没连上过、设置需要更新的设备，每一行旁边有复制消息的按钮" class="shot shot-narrow">
    </a>
    <figcaption>负责人页面的「需要处理」清单，可以直接复制说明给同事。</figcaption>
</figure>

## 不必交出去的文件，Gears 文件工作台

把照片发给记者之前，要先清掉照片里的拍摄位置与手机型号。网上的清除工具几乎都要先上传文件，为了保护一张照片，反而要先把它交给一台不认识的服务器。

要核实、要遮盖的文件，往往是手上最敏感的资料，例如受访者的录音、带着电话号码的截图，这些文件不应该离开你的设备。

所以我们做了 [Gears 文件工作台](https://anoni.net/gears/zh-cn/)，给它定下两层目标。第一层是每个工具在你自己的浏览器里就能完成，不必安装、不必注册，文件不会上传到服务器，第一次打开之后没有网络也能使用。

交出文件之前，可以清除照片、Office 文档、PDF、视频与压缩包里的拍摄位置、作者与设备信息，遮盖截图上的名字与电话。收到可疑的文件时，可以先检查它打开时会连到哪里，下载的 Tor Browser 也能直接验证有没有被改动过。

第二层是用这台设备的算力运行开源模型，把过去只有云端服务才做得到的事，也留在你的手边。录音可以转成文字稿，华语、台语与粤语都支持，截图上的人脸与名字也能自动找出来。

模型只负责加强，每个工具不靠模型也能完成基本的功能，模型找到的结果都要由你确认之后才会应用，加密等需要确定结果的工具则完全不用模型。

在社区用 118 段测试文字做的评测里，只靠固定的规则能找出 22% 的个人信息，在设备上加上开源模型之后可以找出 85%。剩下的仍要靠你自己检查，你的文件也不一定有同样的结果。

Gears 能让文件不离开你的设备，但设备或浏览器本身如果已经被入侵，文件留在手边也不安全。

<figure markdown="span">
    <a href="https://anoni.net/gears/zh-cn/" target="_blank">
        <img src="https://assets.anoni.net/www/articles/gears-local-first-1.zh-CN-a7519403.webp"
            alt="Gears 的桌面，左侧是暂存区与选择文件的按钮，右侧的工具分成交出去之前、安全地发送、检查收到的三组" class="shot">
    </a>
    <figcaption>Gears 的桌面，工具依处境分成交出去之前、安全地发送、检查收到的三组。</figcaption>
</figure>

坦白说，Gears 已经开发了一段时间，网站也可以直接使用，我们却一直还没有正式发布。我想先听到更多人实际用过的感想。

也想请你帮忙测试开源本地模型的效果。模型在电脑上约 15 秒就能加载，但在手机上能不能加载、要花多久，我们手上还没有足够的数字，各种内存大小的 iPhone 与 Android 手机都需要（测试的步骤见[协助测试](https://anoni.net/gears/zh-cn/testing/)）。

## 记不住的隐私清单

保护隐私的建议常写成「不要做什么」的清单，读起来容易，却很难记住每一项的理由。

所以我们做了[隐私推理游戏](https://anoni.net/mystery/zh-cn/)，让玩家换到另一边，当一名调查员，从委托人带来的照片、信件与文件里找出破绽。

目前有内部员工匿名爆料的夜鹭事件，以及一封扣款通知信引出账号盗用的蓝鹊事件，三个语言版本都有交互版、不需要 JavaScript 的静态版与可以打印的 PDF 版。

查过别人留下的线索之后，比较容易发现自己也留下了哪些。

<figure markdown="span">
    <a href="https://anoni.net/mystery/zh-cn/" target="_blank">
        <img src="https://assets.anoni.net/newsletter/newsletter-travel-mystery-lobby-zh-d16744a4.png"
            alt="隐私推理游戏的委托板，蓝鹊事件的卡片写着「信里没有链接，我才以为是真的。」，列出邮件标头、假域名、搜索广告、QR code、已关联设备、陷阱数据等主题，下方有开始调查、资深模式、静态版与 PDF 版四个按钮，再下面是准备中的第三份委托" class="shot shot-narrow">
    </a>
    <figcaption>委托板上的蓝鹊事件，下方是准备中的第三份委托。</figcaption>
</figure>

上线之后，有玩家反馈前两个案件太简单。11 月我们加上了资深模式，没有提示，误判三次案件就结束。

两个案件都可以一个人玩，也可以两到四人合作，一个案件约 45 到 90 分钟，可以排进一堂课、读书会或新闻编辑室的内部培训。第三个案件还在准备中。

## 很少人在测的移动网络

台湾有 45% 的人用手机的移动网络上网，记录网络封锁的测量却只有 4% 来自手机。如果哪天移动网络上发生封锁，几乎不会留下记录。我们在第一期观测季报里看到这个数字，一直放在心上。

缺口靠一般人的手机就能补上。8 月 13 日台湾北部移动网络降速演练那天，我们号召大家用手机记录，有 47 部手机参与（结果见[移动网络降速演练的 OONI 测量结果](/articles/ooni-mobile-throttle-results/)）。

社区的 [OONI Run 链接](https://run.ooni.org/v2/10328)在第三季送出的测量，也是上一季的 2.2 倍。

我们也希望台湾发生的封锁，能被国际的研究者看见。所以我们把 74 个台湾网站补进国际上用来检测封锁的[清单](https://github.com/citizenlab/test-lists/pull/2267)，也把台湾封锁网站时留下的[特征](https://github.com/ooni/blocking-fingerprints/pull/23)提交到上游，特征这一份目前还在等待审查。在那之前，OONI 上还看不到任何一笔台湾国家层级的确认封锁。

2023 年我们发过一期网络观察报告，之后就停在那一期。数据要持续累积才看得出变化，2026 年 10 月起，我们改成每三个月一期的[观测季报](/projects/reports/)。

范围也从台湾扩大到香港、澳门、日本、韩国、东南亚与南亚，第四季的季报预计 2027 年 1 月中发布。

第一期季报也看到，台湾运作中的 11 个 Tor 中继，有 8 个在同一家电信运营商，是我们比较的十个地区里最集中的。网络一旦出事，能撑住的节点很少。

每一期的原始数字都公开在 [GitHub](https://github.com/anoni-net/www/tree/main/data/reports)，欢迎研究者与记者引用，也欢迎指出我们算错的地方。

<figure markdown="span">
    <a href="/projects/reports/2026-q3/" target="_blank">
        <img src="https://assets.anoni.net/reports/2026-q3-og-zh-cn-911c7cc5.png"
            alt="anoni.net 观测季报 2026 Q3 的分享卡，深色底上大字写着 2026 Q3，副标题是台湾与亚洲 7 个地区的 Tor 中继节点与 OONI 观测，右侧是观测地区的地图" class="shot">
    </a>
    <figcaption>第一期观测季报，整理 2026 年第三季台湾与邻近地区的观测数据。</figcaption>
</figure>

## 停在开头的新闻

9 月中，Signal 开放不用电话号码注册的测试版，消息传开的那几天，我们最常听到的疑问是付款记录会不会把身份带回来。

隐私与审查的新闻多半是英文，主角与情境也多在欧美，华语地区的读者看到之后，常常要自行判断跟自己有没有关系、手上的 App 需不需要调整。

9 月底我们开了[新闻导读](https://anoni.net/news/zh-cn/)，每天整理一两则新闻，三个语言版本同时上线。每篇从背后的技术写到读者现在能做的第一步，以及要花多少力气、能不能信任。

每篇导读的事实都附上出处，读者可以自己点进去对照，写错了就三个语言版本一起修正。

<figure markdown="span">
    <a href="https://anoni.net/news/zh-cn/" target="_blank">
        <img src="https://anoni.net/news/og-zh-cn.png"
            alt="深蓝底的 anoni.net 新闻导读横幅，大字写着「新闻导读」，下方一行「从科技与开源的角度，导读国际隐私、匿名网络与审查新闻」" class="shot">
    </a>
</figure>

报道也常停在事情的开头，法案后来有没有通过、功能有没有正式推出，常常没人再写。所以我们在发布时就记下回头核实的日期。

例如涉及加密通信的[加拿大 C-22 合法访问法案](https://anoni.net/news/zh-cn/2026/10/canada-c22-lawful-access/)，就排定在 10 月底回头查审议的进度，后来也接着写了[参议院二读](https://anoni.net/news/zh-cn/2026/10/canada-c22-senate-debate/)与[委员会审查](https://anoni.net/news/zh-cn/2026/11/canada-c22-senate-committee/)两篇后续。

网站上另有[导读历史](https://anoni.net/news/zh-cn/history/)，每天回看同一天发生过的一件隐私事件。每年到了同一天，我们会在同一页再补上一段，几年之后，就能看到一件事跟现在的距离如何变化。

一般的导读整理各方的说法，不评判谁对。有时好几则新闻指向同一个变化，一篇导读写不完，也需要有人写出自己的看法，所以 11 月我们开始刊登由作者署名的专栏。

第一篇〈[AI 时代开源项目收紧的外部贡献入口](https://anoni.net/news/zh-cn/2026/11/open-source-contributions-ai/)〉，从 AI 让修改变得容易、维护者的待审清单被大量投稿塞满写起，谈到我们每天按下 Tor Browser 或 Signal 的更新时，背后是哪些人在维护。

专栏也欢迎你投稿，不必是技术专家，可以用笔名，三种语言都可以写（题目与投稿方式见[投稿专栏](https://anoni.net/news/zh-cn/contribute/)）。

<figure markdown="span">
    <a href="https://theinitium.com/20260917-international-anthropic-threat-intelligence-report/" target="_blank">
        <img src="https://assets.anoni.net/updates/initium-anthropic-report-71b6ecc9.webp"
            alt="端传媒的报道页面，标题是解读：监控、杀猪盘、非法蒸馏，如何理解 Anthropic 的 AI 滥用报告？副标题写着 Anthropic 同时是事件的调查者、数据的持有者，以及有相关商业利益的 AI 公司" class="shot">
    </a>
    <figcaption>端传媒 2026 年 9 月 17 日的报道，点击图片可以阅读全文。</figcaption>
</figure>

9 月，Anthropic 发布的 AI 滥用报告写到台湾，我们整理了[报告里与台湾有关的段落](/articles/anthropic-threat-report-taiwan/)。

端传媒的记者也来采访我们，在〈[监控、杀猪盘、非法蒸馏：如何理解 Anthropic 的 AI 滥用报告？](https://theinitium.com/20260917-international-anthropic-threat-intelligence-report/)〉里，我们谈到报告更像是案例分享，也谈到一个更根本的问题，谁来监督掌握大量用户数据的 AI 公司。

端传媒也把同一个题目做成了一集 [Podcast](https://podcasts.apple.com/tw/podcast/%E6%97%A2%E6%98%AF%E9%81%B8%E6%89%8B%E5%8F%88%E6%98%AF%E8%A3%81%E5%88%A4-%E8%A7%A3%E8%AE%80anthropic%E7%9A%84ai%E6%BF%AB%E7%94%A8%E5%A0%B1%E5%91%8A/id1572879315?i=1000793624248)。

## 有了正体中文的工具

有一套好工具，界面却没有自己读得懂的语言，很多人就不会用。CryptPad 是少数连服务器都看不到内容的在线协作工具，过去界面只有英文与简体中文，没有正体中文（也就是繁体中文）。

社区从 2023 年底开始在上游翻译，花了两年半，CryptPad 2026.5.0 终于内置正体中文（见 [CryptPad 2026.5.0 上线](/updates/2026/05/2026-cryptpad-zh-hant/)）。

<figure markdown="span">
    <a href="https://cryptpad.anoni.net/" target="_blank">
        <img src="https://assets.anoni.net/docs/cryptpad-drive-zh-hant.png"
            alt="CryptPad Drive 首页切换为正体中文后的界面，左侧为文件分类，顶端的新增按钮列出 Rich Text、文档、电子表格、演示、看板、白板、绘图、表单、日历等应用" class="shot">
    </a>
    <figcaption>社区自架的 cryptpad.anoni.net，界面切换成正体中文的 Drive 首页。</figcaption>
</figure>

现在打开 Tor Browser、Tails 或 OONI Probe，界面也多半已经有正体中文，由各地的译者一起完成。简体中文的读者也常用这些工具的简体界面。

我们也写了一套小工具，在翻译平台上同步字符串、应用统一的术语表，并检查漏掉的变量与失效的链接。

还没补上的地方也不少，OONI Run 与 OONI 检测清单编辑器还没有正体中文，Tails 网站的文档也只翻了一成多。

## 我们自己犯的翻译错误

2026 年我们也翻译了 [InterSecLab](https://interseclab.org/) 的报告，记录中国的审查技术如何卖到其他国家。5 月的 [MADLink](/library/interseclab-madlink/) 写到台湾上市公司凌华科技的设备出现在其中。

7 月我们与台湾人权促进会（台权会）、InterSecLab 一起办了分享会，讨论台湾企业在出口管制上的灰色地带（见台权会的[侧记](https://www.tahr.org.tw/news/20260814/)）。

10 月，我们回头重新对照 2025 年发布的[网络政变](/library/interseclab-network-coup/)译文，才发现自己漏译、误译了几处会影响判断的内容。读旧版的人可能以为 Tor 已经被攻破，也不知道没有加密的连接连密码都会被拦截。

其中一处误译，就跟我们运营的 WebTunnel 有关，报告写的是与 Geedge 关系密切的实验室在研究如何封锁 WebTunnel，旧译文却写成研究证明 WebTunnel 有效。

错是我们自己犯的，所以八章全部重新翻译，更正的地方也全部写了出来（见网络政变导读页的[译文的修订](/library/interseclab-network-coup/#译文的修订)）。

<figure markdown="span">
    <a href="/library/interseclab-network-coup/" target="_blank">
        <img src="https://assets.anoni.net/the-internet-coup/The-Internet-Coup-InterSecLab-2048x986.png"
            alt="InterSecLab〈The Internet Coup〉报告封面" class="shot">
    </a>
    <figcaption>InterSecLab〈网络政变〉报告，八章在 2026 年 10 月全部重新翻译。</figcaption>
</figure>

## 还没有答案的匿名支付

一笔转账的时间、金额与收款人，几乎能还原一个人的人际关系与活动范围，现金又很难用在跨境、网上付款与组织收捐款。

匿名支付是我们 2026 年的三大主题之一，1 月在 [g0v 黑客松](/updates/2026/01/g0v-hackath71n/)提案讨论，8 月与 [ETHTaipei](https://ethtaipei.org/) 在 [COSCUP](/events/coscup-2026/) 合办匿名支付场次，9 月在 [Global Gathering 2026](/events/gg2026/) 以它为展位主题。

坦白说，一年下来没有大的突破，却有很多人因为匿名支付认识我们，也让我们确定它是很需要、也很困难的题目。

<figure markdown="span">
    <img src="https://assets.anoni.net/event/anoni-net-eth-taipei.webp"
        alt="插画，一群人在户外互相递出硬币与信封，其中几位画成半透明的剪影，硬币沿着虚线在人与人之间跳跃，右上角有淡淡的以太坊菱形标志" class="shot">
    <figcaption>社区与 ETHTaipei 合作匿名支付议程时绘制的插画，也是 COSCUP 2026 议程轨的主视觉。</figcaption>
</figure>

研究的过程里，我们一再碰到一个多数人没听过名字的国际组织。在银行开户要说明往来的目的、在柜台提取大笔现金要留下身份信息、在交易所转出虚拟资产要填写收款人的信息，大多数地方都有类似的规定，背后有一部分来自金融行动特别工作组（FATF）。

它没有立法权，建议也没有条约的效力，各国的反洗钱法规却多半依循它的建议。公民团体的账户被关闭、汇往灾区的捐款被退回，部分原因也出在它公布的名单。

匿名支付或许还要更久才会有答案，我们想先回到原点，从规则的源头慢慢找出关键的线索。

11 月我们开始写 FATF 系列，先从台湾的银行柜台上被问到的问题写起（[台湾洗钱防制的起源与监管现况](/join/payments-research/fatf/taiwan/)），再延伸到 FATF 本身（[FATF，制定反洗钱国际标准的组织](/join/payments-research/fatf/)）。

接下来还会写虚拟资产交易所上的规定、支付隐私的代价，以及 2030 年评估前公民团体能做的事。

2026 年文档站也整理了一篇给倡议组织的[匿名捐款渠道](/join/payments-research/nonprofit-donation/)，我们还追踪了台湾的《[虚拟资产服务法](/join/payments-research/vasp/)》到 6 月 30 日三读通过（研究的全貌见[匿名支付研究专题](/join/payments-research/)）。2027 年我们会继续做下去。

## COSCUP 两天的议程轨

2025 年 8 月的[匿名网络工作坊](/events/workshop-2025/)，有一群伙伴陪我们担任工作人员与培训小帮手。一年后的 COSCUP，伙伴们站上了社区议程轨的舞台，把自己一年来投入的题目分享给更多人，台湾人权促进会与 ETHTaipei 的讲者也一起加入。

看着当时一起筹备工作坊的伙伴走到台前，是我 2026 年很开心的一件事。

提到隐私，很多人想到的是密码与手机的设置，两天的选题，让隐私多了好几个面向。

第一天上午从威胁模型与 metadata 谈起，就算通话内容没有被监听，谁在什么时间联系了谁，往往就足以让消息来源曝光。

第二天有人带大家看家里的路由器还能做哪些设置，有人拆解浏览器如何靠指纹追踪你，也有人用寄明信片比喻，说明连接的路上有哪些角色能偷看或篡改内容。

隐私的问题也不只在自己的设备上，台权会的讲者谈台湾健保数据库案之后，民众如何申请停止利用权，「隐私指南 2026」那一场谈到 NGO 与媒体面对法律调取数据时要准备什么。

第一天下午与 ETHTaipei 合办的匿名支付场，从匿名的资格验证、用零知识证明搭配自然人凭证（台湾的电子身份凭证）证明身份，谈到如何在链上收款而不留下能串起来的记录，最后还有一场实操工作坊。

两天下来，隐私从手机里的设置，延伸到家里的网络、学校的机房、健保数据库与银行开户。谢谢两天站上舞台的每一位讲者，让来参加的朋友带走了好几种看待隐私的角度。

讲者提供的 11 份幻灯片与 1 段录像，都附在 [COSCUP 2026 匿名网络社区议程轨](/events/coscup-2026/)的页面上。

## 谢谢一起投入的伙伴

一年来的文档站、观测工具、Vessel 与隐私推理游戏，都是好几位伙伴一起写的，每个项目在 GitHub 上都留下了他们修改的记录，谢谢每一位。

谢谢 g0v 黑客松让匿名支付有了第一次公开讨论，也谢谢 ETHTaipei 一起合办 COSCUP 的匿名支付场次，让更多人开始认识匿名支付。

谢谢台湾人权促进会与 InterSecLab 一起办[分享会](https://www.tahr.org.tw/event/20260618/)，台湾企业在出口管制上的灰色地带，有了公开讨论的场合。

谢谢台湾新闻记者协会在[台湾媒体战时应变计划](https://www.journalistrights.org.tw/focus/%E6%89%93%E9%80%A0%E6%88%B0%E6%99%82%E7%A4%BE%E6%9C%83%E9%9F%8C%E6%80%A7-%E5%8F%B0%E7%81%A3%E6%96%B0%E8%81%9E%E8%A8%98%E8%80%85%E5%8D%94%E6%9C%83%E5%95%9F%E5%8B%95%E7%82%BA%E6%9C%9F%E4%B8%80%E5%B9%B4/)的[媒体韧性工作坊](https://www.accupass.com/event/2609030628141556419953)，邀请我们分享记者与消息来源的数字安全，也谢谢在田间学邀请我们主讲[数字安全课](https://tian-jian.org/tj-field-school/event/digital-privacy/)。

谢谢端传媒的采访，把 AI 公司由谁监督的问题带给更多读者。

谢谢台师大资讯工程系的教授与教职员，让台湾第一个校园 Tor 中继得以上线，谢谢 NZ 把经验整理成[范本](/join/relay-on-campus/)，也谢谢 Tor Project 刊出[访谈](https://blog.torproject.org/setting-up-tor-university-relay-taiwan/)。

谢谢 Greenhost 协助 Vessel 开通台北机房，也谢谢 [`citizenlab/test-lists`](https://github.com/citizenlab/test-lists) 的维护者，合并了我们补进的台湾网站。

## 写在最后

回头看，展位上听到的断网经历、玩家说案件太简单、读者问付款记录会不会泄露身份，这一年做的许多事都是从这些反馈开始的。

也还有很多没做好的地方，Gears 还没正式发布，匿名支付还没有答案，翻译也会出错。

2027 年想做的事，我们会另外写一篇跟大家分享，[订阅电子报](/contact/)就能收到。正式发布之前，[讨论稿](https://github.com/anoni-net/www/issues/121)先公开收集意见到 1 月底，也可以填写[年末意见问卷](https://form.anoni.net/s/cmxr5kv28000901nxw4h7ags4?from=review)，不需要账号，两者都以正体中文撰写。新闻导读每天更新，观测季报每三个月一期。

如果你只有五分钟，欢迎[写信或到 Matrix](/contact/) 告诉我们，你或身边的人最近遇过哪些网络或隐私上的困扰。

想投入更多的话，翻译、架设网桥或校园的 Tor 中继、投稿新闻导读的专栏，都是可以开始的地方。如果你代表团体，想一起办工作坊、做研究，或把在地的数据提交到上游，也欢迎跟我们联系。

谢谢你读到最后，也谢谢你这一年的陪伴。接下来的 2027 年，也请多多指教。

Toomore（匿名网络社区 anoni.net）
