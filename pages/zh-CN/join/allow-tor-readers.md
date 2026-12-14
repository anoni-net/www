---
title: 网站开放 Tor 读者的设置指南
description: 给负责网站的人：检查网站有没有挡下 Tor 读者、请外包商确认的范例信，以及开放阅读并保留登录、后台与评论防护的设置，含 Cloudflare、AWS、Google Cloud 与 nginx。
---

有些读者会用 Tor Browser 看新闻，因为不方便让别人知道自己在看什么，或是人在封锁台湾网站的地方。

这些读者可能正好连不上你的网站。社区在 2026 年 12 月测试 81 个台湾的媒体、公民团体、政府与政党网站，有 16 个平常可以打开，经过 Tor 却无法打开，或要多试几次。

防火墙与 CDN（把网站内容分发到各地的服务）常有现成的规则，套用之后 Tor 和其他匿名连接会一起被封锁，负责网站的人不一定知道。调整规则之后可以开放阅读，登录与后台的防护维持不变。

!!! tip "不熟悉技术设置的话，先做这两件"

    1. 用 Tor Browser 打开自己的网站，确认首页与文章是否正常，做法见下一节
    2. 无法打开时，把「给外包商或主机商的信」寄给负责维护网站的人

??? note "测试的方法与限制"

    测试对象是在中国或香港有封锁记录的台湾网站，不能代表所有台湾网站。每个网站经过 Tor 测 8 次，一般请求 5 次、浏览器 3 次，另外从机房的主机直接连接测 2 次当作对照。

    81 个网站里有 38 个经过 Tor 无法打开或时好时坏。其中 16 个直接连接正常，其他 22 个直接连接也失败，无法判断是否针对 Tor。

## 网站的检查方式

到 [Tor Project 的网站](https://www.torproject.org/download/)下载 Tor Browser，连上 Tor 之后打开首页，再打开一篇文章。

Tor 的连接从出口节点（读者连到网站前的最后一站）送出，每次可能是不同的节点，有的会被封锁，有的不会。按地址栏旁的线路图标可以更换线路，建议至少试三次。

出现下面的画面时，多半是网站前面的防护服务封锁了连接：

| 画面上的文字 | 可能的来源 |
|---|---|
| `Just a moment...` 或 `Attention Required!` | Cloudflare |
| `403 ERROR`、`The request could not be satisfied`、`Request blocked` | AWS 的 CloudFront |
| `Error: Forbidden`、`Your client does not have permission to get URL` | 看起来是 Google Cloud，官方文档没有列出这个画面 |
| `One moment, please...` | 主机商或其他防护服务的验证页 |

有些画面会要求读者验证是否为真人。验证页通常需要 JavaScript，Tor Browser 的安全级别调到最高时会停用 JavaScript，这些读者无法通过验证。

用一般浏览器也无法打开时，问题多半出在网站本身，和 Tor 无关。

## 给外包商或主机商的信

网站由别人维护时，可以直接转寄下面这段文字，把方括号换成自己的资料。

```text
您好：

我们的网站 [网址] 用 Tor Browser 无法打开，画面显示 [画面上的文字]，
测试时间是 [日期与时间]。

想请您协助确认：

1. 网站前面有没有防火墙或 CDN，是哪一家的服务
2. 哪一条规则挡下了来自 Tor 的连接，是我们要求的，还是服务的默认设置
3. 是否可以开放阅读文章，登录与后台维持现在的防护

设置方式可以参考：https://anoni.net/zh-cn/join/allow-tor-readers/

调整之前请先记下原本的设置，方便需要时改回来。谢谢。
```

## 阅读与登录的分级

看文章和登录后台的风险不同，可以分开设置。Tor Project 给网站管理员的[说明](https://support.torproject.org/abuse/i-want-to-ban-tor/)也建议先在网站的功能上区分，例如发布内容只开放给注册的用户。

| 功能 | 建议 |
|---|---|
| 首页、文章、图片、RSS | 开放，不要求验证 |
| 站内搜索 | 开放，限制频率 |
| 评论、投稿、联系表单 | 开放，加上审核或限制频率 |
| 一般会员的登录与注册 | 开放，加上验证与限制频率 |
| 网站后台 | 可以维持封锁 |

编辑或记者需要用 Tor 登录后台时，后台不要整个封锁，改用两步验证保护账号。

## 设置方式

下面用 WordPress 的登录页 `/wp-login.php` 与后台 `/wp-admin` 当例子，其他系统换成自己的路径。

!!! info "设置的测试范围"

    Cloudflare 与 nginx 的设置，社区在 2026 年 12 月 14 日实际测试过，Cloudflare 用的是 Pro 方案。AWS 与 Google Cloud 依官方文档整理，没有实测。

### Cloudflare

先找出封锁连接的是哪一项功能。在控制台的 Analytics 打开 Events 标签页，用国家 `Tor` 筛选，从「Service」字段可以查到处理这次连接的功能。记录[保留 31 天](https://developers.cloudflare.com/waf/analytics/security-events/)，可能经过采样，不一定每一条都有。

在 Cloudflare 的规则里，Tor 归类成一个国家，代码是 [`T1`](https://developers.cloudflare.com/waf/tools/ip-access-rules/parameters/)。想只在登录页与后台要求验证，新增一条自定义规则，动作选 Managed Challenge：

```text
(ip.src.country eq "T1" and
  (http.request.uri.path eq "/wp-login.php" or
   (starts_with(http.request.uri.path, "/wp-admin") and
    http.request.uri.path ne "/wp-admin/admin-ajax.php")))
```

`admin-ajax.php` 要排除，有些主题与插件在一般页面也会用到它。

原本就有封锁 Tor 的规则时，把那一条删除或停用。规则由别人设置、不方便更改时，在原本的规则前面新增一条动作为 Skip 的规则，勾选跳过其余的自定义规则：

```text
(ip.src.country eq "T1" and
  not http.request.uri.path in {"/wp-login.php" "/wp-comments-post.php"} and
  (not starts_with(http.request.uri.path, "/wp-admin") or
   http.request.uri.path eq "/wp-admin/admin-ajax.php"))
```

加上之后，Tor 读者可以看文章与图片，登录页、后台与提交评论仍然由原本的规则封锁。想一起开放评论时，移除 `"/wp-comments-post.php"`。

封锁读者的是防护级别（Security Level）时，在同一条 Skip 规则里再勾选 Security Level 与 Browser Integrity Check。测试时把网站调到最严格的 Under Attack 模式，加上这条规则之后，Tor 读者可以直接看文章，登录页仍然要求验证。

免费方案的 Bot Fight Mode [不能用 Skip 规则跳过](https://developers.cloudflare.com/waf/custom-rules/skip/)。记录里的 Service 显示 Bot Fight Mode 时，只能关闭这项功能，或改用付费方案的 Super Bot Fight Mode。

### AWS

AWS WAF（AWS 的 Web 应用防火墙）有一组现成的规则 [`AWSManagedRulesAnonymousIpList`](https://docs.aws.amazon.com/waf/latest/developerguide/aws-managed-rule-groups-ip-rep.html)，套用之后默认会封锁 Tor、代理服务器与其他匿名来源。

同一组还有 `HostingProviderIPList`，封锁来自机房的连接。Tor 的出口节点有不少架在机房，只调整前一条，读者可能仍然无法打开网站。

做法是给整组规则加上[范围缩小条件](https://docs.aws.amazon.com/waf/latest/developerguide/waf-rule-scope-down-statements.html)（scope-down statement），只检查路径开头是 `/wp-login.php` 或 `/wp-admin` 的请求，并排除 `/wp-admin/admin-ajax.php`，文章页就不会经过这组规则。

这个调整也会让其他匿名来源与机房的连接可以读文章。正式套用之前，可以先把规则的动作改成 Count，只计数、不封锁，看几天的数字再决定。

### Google Cloud

Cloud Armor（Google Cloud 的防火墙服务）的 [Tor 出口节点清单](https://docs.cloud.google.com/armor/docs/threat-intel)要订阅 Enterprise 才能使用，而且要自行新增规则才会生效。先检查安全策略里有没有这一段：

```text
evaluateThreatIntelligence('iplist-tor-exit-nodes')
```

找到之后，把条件改成只在登录页与后台生效：

```text
evaluateThreatIntelligence('iplist-tor-exit-nodes') &&
request.path.lower().urlDecode().matches('^/(wp-login|wp-admin)') &&
!request.path.endsWith('/admin-ajax.php')
```

官方文档没有这两个条件合并使用的示例。先用[预览模式](https://docs.cloud.google.com/armor/docs/security-policy-overview)执行，确认记录里的结果符合预期，再正式套用。

### nginx

没有使用 CDN、直接用 nginx（网站服务器软件）的网站，多半是某个封锁清单把 Tor 的出口节点列入。先检查 `deny` 设置、`geo` 区块，以及防火墙与 fail2ban 的清单。

移除之后想保留后台的封锁，可以用 Tor Project 公开的[出口节点清单](https://check.torproject.org/torbulkexitlist)。先把清单转成 nginx 的配置格式：

```bash
curl -sf https://check.torproject.org/torbulkexitlist \
  | grep -E '^[0-9.]+$' | sed 's/$/ 1;/' > /etc/nginx/tor-exits.conf
```

接着在 `http` 区块加上：

```nginx
geo $is_tor {
    default 0;
    include /etc/nginx/tor-exits.conf;
}

map "$is_tor:$uri" $tor_blocked {
    default 0;
    "1:/wp-admin/admin-ajax.php" 0;
    "~^1:/(wp-login\.php|wp-admin)" 1;
}
```

最后在网站的 `server` 区块加上一行，用 `nginx -t` 检查之后重新加载：

```nginx
if ($tor_blocked) { return 403; }
```

出口节点会变动，清单要定期更新。清单目前只列 IPv4 的地址，网站支持 IPv6 时，从 IPv6 连接的出口节点不在清单里。

!!! warning "nginx 前面有 CDN 时"

    nginx 取得的会是 CDN 的 IP，上面的设置不会生效。要先用 `real_ip_header` 与 `set_real_ip_from` 还原读者的 IP，或直接在 CDN 设置。

## 有评论区的网站

开放 Tor 之后，网站可能会担心匿名评论变多、人力不足以管理。Tor Project 的说明没有写到评论的审核，这一节是社区的建议。

阅读与评论可以分开决定。人手不足时先开放阅读，评论维持原本的限制，Tor 读者仍然可以看文章。

要一起开放评论时，WordPress 的[讨论设置](https://wordpress.org/documentation/article/settings-discussion-screen/)里有几个选项可以用，适用于所有评论的人：

- **先审后发**：每一条都由管理员批准才公开，适合评论量不大的网站
- **评论过的人直接公开**：第一次评论要审核，通过之后同一个 email 的评论不必再审
- **登录才能评论**：只有注册的用户可以评论
- **链接数量的上限**：链接太多的评论先保留待审，可以减少夹带链接的垃圾评论
- **旧文章自动关闭评论**：减少需要管理的页面

处理骚扰时，建议依评论的内容与账号判断，不要只封锁 IP。很多人共用同一个 Tor 出口节点，封锁之后，骚扰的人换一条线路就能再评论，使用同一个节点的其他读者会受影响。

使用 nginx 的网站可以再限制频率。下面的设置让所有 Tor 读者合计每分钟最多送出 10 条评论，短时间内多送的会被拒绝，其他读者不受影响：

```nginx
# http 区块，接在上一节的 geo 之后
map "$is_tor:$request_method:$uri" $tor_comment_key {
    default "";
    "1:POST:/wp-comments-post.php" tor;
}
limit_req_zone $tor_comment_key zone=tor_comments:1m rate=10r/m;

# server 区块
limit_req zone=tor_comments burst=5 nodelay;
limit_req_status 429;
```

遇到大量骚扰时，可以先暂时关闭 Tor 的评论，文章维持开放。

## 开放后的确认

1. 用 Tor Browser 打开首页与文章，换三条以上的线路，都不应该出现验证页
2. 打开登录页，确认仍然要求验证或被封锁
3. 用一般浏览器确认网站、登录与评论都正常

之后一个月，每周看一次防火墙的记录，比较来自 Tor 的请求有多少送往登录页、多少是看文章。垃圾评论与登录失败的次数也和开放之前比较。

出现滥用时，先调整被滥用的那一项功能，例如限制评论或登录，文章维持开放。

## 相关阅读

- [经 Tor 可以看的台湾新闻网站](docs:tools/taiwan-news-over-tor/)：写给读者的清单，列出经过 Tor 可以打开的网站
- [.onion 服务架设指南](/join/setup-onion-service/)：给网站加上 onion 版本，读者不必经过出口节点
- [组织网站遇到重大漏洞时的确认与应对](/join/org-website-vulnerability/)：和外包商、主机商确认网站安全的做法
- [加入讨论](/join/)：设置时遇到问题，欢迎到社区的频道询问
