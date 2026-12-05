# 評估：把播放來源從 Spotify 改成 YouTube Music

日期：2026-12-05

## 結論

可以改。工作量不大：大約要改 `app.js` 的 120 行，再補一份對照表（156 首曲子對應 YouTube videoId），對照表可以用腳本產出。

前提是要接受下列限制：網頁不能嵌入 `music.youtube.com` 本身，因為它禁止被 iframe 嵌入。實際做法是用 **YouTube IFrame Player API** 播放 YouTube Music 上同一首歌的 videoId，也就是唱片公司上架的「Topic／Art Track」音源影片。音源和 YouTube Music 播放的是同一份，只是播放器換成 YouTube 的播放器。

## 現況：Spotify 綁在哪裡

| 位置 | 內容 |
|---|---|
| `index.html` | 載入 `open.spotify.com/embed/iframe-api/v1` 腳本，用 `#embed-iframe` 當容器 |
| `js/app.js:260-292` | `onSpotifyIframeApiReady`，用 `createController` 載入 `spotify:track:<id>` |
| `js/app.js:297-430` | `handlePlaybackUpdate(data)` 讀取 `position`、`duration`、`isPaused`、`playingURI`：判斷曲子是否結束、依比例自動捲動歌詞，並偵測使用者在 embed 裡換歌 |
| `js/app.js:469-480` | `playTrack` 呼叫 `loadUri()`、`play()` |
| `js/app.js:202` | Start 按鈕呼叫 `embedController.play()` |
| `js/lyrics_db.js` | 每首曲子的 `id` 是 **Spotify track ID**。播放歷史（localStorage）、側欄和 active 狀態都用它當 key |

歌詞沒有逐行時間軸，自動捲動只用「播放位置 ÷ 曲長」的比例計算。換成 YouTube 後，同樣只要能拿到這兩個數字就能沿用。

## 改法

1. **資料**：不改動 `lyrics_db.js` 的 `id`，以免播放歷史、`sync_obsidian_lyrics.py` 和既有網址失效。另外新增 `js/yt_map.js`，內容是 `{ "<spotifyId>": "<youtubeVideoId>", ... }`。
2. **播放器轉接層**：把 Spotify 的那一段換成 `onYouTubeIframeAPIReady` 和 `new YT.Player(...)`。
   - `loadUri(...)` 改成 `player.loadVideoById(ytId)`
   - `play()` 改成 `player.playVideo()`
   - YouTube 沒有 Spotify `playback_update` 那種連續回報的事件，要用 `setInterval`（約 250ms）輪詢 `getCurrentTime()`、`getDuration()`、`getPlayerState()`，組成同樣格式的 `{position, duration, isPaused, playingURI}` 再交給 `handlePlaybackUpdate`。如此一來，歌詞捲動和循環邏輯幾乎不用改。
   - 判斷曲子結束時，改聽 `onStateChange === YT.PlayerState.ENDED`，比「位置接近曲長」更可靠。
   - 監聽 `onError`（101／150 代表禁止嵌入）時自動跳下一首，避免卡住。
3. **（選擇性）雙來源切換**：保留 Spotify 的程式碼，加一個切換鈕或網址參數 `?src=yt`。對不到 YouTube 的曲子就退回 Spotify。

## 對照表怎麼產出

用 `ytmusicapi`（非官方、免登入）以「milet + 曲名」搜尋，只取 `filter="songs"` 的結果，再用 YouTube oEmbed 檢查能不能嵌入。

**實測 5 首（2026-12-05）**：inside you、Anytime Anywhere、Fly High、絆ノ奇跡 都對得到，而且可以嵌入。**Made of Glass** 卻對到另一首歌（Shed a light），所以只靠名稱搜尋會出錯。

建議做法：
- 腳本比對 Spotify 曲長與 YouTube 曲長（誤差在 ±3 秒內才自動採用），其餘列成待人工確認的清單；或者依專輯抓 `get_album` 的曲目，準確度會更高。
- 對照表產出後，人工抽查一次，特別是同名、Live 版、Remix 版的曲子。

## 風險與限制

- **禁止嵌入**：oEmbed 通過不代表一定能播，部分唱片公司的影片要實際播放時才會回傳錯誤 150。上線前要用腳本或瀏覽器逐首實際載入驗證。
- **廣告**：沒有登入 YouTube Premium 的瀏覽器，嵌入播放時可能出現廣告；登入 Premium 的瀏覽器通常不會有。
- **背景播放**：桌面瀏覽器沒問題；手機瀏覽器切到背景時，YouTube 嵌入播放器常會暫停，Spotify embed 也有類似問題。
- **嵌入播放器 UI 換歌**：YouTube 播放器裡點相關影片會跳出清單外，可以用 `rel=0` 減少這種情況。偵測到 videoId 不在對照表時，應忽略或跳回原曲。
- **曲長不同**：MV 版前後常有片頭片尾，所以要選 Art Track 而不是 MV，否則依比例捲動的歌詞會對不準。

## 決定與進度（2026-12-05）

- 分支 `feat/youtube-player`：預設用 YouTube 播放；Spotify 版保留作備援，網址加 `?player=s` 切成 Spotify，`?player=y` 強制 YouTube（舊參數 `?src=spotify` 仍可用）。
- 對照表 `js/yt_map.js` 由 `scripts/build_yt_map.py` 自動比對產出，共 119 首，另外人工補錄 5 首，合計 124／156。
- 沒有對照的 32 首（大多是 Live at 日本武道館版本，或日文標題搜尋不到的曲子）在 YouTube 模式下不出現，明細見 `docs/yt_map_report-20261205.md`。
- 2026-12-05 補齊：依平哥找到的連結與兩張武道館專輯補錄，**156／156 首全數收錄**。
- 以後新增曲子時重跑 `scripts/build_yt_map.py`（增量模式）：只比對 `js/yt_map.js` 裡還沒有的曲子，新曲接在對照表最後，另外產生 `docs/yt_map_report-<日期>.md`。
