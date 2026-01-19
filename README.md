# Mimigame 🐕

A Prince of Persia style game featuring **Mimi the Great Pyrenees**, with hand-crafted pixel art sprites created using authentic rotoscoping techniques.

![Mimi Running Animation](sprites/mimi_animation_preview.png)

## Overview

This project transforms real video footage of Mimi running in the snow into beautiful pixel art sprites suitable for a retro-style platformer game. Using the same rotoscoping technique pioneered by Jordan Mechner in the original Prince of Persia (1989), we've created fluid, natural animations that capture Mimi's galloping motion.

## Features

- 🎨 **Hand-crafted pixel art** - 9-frame running animation in authentic Prince of Persia style
- 🎬 **Rotoscoped from real footage** - Based on 171 frames of actual video
- 🎮 **Interactive demos** - Test the animation with HTML5 and Python demos
- 📦 **Game-ready assets** - Sprite sheets ready to drop into any engine
- 🛠️ **Complete toolchain** - Scripts to create new animations from video
- 📚 **Full documentation** - Guides, examples, and best practices

## Quick Start

### View the Demo

**HTML Demo (Recommended):**
```bash
cd sprites
open demo.html
```

**Python Demo:**
```bash
cd sprites
pip3 install pygame
python3 demo_pygame.py
```

### Use the Sprites in Your Game

**JavaScript/HTML5 Canvas:**
```javascript
const spriteSheet = new Image();
spriteSheet.src = 'sprites/mimi_run_spritesheet.png';

const frameWidth = 80;
const frameHeight = 80;
const totalFrames = 9;
const fps = 10;

// Draw animation
ctx.imageSmoothingEnabled = false; // Keep pixels crisp!
ctx.drawImage(spriteSheet,
    frameIndex * 82, 0, 80, 80,  // Source (82 = 80 + 2px padding)
    x, y, 80, 80                  // Destination
);
```

See `sprites/demo.html` for complete implementation examples.

## Sprite Specifications

| Property | Value |
|----------|-------|
| Frame Size | 80×80 pixels |
| Total Frames | 9 (complete run cycle) |
| Format | PNG with transparency |
| Sprite Sheet | Horizontal strip, 2px padding |
| Recommended FPS | 10-12 |
| Color Palette | 11 colors |
| File Size | ~3KB (sprite sheet) |

## Animation Breakdown

The 9-frame running cycle captures a complete dog gallop:

1. **Contact** - Front paw touches ground
2. **Recoil** - Body compresses, absorbing weight
3. **Passing** - Body rises over support leg
4. **Lift** - Pushing off, extending
5. **Airborne** - All paws off ground, fully extended
6. **Extended** - Peak of flight
7. **Landing** - Legs reaching for ground
8. **Contact Rear** - Rear paw touches down
9. **Push Cycle** - Completing the loop

Each frame flows seamlessly into the next, creating natural, fluid motion.

## Project Structure

```
Mimigame/
├── sprites/                       # Main sprite project
│   ├── final_sprites/            # 9 individual PNG frames
│   ├── mimi_run_spritesheet.png  # Complete sprite sheet
│   ├── demo.html                 # Interactive web demo
│   ├── demo_pygame.py            # Python/Pygame demo
│   └── *.py                      # Helper scripts
├── imgs/                          # Source video frames
│   ├── frames/                   # 109 frames
│   └── frames2/                  # 171 frames
├── index.html                     # Game HTML
├── game.js                        # Game logic
├── style.css                      # Styles
├── Claude.md                      # Development guide
└── README.md                      # This file
```

## Documentation

- **[Claude.md](Claude.md)** - Project conventions and gotchas
- **[sprites/SPRITES_COMPLETE.md](sprites/SPRITES_COMPLETE.md)** - Complete sprite guide
- **[sprites/DEMO_GUIDE.md](sprites/DEMO_GUIDE.md)** - How to use the demos
- **[sprites/START_HERE.md](sprites/START_HERE.md)** - Getting started with sprite creation

## Creating New Animations

Want to create more animations (idle, walking, jumping)?

1. **Extract frames from video**
   ```bash
   cd sprites
   python3 prepare_references.py
   ```

2. **Generate sprites**
   ```bash
   python3 create_mimi_sprites.py
   ```

3. **Test in demo**
   ```bash
   open demo.html
   ```

See [Claude.md](Claude.md) for detailed workflow.

## Technical Details

### Built With

- **LibreSprite 1.2-dev** - Pixel art editor (compiled from source)
- **Python 3** - Image processing and automation
- **PIL/Pillow** - Image manipulation
- **HTML5 Canvas** - Interactive demo
- **Pygame** - Desktop demo application

### Prince of Persia Style

This project follows authentic PoP pixel art principles:

- ✅ **Rotoscoped movement** - Traced from real footage
- ✅ **Bold outlines** - 2-4px thick for readability
- ✅ **Limited palette** - 11 colors maximum
- ✅ **Geometric shapes** - Simplified, not photorealistic
- ✅ **Clear silhouettes** - Readable at any size
- ✅ **Seamless loops** - Perfect cycle animation

## Roadmap

**Planned Animations:**
- [ ] Idle/Standing (breathing animation)
- [ ] Walking (slower pace)
- [ ] Jumping (leap cycle)
- [ ] Turning (change direction)
- [ ] Sitting (rest pose)

**Future Enhancements:**
- [ ] Multiple viewing angles
- [ ] More Great Pyrenees characters
- [ ] Complete platformer game

## Demo Controls

### HTML Demo
- `SPACE` - Play/Pause
- `→ / ←` - Next/Previous frame
- `R` - Reset
- `1-5` - Change background

### Python Demo
- `SPACE` - Play/Pause
- `→ / ←` - Navigate frames
- `↑ / ↓` - Adjust speed
- `1-5` - Change background
- `+ / -` - Adjust scale
- `Q/ESC` - Quit

## Performance

- **Sprite sheet size:** ~3KB
- **Memory usage:** ~230KB (all frames loaded)
- **Render performance:** Negligible impact (60 FPS)
- **Browser compatibility:** All modern browsers

## Credits

**Subject:** Mimi the Great Pyrenees 🐕
**Inspiration:** Prince of Persia (1989) by Jordan Mechner
**Technique:** Rotoscoping
**Development:** AI-assisted sprite creation

### Tools & Libraries
- [LibreSprite](https://libresprite.github.io/) - Pixel art editor
- [Pillow](https://pillow.readthedocs.io/) - Python image library
- [Pygame](https://www.pygame.org/) - Game development library

## License

This project is provided as-is for educational and personal use.

Video footage and sprites featuring Mimi are original content created for this project.

## Contributing

Contributions welcome! Areas where help is appreciated:

- Additional animations (idle, walking, jumping, etc.)
- Game mechanics implementation
- Level design
- Sound effects and music
- Performance optimizations

See [Claude.md](Claude.md) for development guidelines.

## Acknowledgments

Special thanks to:
- Jordan Mechner for pioneering the rotoscoping technique in video games
- The LibreSprite team for maintaining a free, open-source pixel art editor
- Mimi for being a good sport about all the video recording 🐾

---

**Made with ❤️ for pixel art and Great Pyrenees dogs**

🔗 [View Demo](sprites/demo.html) • 📚 [Read Docs](Claude.md) • 🎮 [Play Game](#)
