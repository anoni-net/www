#!/bin/sh
# m6 上建置並發布 anoni.net 首頁與社群頁面，由 systemd 的 anoni-www-deploy.timer
# 每 5 分鐘以 sitebuild 帳號執行一次（tools/systemd/，那裡寫著這個帳號碰得到什麼）。
#
# 本檔是那支腳本的原始檔，改了之後要複製到 m6 的 /opt/sitebuild/www-deploy.sh。那份屬於 root，
# 不直接執行 repo 裡的這一份，建置時執行的程式碼才改不了它。
#
# 目錄結構：
#   /srv/anoni-net-www/repo            anoni-net/www 的 clone，只拉 main
#   /srv/anoni-net-www/releases/<sha>-<小時>  每個 commit 每小時建置一份，保留最近 KEEP 份
#   /srv/anoni-net-www/current         symlink，nginx 讀 current/clearnet 與 current/onion，
#                                      IPFS 鏡像的組裝讀 current/ipfs
#
# ipfs 那份（toomore/anoni-net-ws#422）引用的圖片，照建置寫出的 ipfs-assets.txt 從圖片主機的
# 目錄（IMAGES）放進 ipfs/assets/。圖片屬於別的帳號，不能用硬連結，每一份約 90 MB。找不到的檔案寫進
# log，不擋發布，clearnet 那份不受影響。
#
# 建置完成、檢查通過之後才切換 current，切換是原子操作，建置失敗時線上維持原本的版本。
# 只接受 fast-forward，main 的歷史被改寫時停下來寫進 log，不強制覆蓋，等人處理。
# Tor 中繼節點觀測頁（/projects/pulse/）的圖表在建置時從本機的 Pulse API 讀資料（經 anoni-pulse-build.socket），
# 所以同一個 commit 每小時也重建一次。小時從第 10 分開始算，讓 Pulse 第 5 分的收集先寫進資料庫。
# 同一個 commit 在同一個小時建置失敗過就不再重試，下一個小時或有新的 commit 才會再建置。
# 有新的 commit 或建置失敗時才寫 log，每小時的重建不寫。上一輪還沒跑完時這一輪直接略過。
# 要暫停自動發布（例如手動退回上一版時），建立 /srv/anoni-net-www/hold，刪掉就恢復。
set -eu

BASE=${BASE:-/srv/anoni-net-www}
REPO=$BASE/repo
LOG=$BASE/deploy.log
UV=/opt/sitebuild/bin/uv
KEEP=6
IMAGES=/srv/images-anoni-net
PULSE_API=http://127.0.0.2:8899/api
export PULSE_API

# 鎖檔放在部署目錄，不放 /tmp：/tmp 人人可寫，本機的其他帳號可以先建立同名的檔案擋住部署
exec 9>"$BASE/deploy.lock"
flock -n 9 || exit 0
[ -e "$BASE/hold" ] && exit 0

before=$(git -C "$REPO" rev-parse --short=12 HEAD)
if ! git -C "$REPO" pull --ff-only -q origin main 2>>"$LOG"; then
    echo "$(date -Iseconds) 無法 fast-forward，停在 $before，需要人工處理" >>"$LOG"
    exit 1
fi
sha=$(git -C "$REPO" rev-parse --short=12 HEAD)
hour=$(date -u -d '-10 min' +%Y%m%d%H)
release="$sha-$hour"
current=$(readlink "$BASE/current" 2>/dev/null || true)
[ "$current" = "releases/$release" ] && exit 0
[ "$(cat "$BASE/failed" 2>/dev/null || true)" = "$release" ] && exit 0

dest=$BASE/releases/$release
rm -rf "$dest.tmp"
if ! (cd "$REPO" && "$UV" run --quiet --frozen build.py --check && "$UV" run --quiet --frozen build.py --out "$dest.tmp") >/dev/null 2>>"$LOG"; then
    echo "$(date -Iseconds) $release 建置或檢查失敗，線上維持 ${current:-（尚未發布）}" >>"$LOG"
    echo "$release" >"$BASE/failed"
    rm -rf "$dest.tmp"
    exit 1
fi
missing=0
if [ -s "$dest.tmp/ipfs-assets.txt" ]; then
    while read -r p; do
        case "$p" in /*|*..*) missing=$((missing + 1)); continue ;; esac
        if [ -f "$IMAGES/$p" ]; then
            mkdir -p "$(dirname "$dest.tmp/ipfs/assets/$p")"
            cp "$IMAGES/$p" "$dest.tmp/ipfs/assets/$p"
        else
            missing=$((missing + 1))
        fi
    done <"$dest.tmp/ipfs-assets.txt"
fi
rm -rf "$dest"
mv "$dest.tmp" "$dest"
ln -sfn "releases/$release" "$BASE/current.tmp"
mv -T "$BASE/current.tmp" "$BASE/current"
rm -f "$BASE/failed"
# 只有 commit 換了才寫 log，同一個 commit 的每小時重建不寫
case "$current" in
    "releases/$sha"-*) ;;
    *) echo "$(date -Iseconds) 發布 $release $(git -C "$REPO" log -1 --format=%s)" >>"$LOG"
       [ "$missing" -eq 0 ] || echo "$(date -Iseconds) $release 的 ipfs 那份缺 $missing 個圖片，清單在 $dest/ipfs-assets.txt" >>"$LOG" ;;
esac

# 保留最近 KEEP 份，正在使用的那一份不會被刪
ls -1t "$BASE/releases" | tail -n +$((KEEP + 1)) | while read -r old; do
    [ "releases/$old" = "releases/$release" ] || rm -rf "${BASE:?}/releases/$old"
done
