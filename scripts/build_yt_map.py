#!/usr/bin/env python3
"""建立「Spotify track ID → YouTube Music videoId」對照表（milet）。

資料來源：
- js/lyrics_db.js：只用 regex 抽出 id 與 title，不整份載入。
- YouTube Music：ytmusicapi（免登入）取 milet 專輯與單曲的曲目清單，搜尋後援。
- Spotify：open.spotify.com/embed/track/<id> 的 __NEXT_DATA__ 取曲長（毫秒）。
- 可嵌入檢查：YouTube oEmbed（HTTP 200 才算）。

用法（使用已安裝 ytmusicapi 的 venv，並加 -I）：
    /path/to/venv/bin/python -I scripts/build_yt_map.py

輸出：
- js/yt_map.js：只收錄有把握的配對。
- docs/yt_map_report.md：總數、不確定、找不到、不能嵌入的清單。
"""

import json
import random
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

from ytmusicapi import YTMusic

ROOT = Path(__file__).resolve().parent.parent
LYRICS_JS = ROOT / "js" / "lyrics_db.js"
OUT_JS = ROOT / "js" / "yt_map.js"
# 報告每次另存新檔（docs/yt_map_report-YYYYMMDD.md，UTC+8 日期），不覆蓋舊報告
from datetime import datetime, timedelta, timezone
RUN_DATE = datetime.now(timezone(timedelta(hours=8))).strftime("%Y%m%d")
OUT_REPORT = ROOT / "docs" / f"yt_map_report-{RUN_DATE}.md"


def load_existing_map():
    """讀取既有 js/yt_map.js：回傳 {spotifyId: videoId}。檔案不存在則回傳空 dict。"""
    if not OUT_JS.exists():
        return {}
    return dict(re.findall(r'"([A-Za-z0-9]{22})":\s*"([A-Za-z0-9_-]{11})"', OUT_JS.read_text(encoding="utf-8")))

# 人工補錄：自動比對判為不確定或找不到、經人工確認的曲子（Spotify id → (videoId, 曲名)）
MANUAL_OVERRIDES = {
    "65DlhKHO2oQNat7V2iXGIy": ("PlTXDqFILiQ", '航海前夜'),
    "4attjPgOtka3c2wqZrTDPI": ("y7GfwidYwgc", 'Reiwa'),
    "1mAkfI6N1DSa8Z0jcuJOum": ("aVvSi7r35hM", 'レッドネオン'),
    "5Ed03SNdYyL69YsW0pOfEz": ("lE_JwmTi_fc", 'Future Tone Bender'),
    "6ts1KCOudfDYXYfyWtq0k1": ("jg-uSq64Ru8", 'おもかげ (produced by Vaundy)'),
    "4hvEsIJr5MlTVKF68qRcWB": ("A6sGWPr8B1I", '邂逅'),
    "4em6DN3DvQKTQH8dms0KGy": ("KDM4nDP92fY", 'Fly High - Orchestra Ver.'),
    "22US8etZJDzJoLP19uTqdg": ("0N3j1erm3-Y", '絆ノ奇跡'),
    "4ElhOPvkuYS9S25ylXqzTk": ("QRVCYznn3J4", 'コイコガレ'),
    "0trOO8fKLKqEoV0fWm39l5": ("7Pt-oQazicE", 'Noёl In July'),
    "25GrX05XS8ZvXMHhgkCCEX": ("kOMpKc0-hJo", '海原'),
    "7tjbSp8SC0Gdmei2tDBxb1": ("0UH7cQRFQL0", 'My Dreams Are Made of Hell(Live at 日本武道館)'),
    "0dfGBXT5ava4VoC1rq0LPC": ("g3Vp8pGeMW8", '邂逅(Live at 日本武道館)'),
    "5GPnAvSePToOlRbXnGLuIV": ("V6NBQ4GTYDM", 'コイコガレ(Live at 日本武道館)'),
    "7lIPS0upbwAbtICYbNkiJl": ("Tt1oOs5a-zU", 'おもかげ(Live at 日本武道館)'),
    "595dbjQxb9iwW3ruAZmJ7F": ("BIvQOoeBs1E", '絆ノ奇跡(Live at 日本武道館)'),
    "2a2QyniCnNcra1EU1Wekpx": ("0031tmUFrzQ", '航海前夜 (Live at Nippon Budokan "Ray of Water")'),
    "1U4frFXhR3EBU2uWaYVPjr": ("oNmV6v-xDe8", '海原 (Live at Nippon Budokan "Ray of Water")'),
    "5mAQI2SXYGhyGyfvEVjEaT": ("vwGj-pSgwww", 'Fire Arrow'),
    "1fMuHK8DWgtSiNrEi5hTSn": ("BUbV10yimhI", 'jam'),
    "64fy82xfHKKcJenT2vOwWX": ("bJyM5gROhK8", 'Flare'),
    "79TlP0sKVFyCHazSXYKeI6": ("oiMye9rSxsU", 'Higher'),
    "6Z4AkZ7t1LiebfDzb5QysL": ("RxxwdXBggr8", "Walkin' In My Lane(Live at 日本武道館)"),
    "26fgFSNyJUD2WmipnQkgX6": ("sjWaBiN5UBs", 'Final Call(Live at 日本武道館)'),
    "5ukG5SZtN8EczCw25wa9yD": ("n_N-xjbI6T8", 'Always You(Live at 日本武道館)'),
    "4E5UjtswiW1BXEvuN8YpSf": ("n0T2yP-a4ZU", 'Ashes(Live at 日本武道館)'),
    "2OyRLv0MuCTpHpuTS5xgaw": ("7SjqGuUJmFI", 'Prover(Live at 日本武道館)'),
    "112ZGgNJgHS32JpJSOf1xQ": ("soQlgOl9aaA", 'inside you(Live at 日本武道館)'),
    "10WYC2XMs7hdWfkla5EhHk": ("ebD1KIRC1aU", 'Dome(Live at 日本武道館)'),
    "2XucTwrwLm0ykZpmqfaaTs": ("TAIAQfP0JxY", 'One Reason(Live at 日本武道館)'),
    "64JtP1FmTZR4OV1YkDirjn": ("4VPb2VlIOiQ", 'Ordinary days(Live at 日本武道館)'),
    "3nBsoQQ9lvEqt8RhGPmRi1": ("BDJ0h2kV-iE", 'jam(Live at 日本武道館)'),
    "6blY3zstgaDAou7lnsa2rx": ("u7EIKZA5Odw", 'Again and Again(Live at 日本武道館)'),
    "6y3uYgyTR2vo4sDcvVLwEC": ("ZFHro1xIrGs", 'Runway(Live at 日本武道館)'),
    "4stUUCFBFS5dEgpTllRMgY": ("KRwelk0WPcs", 'Fine Line(Live at 日本武道館)'),
    "4xFH5vLIvinWLhYQ8RALSJ": ("6BDrPnHWwJU", 'Flare(Live at 日本武道館)'),
    "5aZTtZlH5VqnQVtWRPtrjS": ("afsLxDZIYqE", 'Cheat Day (feat. milet)'),
}

ARTIST_QUERY = "milet"
ARTIST_NAME = "milet"
DURATION_TOLERANCE_SEC = 3
SPOTIFY_INTERVAL_SEC = 0.5
ALBUM_INTERVAL_SEC = 0.3
HTTP_UA = "Mozilla/5.0 (compatible; playlist-map-builder/1.0)"
ATV = "MUSIC_VIDEO_TYPE_ATV"

# 版本標記：候選標題含有、而 Spotify 標題沒有的版本字，排序時往後放
VERSION_RE = re.compile(
    r"(?<![a-z])(live|remix|instrumental|inst|tv ?size|acoustic|karaoke|cover|"
    r"ver|version|edit|remaster(?:ed)?|off ?vocal|sped ?up|slowed|nightcore|"
    r"demo|first ?take)(?![a-z])"
    r"|ライブ|リミックス|インスト|カラオケ"
)


def nfkc(s):
    return unicodedata.normalize("NFKC", s or "")


def norm(s):
    """NFKC、小寫、去掉標點與空白，只留字母與數字（含中日文）。"""
    return re.sub(r"[\W_]+", "", nfkc(s).lower())


def strip_parens(s):
    """去掉括號與其中內容，供「僅去括號後相符」的次級判斷用。"""
    return re.sub(r"[\(\[（【][^\)\]）】]*[\)\]）】]", "", nfkc(s))


def version_set(s):
    return {m.group(0).replace(" ", "") for m in VERSION_RE.finditer(nfkc(s).lower())}


def is_milet(artists):
    return any(norm(a.get("name", "")) == norm(ARTIST_NAME) for a in (artists or []))


def fmt_sec(sec):
    if sec is None:
        return "—"
    return f"{int(sec) // 60}:{int(sec) % 60:02d}"


# ---------------------------------------------------------------- 讀取 Spotify 清單
def load_playlist():
    src = LYRICS_JS.read_text(encoding="utf-8")
    pairs = re.findall(r'"id":\s*"([^"]+)",\s*"title":\s*"((?:[^"\\]|\\.)*)"', src)
    tracks = []
    for sid, raw_title in pairs:
        title = json.loads('"' + raw_title + '"')
        tracks.append({"id": sid, "title": title})
    return tracks


# ---------------------------------------------------------------- Spotify 曲長
def fetch_spotify(sid):
    """回傳 (曲長秒數或 None, Spotify 標題或 None, 錯誤訊息或 None)。"""
    url = f"https://open.spotify.com/embed/track/{sid}"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": HTTP_UA})
        with urllib.request.urlopen(req, timeout=20) as resp:
            page = resp.read().decode("utf-8", "replace")
    except Exception as e:  # noqa: BLE001
        return None, None, f"請求失敗：{e}"
    m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', page, re.S)
    if not m:
        return None, None, "找不到 __NEXT_DATA__"
    try:
        data = json.loads(m.group(1))
        entity = data["props"]["pageProps"]["state"]["data"]["entity"]
    except (KeyError, TypeError, json.JSONDecodeError) as e:
        return None, None, f"解析失敗：{e}"
    ms = entity.get("duration")
    dur = ms / 1000.0 if isinstance(ms, (int, float)) else None
    return dur, entity.get("title"), None if dur is not None else "無曲長欄位"


# ---------------------------------------------------------------- YouTube Music 目錄
def find_artist_id(yt):
    results = yt.search(ARTIST_QUERY, filter="artists")
    for r in results:
        if norm(r.get("artist", "")) == norm(ARTIST_NAME) and r.get("browseId"):
            return r["browseId"]
    raise SystemExit("找不到 milet 的藝人頁")


def collect_album_ids(yt, artist_id):
    """專輯與單曲的 browseId（去重）。"""
    art = yt.get_artist(artist_id)
    ids = []
    seen = set()

    def add(item):
        bid = item.get("browseId")
        if bid and bid not in seen:
            seen.add(bid)
            ids.append((bid, item.get("title", "")))

    albums = art.get("albums") or {}
    for item in albums.get("results", []):
        add(item)
    if albums.get("params") and albums.get("browseId"):
        for item in yt.get_artist_albums(albums["browseId"], albums["params"]):
            add(item)
    singles = art.get("singles") or {}
    if singles.get("browseId") and singles.get("params"):
        for item in yt.get_artist_albums(singles["browseId"], singles["params"]):
            add(item)
    else:
        for item in singles.get("results", []):
            add(item)
    return ids


def collect_catalog(yt):
    artist_id = find_artist_id(yt)
    album_ids = collect_album_ids(yt, artist_id)
    print(f"[目錄] 專輯／單曲 {len(album_ids)} 張", flush=True)
    catalog = []
    for i, (bid, name) in enumerate(album_ids, 1):
        try:
            alb = yt.get_album(bid)
        except Exception as e:  # noqa: BLE001
            print(f"  [警告] 無法取得 {name} ({bid})：{e}", flush=True)
            continue
        album_title = alb.get("title", name)
        for t in alb.get("tracks", []):
            if not t.get("videoId"):
                continue
            if not is_milet(t.get("artists")):
                continue
            catalog.append(
                {
                    "videoId": t["videoId"],
                    "title": t.get("title", ""),
                    "duration_seconds": t.get("duration_seconds"),
                    "videoType": t.get("videoType"),
                    "album": album_title,
                    "source": "album",
                }
            )
        time.sleep(ALBUM_INTERVAL_SEC)
    print(f"[目錄] milet 曲目候選 {len(catalog)} 筆", flush=True)
    return catalog


# ---------------------------------------------------------------- 配對
def search_fallback(yt, title):
    """專輯裡找不到時，用「milet + 曲名」搜尋歌曲後援。"""
    out = []
    try:
        results = yt.search(f"{ARTIST_QUERY} {title}", filter="songs")
    except Exception as e:  # noqa: BLE001
        print(f"  [警告] 搜尋失敗 {title}：{e}", flush=True)
        return out
    for r in results:
        if not r.get("videoId") or not is_milet(r.get("artists")):
            continue
        out.append(
            {
                "videoId": r["videoId"],
                "title": r.get("title", ""),
                "duration_seconds": r.get("duration_seconds"),
                "videoType": r.get("videoType"),
                "album": (r.get("album") or {}).get("name") if isinstance(r.get("album"), dict) else r.get("album"),
                "source": "search",
            }
        )
    return out


def is_embeddable(video_id):
    url = (
        "https://www.youtube.com/oembed?url="
        + urllib.parse.quote(f"https://www.youtube.com/watch?v={video_id}", safe="")
        + "&format=json"
    )
    try:
        req = urllib.request.Request(url, headers={"User-Agent": HTTP_UA})
        with urllib.request.urlopen(req, timeout=20) as resp:
            return resp.status == 200, resp.status
    except urllib.error.HTTPError as e:
        return False, e.code
    except Exception:  # noqa: BLE001
        return False, None


def rank_key(cand, spot_dur, spot_versions):
    """越小越好：先比版本字多出來的數量，再比曲長差距。"""
    extra = len(version_set(cand["title"]) - spot_versions)
    diff = abs(cand["duration_seconds"] - spot_dur) if (spot_dur is not None and cand["duration_seconds"] is not None) else 0.0
    return (extra, diff)


def match_track(yt, spot, catalog):
    """回傳 dict：status = confident / uncertain / notfound，並附原因與候選。"""
    title = spot["title"]
    spot_dur = spot["spot_dur"]
    spot_versions = version_set(title)
    key = norm(title)

    exact = [c for c in catalog if norm(c["title"]) == key]
    atv_exact = [c for c in exact if c["videoType"] == ATV]

    # 專輯找不到（或找到的都不是 ATV）→ 後援搜尋
    if not atv_exact:
        seen_ids = {c["videoId"] for c in exact}
        for c in search_fallback(yt, title):
            if c["videoId"] in seen_ids:
                continue
            if norm(c["title"]) == key:
                exact.append(c)
                seen_ids.add(c["videoId"])
        atv_exact = [c for c in exact if c["videoType"] == ATV]

    if not exact:
        loose = [
            c for c in catalog
            if norm(strip_parens(c["title"])) == norm(strip_parens(title))
        ]
        if loose:
            return {
                "status": "uncertain",
                "reason": "標題只有去掉括號後才相符，版本可能不同",
                "candidates": loose,
            }
        return {"status": "notfound", "reason": "專輯與搜尋後援都找不到", "candidates": []}

    if not atv_exact:
        return {
            "status": "uncertain",
            "reason": "只找到非 ATV（MV 或 UGC），未選用",
            "candidates": exact,
        }

    if spot_dur is not None:
        in_tol = [
            c for c in atv_exact
            if c["duration_seconds"] is not None
            and abs(c["duration_seconds"] - spot_dur) <= DURATION_TOLERANCE_SEC
        ]
        if not in_tol:
            return {
                "status": "uncertain",
                "reason": f"標題相符但曲長差距超過 {DURATION_TOLERANCE_SEC} 秒",
                "candidates": atv_exact,
            }
        pool = in_tol
    else:
        pool = atv_exact

    pool_sorted = sorted(pool, key=lambda c: rank_key(c, spot_dur, spot_versions))
    best_key = rank_key(pool_sorted[0], spot_dur, spot_versions)
    tied_ids = {c["videoId"] for c in pool_sorted if rank_key(c, spot_dur, spot_versions) == best_key}
    best = pool_sorted[0]

    if len(tied_ids) > 1:
        return {
            "status": "uncertain",
            "reason": "同級候選有多個不同 videoId，無法判定原版",
            "candidates": pool_sorted,
            "chosen": best,
        }
    if spot_dur is None:
        reason_note = "Spotify 曲長抓不到，僅以標題比對"
    else:
        reason_note = ""
    return {
        "status": "confident",
        "chosen": best,
        "candidates": pool_sorted,
        "note": reason_note,
    }


# ---------------------------------------------------------------- 主流程
def main():
    playlist = load_playlist()
    print(f"[清單] 共 {len(playlist)} 首", flush=True)

    # 增量模式：既有 js/yt_map.js 已收錄（含人工補錄）的曲子沿用，不再比對
    existing = load_existing_map()
    total = len(playlist)
    playlist = [t for t in playlist if t["id"] not in existing and t["id"] not in MANUAL_OVERRIDES]
    print(f"[增量] 既有對照 {len(existing)} 首沿用，本次比對新曲 {len(playlist)} 首", flush=True)
    if not playlist:
        print("[完成] 沒有新曲，不更新 js/yt_map.js，也不產生報告", flush=True)
        return

    yt = YTMusic()
    catalog = collect_catalog(yt)

    # Spotify 曲長
    for i, t in enumerate(playlist, 1):
        dur, sp_title, err = fetch_spotify(t["id"])
        t["spot_dur"] = dur
        t["spot_title"] = sp_title
        t["spot_err"] = err
        time.sleep(SPOTIFY_INTERVAL_SEC)
    print(
        f"[Spotify] 抓到曲長 {sum(1 for t in playlist if t['spot_dur'] is not None)} / {len(playlist)}",
        flush=True,
    )

    confident, uncertain, notfound, noembed = [], [], [], []
    for i, t in enumerate(playlist, 1):
        res = match_track(yt, t, catalog)
        t["match"] = res
        if res["status"] == "confident":
            vid = res["chosen"]["videoId"]
            ok, code = is_embeddable(vid)
            if ok:
                confident.append(t)
            else:
                t["embed_code"] = code
                noembed.append(t)
        elif res["status"] == "uncertain":
            uncertain.append(t)
        else:
            notfound.append(t)
        if i % 20 == 0:
            print(f"  進度 {i}/{len(playlist)}", flush=True)

    # 輸出 js/yt_map.js：既有內容原樣保留，新曲接在最後
    if existing:
        old = OUT_JS.read_text(encoding="utf-8").rstrip()
        assert old.endswith("};")
        lines = [old[:-2].rstrip("\n")]
        if confident:
            lines.append(f"  // {RUN_DATE} 新增（自動比對）")
        auto_ids = set(existing)
    else:
        lines = ["const ytMap = {"]
        auto_ids = set()
    auto_ids |= {t["id"] for t in confident}
    for t in confident:
        title = t["title"].replace("\\", "\\\\").replace("\n", " ")
        vid = t["match"]["chosen"]["videoId"]
        lines.append(f'  "{t["id"]}": "{vid}", // {title}')
    manual = [] if existing else [(sid, vid, title) for sid, (vid, title) in MANUAL_OVERRIDES.items() if sid not in auto_ids]  # 從零重建時才寫入人工補錄
    if manual:
        lines.append("  // 以下為人工補錄（同曲不同專輯上架，或曲長差 4 秒內）")
        for sid, vid, title in manual:
            lines.append(f'  "{sid}": "{vid}", // {title}')
    lines.append("};")
    OUT_JS.write_text("\n".join(lines) + "\n", encoding="utf-8")

    # 輸出 docs/yt_map_report.md
    def cand_line(c):
        return f"`{c['videoId']}` {c['title']}（{c.get('album') or '—'}，{c.get('videoType') or '類型未知'}，曲長 {fmt_sec(c.get('duration_seconds'))}）"

    rep = []
    rep.append(f"# milet YouTube Music 對照表報告（{RUN_DATE}）\n")
    rep.append(f"- 曲庫總數：{total}；既有對照沿用：{total - len(playlist)}")
    rep.append(f"- 本次比對新曲：{len(playlist)}")
    rep.append(f"- 有把握（收錄於 js/yt_map.js）：{len(confident)}")
    rep.append(f"- 不確定（未收錄）：{len(uncertain)}")
    rep.append(f"- 找不到：{len(notfound)}")
    rep.append(f"- 可嵌入檢查失敗（未收錄）：{len(noembed)}")
    rep.append(f"- Spotify 曲長抓不到：{sum(1 for t in playlist if t['spot_dur'] is None)}\n")

    rep.append("## 不確定\n")
    if not uncertain:
        rep.append("無。\n")
    for t in uncertain:
        m = t["match"]
        rep.append(f"### {t['title']}")
        rep.append(f"- Spotify id：`{t['id']}`；Spotify 曲長：{fmt_sec(t['spot_dur'])}")
        rep.append(f"- 原因：{m['reason']}")
        if m.get("chosen"):
            rep.append(f"- 暫定最佳（未收錄）：{cand_line(m['chosen'])}")
        for c in m.get("candidates", [])[:8]:
            rep.append(f"  - 候選：{cand_line(c)}")
        rep.append("")

    rep.append("## 找不到\n")
    if not notfound:
        rep.append("無。\n")
    for t in notfound:
        rep.append(f"- {t['title']}（`{t['id']}`，Spotify 曲長 {fmt_sec(t['spot_dur'])}）")
    rep.append("")

    rep.append("## 不能嵌入\n")
    if not noembed:
        rep.append("無。\n")
    for t in noembed:
        c = t["match"]["chosen"]
        rep.append(f"- {t['title']}（`{t['id']}`）→ {cand_line(c)}；oEmbed 狀態碼 {t.get('embed_code')}")
    rep.append("")

    rep.append("## Spotify 曲長抓取失敗\n")
    miss = [t for t in playlist if t["spot_dur"] is None]
    if not miss:
        rep.append("無。\n")
    for t in miss:
        rep.append(f"- {t['title']}（`{t['id']}`）：{t['spot_err']}")
    rep.append("")

    OUT_REPORT.write_text("\n".join(rep), encoding="utf-8")
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import report_links
    report_links.main(OUT_REPORT)

    print(f"[完成] 收錄 {len(confident)}，不確定 {len(uncertain)}，找不到 {len(notfound)}，不能嵌入 {len(noembed)}", flush=True)
    print(f"[輸出] {OUT_JS}", flush=True)
    print(f"[輸出] {OUT_REPORT}", flush=True)

    # 抽查 3 首（隨機）
    if confident:
        random.seed(20261205)
        for t in random.sample(confident, min(3, len(confident))):
            c = t["match"]["chosen"]
            print(
                f"[抽查] 清單「{t['title']}」 Spotify 曲長 {fmt_sec(t['spot_dur'])}"
                f" | YT 標題「{c['title']}」 曲長 {fmt_sec(c['duration_seconds'])} videoId {c['videoId']}",
                flush=True,
            )


if __name__ == "__main__":
    sys.exit(main())
