import os
import json
import re
import glob

# Config
OBSIDIAN_DIR = '/Users/gjrobert/NAS/Obsidian/Main/titles/milet'
LYRICS_DB_JS = '/Users/gjrobert/NAS/projects/miletdoscope/js/lyrics_db.js'

def parse_markdown_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Match YAML frontmatter
    frontmatter_match = re.match(r'^---\n(.*?)\n---\n(.*)', content, re.DOTALL)
    if not frontmatter_match:
        return None, None, False

    frontmatter = frontmatter_match.group(1)
    body = frontmatter_match.group(2).strip()

    # Check if tags contain "已校正"
    is_validated = '已校正' in frontmatter
        
    # Find aliases or title from frontmatter
    aliases = []
    
    # Very basic YAML parsing for 'aliases' list and 'title' string
    alias_match = re.search(r'aliases:\n((?:  - .*\n)*)', frontmatter)
    if alias_match:
        for line in alias_match.group(1).split('\n'):
            if line.strip().startswith('- '):
                aliases.append(line.strip()[2:].strip())
                
    title_match = re.search(r'^title:\n?\s*(.+)$', frontmatter, re.MULTILINE)
    if title_match:
        aliases.append(title_match.group(1).strip())
        
    return aliases, body, is_validated

def main():
    print(f"Scanning {OBSIDIAN_DIR} for Markdown files...")
    
    md_files = glob.glob(os.path.join(OBSIDIAN_DIR, '*.md'))
    md_files.append('/Users/gjrobert/NAS/Obsidian/Main/titles/絆ノ奇跡.md')
    # Because of macOS NFD vs NFC issues in globbing, use the exact decomposed filename found by ls:
    md_files.append('/Users/gjrobert/NAS/Obsidian/Main/titles/コイコガレ.md')
    synced_content = {}
    
    for filepath in md_files:
        basename = os.path.basename(filepath).replace('.md', '')
        aliases, body, is_validated = parse_markdown_file(filepath)
        
        if aliases is None:
            continue
            
        aliases.append(basename) # Fallback to filename
        
        # Clean up aliases (e.g., lowercasing for easier matching)
        import unicodedata
        aliases = [unicodedata.normalize('NFC', a).lower().replace('ё', 'ë').replace('Ё', 'ë') for a in aliases]
        
        print(f"Found lyrics for: {basename} (Validated: {is_validated})")
        synced_content[basename] = {
            'aliases': aliases,
            'body': body,
            'is_validated': is_validated
        }
        
    print(f"Found {len(synced_content)} markdown files.")
    
    # Now read lyrics_db.js
    with open(LYRICS_DB_JS, 'r', encoding='utf-8') as f:
        js_content = f.read()
        
    # Extract JSON string from js_content
    json_match = re.search(r'const playlistData = (\[.*\]);', js_content, re.DOTALL)
    if not json_match:
        print("Failed to parse existing lyrics_db.js")
        return
        
    playlist_data = json.loads(json_match.group(1))
    
    updated_count = 0
    primary_lyrics_map = {} # Maps title_lower to the ID of the track that holds the actual lyrics

    for track in playlist_data:
        # Check if the original full title matches an alias directly
        full_title_lower = unicodedata.normalize('NFC', track['title']).strip().lower().replace('ё', 'ë').replace('Ё', 'ë')
        
        # Strip parenthesis and anything after a hyphen to ignore version suffixes
        clean_title = re.sub(r'\(.*?\)', '', track['title'])
        clean_title = re.sub(r'\s*-.*$', '', clean_title)
        clean_title_lower = unicodedata.normalize('NFC', clean_title).strip().lower().replace('ё', 'ë').replace('Ё', 'ë')
        
        # Find matching content
        matched_body = None
        is_validated = False
        matched_map_key = None
        
        for key, data in synced_content.items():
            if full_title_lower in data['aliases']:
                matched_body = data['body']
                is_validated = data['is_validated']
                matched_map_key = full_title_lower
                break
            elif clean_title_lower in data['aliases']:
                matched_body = data['body']
                is_validated = data['is_validated']
                matched_map_key = clean_title_lower
                break
                
        if matched_body:
            if matched_map_key not in primary_lyrics_map:
                # First time seeing this song: embed full lyrics
                track['lyrics'] = [{'time': 0, 'text': matched_body}]
                track['validated'] = is_validated
                if 'lyrics_ref' in track:
                    del track['lyrics_ref']
                primary_lyrics_map[matched_map_key] = track['id']
            else:
                # We already have these lyrics: just reference the primary track
                track['lyrics_ref'] = primary_lyrics_map[matched_map_key]
                track['validated'] = is_validated
                if 'lyrics' in track:
                    del track['lyrics']
            
            updated_count += 1
            
    print(f"Successfully updated {updated_count} tracks in playlist_data.")
    
    # Save back to lyrics_db.js
    new_js_content = f"const playlistData = {json.dumps(playlist_data, indent=4, ensure_ascii=False)};\n"
    with open(LYRICS_DB_JS, 'w', encoding='utf-8') as f:
        f.write(new_js_content)
        
    print("Done writing to lyrics_db.js")

if __name__ == '__main__':
    main()
