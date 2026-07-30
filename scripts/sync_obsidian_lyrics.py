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
    synced_content = {}
    
    for filepath in md_files:
        basename = os.path.basename(filepath).replace('.md', '')
        aliases, body, is_validated = parse_markdown_file(filepath)
        
        if aliases is None:
            continue
            
        aliases.append(basename) # Fallback to filename
        
        # Clean up aliases (e.g., lowercasing for easier matching)
        aliases = [a.lower() for a in aliases]
        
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
    for track in playlist_data:
        title_lower = track['title'].lower()
        
        # Find matching content
        matched_body = None
        is_validated = False
        for key, data in synced_content.items():
            if title_lower in data['aliases']:
                matched_body = data['body']
                is_validated = data['is_validated']
                break
                
        if matched_body:
            track['lyrics'] = [{'time': 0, 'text': matched_body}]
            track['validated'] = is_validated
            updated_count += 1
            
    print(f"Successfully updated {updated_count} tracks in playlist_data.")
    
    # Save back to lyrics_db.js
    new_js_content = f"const playlistData = {json.dumps(playlist_data, indent=4, ensure_ascii=False)};\n"
    with open(LYRICS_DB_JS, 'w', encoding='utf-8') as f:
        f.write(new_js_content)
        
    print("Done writing to lyrics_db.js")

if __name__ == '__main__':
    main()
