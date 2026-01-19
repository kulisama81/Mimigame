# 🎮 START HERE - Mimi Prince of Persia Sprites

## Everything is Ready! Here's What You Have:

### ✅ Reference Materials Created
1. **animation_reference_sheet.png** - All 9 key running poses in sequence
2. **complete_drawing_guide.png** - References with drawing grid overlay
3. **processed_refs/** - Individual 80x80px reference frames
4. **mimi_palette.gpl** - Color palette ready to import
5. **example_sprite_template.png** - Style guide

## 🚀 Quick Start - Three Ways to Begin

### Method 1: Draw Directly in LibreSprite (Recommended)

**Open LibreSprite:**
```bash
cd /Users/loicdeniel/Dev/Mimigame/sprites
/Users/loicdeniel/.local/bin/libresprite
```

**Then in LibreSprite:**
1. **File → New**
   - Width: `80` pixels
   - Height: `80` pixels
   - Color Mode: `RGBA`
   - Click OK

2. **Import the color palette:**
   - Palette menu (bottom right) → Load Palette
   - Select `mimi_palette.gpl`

3. **Create 9 frames:**
   - Timeline (bottom) → Right-click frame → New Frame
   - Repeat until you have 9 frames

4. **Import first reference:**
   - Layer → New → Layer (name it "Reference")
   - File → Import → processed_refs/sprite_ref_010.png
   - Lower opacity to 50% in layer panel

5. **Create drawing layer:**
   - Layer → New → Layer (name it "Mimi")
   - Start drawing!

### Method 2: Use the Drawing Guide

Open **complete_drawing_guide.png** in a second window:
- Top row = your references
- Middle row = blank grids for planning
- Bottom row = references with grid overlay

Print this out or keep it on a second monitor while you draw!

### Method 3: Trace Over References

For each frame:
1. Import reference image as background layer
2. Create new layer on top
3. Trace the silhouette
4. Fill and add details
5. Delete reference layer
6. Move to next frame

## 🎨 Drawing Order (Follow This!)

### Frame 1: Contact Pose
- **What to draw**: Front paw touching ground, body compressed
- **Reference**: sprite_ref_010.png
- **Start with**: Just the silhouette outline in black
- **Then**: Fill with white, add one shadow color
- **Finally**: Add details (eyes, nose, ears)

### Frame 2: Passing Pose
- **What to draw**: Body moving forward over grounded paw
- **Reference**: sprite_ref_020.png
- **Copy**: Previous frame, modify the legs/body position

### Frame 3: Airborne/Extended
- **What to draw**: All paws off ground, body stretched
- **Reference**: sprite_ref_030.png
- **Key feature**: Feeling of flight, tail streaming back

### Frames 4-9: Continue the cycle
Follow the animation_reference_sheet.png sequence!

## ⚡ Quick Tips

**Shortcuts in LibreSprite:**
- `B` = Pencil tool (main drawing tool)
- `Alt + O` = Onion skin (see prev/next frames)
- `Enter` = Play animation
- `Ctrl + Z` = Undo
- `G` = Fill tool
- `K` = Line tool

**Drawing Strategy:**
1. Draw ALL silhouettes first (all 9 frames, just outlines)
2. Play animation (Enter) to check movement
3. Go back and add colors/details
4. Play again, refine

**Prince of Persia Style Rules:**
- **Bold outlines** (2-3 pixels thick, dark color)
- **Simple shapes** (geometric, not realistic)
- **High contrast** (clear silhouette)
- **Limited detail** (suggest features, don't draw every hair)

## 📊 Your Animation Reference

Looking at the animation_reference_sheet.png:
- **F1**: Front legs extended, body low
- **F2-F3**: Body rising, legs gathering
- **F4-F5**: Mid-air, body extended
- **F6-F7**: Landing preparation, legs forward
- **F8-F9**: Contact and push-off, cycle repeats

## 🎯 Goal for Today

**Minimum Viable Animation:**
Just get 9 rough frames showing the movement!
- Silhouette only is fine
- 2-3 colors max
- Focus on getting the poses right
- Details come later

**When you're done:**
- File → Export → Sprite Sheet
- Save as `mimi_run_cycle.png`
- Check the TODO list for next steps

## 🆘 Need Help?

**Common issues:**
- "Can't see my drawing" → Make sure drawing layer is ABOVE reference
- "Colors look wrong" → Import the palette (mimi_palette.gpl)
- "Animation looks choppy" → That's normal! Add in-between frames later
- "Can't import reference" → Use File → Import, not File → Open

**Ready? Let's make Mimi run!**

Launch LibreSprite and start with Frame 1! 🐕💨
