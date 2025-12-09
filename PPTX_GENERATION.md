# PPTX Generation - Optimized Version

## Key Improvements

### 1. **Modern & Professional Design**
- Gradient backgrounds for title and quote slides
- Clean white backgrounds for content slides
- Modern color scheme (Deep Blue, Green, Orange)
- Rounded rectangles for comparison panels
- Professional typography with proper spacing

### 2. **Real Images from Wikimedia Commons**
- Automatic image search using keywords
- Downloads and resizes images appropriately
- Fallback mechanism if image not found
- Proper image placement with shadows

### 3. **Fixed Text Issues**
- Proper text wrapping enabled
- Auto-sizing for long content
- Correct font sizes for readability
- Proper line spacing (1.3-1.4)
- Text stays within slide boundaries

### 4. **Improved Shapes**
- Shapes properly positioned
- No overlapping elements
- Clean timeline with circles and connecting lines
- Comparison boxes with proper spacing
- Decorative elements don't obscure content

### 5. **Better Cover Slide**
- Gradient background
- Large, bold title
- Clear subtitle
- University, group, and student info
- Modern decorative element

### 6. **Proper Footer**
- Thin line separator
- Student name, subject, slide number
- Consistent across all slides
- Doesn't interfere with content

## Usage

### Generate All Presentations
```python
python generate_pptx.py
```

This will:
- Process all JSON files in `presentations/` folder (Jahon tarixi)
- Process all JSON files in `presentations_uzbek/` folder (O'zbekiston tarixi)
- Create PPTX files in `pptx_output/presentations/` and `pptx_output/presentations_uzbek/`
- Download relevant images from Wikimedia Commons

### Generate Single Presentation
```python
from generate_pptx import ModernPresentationGenerator
import json

# Load JSON
with open('presentations/01-geografik-kashfiyotlar.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Generate
generator = ModernPresentationGenerator(data)
generator.generate('output.pptx')
```

## Features

### Slide Types Supported
1. **TITLE_SLIDE** - Modern gradient cover with decorative element
2. **SECTION_HEADER / TITLE_AND_CONTENT** - Content with optional image
3. **TIMELINE** - Vertical timeline with circles and events
4. **COMPARISON** - Side-by-side comparison panels
5. **QUOTE** - Full-screen quote with gradient background
6. **SUMMARY** - Bullet points summary

### Image Integration
- Searches Wikimedia Commons API
- Uses keywords from JSON
- Downloads and resizes images
- Handles errors gracefully
- Falls back if no image found

### Design Elements
- 16:9 aspect ratio (modern standard)
- Consistent color theme
- Professional fonts (Arial)
- Proper margins and spacing
- Visual hierarchy

## Requirements
```
python-pptx
Pillow
requests
```

Install with:
```bash
pip install -r requirements.txt
```

## Output Structure
```
pptx_output/
├── presentations/          # World history (Jahon tarixi)
│   ├── 01-geografik-kashfiyotlar.pptx
│   ├── 02-taskonelli-kolumb-gama-magellan.pptx
│   └── ...
└── presentations_uzbek/    # Uzbek history (O'zbekiston tarixi)
    ├── 01-turkistonda-muhtoriyatchilik.pptx
    ├── 02-istiqlolchilik-basmachi.pptx
    └── ...
```

## Differences from Old Version

| Issue | Old Version | New Version |
|-------|-------------|-------------|
| Images | Placeholder text images | Real Wikimedia Commons images |
| Design | Basic shapes | Modern gradients & rounded corners |
| Text overflow | Text goes outside slides | Proper wrapping & auto-sizing |
| Shapes | Too many overlapping | Clean, minimal, purposeful |
| Colors | Basic RGB | Professional theme palette |
| Layout | Cramped | Proper spacing & margins |
| Footer | Simple text | Professional line + text |
| Cover | Plain | Gradient with decorative element |

## Tips for Best Results

1. **Keywords matter**: Better keywords = better images
2. **Internet required**: For downloading Wikimedia images
3. **Processing time**: ~30-60 seconds per presentation (due to image downloads)
4. **Image quality**: Automatically resized to 800x600 max
5. **Fallback**: If no image found, content expands to full width
