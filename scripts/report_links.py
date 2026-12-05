"""為 docs/yt_map_report.md 加上可點的連結，並附「已收錄」清單。

- 報告裡用反引號標示的 YouTube videoId（11 碼）→ YouTube Music 連結
- Spotify track ID（22 碼）→ Spotify 連結
- 「找不到」的曲子 → 附 YouTube Music 搜尋連結
- 依 js/yt_map.js 產生「已收錄」表格（含 YouTube Music 與 Spotify 連結）

可重複執行（不會重複加連結）。build_yt_map.py 輸出報告後會自動呼叫；
也可以單獨執行：python3 scripts/report_links.py [報告路徑]（省略則處理最新一份 docs/yt_map_report-*.md）
"""
import re
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
YT_MAP_JS = ROOT / "js" / "yt_map.js"

YTM = "https://music.youtube.com/watch?v={}"
SPOT = "https://open.spotify.com/track/{}"
LISTED_HEADER = "## 已收錄（js/yt_map.js）"


def linkify(text: str, ytmap_js: str) -> str:
    # 先移除舊的「已收錄」節，避免重複
    if LISTED_HEADER in text:
        text = text[: text.index(LISTED_HEADER)].rstrip() + "\n"

    # 反引號 ID → 連結（前面已是「[」的表示已處理過）
    text = re.sub(r"(?<!\[)`([A-Za-z0-9_-]{11})`", lambda m: f"[`{m.group(1)}`]({YTM.format(m.group(1))})", text)
    text = re.sub(r"(?<!\[)`([A-Za-z0-9]{22})`", lambda m: f"[`{m.group(1)}`]({SPOT.format(m.group(1))})", text)

    # 「找不到」節：每行附搜尋連結
    out, section = [], None
    for line in text.split("\n"):
        if line.startswith("## "):
            section = line
        if section == "## 找不到" and line.startswith("- ") and "🔍" not in line:
            title = line[2:].split("（")[0]
            q = urllib.parse.quote(f"milet {title}")
            line += f" 🔍 [YouTube Music 搜尋](https://music.youtube.com/search?q={q})"
        out.append(line)
    text = "\n".join(out).rstrip() + "\n"

    # 已收錄清單
    rows = re.findall(r'"([A-Za-z0-9]{22})":\s*"([A-Za-z0-9_-]{11})",\s*//\s*(.*)', ytmap_js)
    if rows:
        text += f"\n{LISTED_HEADER}\n\n共 {len(rows)} 首。\n\n| 曲名 | YouTube Music | Spotify |\n|---|---|---|\n"
        for sid, vid, title in rows:
            t = title.strip().replace("|", "\\|")
            text += f"| {t} | [▶ {vid}]({YTM.format(vid)}) | [Spotify]({SPOT.format(sid)}) |\n"
    return text


def main(report=None):
    if report is None:
        report = sorted((ROOT / "docs").glob("yt_map_report-*.md"))[-1]
    report = Path(report)
    report.write_text(
        linkify(report.read_text(encoding="utf-8"), YT_MAP_JS.read_text(encoding="utf-8")),
        encoding="utf-8",
    )
    print(f"[輸出] {report}")


if __name__ == "__main__":
    import sys
    main(sys.argv[1] if len(sys.argv) > 1 else None)
