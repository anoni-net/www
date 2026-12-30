<a id="zh-tw"></a>

# anoni.net

**正體中文** | [English](#en)

`anoni.net` 首頁與社群頁面的原始碼，包含社群介紹、參與方式、專案與自架服務的目錄、活動與社群動態，以及架設節點與服務的指南、觀測資料的讀法這類寫給技術讀者的頁面。由[匿名網路社群 anoni.net](https://anoni.net/) 維護。

## 跟其他 repo 的分工

社群自己寫的內容與程式稱為專案，各自一個 repo，掛在 `anoni.net` 底下的路徑。社群架設、由其他開源專案開發的軟體稱為服務，各自一個子網域。專案與服務的開發說明寫在各自的 repo。

本站與文件站依讀者與內容的性質分工。文件站是個人隱私手冊，寫給剛開始接觸匿名網路與隱私的人，讀者可能還不知道 Tor、.onion 是什麼，整站可以存進裝置離線閱讀。本站展現社群的技術能力，讀者是技術同好、開源與公民科技社群、Tor 上游與合作單位，讀完要知道社群做過什麼、技術能力在哪裡，進而合作或加入。判斷不了一頁該放哪裡時問兩句：讀之前需要先懂 Tor 嗎？是幫助個人保護自己隱私的概念、工具或情境嗎？需要先懂 Tor，或屬於制度介紹、外部文件這類內容，就放本站。

| 網址 | repo |
|---|---|
| `anoni.net/` | 本 repo |
| `anoni.net/docs/` | [`anoni-net/docs`](https://github.com/anoni-net/docs) |
| `anoni.net/news/` | [`anoni-net/news`](https://github.com/anoni-net/news) |

## 狀態

社群頁面在 2026-10 從文件站搬完，導覽列六項都是本站的頁面。文件站部落格裡 2026-10 以前的 31 篇社群文章也搬到了 `updates/`，舊網址由 nginx 轉過來（#42）。2026-10-13 依上面的分工，再把文件站裡寫給技術讀者的 12 頁搬過來：參與 Tor Project、OONI 觀測涵蓋率底下讀懂觀測資料的 4 頁、參與底下架設與營運的 4 份指南，以及校園中繼專題底下的 3 份範本（#56、#61、#62、#63）。同一天文件站取消進階層，進階區與部落格的技術文章搬到新開的[技術文章](#技術文章)，部落格的 4 篇公告搬到 `updates/`。2026-11 文件站改成隱私手冊，「研究報告中譯」的兩份 InterSecLab 譯文搬到新開的[報告與指引中譯](#報告與指引中譯)（#108）。

## 建置

```bash
uv sync
uv run build.py          # 產生 public/clearnet、public/onion 與 public/ipfs
uv run build.py --check  # 產生到暫存目錄並檢查，CI 跑同一個指令
```

不採用現成的靜態網站產生器，`build.py` 讀 Markdown 頁面與資料檔，用 Jinja 模板輸出純 HTML 與一份 CSS，不載入任何框架或外部字型。

| 位置 | 內容 |
|---|---|
| `pages/<語系>/` | 每一頁一個 Markdown 檔，三個語系的檔名要一致，`library/` 底下的章節頁例外 |
| `updates/<語系>/` | 社群動態，一篇一個 Markdown 檔，見下方「社群動態」 |
| `reports/<語系>/` | 觀測季報，見下方「觀測季報」 |
| `data/` | 主題、專案、服務的資料，三個語系寫在同一筆 |
| `site.toml` | 語系、導覽列、三個輸出目標與 onion、IPFS 的網址改寫 |
| `strings.toml` | 模板裡的介面文字 |
| `templates/` | 頁面模板，`_block-*.html.j2` 是可以插進 Markdown 的區塊 |
| `static/` | CSS、logo、PGP 公鑰等原樣複製的檔案 |
| `extra/` | 只有部分目標需要的檔案，例如 clearnet 的 `llms.txt`，在 `site.toml` 指定 |
| `icons/` | 內嵌的 SVG 圖示，來源與授權見該目錄的 README |
| `tools/` | 部署、從文件站搬文章、產生季報、地圖與分享卡的腳本 |

Markdown 裡的連結有三種寫法，建置時依語系展開：

- `/join/`：本站的頁面，加上語系前綴，例如英文版變成 `/en/join/`
- `docs:tools/what-is-tor/`：文件站同語系的頁面
- `news:about/`：新聞導讀同語系的頁面

在 Markdown 裡單獨一行寫 `<!-- topics -->`，建置時換成 `templates/_block-topics.html.j2` 的內容，主題、專案卡片、服務卡片都用這個方式放進頁面。

頁面分兩種頁型。文件頁的右側有「本頁內容」，由 `build.py` 的 `toc()` 從頁面裡帶 id 的 h2 產生，小節少於兩個時不放。社群動態的側欄在目錄下面另外列出三篇其他的動態。首頁與各區的入口頁是目錄頁，整頁排成格狀，名單寫在 `templates/page.html.j2` 的 `index`，新增一個區的入口頁時要加進去，否則會被當成文件頁。版面與配色的規格寫在[品牌素材](https://anoni.net/brand/)的「社群首頁的配色與版面」。

每一頁的 `<head>` 由 `templates/_layout.html.j2` 產生，搜尋引擎與社群平台讀的標籤都在那裡：description、canonical、hreflang（含 x-default，只列真的有翻譯的版本）、og 與 `twitter:card`。結構化資料由 `build.py` 的 `jsonld()` 產生，每頁都有 WebSite 與 Organization，子頁加麵包屑，社群動態是 BlogPosting，季報是 Article，兩個觀測頁的主頁是 Dataset。description 是搜尋結果的摘要，中文寫在 100 字以內、英文 155 個字元以內，超過的部分不會顯示。
sitemap 的 `lastmod` 取自 git 的 commit 日期。頁面看自己的原始檔與嵌入區塊讀的資料（對照表在 `build.py` 的 `BLOCK_SOURCES`）。動態與季報維持發布日期，2026-10 搬遷與全站校稿這類批次修改會讓上百篇的 commit 日期落在同一天，不算內容更新。m6 每小時重建，改用建置時間的話每個網址每小時都算更新過，Google 會整份不採信。首頁與兩個觀測頁帶即時資料，不寫 `lastmod`。淺層 clone（例如 GitHub Actions 的 checkout）看不到完整歷史，這時整份 sitemap 都不寫。


onion 版本在寫檔前把 `https://anoni.net/docs` 這類 clearnet 網址改寫成 onion 位址，對照表在 `site.toml` 的 `[targets.onion.rewrite]`。`--check` 會檢查三個語系的頁面是否一致、站內連結是否找得到檔案，以及 onion 版本有沒有漏改的網址。頁面載入的圖片、影音與指令碼只能來自 anoni.net 的主機，引用其他網站的圖片時檢查不會通過，圖片先放到 assets.anoni.net 再引用。

IPFS 版本給 anoni.net 的 IPFS 鏡像用，整個網站掛在閘道的根目錄，文件站、新聞導讀、mystery 與 ESP32 工坊在組裝時放進同一個根目錄。鏡像是備援，canonical、og、hreflang、結構化資料、sitemap 與 RSS 都指回 `https://anoni.net`。改寫的只有 `<body>` 裡 `href` 與 `src` 的網址，改成根目錄的相對路徑，內文寫出來的網址不動，也不載入流量統計。Gears 與 API 不在鏡像裡，連結維持 clearnet。assets.anoni.net 的圖片改成 `/assets/`，建置時把引用到的檔案列在輸出目錄旁的 `ipfs-assets.txt`，部署腳本照著複製進來。`--check` 會檢查 IPFS 版本的連結都改寫過、canonical 指向 anoni.net。

clearnet 版本載入自架的 Umami 流量統計，設定在 `site.toml` 的 `[targets.clearnet.analytics]`，onion 與 IPFS 版本不載入。送出前的過濾寫在 `templates/_analytics.html.j2`，網址只留 `utm_source`、`utm_medium`、`utm_campaign`、`utm_content` 四個參數，螢幕尺寸捨去到百位，瀏覽器開了 Do Not Track 或 Global Privacy Control 時一筆都不送。自訂事件只送 `build.py` 的 `ANALYTICS_EVENTS` 列出的事件與值，目前沒有。`--check` 只放行結構化資料與這兩支 script，Umami 那支少了 `data-before-send`、`data-domains` 或 `data-do-not-track` 都不會通過。做法跟新聞導讀與文件站相同，2026-12 之前首頁只載入 Umami 本身，查詢字串原樣送出，也不理會 Do Not Track（anoni-net/www#123）。給讀者看的說明在「關於我們」的 `#privacy` 一節（`pages/<語系>/about.md`），改送出的欄位、事件或過濾方式時，三個語系一起更新。

## 社群動態

社群公告寫在 `updates/<語系>/`，一篇一個 Markdown 檔，front matter 要有 `title`、`description` 與 `date`（`YYYY-MM-DD`），網址是 `/updates/YYYY/MM/<檔名>/`，跟文件站部落格的格式一樣。三個語系不強制都有，檔名相同的會互相連成語言切換，沒有對應版本的語系切過去會回到動態列表。

`/updates/` 的列表、首頁的「最新動態」與每個語系的 RSS（`/updates/feed.xml`）都從 `updates/` 產生。文件站部落格裡 2026-10 以前的社群文章已經全部搬過來，見下方「部署」的搬文章說明。

列表上每一則可以帶一個標籤：`新增`（專案或服務上線）、`活動`（活動公告與回顧）、`更新`（工作進度），顏色照品牌素材頁的「公告 tag」。在 front matter 寫 `kind: new`、`event` 或 `update`。社群的觀點、立場與經驗不加標籤，`kind` 不寫。

動態裡可以嵌入觀測季報的圖表，寫成 `<!-- rq-types@2026-q3 -->`，`@` 前面是季報的區塊名稱（`REPORT_BLOCKS`），後面是季度，圖表與那一期季報頁上的同一張一樣，從 `data/reports/<季度>.json` 畫出來。名稱或季度不存在時建置會停下來。

寫給技術讀者的分析與翻譯導讀放在下方的「技術文章」。文件站的部落格在 2026-12 下架，剩下的翻譯與分析搬到技術文章，網路政變重譯的說明併進導讀頁，文件站自己的兩篇更新回顧搬到 `updates/`。

## 技術文章

`/articles/` 放寫給技術讀者的原理說明、社群自己的量測分析，以及上游專案技術文章的導讀。2026-10-13 文件站取消「進階」這一層，進階區的三頁與部落格裡需要先懂 Tor、密碼學或網路量測才讀得懂的文章搬到這裡。

每一篇是 `pages/<語系>/articles/<slug>.md`，跟一般頁面一樣三個語系都要有。front matter 除了 `title`、`description`，還要寫 `date`（`YYYY-MM-DD`，原文或首次發表的日期），頁面在標題下顯示日期，結構化資料是 Article。列表頁 `pages/<語系>/articles.md` 用 `<!-- articles -->` 放進由新到舊的清單，依年份分組，清單由 `build.py` 的 `articles_for()` 掃目錄產生，新增文章不必改列表頁。首頁的「技術文章」一節用 `<!-- latest-articles -->` 列出最新三篇，連到列表頁，導覽列沒有這一區的入口。

首頁的「新聞導讀」一節用 `<!-- latest-news -->` 列出新聞導讀最新的三篇，建置時由 `latest.py` 讀新聞導讀各語系的 RSS，一小時內的建置用快取，讀不到時只留連到新聞導讀的連結。專案卡片只放一句介紹，不列最新文章，其他專案的網站沒有 RSS，列了會讓卡片的高度不一致（anoni-net/www#147 先放在卡片裡，隔天移出來）。

文件站的圖表用 Vega-Lite 在瀏覽器裡畫，本站不載入 JavaScript，搬過來的圖表先在本機用 headless Chrome 算成 PNG，上傳到 assets.anoni.net 的 `www/articles/`，文章裡用圖片引用。

## 報告與指引中譯

`/library/` 收社群翻譯成正體中文的外部長篇文件，包含研究報告與標準機構的指引，每份都附上原文連結、翻譯說明與編輯立場聲明（anoni-net/www#108）。跟其他兩區的分工是：`/projects/reports/` 是社群自己的觀測季報，`/articles/` 是單篇、三個語系齊全的技術文章，`/library/` 是多章節的外部文件全文，譯文只有正體中文。2026-11 文件站改成隱私手冊，原本的「研究報告中譯」（InterSecLab 的網路政變與 MADLink）搬到這裡，舊網址由文件站的 `redirect_maps` 與 `tools/docs_moved.toml` 產生的 nginx 對照表轉過來。

一份文件放成三種頁面：

| 檔案 | 網址 | 語系 |
|---|---|---|
| `pages/<語系>/library.md` | `/library/` | 三個語系，`<!-- library -->` 由 `build.py` 的 `library_for()` 列出各份文件 |
| `pages/<語系>/library/<文件>.md` | `/library/<文件>/` | 三個語系。正體中文是譯文的導讀頁，簡體中文與英文寫摘要，連到原文與正體中文譯文 |
| `pages/zh-TW/library/<文件>/<章節>.md` | `/library/<文件>/<章節>/` | 只有正體中文 |

導讀頁的 front matter 除了 `title`、`description`，還要寫 `date`（譯文首次發布的日期，列表依它排序，結構化資料是 Article）與 `source`（原文的發布者，列表上顯示）。正體中文的導讀頁另外用 `chapters` 依序列出章節頁的檔名，章節頁底下的上一章、下一章照這個順序，第一章往前與最後一章往後回到導讀頁。`--check` 會比對 `chapters` 跟目錄裡的章節頁，少列或多列都不會通過。章節頁的檔名用 `chapter-<N>`，附錄之類不在章節編號裡的用描述性的名稱（例如 `appendix-a`），順序一律以 `chapters` 為準。

`--check` 要求每一頁三個語系都有，`library/<文件>/` 底下的章節頁例外，簡體中文與英文不產生這些頁面，語言切換回到該語系的導讀頁，hreflang 與 sitemap 只列正體中文。簡體中文與英文的頁面要連到章節頁時寫 `zh-tw:/library/<文件>/<章節>/`，建置時不加語系前綴，直接寫 `/library/...` 會被加上目前語系的前綴而連到不存在的頁面。章節頁的 `<title>` 與預覽卡片帶上文件的標題，導讀頁標題太長時可以在 front matter 寫 `short_title` 給章節頁用。

譯文用的 admonition、`<figure markdown="span">`、註腳、縮寫定義（`*[WMS]: ...`）與標題錨點（`{ #錨點 }`）都跟文件站的設定相同，可以直接使用。原文的圖片先放到 assets.anoni.net 的 `www/library/<文件>/` 再引用（網路政變的圖在更早的 `the-internet-coup/`），建置檢查會擋下其他網站的圖片。

## 部署

在 m6 上建置，不經過 GitHub Actions。m6 的 systemd timer 每 5 分鐘執行一次 [`tools/deploy-m6.sh`](./tools/deploy-m6.sh)（複製到 `/opt/sitebuild/www-deploy.sh`），合併進 `main` 之後幾分鐘內上線。建置會執行 repo 與相依套件的程式碼，所以用專門的帳號 `sitebuild`（沒有 sudo 與 docker），能寫入的目錄與能連的網路限制在 `tools/systemd/` 的單元裡。

| m6 上的位置 | 內容 |
|---|---|
| `/srv/anoni-net-www/repo` | 本 repo 的 clone，只拉 `main` |
| `/srv/anoni-net-www/releases/<commit>-<小時>` | 每個 commit 每小時建置一份，保留最近六份 |
| `/srv/anoni-net-www/current` | symlink，指向線上的那一份 |
| `/srv/anoni-net-www/deploy.log` | 每次發布與失敗的紀錄 |

部署腳本與單元不會自動更新，改了之後在 m6 上重新安裝：

```bash
sudo install -m 755 tools/deploy-m6.sh /opt/sitebuild/www-deploy.sh
sudo install -m 644 tools/systemd/* /etc/systemd/system/
sudo systemctl daemon-reload && sudo systemctl enable --now anoni-pulse-build.socket anoni-www-deploy.timer
```

同一個 commit 每小時也重建一次，給 Tor 中繼節點觀測頁更新資料，見下方「Tor 中繼節點觀測」。腳本先執行 `--check`，通過之後建置到新的目錄，最後才切換 `current`，建置失敗時線上維持原本的版本。nginx 的 `anoni.net` 與根 onion 位址都讀 `current`（IPFS 鏡像的組裝讀 `current/ipfs`），設定在 m6 的 `/etc/nginx/conf.d/anoninet.conf`，`error_page 404` 指到根目錄的 `404.html`。

頁面引用 `static/` 底下的樣式時用模板的 `asset()`，網址後面接檔案內容的雜湊（`/css/site.css?v=<雜湊>`），跟新聞導讀的做法一樣。樣式改了網址就跟著變，瀏覽器與 Cloudflare 會抓新的檔案，部署後不必為了樣式清快取。2026-10-13 以前是固定的 `/css/site.css`，清了 Cloudflare 的快取，讀者的瀏覽器仍會用舊樣式最多 4 小時。

從文件站搬過來的頁面記在 [`tools/docs_moved.toml`](./tools/docs_moved.toml)，搬內容、產生舊網址的轉址對照表都讀這一份：

```bash
uv run tools/import_from_docs.py --import about/governance  # 把文件站的原始檔轉成 pages/ 底下的頁面
uv run tools/import_from_docs.py --nginx                    # 重新產生 tools/nginx-docs-moved.conf
```

部落格文章也可以登記在 `docs_moved.toml`（`docs = "blog/posts/<檔名>"`），舊網址從文章 front matter 的日期與 slug 組出來，轉換時把 H1 放進 `title`、保留 `date`，搬到技術文章用的就是這個方式。轉換工具讀的是文件站 clone 的 `origin/main`，站內連結依目標改寫：搬過來的頁面改成本站網址，其他的改成 `docs:` 簡寫，部落格文章從 front matter 組出網址。轉完會拿每個 `docs:` 連結比對文件站的網址合約，找不到或只是轉址都會印警告。卡片格線這類文件站特有的版面元件要手動改寫。

轉換只處理機械性的部分，內容要照[寫作風格規範](https://anoni.net/join/writing-style/)逐句校稿，三個語系各照各的規則，工具每次搬完都會印出這個提醒。搬過來的多半是較早寫的頁面，linter 抓不到的口語、結論句加說明、動詞開頭的小標都要人工改。2026-10-13 搬 `/join/tor-project/` 時漏了這一步，上線前才整頁重寫（#56）。

文件站部落格的社群文章在 2026-10-11 全部搬到 `/updates/`（#42）。搬的方式是在 `tools/docs_updates.toml` 的 `moved` 加上檔名，再執行 `--import-post`：標題取 H1、日期只取發布日、依名單的組別帶上 `kind`，文件站 repo 裡的圖片上傳到 assets.anoni.net 的 `updates/`，上傳目的地放在環境變數 `WWW_UPDATES_RSYNC`。分享圖不搬，改用 `tools/make_og_cards.py` 產生。`--nginx` 讀 `moved` 產生文章舊網址的 301，文件站已經刪掉的文章改讀刪除前的版本，所以 `moved` 不能拿掉，拿掉的話轉址也會跟著消失。

```bash
WWW_UPDATES_RSYNC=<主機>:<目錄> uv run tools/import_from_docs.py --import-post move-to-anoni-net.md
uv run tools/import_from_docs.py --nginx
```

舊網址在 m6 的 nginx 用 301 轉過來，clearnet 與 onion 各一份 `map`，把產生的對照表複製到 `/etc/nginx/conf.d/anoni-docs-moved.conf` 再 reload。順序是新頁面先上線，再套轉址，最後在文件站刪原始檔、補 `redirect_maps`。

要退回上一版，先用 `sudo -u sitebuild touch /srv/anoni-net-www/hold` 暫停自動發布，再以同一個帳號把 `current` 改指到 `releases/` 底下較舊的那一份。修好之後刪掉 `hold`，下一輪就會發布 `main` 的最新版。

## 預覽卡片

分享到社群平台時的預覽圖（og:image），每一頁三個語系各一張，寫著區塊、頁面標題、導言與網址。兩個觀測頁與各地區的子頁加上觀測地區地圖，標出那一頁的地區。地圖只畫亞洲，德國、荷蘭、美國的子頁不放地圖。

卡片不進版控。[`tools/make_og_cards.py`](./tools/make_og_cards.py) 用 `templates/og-card.html.j2` 截圖，上傳到 assets.anoni.net 的 `www/og/`，網址寫進 `og_cards.toml`。建置時每一頁從卡片上的文字、模板與 logo 算出檔名的雜湊（規則在 [`og_cards.py`](./og_cards.py) 開頭），跟登記表一致才用，還沒產生或內容改過時用根目錄的 `og.png`，所以 m6 建置不需要瀏覽器。front matter 寫了 `og_image` 的頁面用指定的圖。

新增頁面、改了標題或導言之後，在合併前執行一次，把更新過的 `og_cards.toml` 跟內容放在同一個 PR：

```bash
uv run --with playwright tools/make_og_cards.py --dry-run  # 只產圖，.cache/og-cards/preview.html 排在一起看
WWW_OG_RSYNC=<主機>:<目錄> uv run --with playwright tools/make_og_cards.py
```

上傳目的地只放在環境變數，不寫進公開的 repo。`build.py --check` 會提示有幾頁的卡片缺少或過期，但不算失敗，GitHub 上的 CI 不能上傳圖片。改了模板，所有卡片的雜湊都會換，要整批重新產生，再到圖片主機刪掉登記表裡已經沒有的舊檔。

## Tor 中繼節點觀測

`/projects/pulse/` 是 [Pulse](https://github.com/anoni-net/pulse) 的觀測頁，原本是文件站的「Tor Relays 觀測點」。頁面的文字在 `pages/<語系>/projects/pulse.md`，`<!-- pulse -->` 的位置放儀表板，國家清單與圖表上的文字在 `data/pulse.toml`。第一個國家是主頁，其他國家各一頁 `/projects/pulse/<代碼>/`，由同一份 Markdown 產生。

建置時 [`pulse.py`](./pulse.py) 從 Pulse 的 `/api/summary` 讀每個國家的資料，圖表畫成內嵌的 SVG，頁面不需要 JavaScript，onion 版也不會連到 clearnet。每個長條與資料點都帶 `<title>`，滑鼠停在上面會顯示數值。顏色只用 cyan 的五個深淺，CSS 在 `site.css` 的 `.pulse` 一段。長條、折線與地圖在載入時有一段出場動畫，同樣只用 CSS，系統設定要求減少動態效果時不播放。頁尾的各地區比較是小倍數圖，所有地區共用同一個刻度，中繼數以各地區第一天為 100，涵蓋率直接用百分比，刻度範圍寫在格子下方。

| 環境變數 | 用途 |
|---|---|
| `PULSE_API` | API 的位址，預設 `https://anoni.net/api`。m6 的部署腳本設成 `http://127.0.0.2:8899/api`，由 `tools/systemd/anoni-pulse-build.socket` 轉到本機的 API |
| `WWW_OFFLINE` | 設了就不讀任何外部資料（Pulse、Tor Metrics、OONI、APNIC、RIPE），只用 `.cache/` 裡現有的，沒有就當作讀不到。GitHub 上的 CI 用這個模式，幾秒就完成檢查 |

讀到的資料寫進 `.cache/pulse/`，十分鐘內的建置直接用快取，部署腳本先 `--check` 再建置，同一輪只讀一次 API。API 沒有回應時退回舊的快取，頁面標示資料是快取。連快取都沒有時頁面顯示提示，建置照樣成功。GitHub 上的 CI 設了 `WWW_OFFLINE`，不連外部資料，直接走這條路，外部的 API 再慢也不影響檢查的時間。

在本機預覽時讀的是公開的 API，回應經過 Cloudflare 的快取，Pulse 剛改過端點時可能讀到舊的回應，清掉 `/api/summary?country=<代碼>&days=60` 的快取即可。

「使用與貢獻」一段另外讀 [Tor Metrics](https://metrics.torproject.org/) 的使用者估計（[`tor_users.py`](./tor_users.py)），每個國家兩份 CSV（直接連線、透過橋接），加上全球兩份當分母，寫進 `.cache/tor-users/`。Tor Metrics 每天更新一次、晚兩三天，所以快取 12 小時，十五國重讀一輪約 30 秒。讀不到時退回快取，連快取都沒有就不畫那一段。中繼占全網路的權重來自 `/api/summary` 的 `weight`，Pulse 2026-10 起才收集，更早的日子是空的。

國家清單要跟 Pulse 的 `backend/countries.py` 一致。新增國家時先部署 Pulse，再改 `data/pulse.toml`，順序反過來的話 `/api/summary` 對新國家回 422，那幾頁會顯示資料暫時無法取得。

共用的圖表函式在 [`charts.py`](./charts.py)，下一節的 OONI 觀測涵蓋率頁也用同一套。

圖表的名稱寫在圖說（`figcaption`），替代文字（`aria-label`）由 `charts.py` 的 `describe()` 從資料算出起訖日期與每個系列的起點、最新值、最低與最高，文字在 `data/charts.toml`。`figure` 裡的表格各有一個只給螢幕閱讀器讀的 `<caption>`。`build.py --check` 會擋下沒有替代文字的圖片、跟圖說相同或只有圖號的替代文字，以及 `figure` 裡沒有 `<caption>` 的表格。

子頁「台灣的 Tor 使用者數」（`/projects/pulse/tor-users/`）是寫給記者與研究者引用的分析，正文的數字都標了查核日期。頁上的三張圖跟觀測頁不同，不在建置時重抓，長期曲線讀 `data/tor-users/tw-relay.csv` 的快照，兩張地區比較讀 `data/tor-users.toml`，Markdown 裡寫 `<!-- tu-trend -->`、`<!-- tu-growth -->`、`<!-- tu-density -->`。改寫正文的數字時，快照與設定檔一起更新。

兩個觀測頁的頁首與社群動態文章裡的 `<!-- region-map -->` 放一張觀測地區地圖（[`region_map.py`](./region_map.py)），觀測地區用主色、參照地區用淺色，點下去開那個地區的頁面。國界資料在 `data/region-map.json`，由 `tools/make_region_map.py` 從 [Natural Earth](https://www.naturalearthdata.com/) 的 1:50m 國界（公有領域）產生，只留亞洲那一塊、簡化到一個像素，約 25 KB。國界很少變動，資料改了才需要重新執行，產出的 JSON 進版控，建置時不連網路。香港、澳門、新加坡小到看不見，畫成圓點。

兩個觀測頁的地圖另外依數值分五級上色，Tor 中繼節點觀測看運作中的中繼數，OONI 觀測涵蓋率看涵蓋的使用者比例，分界寫在各自設定檔的 `map_steps`。分級上色時，目前這一頁的地區改用外框標出，參照地區改用斜線。

季報開頭也放一張，數字檔的 `countries`（該期比較的地區）用主色，目前觀測、但該期還沒比較的地區用淺色。讀者看得到完整的觀測範圍，也分得出季報的數字涵蓋哪些地區。舊季報的數字不會因為新增地區而改變。每一期季報另有一組分享圖與電子報 banner，由 `tools/make_report_images.py <季度>` 產生並上傳到 assets.anoni.net 的 `reports/`（圖不進版控，用法寫在工具開頭），季報頁與那一期的社群動態在 front matter 用 `og_image` 寫完整網址，其他頁面用下方「預覽卡片」自動產生的卡片。

文章與電子報需要其他範圍的地圖時，用 `tools/make_marker_map.py`。每張地圖一個設定檔，放在 `tools/maps/`，寫經緯度範圍、要上色的國家與編號的位置，國界資料與投影跟觀測地區地圖相同。地圖只放編號，地名寫在圖說，一張 SVG 三個語系共用，顏色用 `prefers-color-scheme` 切換深色模式。電子報不能用 SVG，加 `--png` 另外截成淺色與深色兩張 PNG。圖不進版控，上傳目的地放在環境變數 `WWW_MAP_RSYNC`，用法寫在工具開頭。兩組國家預設是主色較深、另一種色調較淺，設定檔可以用 `[colors]` 改成其他色值，各寫淺色與深色模式的一組。目前的設定檔有〈Geedge 外洩一年後的研究回顧〉的部署地點地圖，以及 FATF 系列〈FATF，制定防制洗錢國際標準的組織〉的灰名單與黑名單地圖（`fatf-lists-2026-10.toml`，黑名單比灰名單嚴重，用 `[colors]` 改成最醒目的一階，名單有異動時要重新產生）。

有順序的分級（例如評分高低）用 `[[classes]]`，每一級寫國碼、淺色與深色模式的色值，依序對應 `c1`、`c2`……。小到看不見的島國用 `dots` 畫成同色的圓點，`dots` 要寫在 `[[classes]]` 之前，TOML 表格之後的鍵都屬於那個表格。`wrap = true` 讓地圖以太平洋為中心，整個環都在西半球的多邊形加 360 度，跨本初子午線的國家維持原樣。〈台灣洗錢防制的起源與監理現況〉的 APG 成員評分地圖（`fatf-apg-ratings.toml`）用了這三項。

## OONI 觀測涵蓋率

`/projects/asn-coverage/` 對照 OONI 的測量數與各 ASN 的使用者人數，看測量涵蓋多少使用者、集中在哪些網路、哪些網路還沒有測量，原本只有文件站一篇 2023 年的分析（ASN 自治網路觀測資料分析）。頁面的文字在 `pages/<語系>/projects/asn-coverage.md`，`<!-- asn-coverage -->` 的位置放儀表板，地區清單與圖表上的文字在 `data/asn-coverage.toml`，分頁方式跟 Tor 中繼節點觀測相同。

建置時 [`asn_coverage.py`](./asn_coverage.py) 讀三個公開來源，寫進 `.cache/asn-coverage/`：

| 來源 | 內容 | 快取 |
|---|---|---|
| [OONI 彙總 API](https://api.ooni.io/) | 各 ASN 每天的測量數，分成正常、異常、確認封鎖、測量失敗 | 6 小時 |
| [APNIC 的 ASN 使用者估計](https://stats.labs.apnic.net/aspop/) | 各 ASN 的使用者人數與名稱，APNIC 每週更新 | 7 天 |
| [RIPE NCC 的 ASN 名稱表](https://ftp.ripe.net/ripe/asnames/asn.txt) | 不在 APNIC 估計裡的網路名稱，例如學術網路 | 7 天 |
| OONI 彙總 API，`axis_x=probe_cc` | Signal、WhatsApp、Telegram 測試在各國最近 30 天的結果，一個 App 一次查完所有國家 | 6 小時 |

部署在 m6 時每小時重建一次，OONI 每六小時才真的重讀，十二個地區約 25 秒（本機實測），APNIC 與 RIPE 每週重讀一次。讀取失敗的處理跟 Pulse 相同，退回快取並標示。APNIC 的資料允許註明出處後再利用，頁面的「資料的計算方式」寫了來源。

穩定涵蓋率只算最近 30 天裡至少 15 天有測量的網路，跟「有一筆就算」的涵蓋率並排，看使用者有多少在只有零星測量的網路上，門檻是 `asn_coverage.py` 的 `STABLE_DAYS`。通訊 App 的比較表除了有頁面的地區，另外列 `data/asn-coverage.toml` 的 `[[apps.regions]]`，那些地區有封鎖紀錄，可以拿來對照。Messenger 的測試在沒有封鎖紀錄的地區也常有一成以上的異常，所以不列。

需要網路類型（行動、寬頻）或封鎖方式的細節時，用 [ASN Coverage](https://github.com/anoni-net/asn-coverage) 下載原始測量分析，彙總 API 沒有這兩項。

## 觀測季報

`/projects/reports/` 每季整理一次 Tor 中繼節點與 OONI 觀測涵蓋率，兩個觀測頁顯示最近 60 天，季報把當季的數字定格下來，加上社群的解讀。每一期的本文在 `reports/<語系>/<季度>.md`（例如 `reports/zh-TW/2026-q3.md`），三個語系都要有，缺一個 `build.py --check` 就不會通過。列表頁是 `pages/<語系>/projects/reports.md`。

圖表與表格用 `<!-- rq-名稱 -->` 放進本文，名稱對應 `templates/_report.html.j2` 的 macro，整理數字的程式在 [`reports.py`](./reports.py)，圖表上的文字在 `data/reports.toml`。數字來自 `data/reports/<季度>.json`，進版控之後就是那一季定格的數字，之後重建網站也不會變。文末的名詞說明寫在 `data/reports.toml` 的 `[[glossary]]`，用 `<!-- rq-glossary -->` 放進本文，每一期共用，新增欄位或改算法時一起更新。

每季產生一次數字檔，步驟寫在 [`tools/quarterly_report.py`](./tools/quarterly_report.py) 的開頭：

1. 在 m6 上對 Pulse 的資料庫執行 `tools/quarterly_pulse.sql`（唯讀），比對季初與季末的中繼名單與 ASN 分布。Pulse 的 API 目前沒有這兩項
2. 執行 `tools/quarterly_report.py <季度> --pulse-extra <上一步的輸出>`，抓 Pulse 的每日總數與版本、OONI 的彙總、APNIC 的使用者估計與 RIPE 的 ASN 名稱，合併成數字檔

APNIC 的估計可以查過去任一天的版本（每一份用 60 天的樣本），每一期用本季與上一季季末那一天的估計，日期記在數字檔裡。季末之前先行產生數字檔時，查詢的日期還沒到，工具會先用最新的一份並印出提醒。第一期（2026 Q3）兩季都用 2026-10-08 那一份。網路類型（行動、固網與有線寬頻、學術）的人工標記在 `data/reports/asn-types.toml`。

電子報的版本用 [`tools/report_email.py`](./tools/report_email.py) 產生，從同一份數字檔輸出幾張圖表的 HTML 與純文字，貼進 mail-mass 的信件模板。信件程式大多不顯示 SVG，遠端圖片又會回傳開信紀錄，所以信裡的圖表用表格與底色畫（`templates/_report_email.html.j2`），純文字版用 `█` 字元畫長條。

## 示意圖

關於頁的社群全貌、關注地區與時間軸由 [`diagrams.py`](./diagrams.py) 在建置時產生，Markdown 裡寫 `<!-- diagram-community -->`、`<!-- diagram-regions -->`、`<!-- diagram-history -->`。圖上的文字三個語系都在 `data/diagrams.toml`，改內容不必動程式。跟觀測頁的圖表一樣是內嵌的 SVG，頁面不需要 JavaScript，顏色用 CSS class，深色模式跟著換。

SVG 的畫布照手機的寬度設計，約 360 單位寬，桌機用 `max-width` 限制放大的倍數。SVG 的文字不會自動換行，`diagrams.py` 依字數估算寬度自行斷行，各行長度盡量平均。時間軸的文字比較多，改用 HTML 的有序清單，文字照常換行，讀屏軟體也讀得到順序。時間軸連到的社群動態要三個語系都有，缺語系的改連主題頁，建置時會檢查。事件多的時間軸可以依時期分組，外層用 `<div class="tl-phases">`，每一期是一個 `<details class="tl-phase">`，`<summary>` 裡放年份（`.tl-span`）、時期名稱（`.tl-name`）與一句摘要（`.tl-sum`），展開後才是原本的 `ol.tl`。收合時讀者先看到幾個時期的摘要，FATF 系列〈台灣洗錢防制的起源與監理現況〉的時間軸就是這樣排。

依序進行的步驟用 `ol.flow` 寫在 Markdown 裡，每一步是編號圓點、名稱、說明與結果，最後一步加上 `ok` class 用實心圓點，樣式在 `site.css` 的「步驟流程」一段。手機上結果排在說明下方，桌機靠右對齊。第一個用在 [OONI 的封鎖判定方式](https://anoni.net/projects/asn-coverage/ooni-blocking-determination/)，取代文件站搬過來的 SVG 流程圖，深色模式也跟著換色。

## 匿名支付主題的 FATF 系列

`/join/payments-research/fatf/` 是匿名支付主題底下介紹 FATF 的系列，第 2 篇〈FATF，制定防制洗錢國際標準的組織〉的圖由 [`fatf.py`](./fatf.py) 在建置時畫成內嵌的 SVG，Markdown 寫 `<!-- fatf-grey -->`、`<!-- fatf-share -->`、`<!-- fatf-ratings -->`、`<!-- fatf-groups -->`、`<!-- fatf-imf -->`。圖上的文字三個語系都在 `data/fatf.toml`，IMF 論文的數字也在那裡。全球體系與台灣位置的組織圖（`<!-- fatf-org -->`）用 HTML 排，文字可以換行，讀屏軟體照順序讀得到層級。9 個區域組織依字母排列，APG 放在第 7 個，三欄排列時落在最後一列的第一格，往下連到 APG 成員的短線才會接在它下方。第 1 篇〈台灣洗錢防制的起源與監理現況〉（`/join/payments-research/fatf/taiwan/`）的圖也在 `fatf.py`，Markdown 寫 `<!-- tw-str -->`、`<!-- tw-alert -->`。兆豐案的示意圖 `<!-- tw-mega -->` 用 HTML 排（`mega_flow`），文字在 `data/fatf.toml` 的 `[taiwan.mega]`，桌機三欄、手機一欄。虛擬通貨業者的申報件數 `<!-- tw-va -->` 留給第 3 篇使用，資料是 `data/fatf/tw-str.csv`（調查局年報的可疑交易報告件數）與 `data/fatf/tw-alert.csv`（金管會的警示帳戶季統計）。

資料在 `data/fatf/`：`income-groups.csv` 是 2018/02 到 2026/10 每次全體大會的灰名單依世界銀行所得分組的國家數，`ratings.csv` 是以 2013 年評鑑方法完成的相互評鑑，每個司法管轄區達到實質或高度有效的項數。fatf-gafi.org 擋下自動下載，灰名單改用法務部調查局、美國 FinCEN 與紐西蘭內政部轉載的聲明。FATF 每年 2 月、6 月、10 月開會。名單有異動時更新 CSV，正文的數字一起改。`build.py --check` 會檢查各分組加總是否等於當次的國家數。

所得分組是有順序的類別，顏色用同一個 cyan 由深到淺。淺色模式用 900、800、600、400，深色模式另選 100、300、600、800，兩組都過了色階的明度單調、相鄰差距與淺端對底色的檢查。未分類用灰色斜線，斜線的 `<pattern>` 放在獨立的零尺寸 SVG，桌機與手機兩張圖共用。時間軸的兩張圖與 IMF 的圖在手機上換成較高的版本（`.fi-narrow`），在 560px 的斷點切換，文字不會被拉長。台灣篇的可疑交易報告與警示帳戶兩張圖類別多、橫軸文字長，手機版改成一列一根的橫向長條（`simple_hbars`），年份不會疊在一起。

## 分類

站上的內容分成專案、服務、主題三類，判斷的依據是誰開發的。

| 分類 | 定義 | 例子 | 頁面 | 資料 |
|---|---|---|---|---|
| 專案 | 社群自己寫的內容或程式，有自己的路線圖與貢獻者 | docs、news、Gears、Vessel、mystery、ESP32 工坊、onionoo-mcp、Pulse、ASN Coverage | `/projects/` | `data/projects.toml` |
| 服務 | 其他開源專案開發的軟體，社群負責架設與維運 | Matrix、CryptPad、Etherpad、SearXNG、Send、Formbricks | `/services/` | `data/services.toml` |
| 主題 | 年度的工作方向，讀者可以認領、加入，不是成品 | 2026 年的個人隱私指引、Tor Relay 校園建立、匿名支付 | `/join/` | `data/topics.toml` |

兩類都說得通時，照開發者判斷。onionoo-mcp 是社群寫的程式，也架設成公開服務，歸在專案。之後新架設的開源軟體歸服務，社群新寫的工具歸專案。

本站只放專案的卡片與一句介紹，連到專案自己的關於頁，詳細介紹寫在專案的 repo。同一份介紹放兩處，改的時候容易漏掉一邊。

### 名稱與代號

三個觀測工具對讀者用正式名稱，跟頁面標題、專案列表一致。代號是 repo、API 與程式裡的名字，只在提到程式本身時使用，第一次出現寫成「正式名稱（代號）」。文件站、本站、各 repo 的 README 與 GitHub 說明都照這張表。

| 代號 | repo | 正體 | 簡體 | 英文 | 頁面 |
|---|---|---|---|---|---|
| Pulse | `anoni-net/pulse` | Tor 中繼節點觀測 | Tor 中继节点观测 | Tor Relay Watch | `/projects/pulse/` |
| ASN Coverage | `anoni-net/asn-coverage` | OONI 觀測涵蓋率 | OONI 观测覆盖率 | OONI Coverage | `/projects/asn-coverage/` |
| onionoo MCP | `anoni-net/onionoo-fastapi` | AI 助理的 Tor 節點查詢 | AI 助手的 Tor 节点查询 | Tor relay lookup for AI assistants | `/projects/onionoo-mcp/` |

舊的名稱「Tor Relays 觀測點」、「Tor relay watcher」、「ASN 涵蓋分析工具」不再使用。部落格文章的標題與內文保留發布當時的寫法，只有指到觀測頁的連結文字改成正式名稱。

### 圖示的分類色

列表與卡片前面的圓形圖示，圖示圈的顏色代表這一項屬於哪一類工作，共八類：`privacy`（個人隱私）、`relay`（Tor 與中繼）、`payments`（匿名支付）、`observe`（網路觀測）、`content`（內容與寫作）、`dev`（開發與技術）、`secure`（機敏與安全）、`community`（社群與治理）。色值與每一類的例子寫在[品牌素材](https://anoni.net/brand/)的「圖示的分類色」，CSS 變數是 `static/css/site.css` 的 `--cat-*`。

`topics.toml`、`projects.toml` 與 `services.toml` 用 `cat` 欄位指定，Markdown 裡手寫的列表在圖示加上 `class="ic cat-relay"`，或在整個 `<ul class="rows">` 加上 class。新增一列時挑一類，不屬於任何一類的不加，維持中性灰。

## 寫作規則

[寫作風格規範](https://anoni.net/join/writing-style/)是本站的一頁，原始檔在 `pages/<語系>/join/writing-style.md`。社群首頁、文件站、新聞導讀與各 repo 的說明文件共用這一份。可以機器判斷的規則寫在 `anoni-net/docs` 的 `tools/docs_style_lint.py`，改規則時兩邊一起改。

PR 改到 `pages/` 或 `updates/` 的 Markdown 時，`style-lint` 這支 CI 會取用文件站 main 上的 linter，只掃變更的檔案。error 會擋下 PR，warn 只標註。標題與 description 寫在 front matter，linter 本身跳過那一段，由 `tools/front_matter_text.py` 抽出這次改到的欄位再掃。標題的冒號句構只報作者動過的行，改標題會換掉錨點，既有的冒號標題留到動到那一行時再改。本機的執行方式寫在寫作風格規範的「套用範圍」。

## 授權

程式碼與頁面內容分開授權：

| 授權 | 涵蓋 |
|---|---|
| [MIT](./LICENSE-code) | `build.py`、`site.toml`、`pyproject.toml`、`templates/`、`static/css/`、`tools/`、`.github/` |
| 各圖示套件的授權 | `icons/`，來源與授權見 [`icons/README.md`](./icons/README.md) |
| [CC-BY 4.0](./LICENSE) | 其餘檔案，包含 `pages/`、`updates/`、`data/`、`strings.toml` 這些頁面上讀得到的文字，以及 `static/` 底下的 logo、favicon 與預覽圖 |

logo、wordmark 與色票的使用方式寫在本站的[品牌素材](https://anoni.net/brand/)（`pages/<語系>/brand.md`），下載用的 SVG 放在 `static/brand/`。文件站的 header 與 favicon 用的是同一批檔案，要換 logo 時兩邊一起換。

---

<a id="en"></a>

# anoni.net

[正體中文](#zh-tw) | **English**

Source for the `anoni.net` home page and community pages: who we are, how to take part, the directory of projects and self-hosted services, events and community updates, plus pages written for technical readers, such as guides to running nodes and services and to reading measurement data. It is maintained by [anoni.net](https://anoni.net/), a community based in Taiwan.

## Division of work with the other repositories

Content and code written by the community are called projects. Each has its own repository and is served from a path under `anoni.net`. Software developed by other open-source projects and run by the community is called a service, and each service has its own subdomain. Projects and services document their development in their own repositories.

This site and the docs site divide the work by reader and by kind of content. The docs site is a personal privacy handbook for people just starting out with anonymity networks and privacy, who may not yet know what Tor or .onion is, and the whole site can be saved for offline reading. This site shows the community's technical work, for technical peers, the open-source and civic-tech communities, Tor upstream and partner organisations, who should come away knowing what the community has built and where its skills lie, and then work with us or join. When you cannot tell where a page belongs, ask two questions. Does a reader need to understand Tor first? Is it a concept, tool or situation that helps individuals protect their own privacy? Pages that need Tor knowledge first, explain institutions or carry outside documents belong here.

| URL | Repository |
|---|---|
| `anoni.net/` | This repository |
| `anoni.net/docs/` | [`anoni-net/docs`](https://github.com/anoni-net/docs) |
| `anoni.net/news/` | [`anoni-net/news`](https://github.com/anoni-net/news) |

## Status

The community pages finished moving over from the docs site in 2026-10, and all six items in the navigation bar now point to pages on this site. The 31 community posts published on the docs site's blog before 2026-10 have moved to `updates/` as well, with nginx redirecting their old addresses (#42). On 2026-10-13, following the division above, 12 more pages written for technical readers moved over from the docs site: Contributing to the Tor Project, the four pages on reading measurement data under OONI Coverage, the four setup guides under Take part, and the three campus relay templates under the campus track (#56, #61, #62, #63). The same day the docs site dropped its Advanced section: the Advanced pages and the blog's technical posts moved to the new [Articles](#articles) section, and four blog announcements moved to `updates/`. In 2026-11 the docs site became a privacy handbook, and the two InterSecLab translations in its Translated Reports moved to the new [Translated reports and guidance](#translated-reports-and-guidance) section (#108).

## Building

```bash
uv sync
uv run build.py          # writes public/clearnet, public/onion and public/ipfs
uv run build.py --check  # builds into a temporary directory and checks it; CI runs the same command
```

We do not use an off-the-shelf static site generator. `build.py` reads the Markdown pages and data files and renders plain HTML and a single CSS file through Jinja templates, without loading any framework or external fonts.

| Location | Contents |
|---|---|
| `pages/<locale>/` | One Markdown file per page; file names must match across the three locales, except the chapter pages under `library/` |
| `updates/<locale>/` | Community updates, one Markdown file per post (see "Community updates" below) |
| `reports/<locale>/` | The quarterly measurement reports (see "Quarterly reports" below) |
| `data/` | Topics, projects and services, with all three locales in the same entry |
| `site.toml` | Locales, the navigation bar, the three output targets and the onion and IPFS URL rewrites |
| `strings.toml` | Interface text used in the templates |
| `templates/` | Page templates; `_block-*.html.j2` are blocks that can be placed inside Markdown |
| `static/` | Files copied as they are, such as the CSS, the logo and the PGP public key |
| `extra/` | Files only some targets need, such as `llms.txt` for clearnet, listed in `site.toml` |
| `icons/` | Inline SVG icons; their sources and licenses are in that directory's README |
| `tools/` | Scripts for deployment, moving pages from the docs site, and producing quarterly reports, maps and share cards |

Links in Markdown come in three forms, expanded for each locale at build time:

- `/join/`: a page on this site, given the locale prefix, so the English version becomes `/en/join/`
- `docs:tools/what-is-tor/`: a page on the docs site in the same locale
- `news:about/`: a page on News in the same locale

A line in Markdown containing only `<!-- topics -->` is replaced at build time with the contents of `templates/_block-topics.html.j2`. Topics, project cards and service cards are all placed on pages this way.

Pages come in two types. Document pages have an "On this page" column on the right, generated by `toc()` in `build.py` from the h2 headings that carry an id, and left out when a page has fewer than two sections; on community updates the column also lists three other updates below the contents. The home page and the section landing pages are index pages laid out as a grid. They are listed under `index` in `templates/page.html.j2`, so a new section landing page has to be added there, otherwise it is treated as a document page. The colour and layout spec is in "Colour and layout of the community site" on the [brand page](https://anoni.net/en/brand/).

Each page's `<head>` comes from `templates/_layout.html.j2`, which holds the tags search engines and social platforms read: the description, canonical, hreflang (with x-default, listing only versions that really are translations), og and `twitter:card`. Structured data comes from `jsonld()` in `build.py`: every page has WebSite and Organization, subpages add breadcrumbs, community updates are BlogPosting, quarterly reports are Article, and the main pages of the two dashboards are Dataset. The description is the snippet in search results; keep it within 100 characters in Chinese and 155 in English, since anything longer is cut off.
The sitemap's `lastmod` comes from git commit dates. A page uses its own source file plus the data its embedded blocks read (mapped in `BLOCK_SOURCES` in `build.py`). Updates and quarterly reports keep their publication date, since batch edits such as the 2026-10 move and site-wide proofreading put over a hundred posts on the same commit date without changing what they say. m6 rebuilds every hour, so build times would mark every URL as changed every hour and Google would ignore the whole file. The home page and the two dashboards carry live data and get no `lastmod`. A shallow clone (such as the GitHub Actions checkout) cannot see the full history, so the sitemap then has no `lastmod` at all.


Before writing files, the onion build rewrites clearnet URLs such as `https://anoni.net/docs` to their onion addresses, using the table in `[targets.onion.rewrite]` in `site.toml`. `--check` verifies that the three locales have matching pages, that internal links resolve to files, and that no clearnet URL was missed in the onion build. Images, media and scripts that a page loads must come from anoni.net hosts. A page that embeds an image from another site fails the check, so upload the image to assets.anoni.net first.

The IPFS build is for anoni.net's IPFS mirror, which mounts the whole site at the gateway's root, with the docs site, the news digest, the mysteries and the ESP32 Workshop added under the same root when it is assembled. The mirror is a fallback, so canonical, og, hreflang, structured data, the sitemap and RSS all point back to `https://anoni.net`; only `href` and `src` in the `<body>` become root-relative, URLs written in the text stay as they are, and no analytics are loaded. Gears and the API are not in the mirror, so links to them stay on clearnet. Images on assets.anoni.net become `/assets/`: the build lists the files it uses in `ipfs-assets.txt` next to the output directory, and the deployment script copies them in. `--check` verifies that the IPFS build's links were all rewritten and that its canonical points to anoni.net.

The clearnet build loads the self-hosted Umami analytics, configured under `[targets.clearnet.analytics]` in `site.toml`; the onion and IPFS builds do not load it. Every hit first passes the filter in `templates/_analytics.html.j2`: URLs keep only the four parameters `utm_source`, `utm_medium`, `utm_campaign` and `utm_content`, screen sizes are rounded down to the hundred, and nothing is sent when the browser has Do Not Track or Global Privacy Control on. Custom events are sent only if they and their values are listed in `ANALYTICS_EVENTS` in `build.py`, and there are none yet. `--check` allows only structured data and these two scripts, and fails if the Umami script lacks `data-before-send`, `data-domains` or `data-do-not-track`. This matches the news digest and the docs site. Before 2026-12 the home page loaded Umami on its own, sending query strings as they were and ignoring Do Not Track (anoni-net/www#123). The reader-facing explanation is the `#privacy` section of the About page (`pages/<lang>/about.md`); update all three languages whenever the fields, events or filtering change.

## Community updates

Community announcements go in `updates/<locale>/`, one Markdown file per post. The front matter needs `title`, `description` and `date` (`YYYY-MM-DD`), and the URL is `/updates/YYYY/MM/<file name>/`, the same format as the docs site's blog. A post does not need all three locales. Files with the same name are linked to each other by the language switcher, and switching to a locale without that post leads back to the updates list.

The `/updates/` list, the "latest updates" section on the home page and each locale's RSS feed (`/updates/feed.xml`) are all generated from `updates/`. The community posts published on the docs site's blog before 2026-10 have all moved here; see the note on moving posts under "Deployment" below.

Each entry can carry a tag: `New` (a project or service going live), `Event` (event announcements and recaps) or `Update` (progress reports), coloured as the announcement tags on the brand assets page specify. Posts set `kind: new`, `event` or `update` in their front matter. Posts sharing the community's views, positions or experience carry no tag and leave `kind` out.

A post can embed a chart from a quarterly report by writing `<!-- rq-types@2026-q3 -->`: the report block name (`REPORT_BLOCKS`) before the `@` and the quarter after it. The chart is the same one shown on that quarter's report page, drawn from `data/reports/<quarter>.json`, and the build stops if the name or the quarter does not exist.

Analyses and research guides written for technical readers go in "Articles" below. The docs site's blog was retired in 2026-12: its remaining translations and analyses moved to Articles, the note on the retranslation of The Internet Coup was folded into that report's overview page, and the docs site's two update reviews moved to `updates/`.

## Articles

`/articles/` holds protocol and cryptography explainers, the community's own measurement studies, and guides to technical writing from upstream projects. On 2026-10-13 the docs site dropped its Advanced section, and the three Advanced pages, together with the blog posts that only make sense once you know Tor, cryptography or network measurement, moved here.

Each article is `pages/<locale>/articles/<slug>.md` and, like any page, needs all three locales. Besides `title` and `description`, the front matter needs `date` (`YYYY-MM-DD`, when the piece or its original was first published); the page shows the date under the title and its structured data is an Article. The list page `pages/<locale>/articles.md` places a newest-first list, grouped by year, with `<!-- articles -->`. `articles_for()` in `build.py` builds the list by scanning the directory, so adding an article does not require editing the list page. The home page's Articles section lists the newest three with `<!-- latest-articles -->` and links to the list page; the navigation bar has no entry for this section.

The home page's News section lists the three newest News stories with `<!-- latest-news -->`. At build time `latest.py` reads each locale's News RSS feed, using the cache for builds within the hour; if the feed cannot be read, the section keeps only the link to News. Project cards carry a one-line summary and no latest posts: the other projects' sites have no RSS feed, and listing posts on one card only made the cards uneven in height (anoni-net/www#147 first put them on the card and they moved out a day later).

The docs site draws its charts in the browser with Vega-Lite. This site loads no JavaScript, so charts that moved over were rendered to PNG locally with headless Chrome, uploaded to `www/articles/` on assets.anoni.net and referenced as images.

## Translated reports and guidance

`/library/` holds long-form external documents that the community has translated into Traditional Chinese, including research reports and guidance from standards bodies. Each comes with a link to the original, translation notes and an editorial statement (anoni-net/www#108). The division with the other two sections: `/projects/reports/` is the community's own quarterly measurement reports, `/articles/` is single-piece technical writing in all three locales, and `/library/` is full multi-chapter external documents whose translation exists in Traditional Chinese only. When the docs site became a privacy handbook in 2026-11, its "Translated Reports" (InterSecLab's The Internet Coup and MADLink) moved here. Their old URLs are redirected by the docs site's `redirect_maps` and by the nginx map generated from `tools/docs_moved.toml`.

Each document uses three kinds of page:

| File | URL | Locales |
|---|---|---|
| `pages/<locale>/library.md` | `/library/` | All three. `<!-- library -->` lists the documents via `library_for()` in `build.py` |
| `pages/<locale>/library/<doc>.md` | `/library/<doc>/` | All three. The zh-TW page introduces the translation; zh-CN and en summarize the document and link to the original and the zh-TW translation |
| `pages/zh-TW/library/<doc>/<chapter>.md` | `/library/<doc>/<chapter>/` | zh-TW only |

Besides `title` and `description`, an overview page's front matter needs `date` (when the translation was first released; the list sorts by it and the structured data is an Article) and `source` (who published the original, shown in the list). The zh-TW overview also lists its chapter files in order under `chapters`. The previous and next links at the bottom of each chapter follow that order, with the first and last chapters linking back to the overview. `--check` compares `chapters` with the chapter files in the directory and fails if one is missing from either side. Chapter files are named `chapter-<N>`; parts outside the numbering, such as appendices, get descriptive names (for example `appendix-a`), and `chapters` alone decides the order.

`--check` requires every page in all three locales, except the chapter pages under `library/<doc>/`. zh-CN and en do not build them, the language switcher falls back to that locale's overview, and hreflang and the sitemap list zh-TW only. When a zh-CN or en page links to a chapter, write `zh-tw:/library/<doc>/<chapter>/`, which the build leaves without a locale prefix; a plain `/library/...` would get the current locale's prefix and point at a page that does not exist. A chapter's `<title>` and preview card carry the document's title; if the overview's title is too long, set `short_title` in its front matter for the chapters to use.

The translations can use the same admonitions, `<figure markdown="span">`, footnotes, abbreviation definitions (`*[WMS]: ...`) and heading anchors (`{ #anchor }`) as the docs site. Upload images from the original to `www/library/<doc>/` on assets.anoni.net first (The Internet Coup's images are in the older `the-internet-coup/`); the build check rejects images from other sites.

## Deployment

The site is built on m6, not through GitHub Actions. A systemd timer on m6 runs [`tools/deploy-m6.sh`](./tools/deploy-m6.sh) (copied to `/opt/sitebuild/www-deploy.sh`) every 5 minutes, so a merge into `main` goes live within a few minutes. A build runs code from the repository and its dependencies, so it runs as an account of its own, `sitebuild`, without sudo or Docker; the unit in `tools/systemd/` limits the directories it can write to and the network it can reach.

| Location on m6 | Contents |
|---|---|
| `/srv/anoni-net-www/repo` | A clone of this repository that only pulls `main` |
| `/srv/anoni-net-www/releases/<commit>-<hour>` | One build per commit per hour; the six most recent are kept |
| `/srv/anoni-net-www/current` | A symlink to the live build |
| `/srv/anoni-net-www/deploy.log` | A record of every release and failure |

The deploy script and the units are not updated automatically. After changing them, install them on m6 again:

```bash
sudo install -m 755 tools/deploy-m6.sh /opt/sitebuild/www-deploy.sh
sudo install -m 644 tools/systemd/* /etc/systemd/system/
sudo systemctl daemon-reload && sudo systemctl enable --now anoni-pulse-build.socket anoni-www-deploy.timer
```

The same commit is also rebuilt every hour so the Tor Relay Watch pages get fresh data (see "Tor Relay Watch" below). The script runs `--check` first, builds into a new directory if it passes, and only then switches `current`, so a failed build leaves the live site on the previous version. nginx serves both `anoni.net` and the root onion address from `current` (the IPFS mirror is assembled from `current/ipfs`), configured in `/etc/nginx/conf.d/anoninet.conf` on m6, with `error_page 404` pointing to `404.html` at the root.

Pages reference stylesheets under `static/` through the template's `asset()`, which appends a hash of the file's contents (`/css/site.css?v=<hash>`), the same approach as News. When the styles change the URL changes with them, so browsers and Cloudflare fetch the new file and no cache purge is needed after a deploy. Before 2026-10-13 the URL was a fixed `/css/site.css`, and even after purging Cloudflare, readers' browsers kept the old styles for up to 4 hours.

Pages moved over from the docs site are recorded in [`tools/docs_moved.toml`](./tools/docs_moved.toml), which both the import and the redirect table for old URLs are generated from:

```bash
uv run tools/import_from_docs.py --import about/governance  # convert a docs source file into a page under pages/
uv run tools/import_from_docs.py --nginx                    # regenerate tools/nginx-docs-moved.conf
```

Blog posts can be listed in `docs_moved.toml` too (`docs = "blog/posts/<file name>"`): the old address is built from the post's front matter date and slug, and the converter moves the H1 into `title` and keeps `date`. That is how posts moved into Articles. The converter reads `origin/main` of a docs clone and rewrites internal links by destination: moved pages become URLs on this site, everything else becomes the `docs:` shorthand, and blog post URLs are built from their front matter. Afterwards it checks every `docs:` link against the docs site's URL contract and prints a warning for any link that is missing or only redirects. Layout components specific to the docs site, such as card grids, have to be rewritten by hand.

The converter only handles the mechanical part. The content has to be reviewed sentence by sentence against the [writing style guide](https://anoni.net/en/join/writing-style/), each locale under its own rules, and the tool prints this reminder after every import. Most moved pages were written earlier, and the linter misses colloquialisms, verdict-then-explanation sentences, and headings built on verbs, so those need a human pass. That step was skipped when `/join/tor-project/` moved on 2026-10-13, and the page had to be rewritten before it went live (#56).

The community posts on the docs site's blog all moved to `/updates/` on 2026-10-11 (#42). A post was moved by adding its file name to `moved` in `tools/docs_updates.toml` and running `--import-post`: the title comes from the H1, only the publication date is kept, and `kind` follows the post's group in the list. Images in the docs repository were uploaded to `updates/` on assets.anoni.net, with the destination in the `WWW_UPDATES_RSYNC` environment variable. Preview images were not moved; `tools/make_og_cards.py` generates new ones. `--nginx` reads `moved` to produce 301s for the posts' old URLs, falling back to the version before deletion for posts already removed from the docs site, so `moved` must stay; removing it would drop the redirects too.

```bash
WWW_UPDATES_RSYNC=<host>:<directory> uv run tools/import_from_docs.py --import-post move-to-anoni-net.md
uv run tools/import_from_docs.py --nginx
```

Old URLs are redirected with a 301 by nginx on m6, with one `map` for clearnet and one for onion. Copy the generated table to `/etc/nginx/conf.d/anoni-docs-moved.conf` and reload. The order is: the new pages go live first, then the redirects are applied, and finally the source files are deleted from the docs site and its `redirect_maps` are updated.

To roll back, first pause automatic releases with `sudo -u sitebuild touch /srv/anoni-net-www/hold`, then as the same account point `current` at an older build under `releases/`. Once the problem is fixed, delete `hold` and the next run releases the latest `main`.

## Preview cards

The preview image shown when a page is shared on social media (og:image) is one card per page per locale, carrying the section, the page title, its lead and the URL. The two dashboards and their regional subpages add the map of observed regions with that page's region highlighted. The map covers Asia only, so the subpages for Germany, the Netherlands and the United States leave it out.

The cards are not committed. [`tools/make_og_cards.py`](./tools/make_og_cards.py) screenshots `templates/og-card.html.j2`, uploads the cards to `www/og/` on assets.anoni.net and records their URLs in `og_cards.toml`. At build time each page computes the hash in its card's file name from the text on the card, the template and the logo (the rules are at the top of [`og_cards.py`](./og_cards.py)), and uses the card only when the registry matches. Pages whose card is missing or out of date use `og.png` at the root, so building on m6 needs no browser. Pages that set `og_image` in their front matter use that image.

After adding a page or changing a title or lead, run the tool before merging and include the updated `og_cards.toml` in the same PR:

```bash
uv run --with playwright tools/make_og_cards.py --dry-run  # images only; .cache/og-cards/preview.html shows them side by side
WWW_OG_RSYNC=<host>:<directory> uv run --with playwright tools/make_og_cards.py
```

The upload destination lives only in the environment variable and is never written into the public repository. `build.py --check` reports how many pages have a missing or outdated card without failing, since CI on GitHub cannot upload images. Changing the template changes every card's hash, so regenerate them all, then delete the old files on the image host that the registry no longer lists.

## Tor Relay Watch

`/projects/pulse/` is the dashboard for [Pulse](https://github.com/anoni-net/pulse), which used to be the docs site's "Tor Relays 觀測點". The page text is in `pages/<locale>/projects/pulse.md`, the dashboard goes where `<!-- pulse -->` is, and the country list and chart labels are in `data/pulse.toml`. The first country is the main page, and every other country gets its own page, `/projects/pulse/<code>/`, generated from the same Markdown.

At build time [`pulse.py`](./pulse.py) reads each country's data from Pulse's `/api/summary` and draws the charts as inline SVG, so the page needs no JavaScript and the onion build never reaches out to clearnet. Every bar and data point carries a `<title>`, so hovering shows its value. The colours are limited to five shades of cyan, and the CSS is the `.pulse` section of `site.css`. Bars, lines and the map play a short entrance animation on load, also CSS only, and it is skipped when the system asks for reduced motion. The comparison across regions at the bottom is a set of small multiples on one shared scale: relay counts are indexed to 100 on each region's first day, coverage is plain percentages, and the scale range is printed under the grid.

| Environment variable | Purpose |
|---|---|
| `PULSE_API` | The API address, `https://anoni.net/api` by default. The deploy script on m6 sets it to `http://127.0.0.2:8899/api`, which `tools/systemd/anoni-pulse-build.socket` forwards to the local API |
| `WWW_OFFLINE` | When set, nothing is read from outside (Pulse, Tor Metrics, OONI, APNIC, RIPE); only what is already in `.cache/` is used, and anything missing counts as unavailable. CI on GitHub runs in this mode and finishes in seconds |

Responses are written to `.cache/pulse/`, and builds within ten minutes reuse the cache. The deploy script runs `--check` before building, so each run reads the API only once. When the API does not respond, the build falls back to the old cache and the page says the data is cached. With no cache at all the page shows a notice and the build still succeeds. CI on GitHub sets `WWW_OFFLINE` and takes that path directly without going online, so a slow external API never slows the check down.

A local preview reads the public API, whose responses go through Cloudflare's cache, so right after Pulse changes an endpoint you may get a stale response. Purging the cache for `/api/summary?country=<code>&days=60` fixes it.

The "Use and contribution" section also reads the user estimates from [Tor Metrics](https://metrics.torproject.org/) ([`tor_users.py`](./tor_users.py)): two CSVs per country (direct connections and via bridges), plus the two global ones as the denominator, written to `.cache/tor-users/`. Tor Metrics updates once a day and runs two or three days behind, so the cache lasts 12 hours, and rereading all fifteen countries takes about 30 seconds. If the data cannot be read the build falls back to the cache, and with no cache that section is left out. Relays' share of the network's weight comes from `weight` in `/api/summary`. Pulse started collecting it in 2026-10, so earlier days are empty.

The country list must match Pulse's `backend/countries.py`. To add a country, deploy Pulse first and then edit `data/pulse.toml`. In the other order `/api/summary` returns 422 for the new country, and those pages say the data is temporarily unavailable.

The shared chart functions are in [`charts.py`](./charts.py), which the OONI Coverage pages in the next section use as well.

A chart's name goes in its `figcaption`. Its text alternative (`aria-label`) is computed from the data by `describe()` in `charts.py`: the date range, and each series' first, latest, lowest and highest value, with the wording in `data/charts.toml`. Each table inside a `figure` has its own `<caption>`, visible only to screen readers. `build.py --check` rejects images without alt text, alt text that repeats the caption or is only a figure number, and tables inside a `figure` without a `<caption>`.

The "Tor Users in Taiwan" subpage (`/projects/pulse/tor-users/`) is an analysis written for journalists and researchers to cite, and every figure in its text carries a check date. Unlike the observation pages, its three charts are not refetched at build time: the long-term curve reads the snapshot in `data/tor-users/tw-relay.csv`, the two regional comparisons read `data/tor-users.toml`, and the Markdown places them with `<!-- tu-trend -->`, `<!-- tu-growth -->` and `<!-- tu-density -->`. When the figures in the text are revised, update the snapshot and the data file with them.

The header of both dashboards, and `<!-- region-map -->` in a community update, show a map of the regions we observe ([`region_map.py`](./region_map.py)). Observed regions use the main colour and reference regions a lighter one, and clicking a region opens its page. The borders are in `data/region-map.json`, generated by `tools/make_region_map.py` from the 1:50m country borders of [Natural Earth](https://www.naturalearthdata.com/) (public domain), cropped to Asia and simplified to one pixel, about 25 KB. Borders rarely change, so the tool only needs rerunning when the source data does. The generated JSON is committed, and the build does not go online for it. Hong Kong, Macao and Singapore are too small to see, so they are drawn as dots.

On the two dashboards the map is also shaded in five steps by value: running relays on Tor Relay Watch and users covered on OONI Coverage. The step boundaries are `map_steps` in each data file. With shading on, the current page's region is marked with an outline and reference regions are hatched.

Each quarterly report opens with the same map. The `countries` in that quarter's numbers file (the regions the report compares) use the main colour, and regions observed now but not compared in that quarter use a lighter one, so readers see the full range we observe and can still tell which regions the numbers cover. Adding regions never changes an old report's numbers. Each quarter also has a set of preview images and an email banner, generated by `tools/make_report_images.py <quarter>` and uploaded to `reports/` on assets.anoni.net (the images are not committed; usage is at the top of the tool). The report pages and that quarter's community update set `og_image` to the full URL in their front matter, and every other page uses the generated card described in "Preview cards" below.

For maps with other extents in articles and newsletters, use `tools/make_marker_map.py`. Each map has a config file in `tools/maps/` giving the longitude and latitude range, the countries to colour and where the numbered markers go; the boundary data and projection match the observation map. The map carries only numbers, with place names in the caption, so one SVG serves all three languages, and `prefers-color-scheme` switches it to dark mode. Newsletters cannot use SVG, so `--png` also renders light and dark PNGs. The images are not committed; the upload destination is the `WWW_MAP_RSYNC` environment variable, and usage is at the top of the tool. By default the primary group is the darker colour and the secondary group the lighter one; a config can set other fills with `[colors]`, giving a light-mode and a dark-mode value for each. The current configs are the deployment map in "One Year of Research on the Geedge Leak" and the grey and black list map in the FATF series article on the FATF itself (`fatf-lists-2026-10.toml`, which uses `[colors]` to give the black list the most prominent step; regenerate it when the lists change).

Ordered classes, such as rating levels, go in `[[classes]]`: each level lists country codes and a light-mode and dark-mode fill, mapped in order to `c1`, `c2` and so on. Island states too small to see are drawn as dots in the same colour via `dots`, which must come before `[[classes]]` because every key after a TOML table belongs to it. `wrap = true` centres the map on the Pacific by adding 360 degrees to rings lying wholly in the western hemisphere, leaving countries that straddle the prime meridian alone. The APG member ratings map in the Taiwan article (`fatf-apg-ratings.toml`) uses all three.

## OONI Coverage

`/projects/asn-coverage/` compares OONI's measurement counts with the number of users on each ASN, to show how many users the measurements cover, which networks they concentrate on and which networks have none. Before it, the docs site only had one analysis from 2023 (ASN 自治網路觀測資料分析). The page text is in `pages/<locale>/projects/asn-coverage.md`, the dashboard goes where `<!-- asn-coverage -->` is, and the region list and chart labels are in `data/asn-coverage.toml`. Pages are split per region the same way as Tor Relay Watch.

At build time [`asn_coverage.py`](./asn_coverage.py) reads three public sources and writes them to `.cache/asn-coverage/`:

| Source | Contents | Cache |
|---|---|---|
| [OONI aggregation API](https://api.ooni.io/) | Daily measurement counts per ASN, split into OK, anomaly, confirmed blocking and failure | 6 hours |
| [APNIC's ASN user estimates](https://stats.labs.apnic.net/aspop/) | User counts and names per ASN, updated weekly by APNIC | 7 days |
| [RIPE NCC's ASN name list](https://ftp.ripe.net/ripe/asnames/asn.txt) | Names of networks missing from APNIC's estimates, such as academic networks | 7 days |
| OONI aggregation API, `axis_x=probe_cc` | Results of the Signal, WhatsApp and Telegram tests in each country over the last 30 days, one query per app for all countries | 6 hours |

Deployed on m6, the site rebuilds every hour, but OONI is only reread every six hours, about 25 seconds for twelve regions (measured locally), and APNIC and RIPE once a week. Read failures are handled the same way as Pulse: fall back to the cache and say so on the page. APNIC's data may be reused with attribution, and the "How the numbers are calculated" section of the page names the sources.

Steady coverage counts only networks measured on at least 15 of the last 30 days, shown next to the coverage that counts a network after a single measurement, to show how many users sit on networks with only scattered measurements. The threshold is `STABLE_DAYS` in `asn_coverage.py`. Besides the regions with pages, the messaging app table lists the `[[apps.regions]]` in `data/asn-coverage.toml`, regions with a record of blocking, for comparison. Messenger's test often shows more than one in ten anomalies even in regions with no record of blocking, so it is left out.

For network types (mobile, broadband) or details of how blocking works, download the raw measurement analysis with [ASN Coverage](https://github.com/anoni-net/asn-coverage). The aggregation API has neither.

## Quarterly reports

`/projects/reports/` looks at Tor relays and OONI coverage once a quarter. The two dashboards show the last 60 days, and a report fixes that quarter's numbers and adds the community's reading of them. Each report's text is in `reports/<locale>/<quarter>.md` (for example `reports/zh-TW/2026-q3.md`). All three locales are required, and `build.py --check` fails if one is missing. The list page is `pages/<locale>/projects/reports.md`.

Charts and tables go into the text with `<!-- rq-name -->`, where the name matches a macro in `templates/_report.html.j2`. The code that prepares the numbers is in [`reports.py`](./reports.py), and the chart labels are in `data/reports.toml`. The numbers come from `data/reports/<quarter>.json`. Once committed, that file holds the quarter's fixed numbers, and rebuilding the site later does not change them. The glossary at the end of each report lives in `[[glossary]]` in `data/reports.toml` and goes into the text with `<!-- rq-glossary -->`. Every report shares it, so update it whenever a field or calculation changes.

The numbers file is generated once a quarter, with the steps at the top of [`tools/quarterly_report.py`](./tools/quarterly_report.py):

1. On m6, run `tools/quarterly_pulse.sql` (read-only) against Pulse's database to compare the relay list and ASN distribution at the start and end of the quarter. Pulse's API does not offer either yet
2. Run `tools/quarterly_report.py <quarter> --pulse-extra <output of the previous step>` to fetch Pulse's daily totals and versions, OONI's aggregates, APNIC's user estimates and RIPE's ASN names, and merge them into the numbers file

APNIC's estimates can be looked up for any past day (each one is built from 60 days of samples). Each report uses the estimates for the last day of the quarter and of the previous quarter, with the dates recorded in the numbers file. In a trial run before the quarter ends, the tool falls back to the latest estimate and prints a notice. The first report (2026 Q3) used the 2026-10-08 estimate for both quarters. Network types (mobile, fixed and cable broadband, academic) are labelled by hand in `data/reports/asn-types.toml`.

The email version is generated by [`tools/report_email.py`](./tools/report_email.py), which turns the same numbers file into HTML and plain text for a few of the charts, to paste into a mail-mass template. Most email clients do not display SVG, and remote images report back when a message is opened, so the charts in the email are drawn with tables and background colours (`templates/_report_email.html.j2`), and the plain-text version draws bars with `█` characters.

## Diagrams

The community overview, the map of regions we follow and the timeline on the About page are generated at build time by [`diagrams.py`](./diagrams.py), placed in Markdown with `<!-- diagram-community -->`, `<!-- diagram-regions -->` and `<!-- diagram-history -->`. All their text, in all three locales, is in `data/diagrams.toml`, so changing the content needs no code. Like the dashboard charts they are inline SVG, need no JavaScript, and take their colours from CSS classes so dark mode follows.

The SVG canvas is designed for phone width, about 360 units across, and `max-width` caps how far it scales up on desktop. SVG text does not wrap, so `diagrams.py` estimates widths and breaks lines itself, keeping line lengths even. The timeline carries more text, so it is an HTML ordered list instead: text wraps normally and screen readers keep the order. Community updates linked from the timeline must exist in all three locales; link a theme page when one is missing, and the build checks this. A long timeline can be grouped by period: wrap it in `<div class="tl-phases">` and give each period a `<details class="tl-phase">` whose `<summary>` holds the years (`.tl-span`), the period name (`.tl-name`) and a one-line summary (`.tl-sum`), with the usual `ol.tl` inside. Collapsed, readers see one summary per period first; the Taiwan article in the FATF series uses this layout.

Sequential steps are written in Markdown as an `ol.flow`: each step has a numbered dot, a name, a description and a result, and the last step takes the `ok` class for a solid dot. The styles are in the step flow section of `site.css`. On phones the result sits under the description; on desktop it is right-aligned. It was first used on [OONI Blocking Verdicts](https://anoni.net/en/projects/asn-coverage/ooni-blocking-determination/), replacing the SVG flow chart moved over from the docs site, and it follows dark mode.

## The FATF series on anonymous payments

`/join/payments-research/fatf/` is the series on the FATF under the anonymous payments theme. The charts in part 2, on the FATF itself, are drawn as inline SVG at build time by [`fatf.py`](./fatf.py) and placed in Markdown with `<!-- fatf-grey -->`, `<!-- fatf-share -->`, `<!-- fatf-ratings -->`, `<!-- fatf-groups -->` and `<!-- fatf-imf -->`. All chart text, in all three locales, is in `data/fatf.toml`, along with the figures from the IMF paper. The organisation chart of the Global Network and Taiwan's place in it (`<!-- fatf-org -->`) is laid out in HTML, so text wraps and screen readers follow the hierarchy. The nine regional bodies are in alphabetical order except the APG, which is seventh so that it lands first in the last row of the three-column grid, directly above the line to its member breakdown. The charts in part 1, on Taiwan's anti-money laundering regime (`/join/payments-research/fatf/taiwan/`), are also in `fatf.py`, placed with `<!-- tw-str -->` and `<!-- tw-alert -->`, plus the Mega Bank diagram `<!-- tw-mega -->`, laid out in HTML by `mega_flow` with its text under `[taiwan.mega]` in `data/fatf.toml` (three columns on desktop, one on phones); the virtual asset report chart `<!-- tw-va -->` is kept for part 3. Their data is `data/fatf/tw-str.csv` (suspicious transaction reports from the Investigation Bureau's annual reports) and `data/fatf/tw-alert.csv` (the Financial Supervisory Commission's quarterly flagged-account statistics).

The data is in `data/fatf/`: `income-groups.csv` counts grey-listed jurisdictions by World Bank income group at every plenary from February 2018 to October 2026, and `ratings.csv` has the number of effectiveness outcomes, in evaluations under the 2013 methodology, each jurisdiction had rated substantial or high. fatf-gafi.org blocks automated downloads, so the grey lists come from the statements as republished by Taiwan's Investigation Bureau, US FinCEN and New Zealand's Department of Internal Affairs. The FATF meets every February, June and October; when the lists change, update the CSV and the numbers in the text. `build.py --check` verifies that the income groups add up to each plenary's total.

Income groups are ordered categories, so they use one cyan from dark to light: steps 900, 800, 600 and 400 in light mode, and 100, 300, 600 and 800 chosen separately for dark mode. Both sets pass the ramp checks for monotone lightness, adjacent contrast and the light end against the surface. Unclassified uses a grey hatch; its `<pattern>` lives in a separate zero-size SVG shared by the desktop and phone charts. The two time-series charts and the IMF chart switch to a taller phone version (`.fi-narrow`) at the 560px breakpoint, so text is never stretched. In the Taiwan article, the suspicious transaction report and flagged-account charts have many categories with long labels, so their phone version is a horizontal bar chart with one row per category (`simple_hbars`), keeping the year labels apart.

## Categories

Content on the site falls into three categories, projects, services and topics, decided by who develops it.

| Category | Definition | Examples | Page | Data |
|---|---|---|---|---|
| Project | Content or code written by the community, with its own roadmap and contributors | docs, news, Gears, Vessel, mystery, ESP32 Workshop, onionoo-mcp, Pulse, ASN Coverage | `/projects/` | `data/projects.toml` |
| Service | Software developed by other open-source projects, set up and run by the community | Matrix, CryptPad, Etherpad, SearXNG, Send, Formbricks | `/services/` | `data/services.toml` |
| Topic | A direction for the year's work that readers can take up and join, rather than a finished product | Personal privacy guides for 2026, building Tor relays on campuses, anonymous payments | `/join/` | `data/topics.toml` |

When something could fit two categories, decide by who develops it. onionoo-mcp is code written by the community that also runs as a public service, so it is a project. Open-source software we set up in future is a service, and new tools the community writes are projects.

This site carries only a card and a one-line description for each project, linking to the project's own about page, and the full description lives in the project's repository. Keeping the same description in two places makes it easy to update one and miss the other.

### Names and code names

Readers see the three measurement tools under their official names, which match the page titles and the project list. Code names are the names used in repositories, APIs and code, and are only used when talking about the code itself. The first mention reads "official name (code name)". The docs site, this site, each repository's README and the GitHub descriptions all follow this table.

| Code name | Repository | Traditional Chinese | Simplified Chinese | English | Page |
|---|---|---|---|---|---|
| Pulse | `anoni-net/pulse` | Tor 中繼節點觀測 | Tor 中继节点观测 | Tor Relay Watch | `/projects/pulse/` |
| ASN Coverage | `anoni-net/asn-coverage` | OONI 觀測涵蓋率 | OONI 观测覆盖率 | OONI Coverage | `/projects/asn-coverage/` |
| onionoo MCP | `anoni-net/onionoo-fastapi` | AI 助理的 Tor 節點查詢 | AI 助手的 Tor 节点查询 | Tor relay lookup for AI assistants | `/projects/onionoo-mcp/` |

The old names "Tor Relays 觀測點", "Tor relay watcher" and "ASN 涵蓋分析工具" are no longer used. Blog post titles and text keep the wording from when they were published; only the text of links pointing to the dashboards changes to the official names.

### Icon category colours

The ring of the round icon in front of lists and cards says which kind of work the item belongs to. There are eight categories: `privacy`, `relay`, `payments`, `observe`, `content`, `dev`, `secure` and `community`. The values and examples for each are under "Icon category colours" on [Brand Assets](https://anoni.net/en/brand/), and the CSS variables are `--cat-*` in `static/css/site.css`.

`topics.toml`, `projects.toml` and `services.toml` set it with a `cat` field. Hand-written lists in Markdown add it to the icon (`class="ic cat-relay"`) or to the whole `<ul class="rows">`. Pick a category for every new row; items that fit none get no class and stay neutral grey.

## Writing style

The [writing style guide](https://anoni.net/en/join/writing-style/) is a page on this site, with its source in `pages/<locale>/join/writing-style.md`. The community site, the docs site, News and every repository's documentation share it. The rules that can be checked mechanically live in `tools/docs_style_lint.py` in `anoni-net/docs`; when a rule changes, update both.

When a pull request touches Markdown under `pages/` or `updates/`, the `style-lint` workflow fetches the linter from the docs site's main branch and checks only the changed files. Errors fail the check; warnings are annotations. Titles and descriptions live in front matter, which the linter skips, so `tools/front_matter_text.py` extracts the fields changed in the pull request for it to check. Colon-style headings are reported only on lines the author touched, since rewriting a heading changes its anchor.

## License

Code and page content are licensed separately:

| License | Covers |
|---|---|
| [MIT](./LICENSE-code) | `build.py`, `site.toml`, `pyproject.toml`, `templates/`, `static/css/`, `tools/`, `.github/` |
| The license of each icon set | `icons/`; sources and licenses are in [`icons/README.md`](./icons/README.md) |
| [CC-BY 4.0](./LICENSE) | Everything else, including the text readers see on the pages (`pages/`, `updates/`, `data/`, `strings.toml`) and the logo, favicon and preview images under `static/` |

How to use the logo, wordmark and colour palette is described on the site's [brand assets](https://anoni.net/en/brand/) page (`pages/<locale>/brand.md`), and the SVGs for download are in `static/brand/`. The docs site's header and favicon use the same files, so a logo change has to be made in both places.
