import time
import subprocess
import os
import threading
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# Config
WATCH_DIR = '/Users/gjrobert/NAS/Obsidian/Main/titles/milet'
SYNC_SCRIPT = '/Users/gjrobert/NAS/projects/miletdoscope/scripts/sync_obsidian_lyrics.py'

class LyricsSyncHandler(FileSystemEventHandler):
    def __init__(self):
        super().__init__()
        self.debounce_seconds = 30 # Wait 30 seconds after the LAST save before syncing
        self.timer = None

    def on_modified(self, event):
        if not event.is_directory and event.src_path.endswith('.md'):
            self._schedule_sync(event.src_path)
            
    def on_created(self, event):
        if not event.is_directory and event.src_path.endswith('.md'):
            self._schedule_sync(event.src_path)
            
    def on_deleted(self, event):
        if not event.is_directory and event.src_path.endswith('.md'):
            self._schedule_sync(event.src_path)

    def _schedule_sync(self, filepath):
        if self.timer:
            self.timer.cancel()
        
        filename = os.path.basename(filepath)
        print(f"[{time.strftime('%H:%M:%S')}] Detected change in '{filename}'. Waiting {self.debounce_seconds}s before syncing...")
        self.timer = threading.Timer(self.debounce_seconds, self._execute_sync)
        self.timer.start()

    def _execute_sync(self):
        print(f"\n[{time.strftime('%H:%M:%S')}] No changes for {self.debounce_seconds}s. Syncing database...")
        try:
            subprocess.run(['python3', SYNC_SCRIPT], check=True)
            print(f"[{time.strftime('%H:%M:%S')}] Sync complete!")
        except subprocess.CalledProcessError as e:
            print(f"[{time.strftime('%H:%M:%S')}] Sync failed with error: {e}")
        except Exception as e:
            print(f"[{time.strftime('%H:%M:%S')}] Unexpected error: {e}")

if __name__ == "__main__":
    if not os.path.exists(WATCH_DIR):
        print(f"Error: Watch directory does not exist: {WATCH_DIR}")
        exit(1)
        
    if not os.path.exists(SYNC_SCRIPT):
        print(f"Error: Sync script does not exist: {SYNC_SCRIPT}")
        exit(1)

    print(f"[{time.strftime('%H:%M:%S')}] Starting Lyrics Watcher...")
    print(f"Monitoring: {WATCH_DIR}")
    print("Press Ctrl+C to stop.\n")
    
    event_handler = LyricsSyncHandler()
    observer = Observer()
    observer.schedule(event_handler, WATCH_DIR, recursive=False)
    observer.start()
    
    # Run an initial sync to ensure we're up to date
    print("Running initial sync on startup...")
    try:
        subprocess.run(['python3', SYNC_SCRIPT], check=True)
        print("Initial sync complete.\n")
    except Exception as e:
        print(f"Initial sync failed: {e}\n")
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        print("\nWatcher stopped.")
    observer.join()
