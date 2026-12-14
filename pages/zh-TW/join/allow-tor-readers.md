---
title: 網站開放 Tor 讀者的設定指南
description: 給負責網站的人：檢查網站有沒有擋下 Tor 讀者、請外包商確認的範例信，以及開放閱讀並保留登入、後台與留言防護的設定，含 Cloudflare、AWS、Google Cloud 與 nginx。
---

有些讀者會用 Tor Browser 看新聞，因為不方便讓別人知道自己在看什麼，或是人在封鎖台灣網站的地方。

這些讀者可能正好連不上你的網站。社群在 2026 年 12 月測試 81 個台灣的媒體、公民團體、政府與政黨網站，有 16 個平常可以開啟，經過 Tor 卻無法開啟，或要多試幾次。

防火牆與 CDN（把網站內容分送到各地的服務）常有現成的規則，套用之後 Tor 和其他匿名連線會一起被封鎖，負責網站的人不一定知道。調整規則之後可以開放閱讀，登入與後台的防護維持不變。

!!! tip "不熟悉技術設定的話，先做這兩件"

    1. 用 Tor Browser 開啟自己的網站，確認首頁與文章是否正常，做法見下一節
    2. 無法開啟時，把「給外包商或主機商的信」寄給負責維護網站的人

??? note "測試的方法與限制"

    測試對象是在中國或香港有封鎖紀錄的台灣網站，不能代表所有台灣網站。每個網站經過 Tor 測 8 次，一般請求 5 次、瀏覽器 3 次，另外從機房的主機直接連線測 2 次當作對照。

    81 個網站裡有 38 個經過 Tor 無法開啟或時好時壞。其中 16 個直接連線正常，其他 22 個直接連線也失敗，無法判斷是否針對 Tor。

## 網站的檢查方式

到 [Tor Project 的網站](https://www.torproject.org/download/)下載 Tor Browser，連上 Tor 之後開啟首頁，再開啟一篇文章。

Tor 的連線從出口節點（讀者連到網站前的最後一站）送出，每次可能是不同的節點，有的會被封鎖，有的不會。按網址列旁的線路圖示可以更換線路，建議至少試三次。

出現下面的畫面時，多半是網站前面的防護服務封鎖了連線：

| 畫面上的文字 | 可能的來源 |
|---|---|
| `Just a moment...` 或 `Attention Required!` | Cloudflare |
| `403 ERROR`、`The request could not be satisfied`、`Request blocked` | AWS 的 CloudFront |
| `Error: Forbidden`、`Your client does not have permission to get URL` | 看起來是 Google Cloud，官方文件沒有列出這個畫面 |
| `One moment, please...` | 主機商或其他防護服務的驗證頁 |

有些畫面會要求讀者驗證是否為真人。驗證頁通常需要 JavaScript，Tor Browser 的安全等級調到最高時會停用 JavaScript，這些讀者無法通過驗證。

用一般瀏覽器也無法開啟時，問題多半出在網站本身，和 Tor 無關。

## 給外包商或主機商的信

網站由別人維護時，可以直接轉寄下面這段文字，把方括號換成自己的資料。

```text
您好：

我們的網站 [網址] 用 Tor Browser 無法開啟，畫面顯示 [畫面上的文字]，
測試時間是 [日期與時間]。

想請您協助確認：

1. 網站前面有沒有防火牆或 CDN，是哪一家的服務
2. 哪一條規則擋下了來自 Tor 的連線，是我們要求的，還是服務的預設
3. 是否可以開放閱讀文章，登入與後台維持現在的防護

設定方式可以參考：https://anoni.net/join/allow-tor-readers/

調整之前請先記下原本的設定，方便需要時改回來。謝謝。
```

## 閱讀與登入的分級

看文章和登入後台的風險不同，可以分開設定。Tor Project 給網站管理者的[說明](https://support.torproject.org/abuse/i-want-to-ban-tor/)也建議先在網站的功能上區分，例如張貼內容只開放給註冊的使用者。

| 功能 | 建議 |
|---|---|
| 首頁、文章、圖片、RSS | 開放，不要求驗證 |
| 站內搜尋 | 開放，限制頻率 |
| 留言、投稿、聯絡表單 | 開放，加上審核或限制頻率 |
| 一般會員的登入與註冊 | 開放，加上驗證與限制頻率 |
| 網站後台 | 可以維持封鎖 |

編輯或記者需要用 Tor 登入後台時，後台不要整個封鎖，改用兩步驟驗證保護帳號。

## 設定方式

下面用 WordPress 的登入頁 `/wp-login.php` 與後台 `/wp-admin` 當例子，其他系統換成自己的路徑。

!!! info "設定的測試範圍"

    Cloudflare 與 nginx 的設定，社群在 2026 年 12 月 14 日實際測試過，Cloudflare 用的是 Pro 方案。AWS 與 Google Cloud 依官方文件整理，沒有實測。

### Cloudflare

先找出封鎖連線的是哪一項功能。在控制台的 Analytics 開啟 Events 分頁，用國家 `Tor` 篩選，從「Service」欄位可以查到處理這次連線的功能。紀錄[保留 31 天](https://developers.cloudflare.com/waf/analytics/security-events/)，可能經過取樣，不一定每一筆都有。

在 Cloudflare 的規則裡，Tor 歸類成一個國家，代碼是 [`T1`](https://developers.cloudflare.com/waf/tools/ip-access-rules/parameters/)。想只在登入頁與後台要求驗證，新增一條自訂規則，動作選 Managed Challenge：

```text
(ip.src.country eq "T1" and
  (http.request.uri.path eq "/wp-login.php" or
   (starts_with(http.request.uri.path, "/wp-admin") and
    http.request.uri.path ne "/wp-admin/admin-ajax.php")))
```

`admin-ajax.php` 要排除，有些佈景主題與外掛在一般頁面也會用到它。

原本就有封鎖 Tor 的規則時，把那一條刪除或停用。規則由別人設定、不方便更改時，在原本的規則前面新增一條動作為 Skip 的規則，勾選略過其餘的自訂規則：

```text
(ip.src.country eq "T1" and
  not http.request.uri.path in {"/wp-login.php" "/wp-comments-post.php"} and
  (not starts_with(http.request.uri.path, "/wp-admin") or
   http.request.uri.path eq "/wp-admin/admin-ajax.php"))
```

加上之後，Tor 讀者可以看文章與圖片，登入頁、後台與送出留言仍然由原本的規則封鎖。想一起開放留言時，移除 `"/wp-comments-post.php"`。

封鎖讀者的是防護等級（Security Level）時，在同一條 Skip 規則裡再勾選 Security Level 與 Browser Integrity Check。測試時把網站調到最嚴格的 Under Attack 模式，加上這條規則之後，Tor 讀者可以直接看文章，登入頁仍然要求驗證。

免費方案的 Bot Fight Mode [不能用 Skip 規則略過](https://developers.cloudflare.com/waf/custom-rules/skip/)。紀錄裡的 Service 顯示 Bot Fight Mode 時，只能關閉這項功能，或改用付費方案的 Super Bot Fight Mode。

### AWS

AWS WAF（AWS 的網站應用程式防火牆）有一組現成的規則 [`AWSManagedRulesAnonymousIpList`](https://docs.aws.amazon.com/waf/latest/developerguide/aws-managed-rule-groups-ip-rep.html)，套用之後預設會封鎖 Tor、代理伺服器與其他匿名來源。

同一組還有 `HostingProviderIPList`，封鎖來自機房的連線。Tor 的出口節點有不少架在機房，只調整前一條，讀者可能仍然無法開啟網站。

做法是替整組規則加上[範圍縮小條件](https://docs.aws.amazon.com/waf/latest/developerguide/waf-rule-scope-down-statements.html)（scope-down statement），只檢查路徑開頭是 `/wp-login.php` 或 `/wp-admin` 的請求，並排除 `/wp-admin/admin-ajax.php`，文章頁就不會經過這組規則。

這個調整也會讓其他匿名來源與機房的連線可以讀文章。正式套用之前，可以先把規則的動作改成 Count，只計數、不封鎖，看幾天的數字再決定。

### Google Cloud

Cloud Armor（Google Cloud 的防火牆服務）的 [Tor 出口節點清單](https://docs.cloud.google.com/armor/docs/threat-intel)要訂閱 Enterprise 才能使用，而且要自行新增規則才會生效。先檢查安全政策裡有沒有這一段：

```text
evaluateThreatIntelligence('iplist-tor-exit-nodes')
```

找到之後，把條件改成只在登入頁與後台生效：

```text
evaluateThreatIntelligence('iplist-tor-exit-nodes') &&
request.path.lower().urlDecode().matches('^/(wp-login|wp-admin)') &&
!request.path.endsWith('/admin-ajax.php')
```

官方文件沒有這兩個條件合併使用的範例。先用[預覽模式](https://docs.cloud.google.com/armor/docs/security-policy-overview)執行，確認紀錄裡的結果符合預期，再正式套用。

### nginx

沒有使用 CDN、直接用 nginx（網站伺服器軟體）的網站，多半是某個封鎖清單把 Tor 的出口節點列入。先檢查 `deny` 設定、`geo` 區塊，以及防火牆與 fail2ban 的清單。

移除之後想保留後台的封鎖，可以用 Tor Project 公開的[出口節點清單](https://check.torproject.org/torbulkexitlist)。先把清單轉成 nginx 的設定格式：

```bash
curl -sf https://check.torproject.org/torbulkexitlist \
  | grep -E '^[0-9.]+$' | sed 's/$/ 1;/' > /etc/nginx/tor-exits.conf
```

接著在 `http` 區塊加上：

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

最後在網站的 `server` 區塊加上一行，用 `nginx -t` 檢查之後重新載入：

```nginx
if ($tor_blocked) { return 403; }
```

出口節點會變動，清單要定期更新。清單目前只列 IPv4 的位址，網站支援 IPv6 時，從 IPv6 連線的出口節點不在清單裡。

!!! warning "nginx 前面有 CDN 時"

    nginx 取得的會是 CDN 的 IP，上面的設定不會生效。要先用 `real_ip_header` 與 `set_real_ip_from` 還原讀者的 IP，或直接在 CDN 設定。

## 有留言區的網站

開放 Tor 之後，網站可能會擔心匿名留言變多、人力不足以管理。Tor Project 的說明沒有寫到留言的審核，這一節是社群的建議。

閱讀與留言可以分開決定。人手不足時先開放閱讀，留言維持原本的限制，Tor 讀者仍然可以看文章。

要一起開放留言時，WordPress 的[討論設定](https://wordpress.org/documentation/article/settings-discussion-screen/)裡有幾個選項可以用，適用於所有留言的人：

- **先審後刊**：每一則都由管理者核准才公開，適合留言量不大的網站
- **留言過的人直接公開**：第一次留言要審核，通過之後同一個 email 的留言不必再審
- **登入才能留言**：只有註冊的使用者可以留言
- **連結數量的上限**：連結太多的留言先保留待審，可以減少夾帶連結的垃圾留言
- **舊文章自動關閉留言**：減少需要管理的頁面

處理騷擾時，建議依留言的內容與帳號判斷，不要只封鎖 IP。很多人共用同一個 Tor 出口節點，封鎖之後，騷擾的人換一條線路就能再留言，使用同一個節點的其他讀者會受影響。

使用 nginx 的網站可以再限制頻率。下面的設定讓所有 Tor 讀者合計每分鐘最多送出 10 則留言，短時間內多送的會被拒絕，其他讀者不受影響：

```nginx
# http 區塊，接在上一節的 geo 之後
map "$is_tor:$request_method:$uri" $tor_comment_key {
    default "";
    "1:POST:/wp-comments-post.php" tor;
}
limit_req_zone $tor_comment_key zone=tor_comments:1m rate=10r/m;

# server 區塊
limit_req zone=tor_comments burst=5 nodelay;
limit_req_status 429;
```

遇到大量騷擾時，可以先暫時關閉 Tor 的留言，文章維持開放。

## 開放後的確認

1. 用 Tor Browser 開啟首頁與文章，換三條以上的線路，都不應該出現驗證頁
2. 開啟登入頁，確認仍然要求驗證或被封鎖
3. 用一般瀏覽器確認網站、登入與留言都正常

之後一個月，每週看一次防火牆的紀錄，比較來自 Tor 的請求有多少送往登入頁、多少是看文章。垃圾留言與登入失敗的次數也和開放之前比較。

出現濫用時，先調整被濫用的那一項功能，例如限制留言或登入，文章維持開放。

## 相關閱讀

- [經 Tor 可以看的台灣新聞網站](docs:tools/taiwan-news-over-tor/)：寫給讀者的清單，列出經過 Tor 可以開啟的網站
- [.onion 服務架設指南](/join/setup-onion-service/)：替網站加上 onion 版本，讀者不必經過出口節點
- [組織網站遇到重大漏洞時的確認與應對](/join/org-website-vulnerability/)：和外包商、主機商確認網站安全的做法
- [加入討論](/join/)：設定時遇到問題，歡迎到社群的頻道詢問
