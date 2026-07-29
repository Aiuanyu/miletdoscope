import urllib.request
import re
import json
from html import unescape

url = "https://open.spotify.com/playlist/0uYJ36jQIpVEr9BUKSnFNk"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
try:
    html = urllib.request.urlopen(req).read().decode('utf-8')
    
    # Try to find track metadata in <meta> tags or JSON
    # A crude but effective way is to look for "<meta property="music:song" content="https://open.spotify.com/track/([a-zA-Z0-9]{22})">
    # Wait, title is not there.
    # Spotify embeds a json blob <script id="initial-state" type="text/plain">...</script> 
    match = re.search(r'<script id="initial-state" type="text/plain">(.*?)</script>', html)
    if match:
        import base64
        data_b64 = match.group(1)
        data_json = base64.b64decode(data_b64).decode('utf-8')
        data = json.loads(data_json)
        # It's a huge nested dict. Let's just dump the first few characters to see the structure or just use a regex on the json string.
    
    # Simpler regex approach on html:
    # <meta name="description" content="... · Song · 2024">
    # Actually, the Spotify embed page contains the track titles.
    # Let's just hit the API or just regex for track names.
    
    # Let's extract from the <title> or track elements.
    pass
except Exception as e:
    print("Error:", e)
