"""把 front matter 裡寫給讀者看的文字抽成 Markdown，讓 docs_style_lint.py 也掃得到。

linter 跳過 front matter，而本站頁面與社群動態的標題、description 都寫在那裡。title 抽成
標題行，標題的冒號句構（title-colon）才檢查得到，其餘欄位抽成段落。

只抽相對 <base> 有改動的欄位：新檔案抽全部，既有檔案只抽那一行在 diff 裡的欄位。
CI 只想知道作者這次寫的字，改一行內文不該帶出整份檔案的舊標題。

輸出 <輸出目錄>/<語系>/front-matter.md，目錄名稱帶語系，linter 才會套對規則。來源檔與
行號印在標準輸出，對照 linter 報的行號用。

用法：uv run tools/front_matter_text.py <base> <輸出目錄> <檔案>...
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

import yaml

# 標題抽成 H1，其餘欄位抽成段落
HEADING_KEYS = ("title",)
TEXT_KEYS = ("description", "lead", "hero", "hero_sub", "tagline")
LANGS = ("zh-TW", "zh-CN", "en")
HUNK_RE = re.compile(r"^@@ -\d+(?:,\d+)? \+(\d+)(?:,(\d+))? @@", re.M)


def changed_lines(base: str, path: Path) -> set[int] | None:
    """回傳有改動的行號，新檔案回 None（代表全部）。"""
    tracked = subprocess.run(["git", "cat-file", "-e", f"{base}:{path.as_posix()}"],
                             capture_output=True).returncode == 0
    if not tracked:
        return None
    diff = subprocess.run(["git", "diff", "-U0", base, "--", str(path)],
                          capture_output=True, text=True, check=True).stdout
    lines: set[int] = set()
    for m in HUNK_RE.finditer(diff):
        start, count = int(m.group(1)), int(m.group(2) or 1)
        lines.update(range(start, start + count))
    return lines


def lang_of(path: Path) -> str | None:
    for part in path.parts:
        if part in LANGS:
            return part
    return None


def fields(path: Path) -> list[tuple[int, str, str]]:
    """(行號, 欄位, 文字)。行號是欄位那一行在原始檔的位置。"""
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return []
    head = text.split("---\n", 2)[1]
    meta = yaml.safe_load(head) or {}
    out = []
    for offset, line in enumerate(head.splitlines(), 2):
        key = line.split(":", 1)[0]
        if key in HEADING_KEYS + TEXT_KEYS and isinstance(meta.get(key), str):
            out.append((offset, key, meta[key].strip()))
    return out


def main(base: str, target: Path, files: list[str]) -> None:
    buckets: dict[str, list[str]] = {}
    for name in files:
        path = Path(name)
        lang = lang_of(path)
        if lang is None or not path.exists():
            continue
        touched = changed_lines(base, path)
        for lineno, key, value in fields(path):
            if touched is not None and lineno not in touched:
                continue
            rows = buckets.setdefault(lang, [])
            out_line = 1 + sum(row.count("\n") + 2 for row in rows)
            rows.append(f"# {value}" if key in HEADING_KEYS else value)
            print(f"{lang}/front-matter.md:{out_line} ← {path}:{lineno} {key}")
    for lang, rows in buckets.items():
        out = target / lang
        out.mkdir(parents=True, exist_ok=True)
        # 每個欄位之間空一行，各自成為一個段落或標題
        (out / "front-matter.md").write_text("\n\n".join(rows) + "\n", encoding="utf-8")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    main(sys.argv[1], Path(sys.argv[2]), sys.argv[3:])
