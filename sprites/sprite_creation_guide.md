# Mimi Sprite Creation Guide - Prince of Persia Style

## Setup Complete ✓

Your reference frames have been processed and are ready in:
`/Users/loicdeniel/Dev/Mimigame/sprites/processed_refs/`

## Step-by-Step Workflow

### 1. Launch LibreSprite
```bash
cd /Users/loicdeniel/Dev/Mimigame/sprites
/Users/loicdeniel/.local/bin/libresprite
```

### 2. Create New Sprite Project

1. **File > New** (or Ctrl+N)
   - Width: 80 pixels
   - Height: 80 pixels
   - Color Mode: RGB Color
   - Background: Transparent
   - Click OK

2. **Save immediately** as `mimi_run_cycle.ase`

### 3. Set Up Animation Frames

1. Go to **Timeline panel** (bottom of screen)
2. Right-click on frame 1 > **New Frame**
3. Repeat until you have 12 frames total
4. Set frame duration: Right-click frame > Properties > Duration: 100ms

### 4. Import Reference Images

For each frame (1-9):
1. Click on Frame 1
2. **Layer > New > Layer** (create "Reference" layer)
3. **File > Import > Image**
4. Navigate to `processed_refs/sprite_ref_010.png`
5. Place it in the canvas
6. Lower the opacity: Layer panel > Opacity slider to 50%
7. Repeat for other frames with corresponding references

### 5. Create Drawing Layer

1. **Layer > New > Layer** (name it "Mimi")
2. Make sure this layer is ABOVE the reference layer
3. This is where you'll draw your pixel art

### 6. Drawing Tips

**Tools to use:**
- Pencil (B) - main drawing tool
- Line (L) - for straight lines
- Fill (G) - for filling areas
- Eraser (E) - fix mistakes

**Technique:**
1. Start with **silhouette** - draw the outline first
2. Use **3-4 shades** for the white fur
3. Add **darker outlines** for definition
4. Keep it **simple** - reduce detail to essential shapes
5. **Anti-aliasing** sparingly - PoP style uses hard edges mostly

**Color Palette** (create these colors):
```
Outlines: #202020 (dark), #404040 (medium)
White fur: #FFFFFF, #E0E0E0, #C0C0C0, #A0A0A0
Shadows: #808080, #606060
Eyes/Nose: #503020
```

### 7. Animation Workflow

**Frame 1**: Contact position (front paw down)
- Trace the silhouette from reference
- Add basic colors
- Define major shapes

**Frames 2-12**: Continue the cycle
- Work through each frame
- Keep volumes consistent
- Check animation by playing (Enter key)

**Tips:**
- Use **Onion Skin** (Alt+O) to see previous/next frames
- Copy and modify: Right-click frame > Copy > Paste on next frame
- Flip for opposite direction: Edit > Flip Horizontal

### 8. Polish

Once all frames are done:
1. Hide or delete reference layers
2. Check animation flow (Enter to play)
3. Adjust timing if needed
4. Add secondary details (ears bouncing, tail movement)

### 9. Export

**For game use:**
1. **File > Export Sprite Sheet**
2. Settings:
   - Layout: Horizontal Strip or Grid
   - Padding: 2 pixels
   - Format: PNG
3. Save as `mimi_run_spritesheet.png`

**Also save:**
- Keep the .ase file for future edits
- Export individual frames if needed: File > Export > GIF/PNG Sequence

## Pro Tips

1. **Start rough** - block out movement first, refine later
2. **Test early** - play animation frequently to check flow
3. **Reference constantly** - but don't trace exactly, simplify shapes
4. **Exaggerate** - make poses more dynamic than reality
5. **Squash and stretch** - compress/extend body for impact and movement

## Next Animations to Create

After running cycle:
- **Idle standing** (4 frames - breathing)
- **Walking** (8 frames - slower pace)
- **Jumping** (6-8 frames)
- **Landing** (4 frames)

Good luck! The rotoscoping approach will give you that classic PoP fluid animation style.
