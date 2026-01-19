# Mimi Prince of Persia Style Sprite Creation

## Reference Frames
Key frames extracted for animation cycle (every 10 frames):
- ref_frame_001.png through ref_frame_080.png

## Sprite Specifications

### Prince of Persia Style Guidelines
- **Resolution**: 80x80 pixels per frame
- **Canvas**: Side-scrolling view (profile/side view)
- **Style**: Rotoscoped pixel art (realistic movement from reference)
- **Color Palette**: Limited 16-32 colors (retro style)

### Animation Cycles Needed

#### 1. Running Animation (Priority)
- **Frames needed**: 8-12 frames
- **Key poses**:
  - Contact (front paw touches ground)
  - Recoil (body absorbs impact)
  - Passing (body passes over grounded paw)
  - High point (all paws off ground)
  - Contact (rear paw touches ground)

#### 2. Idle/Standing
- **Frames needed**: 4-6 frames
- **Animation**: Breathing, slight movement

#### 3. Walking (Optional)
- **Frames needed**: 8 frames
- **Slower, more controlled movement**

## Color Palette Suggestion
```
White fur: #FFFFFF, #E8E8E8, #D0D0D0, #B8B8B8
Shadows: #A0A0A0, #888888, #707070, #585858
Outline: #404040, #282828, #101010
Accents (eyes, nose): #603020, #402010, #201008
```

## Workflow

1. Open LibreSprite
2. Create new sprite: 80x80 pixels
3. Add 12 frames for running cycle
4. Import reference frames as layers for tracing
5. Draw pixel art over references
6. Remove reference layers
7. Export as sprite sheet

## Commands to Launch
```bash
cd /Users/loicdeniel/Dev/Mimigame/sprites
/Users/loicdeniel/.local/bin/libresprite
```
