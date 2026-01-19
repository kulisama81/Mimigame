# Claude.md - Mimigame Project Guide

This file contains project-specific conventions, setup instructions, and common gotchas for the Mimigame (Prince of Persia style game) project. Anytime you see Claude do something incorrectly, add it here so it doesn't happen again.

## Project Overview

Mimigame is a Prince of Persia style game featuring Mimi the Great Pyrenees. The project includes hand-crafted pixel art sprites created using rotoscoping techniques from real video footage.

**Tech Stack:**
- HTML5 Canvas (vanilla JavaScript)
- Python 3 (sprite generation, demos)
- LibreSprite 1.2-dev (pixel art editor, built from source)
- PIL/Pillow 12.1.0 (image processing)
- Git (version control)

## Development Environment Setup

### LibreSprite Installation
- **Location**: `/Users/loicdeniel/.local/bin/libresprite`
- **Version**: 1.2-dev (compiled from source)
- **Note**: Built from source because Homebrew cask not available
- **Known Issue**: V8 scripting doesn't work (embedder-vs-build mismatch) - GUI works perfectly

### Dependencies
```bash
# Image processing
pip3 install Pillow

# Optional: For Pygame demo
pip3 install pygame
```

### LibreSprite Build Dependencies (if rebuilding)
```bash
brew install gnutls freetype jpeg webp pixman sdl2 sdl2_image \
  tinyxml2 libarchive v8 ninja zlib xmlto dylibbundler cmake pkg-config
```

## Project Structure

```
/Users/loicdeniel/Dev/Mimigame/
├── imgs/                          # Source material (LARGE FILES)
│   ├── frames/                   # Video frames (109 frames)
│   └── frames2/                  # Video frames (171 frames)
├── sprites/                       # Main sprite project
│   ├── final_sprites/            # ✅ USE THESE - 9 PNG frames
│   ├── mimi_run_spritesheet.png  # ✅ USE THIS - Complete sprite sheet
│   ├── demo.html                 # Interactive web demo
│   ├── demo_pygame.py            # Python/Pygame demo
│   └── *.py                      # Helper scripts
├── index.html                     # Game HTML
├── game.js                        # Game logic
├── style.css                      # Game styles
└── Claude.md                      # This file
```

## Git Workflow

### Repository Status
- **Initialized**: 2026-01-18
- **Branch**: main
- **Remote**: None configured yet
- **LibreSprite directory**: Excluded from git (nested git repo)

### Commits
- Use descriptive commit messages focusing on "what" and "why"
- Include `Co-Authored-By: Claude Sonnet 4.5 <noreply@anthropic.com>` in multi-paragraph commits
- **DO NOT** commit LibreSprite source directory (it's a nested git repo)
- Large binary files (video frames, photos) are committed but consider Git LFS for future

### Files to Never Commit
- `.DS_Store` files (macOS metadata)
- `.env` files (if added later)
- `node_modules/` (if npm is added)
- Build artifacts
- LibreSprite source directory

## Architecture & Conventions

### Sprite Specifications
**IMPORTANT**: These specs are fixed - do not change without good reason

- **Frame size**: 80x80 pixels (matches Prince of Persia character size)
- **Total frames**: 9 (complete running cycle)
- **Format**: PNG with transparency (RGBA)
- **Sprite sheet layout**: Horizontal strip, 2px padding between frames
- **Recommended FPS**: 10-12 (for authentic retro feel)
- **Color palette**: 11 colors (see `sprites/mimi_palette.gpl`)

### Prince of Persia Style Rules
1. **Bold outlines**: 2-4px thick, dark color
2. **Limited palette**: 8-12 colors maximum
3. **Geometric shapes**: Simplify, don't trace exactly
4. **Clear silhouettes**: Must be readable at 1x size
5. **Rotoscoped motion**: Based on real footage
6. **Seamless loops**: Last frame must flow to first frame

### File Naming Conventions
- Sprite frames: `mimi_run_01.png` through `mimi_run_09.png` (zero-padded)
- Reference frames: `sprite_ref_001.png` (three digits, zero-padded)
- Sprite sheets: `mimi_[action]_spritesheet.png` (e.g., `mimi_run_spritesheet.png`)
- Demo files: `demo.html`, `demo_pygame.py`

## Code Conventions

### Python Scripts
- All sprite generation scripts use PIL/Pillow
- Use type hints where helpful but not required
- Include docstrings for main functions
- Scripts should be runnable with `python3 script.py`
- Always output status messages so user knows what's happening

### JavaScript (Game Code)
- Vanilla JavaScript (no frameworks currently)
- Use HTML5 Canvas API for rendering
- Disable image smoothing for pixel-perfect sprites: `ctx.imageSmoothingEnabled = false`
- Animation frame rate: Separate from rendering FPS (10-12 fps for sprites, 60 fps for rendering)

### Demo Applications
- HTML demo: Self-contained single file (no external dependencies)
- Python demo: Requires pygame but checks for it gracefully
- Both demos must have keyboard controls documented

## Common Gotchas

### Things NOT to Do

1. **DO NOT change sprite dimensions** - 80x80px is fixed. Prince of Persia used ~80px tall characters.

2. **DO NOT use image smoothing** - Always disable in canvas: `ctx.imageSmoothingEnabled = false`. Pixel art must stay crisp.

3. **DO NOT add more than 12 colors per sprite** - Keep the retro aesthetic. More colors = not Prince of Persia style.

4. **DO NOT make sprites photorealistic** - They should be geometric, simplified, stylized. Not traced exactly.

5. **DO NOT break the seamless loop** - Frame 9 must flow naturally back to Frame 1. Test by playing on repeat.

6. **DO NOT use LibreSprite scripting** - It's broken (V8 mismatch). GUI tools only.

7. **DO NOT commit the LibreSprite source directory** - It's a nested git repo and causes git warnings.

8. **DO NOT rescale sprites with smoothing** - Always use nearest-neighbor (PIL: `Image.NEAREST`, Canvas: `imageSmoothingEnabled = false`)

9. **DO NOT create animations at the wrong FPS** - Recommended: 10-12 FPS for sprites (separate from 60 FPS rendering loop)

10. **DO NOT add anti-aliasing to pixel art** - Hard edges only. Any smoothing ruins the aesthetic.

### Known Issues

- **LibreSprite V8 scripting**: Broken due to embedder-vs-build mismatch. Use GUI only, not scripts.
- **LibreSprite tablet support**: Not available. Use mouse for pixel art (works fine).
- **Large repository size**: Video frame PNGs are 2MB+ each. Consider Git LFS if repo gets too large.
- **macOS window events**: LibreSprite shows harmless warnings about unknown events (10, 12). Ignore them.

### Working with Video Frames

**Source footage location**: `imgs/frames2/` (171 frames from skiing video)

**Key frame selection criteria**:
- Look for distinct poses in the movement cycle
- Every 10th frame works well (001, 010, 020, etc.)
- Need: contact, recoil, passing, lift, airborne, extended, landing poses
- 9 frames = complete galloping cycle for a dog

**Processing pipeline**:
1. Extract frames from video (already done)
2. Select key poses (9 frames from 171)
3. Process to 80x80px (`prepare_references.py`)
4. Enhance contrast and sharpness
5. Use as reference for sprite drawing

## Sprite Creation Workflow

### Creating New Animations

When creating new sprite animations (idle, walking, jumping, etc.):

1. **Extract/select reference frames** from video
   - Use `prepare_references.py` as template
   - Crop to focus on Mimi
   - Resize to 80x80px
   - Enhance contrast

2. **Create sprites programmatically** (recommended approach)
   - Copy `create_mimi_sprites.py` as template
   - Draw frames using PIL/Pillow
   - Export individual frames
   - Generate sprite sheet (horizontal strip)
   - Create preview image

3. **OR use LibreSprite manually** (alternative)
   - Launch: `/Users/loicdeniel/.local/bin/libresprite`
   - Create 80x80px RGBA canvas
   - Import color palette: `mimi_palette.gpl`
   - Create frames, import references as layers
   - Draw pixel art
   - Export sprite sheet

4. **Create demo/test it**
   - Update `demo.html` with new sprite sheet
   - Test at different speeds (8-12 FPS)
   - Verify seamless looping

5. **Document it**
   - Update `SPRITES_COMPLETE.md` with new animation
   - Add to this file under "Recent Changes"

### Animation Frame Counts (Guidelines)

- **Running**: 9-12 frames (we use 9)
- **Walking**: 8 frames
- **Idle/Standing**: 4-6 frames
- **Jumping**: 6-8 frames
- **Turning**: 4-6 frames
- **Sitting**: 4-6 frames
- **Attack/Action**: 3-5 frames

## Testing & Validation

### Before Committing Sprites

```bash
# Check all frames exist and are correct size
cd sprites/final_sprites
for f in mimi_run_*.png; do
  python3 -c "from PIL import Image; img = Image.open('$f'); print('$f:', img.size)"
done
# Should output: (80, 80) for all frames

# Test demo
open demo.html
# Or: python3 demo_pygame.py
```

### Sprite Quality Checklist

- [ ] All frames are 80x80px exactly
- [ ] Transparent background (no white corners)
- [ ] Bold 2-4px outlines
- [ ] 8-12 colors maximum
- [ ] Clear silhouette (recognizable shape)
- [ ] Seamless loop (frame 9 → frame 1)
- [ ] Natural motion (not jerky)
- [ ] File sizes under 1KB per frame
- [ ] Sprite sheet exports correctly
- [ ] Demo plays smoothly at 10-12 FPS

## Performance Considerations

### File Sizes
- Target: <1KB per sprite frame (PNG)
- Sprite sheet: ~3-5KB for 9 frames
- Keep palette limited to reduce file size
- Transparent backgrounds compress well

### Runtime Performance
- Canvas rendering: 60 FPS
- Sprite animation: 10-12 FPS (independent of render loop)
- Use `requestAnimationFrame()` for smooth rendering
- Pre-load all sprite images before starting animation
- Single sprite sheet is more efficient than individual frames

### Memory Usage
- 80×80×4 bytes = 25.6 KB per frame in memory (RGBA)
- 9 frames = ~230 KB total (negligible on modern devices)
- Sprite sheet approach: Load once, use multiple times

## Tools & Commands

### Launch LibreSprite
```bash
/Users/loicdeniel/.local/bin/libresprite
```

### Open HTML Demo
```bash
cd /Users/loicdeniel/Dev/Mimigame/sprites
open demo.html
```

### Run Python Demo
```bash
cd /Users/loicdeniel/Dev/Mimigame/sprites
python3 demo_pygame.py
```

### Process New Reference Images
```bash
cd /Users/loicdeniel/Dev/Mimigame/sprites
python3 prepare_references.py
```

### Generate Sprites Programmatically
```bash
cd /Users/loicdeniel/Dev/Mimigame/sprites
python3 create_mimi_sprites.py
```

### View Sprite Sheet
```bash
open sprites/mimi_run_spritesheet.png
```

## Recent Changes

Track major changes here so Claude knows what's been updated:

- **2026-01-18**: Initial project setup
- **2026-01-18**: Built LibreSprite 1.2-dev from source
- **2026-01-18**: Processed 171 video frames → 9 key reference images
- **2026-01-18**: Created complete 9-frame running animation (Prince of Persia style)
- **2026-01-18**: Built HTML5 Canvas interactive demo with controls
- **2026-01-18**: Built Pygame desktop demo application
- **2026-01-18**: Complete documentation suite created
- **2026-01-18**: Git repository initialized, first commit

## Future Animation Roadmap

**Priority animations to create next**:
1. Idle/Standing (4-6 frames) - Breathing, subtle movement
2. Walking (8 frames) - Slower than running
3. Jumping (6-8 frames) - Leap cycle
4. Turning (4-6 frames) - Change direction
5. Sitting (4-6 frames) - Sit down action

**Nice to have**:
- Barking
- Shaking (water/snow off)
- Sniffing
- Different angles (currently only side view)

## Resources

- [Prince of Persia (1989)](https://en.wikipedia.org/wiki/Prince_of_Persia_(1989_video_game)) - Original game reference
- [Rotoscoping Technique](https://en.wikipedia.org/wiki/Rotoscoping) - Animation method used
- [LibreSprite Docs](https://libresprite.github.io/) - Pixel art editor
- [Pixel Art Tutorial](https://lospec.com/pixel-art-tutorials) - Learning resource
- [PIL/Pillow Docs](https://pillow.readthedocs.io/) - Image processing library

## Questions?

If you're unsure about something:
1. Check this file first
2. Look at `sprites/SPRITES_COMPLETE.md` for technical details
3. Check existing sprite code in `create_mimi_sprites.py`
4. Review the HTML demo source for implementation examples
5. Check git history: `git log --oneline`

## Important Paths

- **Project root**: `/Users/loicdeniel/Dev/Mimigame/`
- **Sprite files**: `/Users/loicdeniel/Dev/Mimigame/sprites/`
- **Source footage**: `/Users/loicdeniel/Dev/Mimigame/imgs/frames2/`
- **LibreSprite**: `/Users/loicdeniel/.local/bin/libresprite`
- **Final sprites**: `/Users/loicdeniel/Dev/Mimigame/sprites/final_sprites/`
- **Sprite sheet**: `/Users/loicdeniel/Dev/Mimigame/sprites/mimi_run_spritesheet.png`

---

**Last Updated**: 2026-01-18
**Maintained by**: Development team (update this file whenever you see Claude make a mistake)
