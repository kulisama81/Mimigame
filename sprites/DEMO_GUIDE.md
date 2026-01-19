# 🎮 Mimi Animation Demo Guide

## Demo Opened!

The interactive demo should now be open in your browser!

**File:** `/Users/loicdeniel/Dev/Mimigame/sprites/demo.html`

---

## ✨ Demo Features

### 🎬 Main Animation Display
- **Watch Mimi run** across the screen continuously
- **Smooth looping** animation with all 9 frames
- **Real-time playback** in your browser

### 🎛️ Interactive Controls

**Playback Controls:**
- ⏸️ **Play/Pause** - Stop and start the animation (or press `SPACE`)
- 🔄 **Reset** - Go back to frame 1 (or press `R`)
- ⏭️ **Step Frame** - Advance one frame at a time (or press `→`)
- ← **Previous Frame** - Press left arrow key

**Sliders:**
- **Speed Control** - Adjust from 1 to 30 FPS (frames per second)
  - Recommended: 10-12 FPS for authentic retro feel
- **Scale Control** - Zoom from 1x to 4x size
  - See the sprites at different sizes

**Background Options:**
- ☀️ **Light** - Light grey background
- 🌙 **Dark** - Dark background
- 🌱 **Grass** - Green grass texture
- 🏜️ **Desert** - Sandy desert texture
- 📐 **Grid** - Grid pattern for alignment

### 📊 Live Information Display
- **Current Frame** - Shows which frame (1-9) is displaying
- **FPS** - Current playback speed
- **Status** - Playing or Paused with indicator
- **Total Frames** - Always 9

### 📏 Size Comparison
Three side-by-side views showing:
- **1x** - Original 80x80px size
- **2x** - Scaled to 160x160px
- **3x** - Scaled to 240x240px

All maintain perfect pixel art (no blurring!)

### 🎞️ Frame Grid
- See all 9 frames at once
- **Click any frame** to jump to it
- **Active frame** is highlighted with golden glow
- Each frame labeled (Frame 1 - Frame 9)

---

## ⌨️ Keyboard Shortcuts

| Key | Action |
|-----|--------|
| `SPACE` | Play/Pause |
| `→` | Next frame |
| `←` | Previous frame |
| `R` | Reset to frame 1 |

---

## 🔧 Troubleshooting

### Demo Not Opening?

**Option 1: Open Manually**
```bash
cd /Users/loicdeniel/Dev/Mimigame/sprites
open demo.html
```

**Option 2: Use Python Server**
```bash
cd /Users/loicdeniel/Dev/Mimigame/sprites
python3 -m http.server 8000
```
Then open browser to: http://localhost:8000/demo.html

### Images Not Loading?

Make sure these files exist:
- `mimi_run_spritesheet.png`
- `final_sprites/mimi_run_01.png` through `mimi_run_09.png`

All files should be in: `/Users/loicdeniel/Dev/Mimigame/sprites/`

### Animation Too Fast/Slow?

- Use the **Speed slider** to adjust FPS
- Recommended range: 8-12 FPS for retro feel
- 10 FPS is ideal for Prince of Persia style

---

## 🎯 What to Look For

### ✅ Good Animation Signs:
- **Smooth motion** - No jerky movements
- **Clear silhouette** - You can tell it's a dog running
- **Seamless loop** - Frame 9 flows back to Frame 1
- **Natural gallop** - Four-legged running motion
- **Readable details** - Eyes, nose, ears visible even at 1x size

### 🎨 Style Check:
- **Bold outlines** - 2-4 pixel thick black borders
- **Limited colors** - White/grey palette with brown accents
- **Pixel-perfect** - No blurring or anti-aliasing artifacts
- **Retro aesthetic** - Classic 90s pixel art look

---

## 📱 Mobile/Tablet Use

The demo is responsive and works on:
- Desktop browsers (Chrome, Firefox, Safari, Edge)
- Tablets
- Mobile phones (touch controls)

On mobile:
- Tap buttons instead of clicking
- Swipe gestures may interfere with frame stepping
- Landscape orientation recommended for best view

---

## 🎮 Integration Tips

### Testing for Your Game

Use the demo to:
1. **Test different speeds** - Find the perfect FPS for your game
2. **Try backgrounds** - See how Mimi looks on different terrains
3. **Check scale** - Determine what size works best
4. **Verify loop** - Make sure the cycle is seamless

### Recommended Settings

**For platformer games:**
- Speed: 10-12 FPS
- Scale: 2x (160x160px)
- Background: Match your game's level design

**For top-down games:**
- Speed: 8-10 FPS
- Scale: 1x or 1.5x
- May need different sprite angle (side view vs top view)

**For pixel art aesthetic:**
- Speed: 8-10 FPS (slower = more authentic)
- Scale: Use integer multiples (1x, 2x, 3x, 4x)
- Avoid fractional scales to maintain pixel sharpness

---

## 🛠️ Want to Modify the Demo?

The demo is a single HTML file with embedded CSS and JavaScript.

**To customize:**
1. Open `demo.html` in a text editor
2. Modify the `<style>` section for appearance
3. Edit the `<script>` section for functionality
4. Save and refresh browser

**Common modifications:**
- Change colors: Edit the CSS gradient in `body` style
- Adjust canvas size: Modify `width` and `height` in canvas tags
- Add new backgrounds: Add cases in `drawBackground()` function
- Change default FPS: Modify `let fps = 10;` line

---

## 📊 Technical Details

**Browser Compatibility:**
- ✅ Chrome/Edge (best performance)
- ✅ Firefox (good)
- ✅ Safari (good)
- ✅ Mobile browsers (works well)

**Performance:**
- Lightweight: ~15KB HTML + sprites
- 60 FPS rendering (smooth)
- No external dependencies
- Works offline

**Canvas Features:**
- Image smoothing disabled (pixel-perfect)
- Transparent background support
- Multiple canvas elements for different views

---

## 🎉 Next Steps

Once you're happy with the animation:

1. **Export settings** you like (FPS, scale)
2. **Test in your game engine**
3. **Create more animations** (idle, walking, jumping)
4. **Build your game!**

---

## 🆘 Need Help?

**Common Questions:**

**Q: Can I use this in my commercial game?**
A: Yes! These sprites were created for your game project.

**Q: How do I export a GIF from this?**
A: Use browser screen recording or a separate tool like GIMP to create GIFs from the sprite sheet.

**Q: Can I edit the sprites?**
A: Absolutely! Open individual frames in any image editor (GIMP, Aseprite, LibreSprite, Photoshop, etc.)

**Q: The animation feels too fast/slow in my game**
A: Use the demo to test different FPS settings, then match that in your game code.

**Q: Can I get different angles (front view, back view)?**
A: The current sprites are side view. Creating other angles would require new artwork based on different reference footage.

---

## 🎨 Create More Animations

Want to expand the sprite set?

**Suggested next animations:**
- **Idle** (4-6 frames) - Standing, breathing
- **Walking** (8 frames) - Slower movement
- **Jumping** (6-8 frames) - Leap cycle
- **Sitting** (4 frames) - Sit down action
- **Barking** (4 frames) - Head animation

Let me know if you'd like me to create any of these!

---

**Enjoy testing your Mimi animation!** 🐕💨

The demo is now running in your browser.
Play around with the controls and see how it looks with different settings!
