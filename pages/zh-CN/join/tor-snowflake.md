---
title: Tor Snowflake 网桥
description: 通过 WebRTC 把流量伪装成视频通话，用浏览器或手机 App 为无法直接连上 Tor 的用户提供临时网桥。
---

在浏览器里启用 Snowflake，就能为无法通过一般方式连上 Tor 的用户提供临时网桥，帮助他们建立 Tor 连接。

!!! warning "香港读者：参与前请先评估风险"

    Snowflake 会让你的浏览器暂时变成替他人转发 Tor 流量的网桥。在香港，2020 年《国安法》与 2026 年 3 月生效的装置解密义务（调查国安案件时可要求交出装置密码，一般须法院手令，拒绝最高可判一年徒刑）之下[^hk]，装置一旦被搜查，浏览器替审查地区的人转发 Tor 流量本身就可能引来额外关注。Snowflake 在技术上合法、可用，参与前请先按自身所在地区评估风险，可参考 [VPN 的风险与选择](docs:tools/vpn-guide/#各地区能不能用先评估不要落地才试)。

## 浏览器版 Snowflake 网桥

Snowflake 的开关放在 Tor Project 的官方页面上：

- 打开官方页面，点击页面上的开关。
- 页面可以放在后台标签页中运行。
- 启动后没有正常运作时，请检查浏览器是否启用了 WebRTC 功能，能进行视频会议的浏览器一般都支持。
- 也可以安装浏览器扩展，详见官方页面的说明。

[打开 Snowflake 官方页面](https://snowflake.torproject.org/zh-CN/){ .btn .solid }

## 手机版的 Snowflake Volunteer App { #snowflake-volunteer }

浏览器标签页版本在手机上有已知限制，标签页进入后台后，Android 系统经常直接中断 WebRTC 连接。想用手机长期贡献，可以改用 Snowflake Volunteer，这支 Android App 由葡萄牙的 App 工作室 [Bloco](https://www.bloco.io/) 开发，只做 Snowflake 网桥一件事。它使用 Android 允许持续执行的后台服务，不受标签页被系统回收的限制。

App 里可以设置在后台执行、只在 Wi-Fi 等非计量网络下运作、只在充电时运作，以及同时协助的连接数上限。勾选只在 Wi-Fi、只在充电时运作，就不会动用移动网络的流量或电量。启用后 App 会自动与需要网桥的用户配对，过程中双方互不知道彼此的身份。

Tor Project 在 2026 年 8 月 3 日的[官方博客文章](https://blog.torproject.org/snowflake-volunteer-standalone-app-to-help-people-bypass-censorship/)介绍了这支 App。4 月上架之后，通过它贡献的不重复网桥 IP 从 5 月平均每天约 1,300 个，增长到 6 月约 1,700 个。

如果你人在中国大陆，自身的网络本就受防火长城管控，能否稳定连上 Snowflake 的媒合服务器（broker）是实际问题，让设备长期运行之前，先想清楚风险与收益是否相称。这支 App 更适合外部连接本身不受严格审查的华语读者，例如住在海外，或身处网络管制相对宽松地区的人。

已经在用 Orbot 的 [Kindness Mode](https://orbot.app/en/kindness/) 的人，不必重复安装。Snowflake Volunteer 只做网桥一件事，可以单独设置只在 Wi-Fi、只在充电时运作，不必开着整个 Orbot。

- 安装：一般用户用 [Google Play](https://play.google.com/store/apps/details?id=io.bloco.snowflake)，偏好开源商店的人用 [F-Droid](https://f-droid.org/en/packages/io.bloco.snowflake/)
- 源代码：开源在 [GitHub](https://github.com/blocoio/snowflake)，可以自行编译，遇到问题可以[提交 issue](https://github.com/blocoio/snowflake/issues/new)
- iPhone：目前没有 iOS 版，可以改用上面的浏览器版网桥
- 语言：App 目前支持 8 种语言，包括简体中文，想协助翻译更多语言可以到 [Weblate 项目页](https://hosted.weblate.org/projects/snowflake-volunteers/)

香港读者用手机参与时，同样请先读上面的风险提醒。

## 常见问题

### Snowflake 的用途

Tor Snowflake 是 Tor 网络的一种网桥技术，帮助用户绕过互联网审查。全世界的志愿者通过 WebRTC 建立临时的点对点连接，让网络受到封锁或限制的用户能够访问被屏蔽的网站和服务。

### Snowflake 的运作方式

Snowflake 使用 WebRTC 技术，视频会议软件通常也用这项技术。它让你的 Tor 流量看起来像是在进行音频或视频通话，以此避开网络审查。

### 用浏览器扩展绕过审查

浏览器扩展是给志愿者提供网桥用的。想绕过审查，需要下载使用 Tor 技术的应用程序，例如 Tor Browser 或 Orbot。应用程序无法连接、看起来仍被封锁时，可以在应用程序的设置中启用 Snowflake 网桥（做法见 [Tor Browser 进阶设定的网桥一节](docs:tools/tor-browser-advanced/#连线Connection-Assist-与桥接)）。

## 相关阅读

- [Tor WebTunnel 网桥架设指南](/join/setup-tor-webtunnel/)：把 Tor 流量伪装成一般 HTTPS 连接的网桥，需要一台 VPS
- [Tor Relay 架设指南](/join/setup-tor-relay/)：中继、网桥与出口节点的差别，以及架设前要评估的事项
- [什么是 Tor](docs:tools/what-is-tor/)：Tor 的运作方式与适用情境

[^hk]: 香港 2026 年 3 月生效的装置解密义务见 [Hong Kong introduces new requirement for national security suspects to hand over passwords](https://hongkongfp.com/2026/03/23/hong-kong-introduces-offence-requiring-national-security-suspects-to-hand-over-passwords/) - HKFP。
