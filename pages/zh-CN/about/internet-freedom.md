---
title: 亚洲的网络自由
description: 从亚洲的语境理解网络审查、监控与平台压力，以及 OONI 观测与 Tor 匿名连接能起到的作用。
---

**网络自由**关注人们能否免于不当干预地获取信息、表达意见，以及选择自己信任的工具与连接方式。它常与匿名、隐私、规避审查一起出现，侧重点不同，可以对照阅读[匿名网络](/about/anonymity-network/)。

!!! info "关于 anoni.net"

    匿名网络社区 anoni.net 的基地在台湾。本页讨论网络自由的普遍问题，台湾是其中一个例子。其他地区（中国大陆、香港、新马、海外华人）的具体环境差异，需要读者结合自身的处境判断。

除了政府封锁与大规模监控，跨境平台的规则、账号处置、算法决定的可见度与数据留存，也会影响谁能说话、谁能被看见。多地的诽谤、国安或信息治理法规争议，会带来制度性的寒蝉效应。对想参与公共讨论的人而言，这些因素直接影响网络自由是否稳固。

下面以东亚、东南亚为例，说明几种常见的压力模式。细节与新闻案例会随时间改变，建议搭配 Freedom House 的 [Freedom on the Net](https://freedomhouse.org/explore-the-map) 国别页与本地报道交叉阅读。

## 东亚

中国的「长城防火墙[^1]」长期过滤大量国际网站与服务，并审查境内平台上政治、宗教与社会议题的内容。朝鲜将一般民众与全球互联网几乎隔绝，只能使用国家管控的内部网络「光明网[^2]」。香港在 2020 年《国安法》生效后出现具体的网站封锁，警方依《国安法》第 43 条要求 ISP 以篡改 DNS 的方式封锁 HKChronicles（香港编年史）、Hong Kong Watch 等网站，2024 年的《维护国家安全条例》（基本法 23 条立法）进一步扩大调查与下架的权限[^hk]。

2025 年 9 月，大量长城防火墙的内部数据外流，规模约 500GB 到 600GB，来自承包商 Geedge Networks 与中国科学院信息工程研究所旗下的 MESA Lab。文件显示这套审查与监控技术已向外输出，至少包括哈萨克斯坦、埃塞俄比亚、缅甸、巴基斯坦，并提到另一个未具名的国家[^11]，外界长期推测的「把审查系统当产品输出」第一次有了内部文件层级的佐证。

区域内各地的开放程度差异很大。即使是相对开放的地区（例如台湾[^10]），也面对跨境平台治理、信息安全与政治操纵的讨论，新闻与倡议工作者也承受法律与舆论的压力。各国的分数与叙述会随调查年度更新，建议用 Freedom House 的互动地图逐国查阅。

!!! note "香港读者请注意"

    上面「相对开放的地区」这个框架不适用于香港。香港在 2020 年《国安法》生效后已经进入有具体法律后果与个案的阶段，阅读社区首页与文档站的其他文章、评估自身的威胁模型时，不要把「目前还相对宽松」的假设套用到香港的处境。

[![Freedom House Freedom on the Net 互动地图](https://assets.anoni.net/www/docs-moved/freedom_house_explore_the_map.png){ .shot }](https://freedomhouse.org/explore-the-map)

## 东南亚

越南政府曾要求国际平台配合下架政治批评内容[^3]。印尼对特定类别的网站采取封锁或限制[^4]。马来西亚曾封锁调查报道媒体与博客[^5]。菲律宾对独立新闻媒体撤照与施压，长期压缩新闻自由的空间[^6]。泰国对皇室相关言论的刑事追诉，长期影响网上的表达空间[^7]。

缅甸在 2021 年政变后反复断网、封锁社交媒体、镇压独立媒体[^8][^9]，是冲突与戒严情境下网络成为战场的极端例子。

管制也从网站延伸到工具与用户本身。印尼自 2026 年 3 月起，在东南亚率先禁止未满 16 岁者使用社交媒体[^12]。缅甸在 2025 年通过网络安全法（Cybersecurity Law），未经许可提供 VPN 服务即属犯罪[^13]。

## 观测与匿名连接

亚太地区的封锁与干预，需要可以验证的公开记录。[OONI](https://ooni.org/) 通过志愿者的探测，把特定网络与规避工具的可及性整理成图表与开放数据，例如 OONI Explorer 上[中国、香港、台湾的规避工具观测](https://explorer.ooni.org/chart/circumvention?since=2025-07-01&until=2026-03-31&probe_cc=CN%2CHK%2CTW)。

[![OONI Explorer：规避工具观测（CN, HK, TW 范例）](https://assets.anoni.net/www/docs-moved/ooni_chart_circumvention.png){ .shot }](https://explorer.ooni.org/chart/circumvention?since=2025-07-01&until=2026-03-31&probe_cc=CN%2CHK%2CTW)

[Tor](https://www.torproject.org/) 通过多层路由与中继网络，协助使用者在高风险环境下维持匿名与连接。Tor 中继是去中心化、由志愿者维护的基础设施，可以在 Tor Metrics 逐国查询分布，例如社区所在的[台湾的节点列表](https://metrics.torproject.org/rs.html#search/country:tw)，其他国家或地区可以在同一个界面切换。

[![Tor Metrics：台湾地区 Tor 中继与守护节点](https://assets.anoni.net/www/docs-moved/tor_relay_tw.png){ .shot }](https://metrics.torproject.org/rs.html#search/country:tw)

执行 OONI 测试、架设 Tor 中继，或协助翻译与教学，都在具体支撑网络自由。在香港这类国安监控升高的地区，公开架设或宣传 Tor 中继的政治风险与台湾不同，参与前应依当地处境另外评估。遇到封锁时的确认与绕过方式，见文档站的[网络封锁的手法与绕过方式](docs:basics/network-censorship/)。

## 相关阅读

- [匿名网络](/about/anonymity-network/)：匿名、隐私、规避审查的关系，以及工具的四个层次
- [ASN 多样性与台湾的观测缺口](/projects/asn-coverage/asn-diversity/)：台湾各 ASN 的 OONI 观测覆盖率分析
- [OONI 网站检测清单的维护](/join/ooni-test-list/)：OONI Probe 检测网站时依据的清单与维护方式
- [中文化与文档翻译](docs:community/i18n/)：参与文档站的翻译

[^1]: [4所大学团队每日测试4亿个网域研究「防火长城」，发现有31万个网域被挡下、部分的封锁只是「意外」](https://www.thenewslens.com/article/153597) - TNL The News Lens 关键评论网
[^2]: [光明网 (朝鲜)：朝鲜国家管控的内部网络](https://zh.wikipedia.org/zh-cn/%E5%85%89%E6%98%8E%E7%BD%91_%28%E6%9C%9D%E9%B2%9C%29) - 维基百科，自由的百科全书
[^3]: [【人权焦点】让我们呼吸! 越南政府的网络审查 与科技巨头的共谋](https://www.amnesty.tw/news/3805) - 国际特赦组织台湾分会
[^4]: [印尼预计6月落实网络新规定，恐剥夺社交平台言论自由](https://www.thenewslens.com/article/164619) - TNL The News Lens 关键评论网（法规细节请以印尼官方与最新报导为准）
[^5]: [马来西亚局内人](https://zh.wikipedia.org/zh-tw/%E9%A9%AC%E6%9D%A5%E8%A5%BF%E4%BA%9A%E5%B1%80%E5%86%85%E4%BA%BA) - 维基百科，自由的百科全书
[^6]: [菲律宾「Rappler」撤照风波：杜特蒂杀向记者的复仇印记？](https://global.udn.com/global_vision/story/8663/6435) - 转角国际 udn Global
[^7]: [泰国王室骂不得！男子脸书PO文惹祸 遭判刑50年破纪录](https://udn.com/news/story/6812/7721452) - 联合新闻网
[^8]: [缅甸被彻底剥夺的新闻自由：报导飓风灾害的记者遭军政府判刑20年监禁](https://feja.org.tw/72219/) - 卓越新闻奖基金会
[^9]: [封锁、断网、审查：从缅甸政变看「网络中立权」的重要性](https://lab.ocf.tw/2022/02/12/mymmar-block/) - OCF Lab 开放实验室
[^10]: [Freedom House：Taiwan（Freedom on the Net 国别条目）](https://freedomhouse.org/country/taiwan/freedom-net/2025)（年度与网址随报告更新，若链接失效请改从[互动地图](https://freedomhouse.org/explore-the-map)进入）
[^11]: [Geedge & MESA Leak: Analyzing the Great Firewall's Largest Document Leak](https://gfw.report/blog/geedge_and_mesa_leak/en/) - GFW Report
[^12]: [Indonesia social media ban for minors comes into effect](https://www.jurist.org/news/2026/03/indonesia-social-media-ban-for-minors-comes-into-effect/) - JURIST。另见 [Indonesia Starts First Southeast Asia Social Media Ban for Kids](https://www.bloomberg.com/news/articles/2026-03-28/indonesia-starts-first-southeast-asia-social-media-ban-for-kids) - Bloomberg（付费墙，标题即点明东南亚首例）
[^13]: [Myanmar enacts cybersecurity law that aims to restrict use of VPNs](https://www.rfa.org/english/myanmar/2025/01/02/cybersecurity-law-vpn/) - Radio Free Asia
[^hk]: 香港网站封锁案例见 [Internet censorship in Hong Kong](https://hongkongfp.com/2024/10/12/internet-censorship-in-hong-kong/) - Hong Kong Free Press。2024 年《维护国家安全条例》（基本法 23 条立法）见 [Hong Kong: New Security Law a Full-Scale Assault on Rights](https://www.hrw.org/news/2024/03/19/hong-kong-new-security-law-full-scale-assault-on-rights) - Human Rights Watch。香港自由度评级见 [Hong Kong: Freedom in the World 2026](https://freedomhouse.org/country/hong-kong/freedom-world/2026) - Freedom House。
