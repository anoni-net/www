"""首頁「新聞導讀」一節的最新幾篇（templates/_block-latest-news.html.j2）。

建置時讀各語系的 RSS，只留標題、網址、日期與摘要，寫進 .cache/latest/<網站>-<語系>.json。
新聞導讀每天都有新稿，一小時內的建置直接用快取（m6 每小時重建一次）。讀取失敗時退回舊的快取，
連快取都沒有就不列文章，那一節只剩連到新聞導讀的連結，建置照樣成功。設了 WWW_OFFLINE 時只用快取。

2026-12-19 起首頁列出新聞導讀最新的三篇（anoni-net/www#147），原本放在專案卡片裡。
其他專案的網站沒有 RSS，卡片的高度會不一致，隔天移到首頁自己的一節。

網址一律是 clearnet 的 https://anoni.net/...，onion 版在寫檔前由 site.toml 的對照表改寫。
"""

import html
import json
import os
import re
import time
import urllib.request
from datetime import datetime
from email.utils import parsedate_to_datetime
from pathlib import Path

MAX_AGE = 3600
# 各網站 RSS 的位置，{prefix} 是語系前綴（正體是空字串，其他是 /zh-cn、/en）。
# 文件站的部落格 2026-12 停止新增，RSS 只剩停刊公告，不列
FEEDS = {
    "news": "https://anoni.net/news{prefix}/feed.xml",
}
SITE = "https://anoni.net/"
ITEM = re.compile(r"<item>(.*?)</item>", re.S)


def _field(item: str, tag: str) -> str:
    m = re.search(rf"<{tag}>(?:<!\[CDATA\[)?(.*?)(?:\]\]>)?</{tag}>", item, re.S)
    return html.unescape(m[1].strip()) if m else ""


def parse(xml: str, limit: int = 20) -> list[dict]:
    items = []
    for raw in ITEM.findall(xml)[:limit]:
        try:
            day = parsedate_to_datetime(_field(raw, "pubDate")).date().isoformat()
        except (TypeError, ValueError):
            continue
        link = _field(raw, "link")
        # 網址會寫進 href，只收本站的 https 網址，RSS 的內容有異狀時不會帶進 javascript: 這類連結
        if not link.startswith(SITE):
            continue
        items.append({"title": _field(raw, "title"), "link": link, "date": day,
                      "summary": _field(raw, "description")})
    # RSS 不保證照時間排，新的在前
    return sorted(items, key=lambda i: i["date"], reverse=True)


def load(product: str, prefix: str, cache_dir: Path, count: int = 3) -> list[dict]:
    """回傳最新的 count 篇，每篇有 title、link、date（datetime.date）與 summary。讀不到就是空的清單。
    沒有列在 FEEDS 的網站也是空的清單。"""
    if product not in FEEDS:
        return []
    cache_dir.mkdir(parents=True, exist_ok=True)
    path = cache_dir / f"{product}-{prefix.strip('/') or 'zh-tw'}.json"
    items = None
    fresh = path.exists() and time.time() - path.stat().st_mtime < MAX_AGE
    if fresh or os.environ.get("WWW_OFFLINE"):
        items = json.loads(path.read_text()) if path.exists() else []
    else:
        url = FEEDS[product].format(prefix=prefix)
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "anoni.net-www-build"})
            with urllib.request.urlopen(req, timeout=30) as resp:
                items = parse(resp.read().decode("utf-8"))
            path.write_text(json.dumps(items, ensure_ascii=False))
        except Exception as err:  # 連不上、逾時、格式不對都退回快取
            print(f"latest：{url} 讀取失敗（{err}），改用快取", flush=True)
            items = json.loads(path.read_text()) if path.exists() else []
    # 加上 summary 之前寫的快取沒有這個欄位，一小時內會被新的取代
    return [{"summary": "", **i, "date": datetime.fromisoformat(i["date"]).date()} for i in items[:count]]
