---
title: Signal Proxy 架设指南
description: 用 Signal 官方的 Signal-TLS-Proxy 在 VPS 上架一台 Signal Proxy，提供给被封锁地区的用户，包含准备、架设步骤、更新、地址的分发与风险评估。
---

Signal Proxy 是一台架在没有封锁地区的转接服务器。伊朗、中国、俄罗斯这些地区封锁了 Signal 的服务器地址。当地用户把 proxy 填进 Signal App 之后，App 的连接先送到这台服务器，再由它转给 Signal 的正式服务器，在当地网络上看起来只是连上一个普通的 HTTPS 网站。用户如何套用、运营者看得到什么，写在文档站的 [Signal Proxy](docs:tools/signal-proxy/)。

Signal 官方维护 [Signal-TLS-Proxy](https://github.com/signalapp/Signal-TLS-Proxy)，用 Docker Compose 包好，架设门槛在抗审查基础建设里属于偏低的一类。这一页给人在网络不受限地区的读者看，架起来的 proxy 提供给被封锁地区的人使用，跟 [Tor Snowflake](docs:tools/tor-snowflake/)、[WebTunnel 网桥](/join/setup-tor-webtunnel/)是同一类的贡献。

## 架设前的准备

- 一台 VPS，`80` 与 `443` 两个端口都要能对外开放。
- 一个域名或子域名，A record 指到这台 VPS 的 IP。
- 主机上装好 Docker。

规格需求不高。Signal 在 2021 年的说明中提到，一台便宜的小型 VPS 就能负担数百个同时连接的用户。

## 架设步骤

```bash
git clone https://github.com/signalapp/Signal-TLS-Proxy.git
cd Signal-TLS-Proxy
./init-certificate.sh
docker compose up --detach
```

`init-certificate.sh` 会用 Let's Encrypt 取得 TLS 证书，执行前要先确认 DNS 已经生效，否则证书申请会失败。执行完之后 proxy 就在运作了，分享链接是 `https://signal.tube/#<你的域名>`。

## 更新与监控

官方对这个 repo 有一份稳定性政策，Signal 服务端的兼容性变更会尽量提前 30 天推上 repo。运营者要至少每 30 天检查一次更新，太久没更新的 proxy 可能突然无法连上 Signal 服务。

更新方式：

```bash
git pull
docker compose down
docker compose build
docker compose up --detach
```

建议搭配一个外部监控，定期从 proxy 以外的网络确认 `443` 还通，服务中断时才不会等到用户回报。

## 地址的分发

地址暴露得越广，被封锁得越快。实务上的做法是公开表明「我有一台 Signal proxy」，地址走私信、加密邮件或小群组给出去。同一台服务器的服务对象太集中在一个地区，也会加速被当地审查系统盯上。

社区层级的做法是多备几台、分散在不同的网络供应商，一台被封就换下一台，跟 Tor 网桥分发的逻辑相同。

## 架设端的风险评估

Signal Proxy 只把流量转给 Signal 的服务器，不是任意目的地的通用出口。从法律风险看，它跟 [Tor 出口节点](/join/setup-tor-relay/)差距很大，出口节点会有任意用户的任意流量以你的 IP 出去，Signal Proxy 的目的地固定且单一，滥用空间小得多。

就目前掌握的信息，台湾这类没有审查命令的地区，没有限制个人或组织提供转接服务的规定。以上是社区的整理，不构成法律意见。实际要留意的是主机商的服务条款，以及带宽用量是否超出方案限制。租用前可以先看主机商对 proxy 与 VPN 类服务的政策说明。人在对绕行审查工具有管制的司法管辖区，架设本身要另外评估，不能照搬。

## 常见问题

??? question "需要的带宽"

    文字消息的流量很小，语音与视频通话才是带宽的主要来源。一般 VPS 方案附的流量额度通常足够，服务量大到需要担心时，会先在主机商的月流量账单上看出来。

??? question "运营者被要求交出用户数据时"

    服务器上能留下的是连接 IP 与时间，消息内容与通讯对象都在端对端加密内，技术上无法取得。降低风险的做法是不开额外的连接记录、不长期保存 log。

??? question "只给特定几个人使用"

    可以。不公开地址、只私下给指定对象，是 Signal 官方建议的分发方式。小规模的私人 proxy 比公开清单上的地址活得久。

??? question "与 Tor Snowflake 的比较"

    两者服务的对象不同。Snowflake 帮的是连不上 Tor 网络的人，涵盖整体网络浏览的匿名需求。Signal Proxy 只处理 Signal 的通讯需求，范围窄，但直接对应「联络不上家人朋友」这个具体处境。架设门槛上，Snowflake 开分页就能运作，Signal Proxy 需要 VPS 与域名，跟 [WebTunnel 网桥](/join/setup-tor-webtunnel/)相近。

## 相关阅读

- [Signal Proxy](docs:tools/signal-proxy/)：用户如何套用 proxy、运营者看得到什么
- [Signal 的设置与群组管理](docs:tools/signal-guide/)
- [匿名通讯工具比较](docs:tools/messaging-comparison/)

## 其他参与方式

- [Tor WebTunnel 网桥架设指南](/join/setup-tor-webtunnel/)：把 Tor 流量伪装成一般的 HTTPS 连接
- [Tor Relay 架设指南](/join/setup-tor-relay/)：架设中继节点的法律、技术与行政考量

## 官方参考文件

- [signalapp/Signal-TLS-Proxy](https://github.com/signalapp/Signal-TLS-Proxy)：架设步骤、更新方式与稳定性政策
- [Help users in Iran reconnect to Signal](https://signal.org/blog/help-iran-reconnect/)：Signal 2021 年向社区征求 proxy 志愿者的公告
- [Proxy Support](https://support.signal.org/hc/en-us/articles/360056052052-Proxy-Support)：Signal 官方的 proxy 使用说明
