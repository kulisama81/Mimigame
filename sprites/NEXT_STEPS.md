# Next Steps - Creating Mimi Sprites

## Current Status ✓

**Setup Complete:**
- ✅ 171 original frames extracted from video
- ✅ 9 key reference frames selected and processed (80x80px)
- ✅ Color palette created (mimi_palette.gpl)
- ✅ Example sprite template created
- ✅ LibreSprite installed and ready

**Files Ready:**
```
/Users/loicdeniel/Dev/Mimigame/sprites/
├── processed_refs/          # 9 reference images (80x80px)
├── mimi_palette.gpl         # Color palette to import
├── example_sprite_template.png  # Style reference
└── sprite_creation_guide.md # Detailed instructions
```

## Now It's Time to Draw! 🎨

### Quick Start - Open LibreSprite and Create Your First Animation

**Option 1: Start from scratch (Recommended for learning)**
```bash
cd /Users/loicdeniel/Dev/Mimigame/sprites
/Users/loicdeniel/.local/bin/libresprite
```

Then follow sprite_creation_guide.md step by step.

**Option 2: Use command line to create starting files**

I can create a base template with:
- Pre-configured 12 frames
- 80x80 canvas
- Imported color palette
- First reference layer set up

Would you like me to:
1. Walk you through LibreSprite GUI manually (you draw)
2. Create more automated reference sheets
3. Generate a basic template sprite programmatically
4. Create additional animation reference guides

## Key Poses to Draw (Priority Order)

### Running Cycle (12 frames) - PRIORITY 1

**Frame 1: CONTACT** - Front paw hits ground
- Body compressed slightly
- Front leg extended forward
- Rear legs pushing off

**Frame 2-3: RECOIL** - Weight absorbing
- Body lowest point
- Paws splayed for stability

**Frame 4-5: PASSING** - Body moving over support
- Body rising
- Legs underneath

**Frame 6-7: HIGH POINT** - All paws off ground
- Body fully extended
- "Flying" pose

**Frame 8-9: LANDING** - Rear paw comes down
- Body preparing for impact
- Front legs extending forward

**Frame 10-12: PUSH OFF** - Rear legs extending
- Body extending
- Cycle completes back to frame 1

## Prince of Persia Animation Principles

1. **12 fps feel** - Each frame holds 80-100ms
2. **Weight and impact** - Squash on landing, stretch in air
3. **Clean silhouettes** - Should read clearly at small size
4. **Limited colors** - 8-12 colors max per sprite
5. **Bold outlines** - 2px black outline for readability
6. **Motion blur sparingly** - Keep frames crisp

## Pro Tips for Your First Sprite

**Start simple:**
- Frame 1: Draw just the outline/silhouette
- Fill with flat white
- Add basic shadow (one shade darker)
- Add outline (dark grey/black)
- Test it moves before adding detail

**Don't aim for perfection:**
- PoP had 80px tall sprites with minimal detail
- Get the movement right first
- Details come last

**Use references but simplify:**
- Your processed refs show exact poses
- Translate to simple shapes
- Think "geometric dog" not "realistic dog"

## Ready to Draw?

Launch LibreSprite and let's create Mimi's running animation!

Type any of these if you need help:
- "show me step 1" - Walk through first frame
- "I'm stuck on [X]" - Get specific help
- "skip to exporting" - If you've finished drawing
- "automate more" - Generate additional helper tools
