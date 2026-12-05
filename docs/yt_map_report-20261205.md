# milet YouTube Music 對照表報告

- 清單總數：156
- 有把握（收錄於 js/yt_map.js）：119
- 不確定（未收錄）：19
- 找不到：18
- 可嵌入檢查失敗（未收錄）：0
- Spotify 曲長抓不到：0

> <sup>20261205 補註。</sup> #Claude/Sonnet-5-5/Code <sup>小蒂兒記。</sup>
> 依平哥找到的連結與兩張武道館專輯複查後，**156 首全數收錄**（自動比對 119 首＋人工補錄 37 首）。下方「不確定」「找不到」各首均已加註 ✅ 採用的 videoId；人工補錄者都確認過可嵌入，且與 Spotify 曲長相差 1 秒內。
> 註：本報告由 `scripts/build_yt_map.py` 產生，重跑會覆蓋這些註記；人工補錄已寫入該腳本的 `MANUAL_OVERRIDES`，對照表不受影響。
> <sup>20261205 補註。</sup> #Claude/Sonnet-5-5/Code <sup>小蒂兒記。</sup> 本檔改名為 `yt_map_report-20261205.md`，作為歷史紀錄。以後重跑腳本只會比對 `js/yt_map.js` 裡還沒有的新曲，另外產生 `yt_map_report-<日期>.md`，不會覆蓋本檔。

## 不確定

### Fire Arrow
- Spotify id：[`5mAQI2SXYGhyGyfvEVjEaT`](https://open.spotify.com/track/5mAQI2SXYGhyGyfvEVjEaT)；Spotify 曲長：3:32
- 原因：標題相符但曲長差距超過 3 秒
  - 候選：[`GLPqZl_4gxM`](https://music.youtube.com/watch?v=GLPqZl_4gxM) Fire Arrow（eyes，MUSIC_VIDEO_TYPE_ATV，曲長 3:36）
- ✅ 已收錄 [`vwGj-pSgwww`](https://music.youtube.com/watch?v=vwGj-pSgwww)（YT 曲長 3:33，可嵌入）：改用曲長更接近的另一份音源（原人工補錄 GLPqZl_4gxM 為 3:36）

### jam
- Spotify id：[`1fMuHK8DWgtSiNrEi5hTSn`](https://open.spotify.com/track/1fMuHK8DWgtSiNrEi5hTSn)；Spotify 曲長：3:25
- 原因：標題只有去掉括號後才相符，版本可能不同
  - 候選：[`BUbV10yimhI`](https://music.youtube.com/watch?v=BUbV10yimhI) jam (feat. iri)（visions，MUSIC_VIDEO_TYPE_ATV，曲長 3:26）
- ✅ 已收錄 [`BUbV10yimhI`](https://music.youtube.com/watch?v=BUbV10yimhI)（YT 曲長 3:26，可嵌入）：維持前次人工補錄

### Flare
- Spotify id：[`64fy82xfHKKcJenT2vOwWX`](https://open.spotify.com/track/64fy82xfHKKcJenT2vOwWX)；Spotify 曲長：3:55
- 原因：同級候選有多個不同 videoId，無法判定原版
- 暫定最佳（未收錄）：[`bJyM5gROhK8`](https://music.youtube.com/watch?v=bJyM5gROhK8) Flare（5am，MUSIC_VIDEO_TYPE_ATV，曲長 3:55）
  - 候選：[`bJyM5gROhK8`](https://music.youtube.com/watch?v=bJyM5gROhK8) Flare（5am，MUSIC_VIDEO_TYPE_ATV，曲長 3:55）
  - 候選：[`teOh3lKKU20`](https://music.youtube.com/watch?v=teOh3lKKU20) Flare（Flare，MUSIC_VIDEO_TYPE_ATV，曲長 3:55）
- ✅ 已收錄 [`bJyM5gROhK8`](https://music.youtube.com/watch?v=bJyM5gROhK8)（YT 曲長 3:55，可嵌入）：維持前次人工補錄（兩候選同曲長，皆為音源版）

### Higher
- Spotify id：[`79TlP0sKVFyCHazSXYKeI6`](https://open.spotify.com/track/79TlP0sKVFyCHazSXYKeI6)；Spotify 曲長：3:43
- 原因：同級候選有多個不同 videoId，無法判定原版
- 暫定最佳（未收錄）：[`oiMye9rSxsU`](https://music.youtube.com/watch?v=oiMye9rSxsU) Higher（Made of Glass，MUSIC_VIDEO_TYPE_ATV，曲長 3:44）
  - 候選：[`oiMye9rSxsU`](https://music.youtube.com/watch?v=oiMye9rSxsU) Higher（Made of Glass，MUSIC_VIDEO_TYPE_ATV，曲長 3:44）
  - 候選：[`kf9O7f4asYM`](https://music.youtube.com/watch?v=kf9O7f4asYM) Higher（Anytime Anywhere，MUSIC_VIDEO_TYPE_ATV，曲長 3:44）
- ✅ 已收錄 [`oiMye9rSxsU`](https://music.youtube.com/watch?v=oiMye9rSxsU)（YT 曲長 3:44，可嵌入）：維持前次人工補錄（兩候選同曲長，皆為音源版）

### Walkin' In My Lane(Live at 日本武道館)
- Spotify id：[`6Z4AkZ7t1LiebfDzb5QysL`](https://open.spotify.com/track/6Z4AkZ7t1LiebfDzb5QysL)；Spotify 曲長：4:07
- 原因：標題只有去掉括號後才相符，版本可能不同
  - 候選：[`heqtvGnFDyA`](https://music.youtube.com/watch?v=heqtvGnFDyA) Walkin' In My Lane（5am，MUSIC_VIDEO_TYPE_OMV，曲長 4:02）
  - 候選：[`heqtvGnFDyA`](https://music.youtube.com/watch?v=heqtvGnFDyA) Walkin' In My Lane（Walkin' In My Lane，MUSIC_VIDEO_TYPE_OMV，曲長 4:01）
- ✅ 已收錄 [`RxxwdXBggr8`](https://music.youtube.com/watch?v=RxxwdXBggr8)（YT 曲長 4:08，可嵌入）：（武道館專輯）

### Final Call(Live at 日本武道館)
- Spotify id：[`26fgFSNyJUD2WmipnQkgX6`](https://open.spotify.com/track/26fgFSNyJUD2WmipnQkgX6)；Spotify 曲長：3:32
- 原因：標題只有去掉括號後才相符，版本可能不同
  - 候選：[`Jo9qHqHkIqI`](https://music.youtube.com/watch?v=Jo9qHqHkIqI) Final Call（5am，MUSIC_VIDEO_TYPE_OMV，曲長 3:36）
  - 候選：[`Jo9qHqHkIqI`](https://music.youtube.com/watch?v=Jo9qHqHkIqI) Final Call（milet X Toru，MUSIC_VIDEO_TYPE_OMV，曲長 3:35）
  - 候選：[`Jo9qHqHkIqI`](https://music.youtube.com/watch?v=Jo9qHqHkIqI) Final Call（Final Call，MUSIC_VIDEO_TYPE_OMV，曲長 3:35）
- ✅ 已收錄 [`sjWaBiN5UBs`](https://music.youtube.com/watch?v=sjWaBiN5UBs)（YT 曲長 3:33，可嵌入）：（武道館專輯）

### Always You(Live at 日本武道館)
- Spotify id：[`5ukG5SZtN8EczCw25wa9yD`](https://open.spotify.com/track/5ukG5SZtN8EczCw25wa9yD)；Spotify 曲長：4:15
- 原因：標題只有去掉括號後才相符，版本可能不同
  - 候選：[`96aBmdfeUwQ`](https://music.youtube.com/watch?v=96aBmdfeUwQ) Always You (5am mix)（5am，MUSIC_VIDEO_TYPE_OMV，曲長 4:04）
  - 候選：[`96aBmdfeUwQ`](https://music.youtube.com/watch?v=96aBmdfeUwQ) Always You（Always You，MUSIC_VIDEO_TYPE_OMV，曲長 4:05）
- ✅ 已收錄 [`n_N-xjbI6T8`](https://music.youtube.com/watch?v=n_N-xjbI6T8)（YT 曲長 4:15，可嵌入）：（武道館專輯）

### Ashes(Live at 日本武道館)
- Spotify id：[`4E5UjtswiW1BXEvuN8YpSf`](https://open.spotify.com/track/4E5UjtswiW1BXEvuN8YpSf)；Spotify 曲長：5:04
- 原因：標題只有去掉括號後才相符，版本可能不同
  - 候選：[`6AIHzY1T0fw`](https://music.youtube.com/watch?v=6AIHzY1T0fw) Ashes（Who I Am，MUSIC_VIDEO_TYPE_ATV，曲長 4:25）
- ✅ 已收錄 [`n0T2yP-a4ZU`](https://music.youtube.com/watch?v=n0T2yP-a4ZU)（YT 曲長 5:04，可嵌入）：（武道館專輯）

### Prover(Live at 日本武道館)
- Spotify id：[`2OyRLv0MuCTpHpuTS5xgaw`](https://open.spotify.com/track/2OyRLv0MuCTpHpuTS5xgaw)；Spotify 曲長：4:07
- 原因：標題只有去掉括號後才相符，版本可能不同
  - 候選：[`5qftJ2P3lrQ`](https://music.youtube.com/watch?v=5qftJ2P3lrQ) Prover（eyes，MUSIC_VIDEO_TYPE_OMV，曲長 4:02）
  - 候選：[`JTk8DTaHB_g`](https://music.youtube.com/watch?v=JTk8DTaHB_g) Prover (Live at Nippon Budokan "Ray of Water")（milet Live at Nippon Budokan "Ray of Water"，MUSIC_VIDEO_TYPE_ATV，曲長 3:39）
  - 候選：[`5qftJ2P3lrQ`](https://music.youtube.com/watch?v=5qftJ2P3lrQ) Prover（Prover / Tell me，MUSIC_VIDEO_TYPE_OMV，曲長 4:02）
  - 候選：[`5qftJ2P3lrQ`](https://music.youtube.com/watch?v=5qftJ2P3lrQ) Prover（Prover，MUSIC_VIDEO_TYPE_OMV，曲長 4:02）
- ✅ 已收錄 [`7SjqGuUJmFI`](https://music.youtube.com/watch?v=7SjqGuUJmFI)（YT 曲長 4:07，可嵌入）：（武道館專輯）

### inside you(Live at 日本武道館)
- Spotify id：[`112ZGgNJgHS32JpJSOf1xQ`](https://open.spotify.com/track/112ZGgNJgHS32JpJSOf1xQ)；Spotify 曲長：3:46
- 原因：標題只有去掉括號後才相符，版本可能不同
  - 候選：[`pHLC_uhnrxk`](https://music.youtube.com/watch?v=pHLC_uhnrxk) Inside You（eyes，MUSIC_VIDEO_TYPE_OMV，曲長 3:43）
  - 候選：[`09rZLnKs1u0`](https://music.youtube.com/watch?v=09rZLnKs1u0) inside you (Live at Nippon Budokan "Ray of Water")（milet Live at Nippon Budokan "Ray of Water"，MUSIC_VIDEO_TYPE_ATV，曲長 2:33）
  - 候選：[`pHLC_uhnrxk`](https://music.youtube.com/watch?v=pHLC_uhnrxk) Inside You（milet X Toru，MUSIC_VIDEO_TYPE_OMV，曲長 3:42）
  - 候選：[`pHLC_uhnrxk`](https://music.youtube.com/watch?v=pHLC_uhnrxk) Inside You（Inside You EP，MUSIC_VIDEO_TYPE_OMV，曲長 3:42）
  - 候選：[`pHLC_uhnrxk`](https://music.youtube.com/watch?v=pHLC_uhnrxk) Inside You（Inside You，MUSIC_VIDEO_TYPE_OMV，曲長 3:42）
- ✅ 已收錄 [`soQlgOl9aaA`](https://music.youtube.com/watch?v=soQlgOl9aaA)（YT 曲長 3:47，可嵌入）：專輯該軌實際播放的是 1chorus EDIT 影片（RmOoC9VxxYA，2:29），另搜到音源版採用

### Dome(Live at 日本武道館)
- Spotify id：[`10WYC2XMs7hdWfkla5EhHk`](https://open.spotify.com/track/10WYC2XMs7hdWfkla5EhHk)；Spotify 曲長：3:41
- 原因：標題只有去掉括號後才相符，版本可能不同
  - 候選：[`7bUC0cR3d5c`](https://music.youtube.com/watch?v=7bUC0cR3d5c) Dome（eyes，MUSIC_VIDEO_TYPE_OMV，曲長 3:44）
- ✅ 已收錄 [`ebD1KIRC1aU`](https://music.youtube.com/watch?v=ebD1KIRC1aU)（YT 曲長 3:42，可嵌入）：（武道館專輯）

### One Reason(Live at 日本武道館)
- Spotify id：[`2XucTwrwLm0ykZpmqfaaTs`](https://open.spotify.com/track/2XucTwrwLm0ykZpmqfaaTs)；Spotify 曲長：4:27
- 原因：標題只有去掉括號後才相符，版本可能不同
  - 候選：[`NaO32afxJZM`](https://music.youtube.com/watch?v=NaO32afxJZM) One Reason（visions，MUSIC_VIDEO_TYPE_OMV，曲長 4:14）
  - 候選：[`NaO32afxJZM`](https://music.youtube.com/watch?v=NaO32afxJZM) One Reason（milet X Toru，MUSIC_VIDEO_TYPE_OMV，曲長 4:14）
- ✅ 已收錄 [`TAIAQfP0JxY`](https://music.youtube.com/watch?v=TAIAQfP0JxY)（YT 曲長 4:27，可嵌入）：（武道館專輯）

### Ordinary days(Live at 日本武道館)
- Spotify id：[`64JtP1FmTZR4OV1YkDirjn`](https://open.spotify.com/track/64JtP1FmTZR4OV1YkDirjn)；Spotify 曲長：8:24
- 原因：標題只有去掉括號後才相符，版本可能不同
  - 候選：[`oPdIjsctolE`](https://music.youtube.com/watch?v=oPdIjsctolE) Ordinary days（visions，MUSIC_VIDEO_TYPE_OMV，曲長 4:31）
  - 候選：[`oPdIjsctolE`](https://music.youtube.com/watch?v=oPdIjsctolE) Ordinary days（Ordinary days，MUSIC_VIDEO_TYPE_OMV，曲長 4:32）
  - 候選：[`oPdIjsctolE`](https://music.youtube.com/watch?v=oPdIjsctolE) Ordinary days（Ordinary days，MUSIC_VIDEO_TYPE_OMV，曲長 4:32）
- ✅ 已收錄 [`4VPb2VlIOiQ`](https://music.youtube.com/watch?v=4VPb2VlIOiQ)（YT 曲長 8:25，可嵌入）：（武道館專輯）

### jam(Live at 日本武道館)
- Spotify id：[`3nBsoQQ9lvEqt8RhGPmRi1`](https://open.spotify.com/track/3nBsoQQ9lvEqt8RhGPmRi1)；Spotify 曲長：3:53
- 原因：標題只有去掉括號後才相符，版本可能不同
  - 候選：[`BUbV10yimhI`](https://music.youtube.com/watch?v=BUbV10yimhI) jam (feat. iri)（visions，MUSIC_VIDEO_TYPE_ATV，曲長 3:26）
- ✅ 已收錄 [`BDJ0h2kV-iE`](https://music.youtube.com/watch?v=BDJ0h2kV-iE)（YT 曲長 3:54，可嵌入）：（武道館專輯）

### Again and Again(Live at 日本武道館)
- Spotify id：[`6blY3zstgaDAou7lnsa2rx`](https://open.spotify.com/track/6blY3zstgaDAou7lnsa2rx)；Spotify 曲長：1:45
- 原因：標題只有去掉括號後才相符，版本可能不同
  - 候選：[`yrM_hIJ40do`](https://music.youtube.com/watch?v=yrM_hIJ40do) Again and Again (eyes mix)（eyes，MUSIC_VIDEO_TYPE_OMV，曲長 3:55）
  - 候選：[`zp8edsWI8eA`](https://music.youtube.com/watch?v=zp8edsWI8eA) Again and Again (Live at Nippon Budokan "Ray of Water")（milet Live at Nippon Budokan "Ray of Water"，MUSIC_VIDEO_TYPE_ATV，曲長 4:37）
  - 候選：[`yrM_hIJ40do`](https://music.youtube.com/watch?v=yrM_hIJ40do) Again and Again（Inside You EP，MUSIC_VIDEO_TYPE_OMV，曲長 3:30）
- ✅ 已收錄 [`u7EIKZA5Odw`](https://music.youtube.com/watch?v=u7EIKZA5Odw)（YT 曲長 1:45，可嵌入）：（武道館專輯）

### Runway(Live at 日本武道館)
- Spotify id：[`6y3uYgyTR2vo4sDcvVLwEC`](https://open.spotify.com/track/6y3uYgyTR2vo4sDcvVLwEC)；Spotify 曲長：2:41
- 原因：標題只有去掉括號後才相符，版本可能不同
  - 候選：[`0HUlhrlX52Q`](https://music.youtube.com/watch?v=0HUlhrlX52Q) Runway（Wonderland EP，MUSIC_VIDEO_TYPE_OMV，曲長 3:26）
- ✅ 已收錄 [`ZFHro1xIrGs`](https://music.youtube.com/watch?v=ZFHro1xIrGs)（YT 曲長 2:42，可嵌入）：（武道館專輯）

### Fine Line(Live at 日本武道館)
- Spotify id：[`4stUUCFBFS5dEgpTllRMgY`](https://open.spotify.com/track/4stUUCFBFS5dEgpTllRMgY)；Spotify 曲長：3:49
- 原因：標題只有去掉括號後才相符，版本可能不同
  - 候選：[`nbD428Y_mbs`](https://music.youtube.com/watch?v=nbD428Y_mbs) Fine Line (Live at Nippon Budokan "Ray of Water")（milet Live at Nippon Budokan "Ray of Water"，MUSIC_VIDEO_TYPE_ATV，曲長 3:37）
  - 候選：[`SX93Ne9T_ow`](https://music.youtube.com/watch?v=SX93Ne9T_ow) Fine Line（Drown / You & I，MUSIC_VIDEO_TYPE_ATV，曲長 3:22）
- ✅ 已收錄 [`KRwelk0WPcs`](https://music.youtube.com/watch?v=KRwelk0WPcs)（YT 曲長 3:49，可嵌入）：（武道館專輯）

### Flare(Live at 日本武道館)
- Spotify id：[`4xFH5vLIvinWLhYQ8RALSJ`](https://open.spotify.com/track/4xFH5vLIvinWLhYQ8RALSJ)；Spotify 曲長：4:32
- 原因：標題只有去掉括號後才相符，版本可能不同
  - 候選：[`f-3ctW5IBuk`](https://music.youtube.com/watch?v=f-3ctW5IBuk) Flare（5am，MUSIC_VIDEO_TYPE_OMV，曲長 3:55）
  - 候選：[`f-3ctW5IBuk`](https://music.youtube.com/watch?v=f-3ctW5IBuk) Flare（Flare，MUSIC_VIDEO_TYPE_OMV，曲長 3:56）
  - 候選：[`f-3ctW5IBuk`](https://music.youtube.com/watch?v=f-3ctW5IBuk) Flare（Flare，MUSIC_VIDEO_TYPE_OMV，曲長 3:55）
- ✅ 已收錄 [`6BDrPnHWwJU`](https://music.youtube.com/watch?v=6BDrPnHWwJU)（YT 曲長 4:33，可嵌入）：（武道館專輯）

### Cheat Day (feat. milet)
- Spotify id：[`5aZTtZlH5VqnQVtWRPtrjS`](https://open.spotify.com/track/5aZTtZlH5VqnQVtWRPtrjS)；Spotify 曲長：3:13
- 原因：標題只有去掉括號後才相符，版本可能不同
  - 候選：[`3O23UKsNB2Y`](https://music.youtube.com/watch?v=3O23UKsNB2Y) Cheat Day（Cheat Day，MUSIC_VIDEO_TYPE_OMV，曲長 3:14）
- ✅ 已收錄 [`afsLxDZIYqE`](https://music.youtube.com/watch?v=afsLxDZIYqE)（YT 曲長 3:13，可嵌入）：改用音源版（Jason Chan, milet）；原候選為 MV，實際 3:23

## 找不到

- 航海前夜（[`65DlhKHO2oQNat7V2iXGIy`](https://open.spotify.com/track/65DlhKHO2oQNat7V2iXGIy)，Spotify 曲長 3:49） 🔍 [YouTube Music 搜尋](https://music.youtube.com/search?q=milet%20%E8%88%AA%E6%B5%B7%E5%89%8D%E5%A4%9C)
  - 平哥找到： #R <sup>20261205 19:51</sup> 覺得沒有很難找，不過沒關係，就人工吧：[YouTube Music](https://music.youtube.com/watch?v=PlTXDqFILiQ)
  - ✅ 已收錄 [`PlTXDqFILiQ`](https://music.youtube.com/watch?v=PlTXDqFILiQ)（YT 曲長 3:50，可嵌入）：平哥找到，採用
- Reiwa（[`4attjPgOtka3c2wqZrTDPI`](https://open.spotify.com/track/4attjPgOtka3c2wqZrTDPI)，Spotify 曲長 4:45） 🔍 [YouTube Music 搜尋](https://music.youtube.com/search?q=milet%20Reiwa)
  - 平哥找到：[Reiwa (合作演出：Milet) | YouTube Music](https://music.youtube.com/watch?v=y7GfwidYwgc)
  - ✅ 已收錄 [`y7GfwidYwgc`](https://music.youtube.com/watch?v=y7GfwidYwgc)（YT 曲長 4:46，可嵌入）：平哥找到，採用
- レッドネオン（[`1mAkfI6N1DSa8Z0jcuJOum`](https://open.spotify.com/track/1mAkfI6N1DSa8Z0jcuJOum)，Spotify 曲長 4:17） 🔍 [YouTube Music 搜尋](https://music.youtube.com/search?q=milet%20%E3%83%AC%E3%83%83%E3%83%89%E3%83%8D%E3%82%AA%E3%83%B3)
  - 平哥找到：[レッドネオン - Red Neon | YouTube Music](https://music.youtube.com/watch?v=aVvSi7r35hM)
  - ✅ 已收錄 [`aVvSi7r35hM`](https://music.youtube.com/watch?v=aVvSi7r35hM)（YT 曲長 4:17，可嵌入）：平哥找到，採用
- Future Tone Bender（[`5Ed03SNdYyL69YsW0pOfEz`](https://open.spotify.com/track/5Ed03SNdYyL69YsW0pOfEz)，Spotify 曲長 3:52） 🔍 [YouTube Music 搜尋](https://music.youtube.com/search?q=milet%20Future%20Tone%20Bender)
  - 平哥找到：[YouTube Music](https://music.youtube.com/watch?v=Mo4sRyy7AIU)
  - ✅ 已收錄 [`lE_JwmTi_fc`](https://music.youtube.com/watch?v=lE_JwmTi_fc)（YT 曲長 3:52，可嵌入）：改用音源版；平哥找到的是 MV（[`Mo4sRyy7AIU`](https://music.youtube.com/watch?v=Mo4sRyy7AIU)，3:58，比 Spotify 多 6 秒）
- おもかげ (produced by Vaundy)（[`6ts1KCOudfDYXYfyWtq0k1`](https://open.spotify.com/track/6ts1KCOudfDYXYfyWtq0k1)，Spotify 曲長 3:08） 🔍 [YouTube Music 搜尋](https://music.youtube.com/search?q=milet%20%E3%81%8A%E3%82%82%E3%81%8B%E3%81%92%20%28produced%20by%20Vaundy%29)
  - 平哥找到：[YouTube Music](https://music.youtube.com/watch?v=jg-uSq64Ru8)
  - ✅ 已收錄 [`jg-uSq64Ru8`](https://music.youtube.com/watch?v=jg-uSq64Ru8)（YT 曲長 3:08，可嵌入）：平哥找到，採用
- 邂逅（[`4hvEsIJr5MlTVKF68qRcWB`](https://open.spotify.com/track/4hvEsIJr5MlTVKF68qRcWB)，Spotify 曲長 4:15） 🔍 [YouTube Music 搜尋](https://music.youtube.com/search?q=milet%20%E9%82%82%E9%80%85)
  - 平哥找到：[邂逅 - Kaikou | YouTube Music](https://music.youtube.com/watch?v=A6sGWPr8B1I)
  - ✅ 已收錄 [`A6sGWPr8B1I`](https://music.youtube.com/watch?v=A6sGWPr8B1I)（YT 曲長 4:15，可嵌入）：平哥找到，採用
- Fly High - Orchestra Ver.（[`4em6DN3DvQKTQH8dms0KGy`](https://open.spotify.com/track/4em6DN3DvQKTQH8dms0KGy)，Spotify 曲長 3:54） 🔍 [YouTube Music 搜尋](https://music.youtube.com/search?q=milet%20Fly%20High%20-%20Orchestra%20Ver.)
  - 平哥找到：[Fly High (Orchestra Ver.) - Fly High (Orchestra Version) | YouTube Music](https://music.youtube.com/watch?v=KDM4nDP92fY)
  - ✅ 已收錄 [`KDM4nDP92fY`](https://music.youtube.com/watch?v=KDM4nDP92fY)（YT 曲長 3:54，可嵌入）：平哥找到，採用
- 絆ノ奇跡（[`22US8etZJDzJoLP19uTqdg`](https://open.spotify.com/track/22US8etZJDzJoLP19uTqdg)，Spotify 曲長 3:43） 🔍 [YouTube Music 搜尋](https://music.youtube.com/search?q=milet%20%E7%B5%86%E3%83%8E%E5%A5%87%E8%B7%A1)
  - 平哥找到：[YouTube Music](https://music.youtube.com/watch?v=0N3j1erm3-Y)
  - ✅ 已收錄 [`0N3j1erm3-Y`](https://music.youtube.com/watch?v=0N3j1erm3-Y)（YT 曲長 3:43，可嵌入）：前次已人工補錄，與平哥找到的相同
- コイコガレ（[`4ElhOPvkuYS9S25ylXqzTk`](https://open.spotify.com/track/4ElhOPvkuYS9S25ylXqzTk)，Spotify 曲長 3:35） 🔍 [YouTube Music 搜尋](https://music.youtube.com/search?q=milet%20%E3%82%B3%E3%82%A4%E3%82%B3%E3%82%AC%E3%83%AC)
  - 平哥找到：[milet×MAN WITH A MISSION「コイコガレ」MUSIC VIDEO(テレビアニメ「鬼滅の刃」刀鍛冶の里編 エンディングテーマ) | YouTube Music](https://music.youtube.com/watch?v=vZUyKVE9dus)
  - ✅ 已收錄 [`QRVCYznn3J4`](https://music.youtube.com/watch?v=QRVCYznn3J4)（YT 曲長 3:36，可嵌入）：改用音源版；平哥找到的是 MV（[`vZUyKVE9dus`](https://music.youtube.com/watch?v=vZUyKVE9dus)，3:45，比 Spotify 多 10 秒）
- Noёl In July（[`0trOO8fKLKqEoV0fWm39l5`](https://open.spotify.com/track/0trOO8fKLKqEoV0fWm39l5)，Spotify 曲長 4:46） 🔍 [YouTube Music 搜尋](https://music.youtube.com/search?q=milet%20No%D1%91l%20In%20July)
  - 平哥找到：[Noёl In July - Noel In July | YouTube Music](https://music.youtube.com/watch?v=7Pt-oQazicE)
  - ✅ 已收錄 [`7Pt-oQazicE`](https://music.youtube.com/watch?v=7Pt-oQazicE)（YT 曲長 4:47，可嵌入）：平哥找到，採用
- My Dreams Are Made of Hell(Live at 日本武道館)（[`7tjbSp8SC0Gdmei2tDBxb1`](https://open.spotify.com/track/7tjbSp8SC0Gdmei2tDBxb1)，Spotify 曲長 3:48） 🔍 [YouTube Music 搜尋](https://music.youtube.com/search?q=milet%20My%20Dreams%20Are%20Made%20of%20Hell%28Live%20at%20%E6%97%A5%E6%9C%AC%E6%AD%A6%E9%81%93%E9%A4%A8%29)
  - 平哥找到：[YouTube Music](https://music.youtube.com/watch?v=0UH7cQRFQL0)
  - ✅ 已收錄 [`0UH7cQRFQL0`](https://music.youtube.com/watch?v=0UH7cQRFQL0)（YT 曲長 3:48，可嵌入）：平哥找到，採用（即武道館專輯曲目）
- 邂逅(Live at 日本武道館)（[`0dfGBXT5ava4VoC1rq0LPC`](https://open.spotify.com/track/0dfGBXT5ava4VoC1rq0LPC)，Spotify 曲長 4:21） 🔍 [YouTube Music 搜尋](https://music.youtube.com/search?q=milet%20%E9%82%82%E9%80%85%28Live%20at%20%E6%97%A5%E6%9C%AC%E6%AD%A6%E9%81%93%E9%A4%A8%29)
  - 平哥找到：[三八啦！2024 武道館的 YT 專輯在這裡耶！還說找不到！](https://music.youtube.com/playlist?list=OLAK5uy_nFex4TU5i7TzNjT8U_20Z9pCeyzCLjBJY)這樣總可以補整張了吧！
  - ✅ 已收錄 [`g3Vp8pGeMW8`](https://music.youtube.com/watch?v=g3Vp8pGeMW8)（YT 曲長 4:22，可嵌入）：取自平哥找到的 2024 武道館專輯
- コイコガレ(Live at 日本武道館)（[`5GPnAvSePToOlRbXnGLuIV`](https://open.spotify.com/track/5GPnAvSePToOlRbXnGLuIV)，Spotify 曲長 3:33） 🔍 [YouTube Music 搜尋](https://music.youtube.com/search?q=milet%20%E3%82%B3%E3%82%A4%E3%82%B3%E3%82%AC%E3%83%AC%28Live%20at%20%E6%97%A5%E6%9C%AC%E6%AD%A6%E9%81%93%E9%A4%A8%29)
  - ✅ 已收錄 [`V6NBQ4GTYDM`](https://music.youtube.com/watch?v=V6NBQ4GTYDM)（YT 曲長 3:33，可嵌入）：專輯該軌實際播放的是 Live 影片（hBnzgfOYTOM，3:43），另搜到音源版採用
- おもかげ(Live at 日本武道館)（[`7lIPS0upbwAbtICYbNkiJl`](https://open.spotify.com/track/7lIPS0upbwAbtICYbNkiJl)，Spotify 曲長 3:23） 🔍 [YouTube Music 搜尋](https://music.youtube.com/search?q=milet%20%E3%81%8A%E3%82%82%E3%81%8B%E3%81%92%28Live%20at%20%E6%97%A5%E6%9C%AC%E6%AD%A6%E9%81%93%E9%A4%A8%29)
  - ✅ 已收錄 [`Tt1oOs5a-zU`](https://music.youtube.com/watch?v=Tt1oOs5a-zU)（YT 曲長 3:23，可嵌入）：取自平哥找到的 2024 武道館專輯
- 絆ノ奇跡(Live at 日本武道館)（[`595dbjQxb9iwW3ruAZmJ7F`](https://open.spotify.com/track/595dbjQxb9iwW3ruAZmJ7F)，Spotify 曲長 3:41） 🔍 [YouTube Music 搜尋](https://music.youtube.com/search?q=milet%20%E7%B5%86%E3%83%8E%E5%A5%87%E8%B7%A1%28Live%20at%20%E6%97%A5%E6%9C%AC%E6%AD%A6%E9%81%93%E9%A4%A8%29)
  - ✅ 已收錄 [`BIvQOoeBs1E`](https://music.youtube.com/watch?v=BIvQOoeBs1E)（YT 曲長 3:41，可嵌入）：取自平哥找到的 2024 武道館專輯
- 航海前夜 (Live at Nippon Budokan "Ray of Water")（[`2a2QyniCnNcra1EU1Wekpx`](https://open.spotify.com/track/2a2QyniCnNcra1EU1Wekpx)，Spotify 曲長 3:55） 🔍 [YouTube Music 搜尋](https://music.youtube.com/search?q=milet%20%E8%88%AA%E6%B5%B7%E5%89%8D%E5%A4%9C%20%28Live%20at%20Nippon%20Budokan%20%22Ray%20of%20Water%22%29)
  - 平哥找到：[然後這是 Ray of Water 武道館演唱會的整張 YT 專輯啊！明明也有！連 SE 也都有！補吧！](https://music.youtube.com/playlist?list=OLAK5uy_kadHgGHainQyk5l7Iq3jC9KLuluqdJnXI)
  - ✅ 已收錄 [`0031tmUFrzQ`](https://music.youtube.com/watch?v=0031tmUFrzQ)（YT 曲長 3:55，可嵌入）：取自平哥找到的 Ray of Water 專輯
- 海原 (Live at Nippon Budokan "Ray of Water")（[`1U4frFXhR3EBU2uWaYVPjr`](https://open.spotify.com/track/1U4frFXhR3EBU2uWaYVPjr)，Spotify 曲長 3:56） 🔍 [YouTube Music 搜尋](https://music.youtube.com/search?q=milet%20%E6%B5%B7%E5%8E%9F%20%28Live%20at%20Nippon%20Budokan%20%22Ray%20of%20Water%22%29)
  - ✅ 已收錄 [`oNmV6v-xDe8`](https://music.youtube.com/watch?v=oNmV6v-xDe8)（YT 曲長 3:56，可嵌入）：取自平哥找到的 Ray of Water 專輯
- 海原（[`25GrX05XS8ZvXMHhgkCCEX`](https://open.spotify.com/track/25GrX05XS8ZvXMHhgkCCEX)，Spotify 曲長 3:57） 🔍 [YouTube Music 搜尋](https://music.youtube.com/search?q=milet%20%E6%B5%B7%E5%8E%9F)
  - 平哥找到：[milet「海原」Music Video -Live Recording ver.- | YouTube Music](https://music.youtube.com/watch?v=byrwH1QWx6Q)
  - ✅ 已收錄 [`kOMpKc0-hJo`](https://music.youtube.com/watch?v=kOMpKc0-hJo)（YT 曲長 3:57，可嵌入）：改用音源版；平哥找到的是 Live Recording MV（[`byrwH1QWx6Q`](https://music.youtube.com/watch?v=byrwH1QWx6Q)，4:02）

#R <sup>20261205 20:08</sup> 上面每個 li 的 YT Music 搜尋連結後面只要有 YT 連結就是我找到的結果，可以用（我懶得逐一斷行、標明是我找的，所以請蒂兒整理讓語意更明確）；若是專輯 playlist 連結，更可以用來重新檢查上面[[#不確定]]節的各首哦。接下來請務必用**增補／註解／更新的方式編輯本文件，做必要的整理、標註**。

<sup>20261205 補註。</sup> #Claude/Sonnet-5-5/Code <sup>小蒂兒記。</sup> 已照辦：平哥找到的連結都移到各首下方「平哥找到」一行；每首另加 ✅ 一行，標明最後採用的 videoId。採用原則是**音源版優先**，所以 MV 長度和 Spotify 差 5 秒以上的，改用同曲的音源版（Future Tone Bender、コイコガレ、海原、Cheat Day）。另外，兩張武道館專輯裡有兩軌（inside you、コイコガレ 的 Live 版）在 YouTube Music 上實際播放的是剪輯過的影片，長度不符，所以另外搜了音源版。

## 不能嵌入

無。


## Spotify 曲長抓取失敗

無。

## 已收錄（js/yt_map.js）

共 156 首。

| 曲名 | YouTube Music | Spotify |
|---|---|---|
| inside you | [▶ 8dCBcVTxRTE](https://music.youtube.com/watch?v=8dCBcVTxRTE) | [Spotify](https://open.spotify.com/track/512a7MbnAlDSFA8R4CAFNc) |
| Again and Again | [▶ 0vlxslwxcs8](https://music.youtube.com/watch?v=0vlxslwxcs8) | [Spotify](https://open.spotify.com/track/2jlaJQKV5DRybRmu7tU2YR) |
| Waterfall | [▶ mDIPk-NyzTE](https://music.youtube.com/watch?v=mDIPk-NyzTE) | [Spotify](https://open.spotify.com/track/2fZvPWgA7HAE71pdA546td) |
| I Gotta Go | [▶ uPj5R08U_rM](https://music.youtube.com/watch?v=uPj5R08U_rM) | [Spotify](https://open.spotify.com/track/4N3DGIRx1UBk8z5AxNR5Js) |
| Wonderland | [▶ nNAV6fbeceM](https://music.youtube.com/watch?v=nNAV6fbeceM) | [Spotify](https://open.spotify.com/track/1G0RqHqZO43rrHBd0qRr8u) |
| Runway | [▶ vR_cYwBEvzo](https://music.youtube.com/watch?v=vR_cYwBEvzo) | [Spotify](https://open.spotify.com/track/346LRxOH2mRQs6QBAkmrBN) |
| Undone | [▶ waa8Pab67qM](https://music.youtube.com/watch?v=waa8Pab67qM) | [Spotify](https://open.spotify.com/track/04CB6fAgoo8cb7G5sjCO2d) |
| THE SHOW | [▶ SUmS45t03us](https://music.youtube.com/watch?v=SUmS45t03us) | [Spotify](https://open.spotify.com/track/5nj834Zranvavw6U527zxh) |
| us | [▶ ZnIqa0H-CbE](https://music.youtube.com/watch?v=ZnIqa0H-CbE) | [Spotify](https://open.spotify.com/track/7xNefPoosMuRlYDwFfRd7T) |
| Diving Board | [▶ HvhDCYKmq_M](https://music.youtube.com/watch?v=HvhDCYKmq_M) | [Spotify](https://open.spotify.com/track/6RnK2LMAtLRC2eRdXTHgTb) |
| Rewrite | [▶ -TKJVVeRD8Q](https://music.youtube.com/watch?v=-TKJVVeRD8Q) | [Spotify](https://open.spotify.com/track/3ykfT0B79sURu78neBSpmw) |
| Drown | [▶ VCxXpSPCC3c](https://music.youtube.com/watch?v=VCxXpSPCC3c) | [Spotify](https://open.spotify.com/track/1Xf2N6dT8pSoHvCQAth97S) |
| You & I | [▶ cvhBDw9EOfg](https://music.youtube.com/watch?v=cvhBDw9EOfg) | [Spotify](https://open.spotify.com/track/4MkhB5RDkiedaD707bWP2c) |
| Fine Line | [▶ SX93Ne9T_ow](https://music.youtube.com/watch?v=SX93Ne9T_ow) | [Spotify](https://open.spotify.com/track/2pY7pQToNZDaam9GDiEumR) |
| Imaginary Love | [▶ jp4-gg5jCzQ](https://music.youtube.com/watch?v=jp4-gg5jCzQ) | [Spotify](https://open.spotify.com/track/5AEO8HOFLSUN4eaQf0qf8B) |
| Prover | [▶ _5UcnQueFaE](https://music.youtube.com/watch?v=_5UcnQueFaE) | [Spotify](https://open.spotify.com/track/27WSZc7SLIzctnXMq07H7l) |
| Tell me | [▶ Ge_YTVsefO8](https://music.youtube.com/watch?v=Ge_YTVsefO8) | [Spotify](https://open.spotify.com/track/18QijSyLLP2SRZ8NdsLinS) |
| Your Light | [▶ sa2aB-PrhFk](https://music.youtube.com/watch?v=sa2aB-PrhFk) | [Spotify](https://open.spotify.com/track/6ykUvUeXnznU62MlJi7Jfl) |
| Again and Again (eyes mix) | [▶ Mkn-WAHPGt4](https://music.youtube.com/watch?v=Mkn-WAHPGt4) | [Spotify](https://open.spotify.com/track/39CuCTOuc8aw5dYozq8fRq) |
| Parachute | [▶ GGscug2YML8](https://music.youtube.com/watch?v=GGscug2YML8) | [Spotify](https://open.spotify.com/track/0x0JLeLnQCefHrIFPfrjWu) |
| Somebody | [▶ nD9Yuy7pokk](https://music.youtube.com/watch?v=nD9Yuy7pokk) | [Spotify](https://open.spotify.com/track/4eoOYDKNkWYNq3L73oO5qB) |
| Grab the air | [▶ bIGdqrTZp3o](https://music.youtube.com/watch?v=bIGdqrTZp3o) | [Spotify](https://open.spotify.com/track/5ZjE8VBWeSKAkQmj81u8Ts) |
| STAY | [▶ _v4DS38zEys](https://music.youtube.com/watch?v=_v4DS38zEys) | [Spotify](https://open.spotify.com/track/3yc7USnBYy9ypwsTxs1SkB) |
| Dome | [▶ cbNVtdQKDXk](https://music.youtube.com/watch?v=cbNVtdQKDXk) | [Spotify](https://open.spotify.com/track/5Q2FE6nxX5AsIhOPQPiVXg) |
| Until I Die | [▶ wxa9WYy7F4o](https://music.youtube.com/watch?v=wxa9WYy7F4o) | [Spotify](https://open.spotify.com/track/64AabSmaHN5uP3T8BcbZJa) |
| Without Your Love | [▶ ixilLmUaLy4](https://music.youtube.com/watch?v=ixilLmUaLy4) | [Spotify](https://open.spotify.com/track/7bhe6A9N7PWEjMlp6TKC9U) |
| The Love We've Made | [▶ KQlNQGLJ04I](https://music.youtube.com/watch?v=KQlNQGLJ04I) | [Spotify](https://open.spotify.com/track/0wuXyvEGqOs2UhfvQK6Cgd) |
| Who I Am | [▶ 4SZUjD15AR8](https://music.youtube.com/watch?v=4SZUjD15AR8) | [Spotify](https://open.spotify.com/track/2zoOmrhuqZ54X9nwHkCbap) |
| The Hardest | [▶ KmAMIWVGlYQ](https://music.youtube.com/watch?v=KmAMIWVGlYQ) | [Spotify](https://open.spotify.com/track/7B5b14iUPIQKVnLcYjVlOH) |
| One Touch | [▶ C3yoIOwrn1g](https://music.youtube.com/watch?v=C3yoIOwrn1g) | [Spotify](https://open.spotify.com/track/7vCpGnaLDBZ53GGsROwMh4) |
| Ashes | [▶ 6AIHzY1T0fw](https://music.youtube.com/watch?v=6AIHzY1T0fw) | [Spotify](https://open.spotify.com/track/6LnTJquGtOqmFt0UWRN4Z7) |
| Grab the air -Reprise- Remixed by Masayuki Nakano | [▶ _coK1v0hBh8](https://music.youtube.com/watch?v=_coK1v0hBh8) | [Spotify](https://open.spotify.com/track/6aeeUTeUcOaKBbn9mQnhKt) |
| inside you - From THE FIRST TAKE | [▶ fsgneCEMpL4](https://music.youtube.com/watch?v=fsgneCEMpL4) | [Spotify](https://open.spotify.com/track/193jXSd6nN3ADkSOksgRlx) |
| checkmate | [▶ 0UnAJxBmZm4](https://music.youtube.com/watch?v=0UnAJxBmZm4) | [Spotify](https://open.spotify.com/track/5C6cwYdWQhqw8BPxY8ZQvY) |
| Ordinary days | [▶ xsp63aPEcZw](https://music.youtube.com/watch?v=xsp63aPEcZw) | [Spotify](https://open.spotify.com/track/267ApJUEY3EAL1Vv2wvccl) |
| Time Is On Our Side | [▶ 9Bb1hS5j1qI](https://music.youtube.com/watch?v=9Bb1hS5j1qI) | [Spotify](https://open.spotify.com/track/5VJ2MAF7Q3b8Oo6XndpjoT) |
| Castle | [▶ KYjWD3sqMmA](https://music.youtube.com/watch?v=KYjWD3sqMmA) | [Spotify](https://open.spotify.com/track/72po2ENmLiz5AmbDX1cC0L) |
| Hit the Lights | [▶ JrUjvFhk3NQ](https://music.youtube.com/watch?v=JrUjvFhk3NQ) | [Spotify](https://open.spotify.com/track/2xpTiin3Iqh7BwEva3j7PS) |
| us - From THE FIRST TAKE | [▶ RTnVifFlv94](https://music.youtube.com/watch?v=RTnVifFlv94) | [Spotify](https://open.spotify.com/track/1R0SjFZ4IfQu8EyF1FlfqR) |
| SEVENTH HEAVEN | [▶ oXMOFGtalPs](https://music.youtube.com/watch?v=oXMOFGtalPs) | [Spotify](https://open.spotify.com/track/6YK1jSYfYeUZybhXRnPKna) |
| Fly High | [▶ QnLsQTVw26I](https://music.youtube.com/watch?v=QnLsQTVw26I) | [Spotify](https://open.spotify.com/track/5sSCbDiYdWsuXPiInTIfV6) |
| Outsider | [▶ Ao1lx_nj9oc](https://music.youtube.com/watch?v=Ao1lx_nj9oc) | [Spotify](https://open.spotify.com/track/3o82XbL3cQ17i0fuzZ0EKZ) |
| Loved By You | [▶ t3nLGs0QAn8](https://music.youtube.com/watch?v=t3nLGs0QAn8) | [Spotify](https://open.spotify.com/track/0sv0tT62PQdkdHZEFEdQIH) |
| On the Edge | [▶ opkNEbaXsk4](https://music.youtube.com/watch?v=opkNEbaXsk4) | [Spotify](https://open.spotify.com/track/2mWuXy0pjUToh1qJhVKgsl) |
| Shed a light | [▶ 66mZt7X5dXw](https://music.youtube.com/watch?v=66mZt7X5dXw) | [Spotify](https://open.spotify.com/track/4Fm4bYWZrOgFembqneDdS9) |
| Come Here (Session1) | [▶ JRp8fLyst7M](https://music.youtube.com/watch?v=JRp8fLyst7M) | [Spotify](https://open.spotify.com/track/3k0ZTRargA0b2hZPvC3KbM) |
| Wake Me Up | [▶ -hnb8BcFQi8](https://music.youtube.com/watch?v=-hnb8BcFQi8) | [Spotify](https://open.spotify.com/track/3dMfoPHWhKxUwyvVneJMcm) |
| One Reason | [▶ Lc2rdHUiugU](https://music.youtube.com/watch?v=Lc2rdHUiugU) | [Spotify](https://open.spotify.com/track/2cUj9S2fFEma91GLWsou4U) |
| Before the Dawn | [▶ Ix240Arv89Y](https://music.youtube.com/watch?v=Ix240Arv89Y) | [Spotify](https://open.spotify.com/track/5WuuJoZCw7HTHGcp0jpGn0) |
| Somebody - Acoustic Session | [▶ oatY0QKs4ho](https://music.youtube.com/watch?v=oatY0QKs4ho) | [Spotify](https://open.spotify.com/track/2TQTFdpBi1d61jyx2ge8m6) |
| Flare (FAULHABER & Crazy Donkey Remix) - SACRA BEATS Singles | [▶ X8UqmlWzedg](https://music.youtube.com/watch?v=X8UqmlWzedg) | [Spotify](https://open.spotify.com/track/5GErg2ckusoQLDm4lNnBEQ) |
| Walkin' In My Lane | [▶ SmDbyelRxKw](https://music.youtube.com/watch?v=SmDbyelRxKw) | [Spotify](https://open.spotify.com/track/7qpcFnhYiDDnCRXdzX3NIR) |
| Love When I Cry | [▶ g_7iPE39zGM](https://music.youtube.com/watch?v=g_7iPE39zGM) | [Spotify](https://open.spotify.com/track/29k3ZcMyvb5H3ZGd33DxHe) |
| My Dreams Are Made of Hell | [▶ Za0cb1TekRQ](https://music.youtube.com/watch?v=Za0cb1TekRQ) | [Spotify](https://open.spotify.com/track/6eH0G2FInznxg0qIREnsov) |
| Always You | [▶ RAGtOq8FZLQ](https://music.youtube.com/watch?v=RAGtOq8FZLQ) | [Spotify](https://open.spotify.com/track/1EHUdFGqQ5o9vltmk90Zlv) |
| Clan | [▶ PX7CsyKe7PA](https://music.youtube.com/watch?v=PX7CsyKe7PA) | [Spotify](https://open.spotify.com/track/3mmffiLl1qm8rBEhu708aa) |
| Into the Mirror | [▶ lL08V1oXRxQ](https://music.youtube.com/watch?v=lL08V1oXRxQ) | [Spotify](https://open.spotify.com/track/09fAqNzIH43lS1OMr2wNaG) |
| Final Call | [▶ PkhX4jAxUns](https://music.youtube.com/watch?v=PkhX4jAxUns) | [Spotify](https://open.spotify.com/track/23UvqSjWD2dilIjKkCd2pf) |
| Clan (5am mix) | [▶ 1dZu08v8t-M](https://music.youtube.com/watch?v=1dZu08v8t-M) | [Spotify](https://open.spotify.com/track/7zmT7GxQkollrTxtQc7VwP) |
| Living My Life | [▶ RbbH7Nf8t6g](https://music.youtube.com/watch?v=RbbH7Nf8t6g) | [Spotify](https://open.spotify.com/track/0u0QdTGos0mxiNW95OH00b) |
| b r o k e n | [▶ hwjHJyTbxCI](https://music.youtube.com/watch?v=hwjHJyTbxCI) | [Spotify](https://open.spotify.com/track/0Wo9S4S1zLwYk50UnMeVjH) |
| Hey Song | [▶ BpIRxawK8CE](https://music.youtube.com/watch?v=BpIRxawK8CE) | [Spotify](https://open.spotify.com/track/2h3LfKfIniaGEJqBQAam7V) |
| You made it | [▶ eCONNe1Ai8Q](https://music.youtube.com/watch?v=eCONNe1Ai8Q) | [Spotify](https://open.spotify.com/track/3nj48FJVListGENwFjV3x9) |
| Always You (5am mix) | [▶ 4MQVyOL3XrQ](https://music.youtube.com/watch?v=4MQVyOL3XrQ) | [Spotify](https://open.spotify.com/track/3GLhJEq1CRZRdzTaFKjr0D) |
| HELL CLUB | [▶ BbvvUQV54zY](https://music.youtube.com/watch?v=BbvvUQV54zY) | [Spotify](https://open.spotify.com/track/31p8VnaOcfvhBz0KzTBKF9) |
| December | [▶ jQLi5A06kts](https://music.youtube.com/watch?v=jQLi5A06kts) | [Spotify](https://open.spotify.com/track/6OTYbrTn8BUb1WViI9HaAS) |
| Anytime Anywhere | [▶ OqQAFmkrzew](https://music.youtube.com/watch?v=OqQAFmkrzew) | [Spotify](https://open.spotify.com/track/2EZl4e5eMMDy9DWtTnM7YD) |
| bliss | [▶ xqAJprQyTRU](https://music.youtube.com/watch?v=xqAJprQyTRU) | [Spotify](https://open.spotify.com/track/3UMRhdJ5UDK68YiW0AqDtH) |
| Wings | [▶ 8ipq9qRe2ls](https://music.youtube.com/watch?v=8ipq9qRe2ls) | [Spotify](https://open.spotify.com/track/5214Wf87SYdmrKOMwM3oCL) |
| hanataba | [▶ _V9voeTW7J4](https://music.youtube.com/watch?v=_V9voeTW7J4) | [Spotify](https://open.spotify.com/track/2vNUHNg2IWPNOmuYx5fRnu) |
| Bluer | [▶ YwmQWcutjNM](https://music.youtube.com/watch?v=YwmQWcutjNM) | [Spotify](https://open.spotify.com/track/2vXFruSgXOUUfRE744AzOG) |
| GREEN LIGHTS | [▶ 37c93hqiytw](https://music.youtube.com/watch?v=37c93hqiytw) | [Spotify](https://open.spotify.com/track/5OH3wDY8pubJC9SwfIvCYH) |
| We All Lie | [▶ 92BAy8OQ7YY](https://music.youtube.com/watch?v=92BAy8OQ7YY) | [Spotify](https://open.spotify.com/track/6aZdiWyBdyuSq9i50YjZe8) |
| Out of the Loop | [▶ hJe9VH1ikhg](https://music.youtube.com/watch?v=hJe9VH1ikhg) | [Spotify](https://open.spotify.com/track/7EZgNdfVVXm7ubLqnSeeTf) |
| HALFWAY | [▶ jT2UWJ5C0dU](https://music.youtube.com/watch?v=jT2UWJ5C0dU) | [Spotify](https://open.spotify.com/track/18LhlLMtKGk2i75vKrNPb1) |
| I still | [▶ qPcPCRnvoB4](https://music.youtube.com/watch?v=qPcPCRnvoB4) | [Spotify](https://open.spotify.com/track/22Z8nF0Tbuwgvc0VgLgb1I) |
| Nobody Knows | [▶ GZ7tfD_l6gY](https://music.youtube.com/watch?v=GZ7tfD_l6gY) | [Spotify](https://open.spotify.com/track/3jpWkQQUpwHe8m741B7bIO) |
| Goddess | [▶ EPD0QPbt-ak](https://music.youtube.com/watch?v=EPD0QPbt-ak) | [Spotify](https://open.spotify.com/track/6PDzZVxbuZHImcACGiaKLt) |
| Waterproof | [▶ pjxareVVtM4](https://music.youtube.com/watch?v=pjxareVVtM4) | [Spotify](https://open.spotify.com/track/1Jz4t6DCDlO4KSF7XvHftU) |
| Swamp | [▶ hY4XpUHuAOA](https://music.youtube.com/watch?v=hY4XpUHuAOA) | [Spotify](https://open.spotify.com/track/0IwVAkclLTBvjBZ3dVWGVQ) |
| The Story of Us | [▶ eDpiKwdf-wQ](https://music.youtube.com/watch?v=eDpiKwdf-wQ) | [Spotify](https://open.spotify.com/track/3dmUtdGIkFNE6IphYz8ZXM) |
| Trace | [▶ zndGiDC2aTQ](https://music.youtube.com/watch?v=zndGiDC2aTQ) | [Spotify](https://open.spotify.com/track/5x9WF5tsjeTZNBQmVmmqe5) |
| Anytime Anywhere - Piano Session | [▶ BiTtNLuZXyU](https://music.youtube.com/watch?v=BiTtNLuZXyU) | [Spotify](https://open.spotify.com/track/1uD0V0FXClTxj1eHd6H3iL) |
| Anytime Anywhere - A.Gt Session | [▶ oSvR4C7RK0w](https://music.youtube.com/watch?v=oSvR4C7RK0w) | [Spotify](https://open.spotify.com/track/0OoWmEz5QT84quvMoIfaYs) |
| Opening (Live at Nippon Budokan "Ray of Water") - Instrumental | [▶ j1Q_9RdTrp8](https://music.youtube.com/watch?v=j1Q_9RdTrp8) | [Spotify](https://open.spotify.com/track/4fs6TbVYOIa19D1zfNQqEg) |
| Shed a Light (Live at Nippon Budokan "Ray of Water") | [▶ hjc2o4AfBaw](https://music.youtube.com/watch?v=hjc2o4AfBaw) | [Spotify](https://open.spotify.com/track/2N38czdVVZqAbAQrUQFUt0) |
| Nobody Knows (Live at Nippon Budokan "Ray of Water") | [▶ DyZVFbbKinI](https://music.youtube.com/watch?v=DyZVFbbKinI) | [Spotify](https://open.spotify.com/track/1GOBwm3DSoC0pceX0krkRz) |
| Fly High (Live at Nippon Budokan "Ray of Water") | [▶ DcaDCSPd1VM](https://music.youtube.com/watch?v=DcaDCSPd1VM) | [Spotify](https://open.spotify.com/track/4Rq2DqYQzTUhVu1XhmNUsH) |
| Loved by You (Live at Nippon Budokan "Ray of Water") | [▶ 5O6mHbfgGww](https://music.youtube.com/watch?v=5O6mHbfgGww) | [Spotify](https://open.spotify.com/track/6adK267bmsvsXrvs4YJdQ4) |
| I still (Live at Nippon Budokan "Ray of Water") | [▶ veHivgGGVmk](https://music.youtube.com/watch?v=veHivgGGVmk) | [Spotify](https://open.spotify.com/track/6atkw0iSM2pPN6Fax8teUu) |
| SE1 (Live at Nippon Budokan "Ray of Water") - Instrumental | [▶ VMLZJd6XpQI](https://music.youtube.com/watch?v=VMLZJd6XpQI) | [Spotify](https://open.spotify.com/track/4qT0Xlk95FozFzJOD3To2y) |
| GREEN LIGHTS (Live at Nippon Budokan "Ray of Water") | [▶ NMeg7lo76Ww](https://music.youtube.com/watch?v=NMeg7lo76Ww) | [Spotify](https://open.spotify.com/track/1Gm8qKMwOq3bEh7IEE1199) |
| SE2 (Live at Nippon Budokan "Ray of Water") - Instrumental | [▶ nxlVUEB0ngg](https://music.youtube.com/watch?v=nxlVUEB0ngg) | [Spotify](https://open.spotify.com/track/14nHXNRGXeiOUfSRDp3lk4) |
| Swamp (Live at Nippon Budokan "Ray of Water") | [▶ m-nOizbQVXg](https://music.youtube.com/watch?v=m-nOizbQVXg) | [Spotify](https://open.spotify.com/track/7e3NzxbYB1xjhSnjfRCg9E) |
| Waterproof (Live at Nippon Budokan "Ray of Water") | [▶ QPl-Q6esU9I](https://music.youtube.com/watch?v=QPl-Q6esU9I) | [Spotify](https://open.spotify.com/track/0Wff16IEOgFNINv4Ew0ntN) |
| SE3 (Live at Nippon Budokan "Ray of Water") - Instrumental | [▶ LMhhCBbKg1o](https://music.youtube.com/watch?v=LMhhCBbKg1o) | [Spotify](https://open.spotify.com/track/26MTbngJKQgmrPI4jSDaN0) |
| HELL CLUB (Live at Nippon Budokan "Ray of Water") | [▶ rPyeWL77fc4](https://music.youtube.com/watch?v=rPyeWL77fc4) | [Spotify](https://open.spotify.com/track/0MWmbZzL644hNF5jqVIgtI) |
| Checkmate (Live at Nippon Budokan "Ray of Water") | [▶ i9TMFXKbzL4](https://music.youtube.com/watch?v=i9TMFXKbzL4) | [Spotify](https://open.spotify.com/track/5hdtVFR29qRoMZQLNZpXXV) |
| SE4 (Live at Nippon Budokan "Ray of Water") - Instrumental | [▶ m-6pztxKwL4](https://music.youtube.com/watch?v=m-6pztxKwL4) | [Spotify](https://open.spotify.com/track/5OD3gVx1U92EFmxtWSikjg) |
| Prover (Live at Nippon Budokan "Ray of Water") | [▶ JTk8DTaHB_g](https://music.youtube.com/watch?v=JTk8DTaHB_g) | [Spotify](https://open.spotify.com/track/4dyyBJHlomEjHtBeeH5UK9) |
| inside you (Live at Nippon Budokan "Ray of Water") | [▶ 09rZLnKs1u0](https://music.youtube.com/watch?v=09rZLnKs1u0) | [Spotify](https://open.spotify.com/track/1GZXgVvIM2S2pLaWRC7DaP) |
| December (Live at Nippon Budokan "Ray of Water") | [▶ TKbaxcmDVeE](https://music.youtube.com/watch?v=TKbaxcmDVeE) | [Spotify](https://open.spotify.com/track/3dXt3wDAZrQ28ImdPSI7H7) |
| Anytime Anywhere (Live at Nippon Budokan "Ray of Water") | [▶ LhnKYTNZAbo](https://music.youtube.com/watch?v=LhnKYTNZAbo) | [Spotify](https://open.spotify.com/track/1yPN6UnbEov84rGzhm8RdV) |
| SE5 (Live at Nippon Budokan "Ray of Water") - Instrumental | [▶ gLMc0li5reY](https://music.youtube.com/watch?v=gLMc0li5reY) | [Spotify](https://open.spotify.com/track/6UXX0JIyCJMOXblkEzunc9) |
| Goddess (Live at Nippon Budokan "Ray of Water") | [▶ hUtdUq5Hflk](https://music.youtube.com/watch?v=hUtdUq5Hflk) | [Spotify](https://open.spotify.com/track/1NSNqY1a5cjdhcDw0q4xbU) |
| Bluer (Live at Nippon Budokan "Ray of Water") | [▶ EV3L3B0BlCU](https://music.youtube.com/watch?v=EV3L3B0BlCU) | [Spotify](https://open.spotify.com/track/725JEcbPOKt8I1NvrY402B) |
| The Story of Us (Live at Nippon Budokan "Ray of Water") | [▶ W8xuOCAAUj8](https://music.youtube.com/watch?v=W8xuOCAAUj8) | [Spotify](https://open.spotify.com/track/3Ue44V0EFbXLEEidjwVjET) |
| us (Live at Nippon Budokan "Ray of Water") | [▶ b0HnjWBoSeQ](https://music.youtube.com/watch?v=b0HnjWBoSeQ) | [Spotify](https://open.spotify.com/track/1Y7iDgJv3m3ORux14jB5sP) |
| Fine Line (Live at Nippon Budokan "Ray of Water") | [▶ nbD428Y_mbs](https://music.youtube.com/watch?v=nbD428Y_mbs) | [Spotify](https://open.spotify.com/track/0mwfDJGLrF00beIPtuM3EE) |
| Again and Again (Live at Nippon Budokan "Ray of Water") | [▶ zp8edsWI8eA](https://music.youtube.com/watch?v=zp8edsWI8eA) | [Spotify](https://open.spotify.com/track/0Ckx1Z3wIGOdtJtrEBKdXr) |
| Sunny | [▶ sxqDXLXquWE](https://music.youtube.com/watch?v=sxqDXLXquWE) | [Spotify](https://open.spotify.com/track/6nmRFTaSwwoZ2e2Q45Pa9l) |
| Hurricane | [▶ jLmiCF-jXmw](https://music.youtube.com/watch?v=jLmiCF-jXmw) | [Spotify](https://open.spotify.com/track/7jvemuPHjetNieTbVAdefW) |
| Golden Ember | [▶ vAiTNf8CzJc](https://music.youtube.com/watch?v=vAiTNf8CzJc) | [Spotify](https://open.spotify.com/track/2SE4mZKGt9G6XMOte8XMJn) |
| hanare banare | [▶ s3ayhnrqGsA](https://music.youtube.com/watch?v=s3ayhnrqGsA) | [Spotify](https://open.spotify.com/track/0RZor5DLFTX52LJZWXdiut) |
| Happily | [▶ uTCasaO0Xe0](https://music.youtube.com/watch?v=uTCasaO0Xe0) | [Spotify](https://open.spotify.com/track/3cves3zTGBkCPwnE6QZ9lJ) |
| Masterpiece | [▶ ULlLkZP4-IY](https://music.youtube.com/watch?v=ULlLkZP4-IY) | [Spotify](https://open.spotify.com/track/4VH7I0cHkZu3zwdUsh9jR7) |
| Christmas Eve | [▶ Kq7QcgNW_KY](https://music.youtube.com/watch?v=Kq7QcgNW_KY) | [Spotify](https://open.spotify.com/track/2gFSwfK1smPgeXWiZ45p7C) |
| Perfect blue | [▶ OHNswkU2xMU](https://music.youtube.com/watch?v=OHNswkU2xMU) | [Spotify](https://open.spotify.com/track/3q6yeIR1h6kapNTfTTJN9M) |
| My Voice, My Life | [▶ Xbu8_7a6mLg](https://music.youtube.com/watch?v=Xbu8_7a6mLg) | [Spotify](https://open.spotify.com/track/3l6K3CclAllSl4mR5DreUx) |
| 航海前夜 | [▶ PlTXDqFILiQ](https://music.youtube.com/watch?v=PlTXDqFILiQ) | [Spotify](https://open.spotify.com/track/65DlhKHO2oQNat7V2iXGIy) |
| Reiwa | [▶ y7GfwidYwgc](https://music.youtube.com/watch?v=y7GfwidYwgc) | [Spotify](https://open.spotify.com/track/4attjPgOtka3c2wqZrTDPI) |
| レッドネオン | [▶ aVvSi7r35hM](https://music.youtube.com/watch?v=aVvSi7r35hM) | [Spotify](https://open.spotify.com/track/1mAkfI6N1DSa8Z0jcuJOum) |
| Future Tone Bender | [▶ lE_JwmTi_fc](https://music.youtube.com/watch?v=lE_JwmTi_fc) | [Spotify](https://open.spotify.com/track/5Ed03SNdYyL69YsW0pOfEz) |
| おもかげ (produced by Vaundy) | [▶ jg-uSq64Ru8](https://music.youtube.com/watch?v=jg-uSq64Ru8) | [Spotify](https://open.spotify.com/track/6ts1KCOudfDYXYfyWtq0k1) |
| 邂逅 | [▶ A6sGWPr8B1I](https://music.youtube.com/watch?v=A6sGWPr8B1I) | [Spotify](https://open.spotify.com/track/4hvEsIJr5MlTVKF68qRcWB) |
| Fly High - Orchestra Ver. | [▶ KDM4nDP92fY](https://music.youtube.com/watch?v=KDM4nDP92fY) | [Spotify](https://open.spotify.com/track/4em6DN3DvQKTQH8dms0KGy) |
| 絆ノ奇跡 | [▶ 0N3j1erm3-Y](https://music.youtube.com/watch?v=0N3j1erm3-Y) | [Spotify](https://open.spotify.com/track/22US8etZJDzJoLP19uTqdg) |
| コイコガレ | [▶ QRVCYznn3J4](https://music.youtube.com/watch?v=QRVCYznn3J4) | [Spotify](https://open.spotify.com/track/4ElhOPvkuYS9S25ylXqzTk) |
| Noёl In July | [▶ 7Pt-oQazicE](https://music.youtube.com/watch?v=7Pt-oQazicE) | [Spotify](https://open.spotify.com/track/0trOO8fKLKqEoV0fWm39l5) |
| 海原 | [▶ kOMpKc0-hJo](https://music.youtube.com/watch?v=kOMpKc0-hJo) | [Spotify](https://open.spotify.com/track/25GrX05XS8ZvXMHhgkCCEX) |
| My Dreams Are Made of Hell(Live at 日本武道館) | [▶ 0UH7cQRFQL0](https://music.youtube.com/watch?v=0UH7cQRFQL0) | [Spotify](https://open.spotify.com/track/7tjbSp8SC0Gdmei2tDBxb1) |
| 邂逅(Live at 日本武道館) | [▶ g3Vp8pGeMW8](https://music.youtube.com/watch?v=g3Vp8pGeMW8) | [Spotify](https://open.spotify.com/track/0dfGBXT5ava4VoC1rq0LPC) |
| コイコガレ(Live at 日本武道館) | [▶ V6NBQ4GTYDM](https://music.youtube.com/watch?v=V6NBQ4GTYDM) | [Spotify](https://open.spotify.com/track/5GPnAvSePToOlRbXnGLuIV) |
| おもかげ(Live at 日本武道館) | [▶ Tt1oOs5a-zU](https://music.youtube.com/watch?v=Tt1oOs5a-zU) | [Spotify](https://open.spotify.com/track/7lIPS0upbwAbtICYbNkiJl) |
| 絆ノ奇跡(Live at 日本武道館) | [▶ BIvQOoeBs1E](https://music.youtube.com/watch?v=BIvQOoeBs1E) | [Spotify](https://open.spotify.com/track/595dbjQxb9iwW3ruAZmJ7F) |
| 航海前夜 (Live at Nippon Budokan "Ray of Water") | [▶ 0031tmUFrzQ](https://music.youtube.com/watch?v=0031tmUFrzQ) | [Spotify](https://open.spotify.com/track/2a2QyniCnNcra1EU1Wekpx) |
| 海原 (Live at Nippon Budokan "Ray of Water") | [▶ oNmV6v-xDe8](https://music.youtube.com/watch?v=oNmV6v-xDe8) | [Spotify](https://open.spotify.com/track/1U4frFXhR3EBU2uWaYVPjr) |
| Fire Arrow | [▶ vwGj-pSgwww](https://music.youtube.com/watch?v=vwGj-pSgwww) | [Spotify](https://open.spotify.com/track/5mAQI2SXYGhyGyfvEVjEaT) |
| jam | [▶ BUbV10yimhI](https://music.youtube.com/watch?v=BUbV10yimhI) | [Spotify](https://open.spotify.com/track/1fMuHK8DWgtSiNrEi5hTSn) |
| Flare | [▶ bJyM5gROhK8](https://music.youtube.com/watch?v=bJyM5gROhK8) | [Spotify](https://open.spotify.com/track/64fy82xfHKKcJenT2vOwWX) |
| Higher | [▶ oiMye9rSxsU](https://music.youtube.com/watch?v=oiMye9rSxsU) | [Spotify](https://open.spotify.com/track/79TlP0sKVFyCHazSXYKeI6) |
| Walkin' In My Lane(Live at 日本武道館) | [▶ RxxwdXBggr8](https://music.youtube.com/watch?v=RxxwdXBggr8) | [Spotify](https://open.spotify.com/track/6Z4AkZ7t1LiebfDzb5QysL) |
| Final Call(Live at 日本武道館) | [▶ sjWaBiN5UBs](https://music.youtube.com/watch?v=sjWaBiN5UBs) | [Spotify](https://open.spotify.com/track/26fgFSNyJUD2WmipnQkgX6) |
| Always You(Live at 日本武道館) | [▶ n_N-xjbI6T8](https://music.youtube.com/watch?v=n_N-xjbI6T8) | [Spotify](https://open.spotify.com/track/5ukG5SZtN8EczCw25wa9yD) |
| Ashes(Live at 日本武道館) | [▶ n0T2yP-a4ZU](https://music.youtube.com/watch?v=n0T2yP-a4ZU) | [Spotify](https://open.spotify.com/track/4E5UjtswiW1BXEvuN8YpSf) |
| Prover(Live at 日本武道館) | [▶ 7SjqGuUJmFI](https://music.youtube.com/watch?v=7SjqGuUJmFI) | [Spotify](https://open.spotify.com/track/2OyRLv0MuCTpHpuTS5xgaw) |
| inside you(Live at 日本武道館) | [▶ soQlgOl9aaA](https://music.youtube.com/watch?v=soQlgOl9aaA) | [Spotify](https://open.spotify.com/track/112ZGgNJgHS32JpJSOf1xQ) |
| Dome(Live at 日本武道館) | [▶ ebD1KIRC1aU](https://music.youtube.com/watch?v=ebD1KIRC1aU) | [Spotify](https://open.spotify.com/track/10WYC2XMs7hdWfkla5EhHk) |
| One Reason(Live at 日本武道館) | [▶ TAIAQfP0JxY](https://music.youtube.com/watch?v=TAIAQfP0JxY) | [Spotify](https://open.spotify.com/track/2XucTwrwLm0ykZpmqfaaTs) |
| Ordinary days(Live at 日本武道館) | [▶ 4VPb2VlIOiQ](https://music.youtube.com/watch?v=4VPb2VlIOiQ) | [Spotify](https://open.spotify.com/track/64JtP1FmTZR4OV1YkDirjn) |
| jam(Live at 日本武道館) | [▶ BDJ0h2kV-iE](https://music.youtube.com/watch?v=BDJ0h2kV-iE) | [Spotify](https://open.spotify.com/track/3nBsoQQ9lvEqt8RhGPmRi1) |
| Again and Again(Live at 日本武道館) | [▶ u7EIKZA5Odw](https://music.youtube.com/watch?v=u7EIKZA5Odw) | [Spotify](https://open.spotify.com/track/6blY3zstgaDAou7lnsa2rx) |
| Runway(Live at 日本武道館) | [▶ ZFHro1xIrGs](https://music.youtube.com/watch?v=ZFHro1xIrGs) | [Spotify](https://open.spotify.com/track/6y3uYgyTR2vo4sDcvVLwEC) |
| Fine Line(Live at 日本武道館) | [▶ KRwelk0WPcs](https://music.youtube.com/watch?v=KRwelk0WPcs) | [Spotify](https://open.spotify.com/track/4stUUCFBFS5dEgpTllRMgY) |
| Flare(Live at 日本武道館) | [▶ 6BDrPnHWwJU](https://music.youtube.com/watch?v=6BDrPnHWwJU) | [Spotify](https://open.spotify.com/track/4xFH5vLIvinWLhYQ8RALSJ) |
| Cheat Day (feat. milet) | [▶ afsLxDZIYqE](https://music.youtube.com/watch?v=afsLxDZIYqE) | [Spotify](https://open.spotify.com/track/5aZTtZlH5VqnQVtWRPtrjS) |
