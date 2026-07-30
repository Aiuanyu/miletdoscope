const trackList = typeof playlistData !== 'undefined' ? playlistData : [];
let embedController = null;
let currentTrackId = null;
let isRandomMode = false;

// Initialize UI elements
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
    
    // Sidebar toggle
    menuBtn.addEventListener('click', () => {
        sidebar.classList.remove('hidden-sidebar');
    });
    
    closeBtn.addEventListener('click', () => {
        sidebar.classList.add('hidden-sidebar');
    });

    // Playback Mode toggle
    modeBtn.addEventListener('click', () => {
        isRandomMode = !isRandomMode;
        modeBtn.textContent = isRandomMode ? "隨機播放 (Random)" : "循序播放 (Sequential)";
    });

    // Start Button
    startBtn.addEventListener('click', () => {
        document.getElementById('start-overlay').classList.add('hidden');
        document.getElementById('main-content').classList.remove('hidden');
        if (embedController) {
            embedController.play();
        }
    });

    // Set initial button text based on initial mode
    modeBtn.textContent = isRandomMode ? "隨機播放 (Random)" : "循序播放 (Sequential)";
}

function populatePlaylist() {
    const container = document.getElementById('playlist-container');
    container.innerHTML = '';
    
    trackList.forEach((track, index) => {
        const li = document.createElement('li');
        let innerHtml = `${index + 1}. ${track.title}`;
        if (track.validated) {
            innerHtml += ' <span class="validated-icon">✓</span>';
        }
        li.innerHTML = innerHtml;
        li.dataset.trackId = track.id;
        li.dataset.index = index;
        
        li.addEventListener('click', () => {
            playTrack(track.id);
            // Close sidebar on mobile/small screens for better UX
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
            // Scroll item into view if possible
            item.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
        } else {
            item.classList.remove('active');
        }
    });
}

// Callback for when the Spotify IFrame API is ready
window.onSpotifyIframeApiReady = (IFrameAPI) => {
    const element = document.getElementById('embed-iframe');
    
    // Start with a random track by default
    const initialTrackId = trackList.length > 0 ? trackList[Math.floor(Math.random() * trackList.length)].id : '';
    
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

function handlePlaybackUpdate(data) {
    if (!data) return;

    // Detect if song has ended
    if (data.duration > 0 && data.position >= data.duration - 500 && !data.isPaused) {
        console.log("Song ended! Loading next track...");
        playNextTrack();
        return;
    }

    if (!data.playingURI) return;

    // Extract Track ID from URI
    const uriParts = data.playingURI.split(':');
    let trackId = null;
    
    if (uriParts.length === 3 && uriParts[1] === 'track') {
        trackId = uriParts[2];
    }

    // Update lyrics and active state if track changed
    if (trackId && trackId !== currentTrackId) {
        currentTrackId = trackId;
        updateLyrics(trackId);
        updateActiveSidebarItem(trackId);
        console.log(`Now playing Track ID: ${trackId}`);
    }
}

function playTrack(trackId) {
    if (!embedController || !trackId) return;
    
    currentTrackId = trackId;
    updateLyrics(trackId);
    updateActiveSidebarItem(trackId);
    
    embedController.loadUri(`spotify:track:${trackId}`);
    
    setTimeout(() => {
        embedController.play();
    }, 500);
}

function playNextTrack() {
    if (trackList.length === 0) return;
    
    let nextTrackId;
    
    if (isRandomMode) {
        const randomIndex = Math.floor(Math.random() * trackList.length);
        nextTrackId = trackList[randomIndex].id;
        
        // Ensure we don't play the exact same track twice in a row if possible
        if (trackList.length > 1 && nextTrackId === currentTrackId) {
            playNextTrack(); // recursive call to pick another
            return;
        }
    } else {
        // Sequential mode
        let currentIndex = trackList.findIndex(t => t.id === currentTrackId);
        if (currentIndex === -1) currentIndex = 0;
        
        let nextIndex = currentIndex + 1;
        // Loop back to start if at the end
        if (nextIndex >= trackList.length) {
            nextIndex = 0;
        }
        nextTrackId = trackList[nextIndex].id;
    }
    
    playTrack(nextTrackId);
}

function updateLyrics(trackId) {
    const lyricsElement = document.getElementById('lyrics-text');
    
    lyricsElement.classList.remove('fade-in');
    lyricsElement.classList.add('fade-out');
    
    setTimeout(() => {
        // Find track in DB
        const track = trackList.find(t => t.id === trackId);
        let newLyrics = "♪ Enjoying milet's music... ♪";
        if (track && track.lyrics && track.lyrics.length > 0) {
            newLyrics = track.lyrics[0].text;
        }
        
        // Use marked.parse if marked is available, otherwise fallback to textContent
        if (typeof marked !== 'undefined') {
            lyricsElement.innerHTML = marked.parse(newLyrics);
        } else {
            lyricsElement.textContent = newLyrics;
        }
        
        lyricsElement.classList.remove('fade-out');
        lyricsElement.classList.add('fade-in');
    }, 400);
}
