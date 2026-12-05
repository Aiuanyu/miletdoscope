const allTracks = typeof playlistData !== 'undefined' ? playlistData : [];
// 播放來源：預設 YouTube（需有 js/yt_map.js）；Spotify 版保留作備援
//   ?player=s（或 spotify）→ Spotify；?player=y（或 youtube）→ 強制 YouTube
//   舊參數 ?src=spotify 仍可用
const PLAYER_SOURCE = (() => {
    const params = new URLSearchParams(window.location.search);
    const p = (params.get('player') || '').toLowerCase();
    const wantSpotify = p === 's' || p === 'spotify' || (!p && params.get('src') === 'spotify');
    if (wantSpotify || typeof ytMap === 'undefined') return 'spotify';
    return 'youtube';
})();
// YouTube 模式只收錄已有對照的曲子
const trackList = PLAYER_SOURCE === 'youtube' ? allTracks.filter(t => ytMap[t.id]) : allTracks;
let embedController = null;
let currentTrackId = null;
const MAX_HISTORY = 20;
let isRandomMode = false;
try {
    const savedMode = localStorage.getItem('miletdoscope_random_mode');
    if (savedMode !== null) {
        isRandomMode = JSON.parse(savedMode);
    }
} catch (e) {}

let repeatMode = 'all'; // 'all' (全曲循環), 'one' (單曲循環), 'off' (完全不循環)
try {
    const savedRepeat = localStorage.getItem('miletdoscope_repeat_mode');
    if (savedRepeat !== null) {
        const parsed = JSON.parse(savedRepeat);
        if (parsed === true || parsed === 'one') {
            repeatMode = 'one';
        } else if (parsed === 'off') {
            repeatMode = 'off';
        } else if (parsed === false || parsed === 'all') {
            repeatMode = 'all';
        }
    }
} catch (e) {}

let isAutoScroll = true;
const MANUAL_SCROLL_TIMEOUT_MS = 300; // 人工捲動後恢復自動捲動的延遲 (毫秒) // GHSRobert: 800 → 500 → 300
let userScrollOffset = 0;
let isUserScrolling = false;
let lastCalculatedBaseScroll = 0;
let scrollTimeout = null;

// --- History State ---
let historyList = [];
let historyIndex = -1;
// When we initiate a track change via playTrack(), we set this to the trackId
// so that handlePlaybackUpdate() knows not to double-record it.
let _pendingTrackId = null;
let _isTransitioning = false; // Prevent multiple Rapid-fire nextTrack triggers

try {
    const saved = localStorage.getItem('miletdoscope_history_v2');
    if (saved) {
        const parsed = JSON.parse(saved);
        if (Array.isArray(parsed.list) && typeof parsed.index === 'number') {
            historyList = parsed.list.slice(-MAX_HISTORY);
            historyIndex = Math.min(parsed.index, historyList.length - 1);
        }
    }
} catch (e) {
    console.error("Failed to load history from localStorage:", e);
}

function saveHistory() {
    try {
        localStorage.setItem('miletdoscope_history_v2', JSON.stringify({
            list: historyList,
            index: historyIndex
        }));
    } catch (e) {}
}

function pushHistory(trackId) {
    // Truncate any forward history
    if (historyIndex < historyList.length - 1) {
        historyList = historyList.slice(0, historyIndex + 1);
    }
    // Don't push consecutive duplicates
    if (historyList.length === 0 || historyList[historyList.length - 1] !== trackId) {
        historyList.push(trackId);
        if (historyList.length > MAX_HISTORY) {
            historyList.shift();
        }
    }
    historyIndex = historyList.length - 1;
    saveHistory();
}

function updatePrevButtonState() {
    const prevBtn = document.getElementById('prev-track-btn');
    if (prevBtn) {
        prevBtn.disabled = (historyIndex <= 0);
    }
}

// --- UI Initialization ---
document.addEventListener('DOMContentLoaded', () => {
    populatePlaylist();
    setupUIControls();
});

function setupUIControls() {
    const sidebar = document.getElementById('sidebar');
    const menuBtn = document.getElementById('menu-btn');
    const closeBtn = document.getElementById('close-sidebar-btn');
    const modeBtn = document.getElementById('mode-toggle-btn');
    const startBtn = document.getElementById('start-btn');
    
    menuBtn.addEventListener('click', () => {
        sidebar.classList.remove('hidden-sidebar');
    });
    
    closeBtn.addEventListener('click', () => {
        sidebar.classList.add('hidden-sidebar');
    });

    // Prev / Next Track buttons
    const prevBtn = document.getElementById('prev-track-btn');
    const nextBtn = document.getElementById('next-track-btn');
    
    if (prevBtn) {
        prevBtn.addEventListener('click', () => playPreviousTrack());
    }
    if (nextBtn) {
        nextBtn.addEventListener('click', () => playNextTrack());
    }

    // Playback Mode toggle
    modeBtn.addEventListener('click', () => {
        isRandomMode = !isRandomMode;
        try {
            localStorage.setItem('miletdoscope_random_mode', JSON.stringify(isRandomMode));
        } catch (e) {}
        document.getElementById('mode-icon').className = isRandomMode ? "fas fa-random" : "fas fa-arrow-right";
        modeBtn.title = isRandomMode ? "隨機播放 / Random" : "循序播放 / Sequential";
    });

    // Repeat Track 3-state toggle: all (全曲循環) -> one (單曲循環) -> off (完全不循環)
    const repeatBtn = document.getElementById('repeat-track-btn');
    function updateRepeatButtonState() {
        if (!repeatBtn) return;
        repeatBtn.classList.remove('repeat-off', 'repeat-all', 'repeat-one', 'active', 'inactive');
        
        if (repeatMode === 'one') {
            repeatBtn.classList.add('repeat-one', 'active');
            repeatBtn.title = "單曲循環（開）/ Repeat: One (點擊完全關閉循環，雙擊立即從頭重播)";
        } else if (repeatMode === 'all') {
            repeatBtn.classList.add('repeat-all', 'active');
            repeatBtn.title = "全曲循環（開）/ Repeat: All (點擊切換單曲循環，雙擊立即從頭重播)";
        } else {
            repeatBtn.classList.add('repeat-off', 'inactive');
            repeatBtn.title = "完全不循環（關閉）/ Repeat: Off (點擊切換全曲循環，雙擊立即從頭重播)";
        }
    }

    if (repeatBtn) {
        repeatBtn.addEventListener('click', () => {
            if (repeatMode === 'all') {
                repeatMode = 'one';
            } else if (repeatMode === 'one') {
                repeatMode = 'off';
            } else {
                repeatMode = 'all';
            }
            try {
                localStorage.setItem('miletdoscope_repeat_mode', JSON.stringify(repeatMode));
            } catch (e) {}
            updateRepeatButtonState();
        });

        // Double click: immediately replay current track without adding to history
        repeatBtn.addEventListener('dblclick', () => {
            if (currentTrackId) {
                console.log("Double-click: Replaying current track from start without adding history...");
                playTrack(currentTrackId, true);
            }
        });
    }

    // Auto-scroll logic
    const autoscrollBtn = document.getElementById('autoscroll-toggle-btn');
    const lyricsContainer = document.getElementById('lyrics-container');
    
    autoscrollBtn.addEventListener('click', () => {
        isAutoScroll = !isAutoScroll;
        document.getElementById('autoscroll-icon').className = isAutoScroll ? "fas fa-lock" : "fas fa-unlock";
        autoscrollBtn.title = isAutoScroll ? "自動捲動鎖定 / Auto-scroll Locked" : "自動捲動解鎖 / Auto-scroll Unlocked";
        if (isAutoScroll) {
            userScrollOffset = 0; // Reset offset when manually re-enabled
        }
    });

    const handleManualScroll = () => {
        if (!isAutoScroll) return;
        isUserScrolling = true;
        clearTimeout(scrollTimeout);
        scrollTimeout = setTimeout(() => {
            isUserScrolling = false;
            userScrollOffset = lyricsContainer.scrollTop - lastCalculatedBaseScroll;
        }, MANUAL_SCROLL_TIMEOUT_MS);
    };
    
    lyricsContainer.addEventListener('wheel', handleManualScroll, { passive: true });
    lyricsContainer.addEventListener('touchmove', handleManualScroll, { passive: true });

    // Start Button
    startBtn.addEventListener('click', () => {
        document.getElementById('start-overlay').classList.add('hidden');
        document.getElementById('main-content').classList.remove('hidden');
        if (embedController) {
            embedController.play();
        }
    });

    // Enter key (⏎) shortcut to start listening from overlay
    document.addEventListener('keydown', (e) => {
        if (e.key === 'Enter') {
            const startOverlay = document.getElementById('start-overlay');
            if (startOverlay && !startOverlay.classList.contains('hidden')) {
                e.preventDefault();
                startBtn.click();
            }
        }
    });

    // Set initial button states
    document.getElementById('mode-icon').className = isRandomMode ? "fas fa-random" : "fas fa-arrow-right";
    modeBtn.title = isRandomMode ? "隨機播放 / Random" : "循序播放 / Sequential";
    updateRepeatButtonState();
    updatePrevButtonState();
}

function populatePlaylist() {
    const container = document.getElementById('playlist-container');
    container.innerHTML = '';
    
    trackList.forEach((track, index) => {
        const li = document.createElement('li');
        let innerHtml = `${index + 1}. ${track.title}`;
        if (track.validated) {
            innerHtml += ' <i class="fas fa-check validated-icon" title="已校正"></i>';
        }
        li.innerHTML = innerHtml;
        li.dataset.trackId = track.id;
        li.dataset.index = index;
        
        li.addEventListener('click', () => {
            playTrack(track.id);
            document.getElementById('sidebar').classList.add('hidden-sidebar');
        });
        
        container.appendChild(li);
    });
}

function updateActiveSidebarItem(trackId) {
    const items = document.querySelectorAll('#playlist-container li');
    items.forEach(item => {
        if (item.dataset.trackId === trackId) {
            item.classList.add('active');
            item.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
        } else {
            item.classList.remove('active');
        }
    });
}

function pickInitialTrackId() {
    let initialTrackId = '';
    const hash = window.location.hash.substring(1);
    
    if (hash) {
        const decodedHash = decodeURIComponent(hash).toLowerCase();
        const matchedTrack = trackList.find(t => t.title.replace(/\s+/g, '-').toLowerCase() === decodedHash);
        if (matchedTrack) {
            initialTrackId = matchedTrack.id;
        }
    }
    
    if (!initialTrackId) {
        initialTrackId = trackList.length > 0 ? trackList[Math.floor(Math.random() * trackList.length)].id : '';
    }
    return initialTrackId;
}

// --- Spotify IFrame API ---
window.onSpotifyIframeApiReady = (IFrameAPI) => {
    if (PLAYER_SOURCE !== 'spotify') return;
    const element = document.getElementById('embed-iframe');
    const initialTrackId = pickInitialTrackId();
    
    const options = {
        width: '100%',
        height: '152',
        uri: `spotify:track:${initialTrackId}`,
        theme: 'dark'
    };

    const callback = (EmbedController) => {
        embedController = EmbedController;
        
        embedController.addListener('playback_update', e => {
            handlePlaybackUpdate(e.data);
        });
    };

    IFrameAPI.createController(element, options, callback);
};

// --- YouTube IFrame API ---
// 以轉接層模擬 Spotify EmbedController（loadUri / play），並輪詢播放狀態，
// 組成與 Spotify playback_update 相同格式的資料交給 handlePlaybackUpdate。
let ytPlayer = null;
const ytToSpotify = {};
if (typeof ytMap !== 'undefined') {
    Object.entries(ytMap).forEach(([sid, vid]) => { ytToSpotify[vid] = sid; });
}

function buildYouTubeUpdate(forceEnded = false) {
    if (!ytPlayer || typeof ytPlayer.getPlayerState !== 'function') return null;
    const state = ytPlayer.getPlayerState();
    const duration = (ytPlayer.getDuration() || 0) * 1000;
    const videoData = typeof ytPlayer.getVideoData === 'function' ? ytPlayer.getVideoData() : null;
    const spotifyId = videoData ? ytToSpotify[videoData.video_id] : null;
    return {
        position: forceEnded ? duration : (ytPlayer.getCurrentTime() || 0) * 1000,
        duration: duration,
        isPaused: forceEnded ? false : state !== YT.PlayerState.PLAYING,
        playingURI: spotifyId ? `spotify:track:${spotifyId}` : null
    };
}

window.onYouTubeIframeAPIReady = () => {
    if (PLAYER_SOURCE !== 'youtube') return;
    const initialTrackId = pickInitialTrackId();

    ytPlayer = new YT.Player('embed-iframe', {
        width: '100%',
        height: '200',
        videoId: ytMap[initialTrackId],
        playerVars: {
            rel: 0,
            playsinline: 1,
            origin: window.location.origin
        },
        events: {
            onReady: () => {
                embedController = {
                    loadUri(uri) {
                        const sid = uri.split(':').pop();
                        const vid = ytMap[sid];
                        if (vid) ytPlayer.loadVideoById(vid);
                    },
                    play() { ytPlayer.playVideo(); }
                };
                setInterval(() => {
                    const data = buildYouTubeUpdate();
                    if (data) handlePlaybackUpdate(data);
                }, 250);
            },
            onStateChange: (e) => {
                if (e.data === YT.PlayerState.ENDED) {
                    handlePlaybackUpdate(buildYouTubeUpdate(true));
                }
            },
            onError: (e) => {
                // 101 / 150：版權方禁止嵌入；100：影片不存在。直接跳下一首。
                console.warn(`YouTube player error ${e.data}, skipping track.`);
                setTimeout(playNextTrack, 1000);
            }
        }
    });
};

function loadPlayerScript() {
    const tag = document.createElement('script');
    tag.async = true;
    tag.src = PLAYER_SOURCE === 'youtube'
        ? 'https://www.youtube.com/iframe_api'
        : 'https://open.spotify.com/embed/iframe-api/v1';
    document.head.appendChild(tag);
}
loadPlayerScript();

function handlePlaybackUpdate(data) {
    if (!data) return;

    // Detect if song has ended (with debounce to prevent rapid-fire triggers)
    if (data.duration > 0 && data.position >= data.duration - 500 && !data.isPaused) {
        if (!_isTransitioning) {
            _isTransitioning = true;
            if (repeatMode === 'one' && currentTrackId) {
                console.log("Repeat mode is ONE: Replaying current track without adding to history...");
                // isHistoryNav = true ensures NO new history entry is recorded!
                playTrack(currentTrackId, true);
            } else if (repeatMode === 'all') {
                console.log("Repeat mode is ALL: Loading next track...");
                playNextTrack();
            } else {
                // repeatMode === 'off' (完全不循環: 播到清單最後一首時停止循環)
                if (!isRandomMode) {
                    let currentIndex = trackList.findIndex(t => t.id === currentTrackId);
                    if (currentIndex !== -1 && currentIndex >= trackList.length - 1) {
                        console.log("Repeat mode is OFF: Reached end of playlist, stopping.");
                        return;
                    }
                }
                console.log("Repeat mode is OFF: Loading next track...");
                playNextTrack();
            }
        }
        return;
    }

    if (!data.playingURI) return;

    // Reset transitioning flag once song is reliably playing earlier in duration
    if (_isTransitioning && data.position < data.duration - 1000) {
        _isTransitioning = false;
    }

    // Handle Proportional Auto-Scroll
    if (isAutoScroll && data.duration > 0 && !data.isPaused) {
        const ratio = data.position / data.duration;
        const lyricsContainer = document.getElementById('lyrics-container');
        const lyricsText = document.getElementById('lyrics-text');
        
        let startScroll = 0;
        let targetBottom = lyricsText.scrollHeight - (window.innerHeight * 0.5); // Default fallback minus 50vh padding
        
        const headings = Array.from(lyricsText.querySelectorAll('h1, h2, h3, h4, h5, h6'));
        const lyricsHeadingIndex = headings.findIndex(h => h.textContent.includes('歌詞對照'));
        
        if (lyricsHeadingIndex !== -1) {
            const heading = headings[lyricsHeadingIndex];
            // Start scrolling such that the heading is at 1/4 of the container height from the top
            startScroll = Math.max(0, heading.offsetTop - (lyricsContainer.clientHeight / 4));

            const nextHeading = headings[lyricsHeadingIndex + 1];
            if (nextHeading) {
                targetBottom = nextHeading.offsetTop;
            } else {
                // Find the table that usually contains the lyrics
                const tables = Array.from(lyricsText.querySelectorAll('table'));
                const table = tables[tables.length - 1]; // Assume the last table is the lyrics table if multiple
                if (table) {
                    targetBottom = table.offsetTop + table.offsetHeight;
                }
            }
        }
        
        let maxScroll = Math.max(0, targetBottom - (lyricsContainer.clientHeight * (2 / 3)));
        const physicalMaxScroll = lyricsContainer.scrollHeight - lyricsContainer.clientHeight;
        
        // Clamp values to physical bounds and logical order
        maxScroll = Math.min(Math.max(startScroll, maxScroll), Math.max(0, physicalMaxScroll));
        startScroll = Math.min(startScroll, maxScroll);
        
        if (maxScroll >= startScroll) {
            const baseScroll = startScroll + (ratio * (maxScroll - startScroll));
            lastCalculatedBaseScroll = baseScroll;
            
            if (!isUserScrolling) {
                const targetScroll = baseScroll + userScrollOffset;
                const isFirefox = navigator.userAgent.toLowerCase().includes('firefox');
                if (isFirefox) {
                    // Restore original graceful smooth easing for Firefox
                    lyricsContainer.scrollTo({ top: targetScroll, behavior: 'smooth' });
                } else {
                    // For Chromium browsers (e.g. Vivaldi), avoid conflicting smooth easing jank
                    const diff = Math.abs(lyricsContainer.scrollTop - targetScroll);
                    if (diff < 40) {
                        lyricsContainer.scrollTop = targetScroll;
                    } else {
                        lyricsContainer.scrollTo({ top: targetScroll, behavior: 'smooth' });
                    }
                }
            }
        }
    }

    // Extract Track ID from URI
    const uriParts = data.playingURI.split(':');
    let trackId = null;
    
    if (uriParts.length === 3 && uriParts[1] === 'track') {
        trackId = uriParts[2];
    }

    if (!trackId) return;

    // Check if Spotify has caught up to our pending track
    if (_pendingTrackId) {
        if (trackId === _pendingTrackId) {
            // The embed finally loaded the track we requested.
            _pendingTrackId = null;
            return;
        } else {
            // Stale event from the previous track while loading the new one. Ignore.
            return;
        }
    }

    // If there is no pending track, then any mismatch with currentTrackId
    // means the user changed the track directly inside the Spotify embed UI.
    if (trackId !== currentTrackId) {
        console.log(`Spotify-initiated track change: ${trackId}`);
        currentTrackId = trackId;
        pushHistory(trackId);
        updatePrevButtonState();
        updateLyrics(trackId);
        updateActiveSidebarItem(trackId);
        updatePageMetadata(trackId);
    }
}

// --- Track Navigation ---

function updatePageMetadata(trackId) {
    const track = trackList.find(t => t.id === trackId);
    if (track) {
        document.title = `miletdoscope - ${track.title}`;
        const newHash = track.title.replace(/\s+/g, '-');
        window.history.replaceState(null, null, `#${newHash}`);
    }
}

/**
 * Central function for playing a track.
 * @param {string} trackId - Spotify track ID
 * @param {boolean} isHistoryNav - true when navigating via prev/next through existing history
 */
function playTrack(trackId, isHistoryNav = false) {
    if (!trackId) return;
    
    // Record in history (unless we're navigating existing history)
    if (!isHistoryNav) {
        pushHistory(trackId);
    }
    updatePrevButtonState();
    
    // Reset manual scroll offset for the new track
    userScrollOffset = 0;
    
    // Update UI immediately
    currentTrackId = trackId;
    updateLyrics(trackId);
    updateActiveSidebarItem(trackId);
    updatePageMetadata(trackId);
    
    // Set safety transition lock to avoid rapid double-switching
    _isTransitioning = true;
    setTimeout(() => {
        _isTransitioning = false;
    }, 2000);

    // Tell Spotify to play. Set _pendingTrackId so handlePlaybackUpdate
    // knows this change came from us and doesn't double-record.
    if (embedController) {
        _pendingTrackId = trackId;
        embedController.loadUri(`spotify:track:${trackId}`);
        setTimeout(() => {
            if (embedController && typeof embedController.play === 'function') {
                try {
                    embedController.play();
                } catch (e) {
                    console.warn("embedController.play() error:", e);
                }
            }
        }, 500);
    }
}

function playPreviousTrack() {
    if (historyIndex <= 0) return;
    
    historyIndex--;
    saveHistory();
    playTrack(historyList[historyIndex], true);
}

function playNextTrack() {
    if (trackList.length === 0) return;
    
    // If we're back in history, move forward through existing history first
    if (historyIndex >= 0 && historyIndex < historyList.length - 1) {
        historyIndex++;
        saveHistory();
        playTrack(historyList[historyIndex], true);
        return;
    }
    
    // At the end of history — pick a genuinely new track
    let nextTrackId;
    
    if (isRandomMode) {
        const randomIndex = Math.floor(Math.random() * trackList.length);
        nextTrackId = trackList[randomIndex].id;
        
        if (trackList.length > 1 && nextTrackId === currentTrackId) {
            playNextTrack();
            return;
        }
    } else {
        let currentIndex = trackList.findIndex(t => t.id === currentTrackId);
        if (currentIndex === -1) currentIndex = 0;
        
        let nextIndex = currentIndex + 1;
        if (nextIndex >= trackList.length) {
            if (repeatMode === 'off') {
                console.log("Repeat mode is OFF: Reached end of playlist, stopping.");
                return;
            }
            nextIndex = 0;
        }
        nextTrackId = trackList[nextIndex].id;
    }
    
    playTrack(nextTrackId);
}

// --- Lyrics Rendering ---

function updateLyrics(trackId) {
    const lyricsElement = document.getElementById('lyrics-text');
    
    lyricsElement.classList.remove('fade-in');
    lyricsElement.classList.add('fade-out');
    
    setTimeout(() => {
        const track = allTracks.find(t => t.id === trackId);
        let newLyrics = "♪ Enjoying milet's music... ♪";
        
        let targetTrack = track;
        if (track && track.lyrics_ref) {
            targetTrack = allTracks.find(t => t.id === track.lyrics_ref) || track;
        }

        if (targetTrack && targetTrack.lyrics && targetTrack.lyrics.length > 0) {
            newLyrics = targetTrack.lyrics[0].text;
        }
        
        if (typeof marked !== 'undefined') {
            lyricsElement.innerHTML = marked.parse(newLyrics);
        } else {
            lyricsElement.textContent = newLyrics;
        }
        
        lyricsElement.classList.remove('fade-out');
        lyricsElement.classList.add('fade-in');
    }, 400);
}
