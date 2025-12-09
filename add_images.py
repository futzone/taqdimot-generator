import json
import os
from pathlib import Path
import urllib.parse

def create_wikimedia_url(keyword):
    """Create Wikimedia Commons search URL for a keyword"""
    encoded = urllib.parse.quote(keyword)
    return f"https://commons.wikimedia.org/wiki/Special:Search?search={encoded}&go=Go"

def add_images_to_json(file_path):
    """Add image URLs to JSON file based on keywords"""
    with open(file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    modified = False
    
    # Process each slide
    for slide in data.get('slides', []):
        # Check if slide has keywords
        if 'keywords' in slide and slide['keywords']:
            # Add image_urls field if it doesn't exist
            if 'image_urls' not in slide:
                slide['image_urls'] = []
                modified = True
            
            # Add Wikimedia URLs for each keyword
            for keyword in slide['keywords']:
                url = create_wikimedia_url(keyword)
                if url not in slide['image_urls']:
                    slide['image_urls'].append({
                        'keyword': keyword,
                        'wikimedia_search': url
                    })
                    modified = True
    
    # Save if modified
    if modified:
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        return True
    return False

def process_directory(directory):
    """Process all JSON files in a directory"""
    directory = Path(directory)
    json_files = list(directory.glob('*.json'))
    
    processed = 0
    for json_file in json_files:
        try:
            if add_images_to_json(json_file):
                print(f"✓ Updated: {json_file.name}")
                processed += 1
            else:
                print(f"- Skipped: {json_file.name} (no keywords or already has images)")
        except Exception as e:
            print(f"✗ Error processing {json_file.name}: {e}")
    
    return processed

if __name__ == "__main__":
    # Process both presentation directories
    print("Processing World History presentations...")
    count1 = process_directory("C:/src/projects/5-semestr/presentations")
    
    print("\nProcessing Uzbek History presentations...")
    count2 = process_directory("C:/src/projects/5-semestr/presentations_uzbek")
    
    print(f"\n✅ Total files updated: {count1 + count2}")
