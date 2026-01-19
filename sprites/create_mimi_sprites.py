#!/usr/bin/env python3
"""
Create complete Mimi running animation in Prince of Persia style
All 9 frames hand-crafted based on the reference photos
"""

from PIL import Image, ImageDraw

class MimiSprite:
    def __init__(self):
        self.size = 80
        self.colors = {
            'outline': (32, 32, 32, 255),
            'outline_light': (64, 64, 64, 255),
            'white_bright': (255, 255, 255, 255),
            'white_light': (232, 232, 232, 255),
            'white_mid': (208, 208, 208, 255),
            'white_dark': (184, 184, 184, 255),
            'shadow_light': (160, 160, 160, 255),
            'shadow_mid': (136, 136, 136, 255),
            'shadow_dark': (112, 112, 112, 255),
            'nose': (80, 50, 40, 255),
            'eye': (50, 30, 20, 255),
        }

    def draw_leg(self, draw, points, color, outline_width=3, inner_width=2):
        """Helper to draw a leg with outline and fill"""
        # Outline
        for i in range(len(points) - 1):
            draw.line([points[i], points[i+1]], fill=self.colors['outline'], width=outline_width)
        # Inner color
        for i in range(len(points) - 1):
            draw.line([points[i], points[i+1]], fill=color, width=inner_width)

    def draw_paw(self, draw, x, y, size=4):
        """Draw a small paw"""
        draw.ellipse([(x-size//2, y-size//2), (x+size//2, y+size//2)],
                    fill=self.colors['shadow_mid'], outline=self.colors['outline'], width=1)

    def create_frame_1_contact(self):
        """Frame 1: Front paw contact, body compressed"""
        img = Image.new('RGBA', (self.size, self.size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)

        # Body - compressed, low
        body = [(28, 42), (40, 38), (52, 40), (58, 46), (54, 52), (42, 54), (30, 50), (26, 46)]
        draw.polygon(body, fill=self.colors['white_mid'], outline=self.colors['outline'], width=2)

        # Head - forward lean
        neck = [(52, 40), (56, 42), (60, 38), (58, 36)]
        draw.polygon(neck, fill=self.colors['white_mid'], outline=self.colors['outline'], width=1)

        head = [(58, 36), (65, 33), (70, 35), (72, 38), (71, 42), (66, 43), (60, 40)]
        draw.polygon(head, fill=self.colors['white_light'], outline=self.colors['outline'], width=2)

        # Legs - front extended, rear bent
        # Front leg extended down
        self.draw_leg(draw, [(58, 46), (60, 58), (62, 68)], self.colors['white_mid'])
        self.draw_paw(draw, 62, 70)

        # Front leg back
        self.draw_leg(draw, [(52, 48), (50, 58), (50, 66)], self.colors['white_dark'])
        self.draw_paw(draw, 50, 68)

        # Rear leg extended back
        self.draw_leg(draw, [(30, 50), (24, 60), (22, 68)], self.colors['white_mid'])
        self.draw_paw(draw, 22, 70)

        # Rear leg bent under
        self.draw_leg(draw, [(34, 50), (36, 56), (38, 60)], self.colors['white_dark'])
        self.draw_paw(draw, 38, 62)

        # Tail curved up
        tail = [(28, 44), (22, 38), (20, 32), (19, 28)]
        for i in range(len(tail) - 1):
            draw.line([tail[i], tail[i+1]], fill=self.colors['outline'], width=4)
            draw.line([tail[i], tail[i+1]], fill=self.colors['white_bright'], width=2)

        # Ear
        draw.polygon([(62, 34), (60, 30), (64, 33)], fill=self.colors['white_dark'], outline=self.colors['outline'])

        # Eye and nose
        draw.ellipse([(67, 36), (69, 38)], fill=self.colors['eye'])
        draw.ellipse([(70, 39), (72, 41)], fill=self.colors['nose'])

        # Shading
        draw.arc([(30, 48), (52, 54)], 180, 360, fill=self.colors['shadow_mid'], width=2)

        return img

    def create_frame_2_recoil(self):
        """Frame 2: Weight absorbing, body lowest"""
        img = Image.new('RGBA', (self.size, self.size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)

        # Body - most compressed
        body = [(30, 44), (42, 40), (54, 42), (60, 48), (56, 54), (44, 56), (32, 52), (28, 48)]
        draw.polygon(body, fill=self.colors['white_mid'], outline=self.colors['outline'], width=2)

        # Head
        neck = [(54, 42), (58, 44), (62, 40), (60, 38)]
        draw.polygon(neck, fill=self.colors['white_mid'], outline=self.colors['outline'], width=1)

        head = [(60, 38), (66, 35), (71, 37), (72, 40), (70, 44), (64, 45), (60, 42)]
        draw.polygon(head, fill=self.colors['white_light'], outline=self.colors['outline'], width=2)

        # All legs bent, weight distributed
        self.draw_leg(draw, [(60, 48), (62, 58), (60, 68)], self.colors['white_mid'])
        self.draw_paw(draw, 60, 70)

        self.draw_leg(draw, [(54, 50), (52, 60), (50, 68)], self.colors['white_dark'])
        self.draw_paw(draw, 50, 70)

        self.draw_leg(draw, [(32, 52), (28, 62), (26, 68)], self.colors['white_dark'])
        self.draw_paw(draw, 26, 70)

        self.draw_leg(draw, [(38, 52), (40, 60), (42, 66)], self.colors['white_mid'])
        self.draw_paw(draw, 42, 68)

        # Tail
        tail = [(30, 46), (24, 40), (22, 34), (22, 30)]
        for i in range(len(tail) - 1):
            draw.line([tail[i], tail[i+1]], fill=self.colors['outline'], width=4)
            draw.line([tail[i], tail[i+1]], fill=self.colors['white_bright'], width=2)

        # Ear, eye, nose
        draw.polygon([(63, 36), (61, 32), (65, 35)], fill=self.colors['white_dark'], outline=self.colors['outline'])
        draw.ellipse([(67, 38), (69, 40)], fill=self.colors['eye'])
        draw.ellipse([(70, 41), (72, 43)], fill=self.colors['nose'])

        # Heavy shading (compressed)
        draw.arc([(32, 50), (54, 56)], 180, 360, fill=self.colors['shadow_dark'], width=2)

        return img

    def create_frame_3_passing(self):
        """Frame 3: Body passing over support, rising"""
        img = Image.new('RGBA', (self.size, self.size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)

        # Body - rising, less compressed
        body = [(30, 40), (42, 36), (54, 38), (60, 44), (56, 50), (44, 52), (32, 48), (28, 44)]
        draw.polygon(body, fill=self.colors['white_mid'], outline=self.colors['outline'], width=2)

        # Head - level
        neck = [(54, 38), (58, 40), (62, 36), (60, 34)]
        draw.polygon(neck, fill=self.colors['white_mid'], outline=self.colors['outline'], width=1)

        head = [(60, 34), (66, 31), (71, 33), (72, 36), (70, 40), (64, 41), (60, 38)]
        draw.polygon(head, fill=self.colors['white_light'], outline=self.colors['outline'], width=2)

        # Front legs gathering
        self.draw_leg(draw, [(60, 44), (58, 56), (56, 66)], self.colors['white_mid'])
        self.draw_paw(draw, 56, 68)

        self.draw_leg(draw, [(54, 46), (50, 56), (48, 64)], self.colors['white_dark'])
        self.draw_paw(draw, 48, 66)

        # Rear legs pushing
        self.draw_leg(draw, [(32, 48), (30, 58), (30, 66)], self.colors['white_mid'])
        self.draw_paw(draw, 30, 68)

        self.draw_leg(draw, [(36, 48), (38, 56), (40, 62)], self.colors['white_dark'])
        self.draw_paw(draw, 40, 64)

        # Tail
        tail = [(30, 42), (24, 36), (22, 30), (22, 26)]
        for i in range(len(tail) - 1):
            draw.line([tail[i], tail[i+1]], fill=self.colors['outline'], width=4)
            draw.line([tail[i], tail[i+1]], fill=self.colors['white_bright'], width=2)

        draw.polygon([(63, 32), (61, 28), (65, 31)], fill=self.colors['white_dark'], outline=self.colors['outline'])
        draw.ellipse([(67, 34), (69, 36)], fill=self.colors['eye'])
        draw.ellipse([(70, 37), (72, 39)], fill=self.colors['nose'])

        draw.arc([(32, 46), (54, 52)], 180, 360, fill=self.colors['shadow_mid'], width=2)

        return img

    def create_frame_4_lift(self):
        """Frame 4: Pushing off, body extending"""
        img = Image.new('RGBA', (self.size, self.size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)

        # Body - extending, higher
        body = [(28, 38), (40, 34), (52, 36), (58, 42), (54, 48), (42, 50), (30, 46), (26, 42)]
        draw.polygon(body, fill=self.colors['white_mid'], outline=self.colors['outline'], width=2)

        # Head - lifting
        neck = [(52, 36), (56, 38), (60, 34), (58, 32)]
        draw.polygon(neck, fill=self.colors['white_mid'], outline=self.colors['outline'], width=1)

        head = [(58, 32), (64, 29), (69, 31), (70, 34), (68, 38), (62, 39), (58, 36)]
        draw.polygon(head, fill=self.colors['white_light'], outline=self.colors['outline'], width=2)

        # Front legs lifting
        self.draw_leg(draw, [(58, 42), (56, 52), (54, 60)], self.colors['white_mid'])
        self.draw_paw(draw, 54, 62)

        self.draw_leg(draw, [(52, 44), (48, 52), (46, 58)], self.colors['white_dark'])
        self.draw_paw(draw, 46, 60)

        # Rear legs extending
        self.draw_leg(draw, [(30, 46), (28, 56), (28, 64)], self.colors['white_mid'])
        self.draw_paw(draw, 28, 66)

        self.draw_leg(draw, [(34, 46), (34, 54), (36, 60)], self.colors['white_dark'])
        self.draw_paw(draw, 36, 62)

        # Tail streaming
        tail = [(28, 40), (22, 34), (20, 28), (20, 24)]
        for i in range(len(tail) - 1):
            draw.line([tail[i], tail[i+1]], fill=self.colors['outline'], width=4)
            draw.line([tail[i], tail[i+1]], fill=self.colors['white_bright'], width=2)

        draw.polygon([(61, 30), (59, 26), (63, 29)], fill=self.colors['white_dark'], outline=self.colors['outline'])
        draw.ellipse([(65, 32), (67, 34)], fill=self.colors['eye'])
        draw.ellipse([(68, 35), (70, 37)], fill=self.colors['nose'])

        return img

    def create_frame_5_airborne(self):
        """Frame 5: All paws off ground, fully extended"""
        img = Image.new('RGBA', (self.size, self.size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)

        # Body - fully extended, flying
        body = [(26, 36), (38, 32), (50, 34), (56, 40), (52, 46), (40, 48), (28, 44), (24, 40)]
        draw.polygon(body, fill=self.colors['white_mid'], outline=self.colors['outline'], width=2)

        # Head - forward
        neck = [(50, 34), (54, 36), (58, 32), (56, 30)]
        draw.polygon(neck, fill=self.colors['white_mid'], outline=self.colors['outline'], width=1)

        head = [(56, 30), (62, 27), (67, 29), (68, 32), (66, 36), (60, 37), (56, 34)]
        draw.polygon(head, fill=self.colors['white_light'], outline=self.colors['outline'], width=2)

        # All legs extended in air
        # Front legs forward
        self.draw_leg(draw, [(56, 40), (60, 48), (62, 54)], self.colors['white_mid'])
        self.draw_paw(draw, 62, 56)

        self.draw_leg(draw, [(50, 42), (52, 50), (54, 56)], self.colors['white_light'])
        self.draw_paw(draw, 54, 58)

        # Rear legs back
        self.draw_leg(draw, [(28, 44), (22, 52), (20, 58)], self.colors['white_mid'])
        self.draw_paw(draw, 20, 60)

        self.draw_leg(draw, [(32, 44), (28, 50), (26, 56)], self.colors['white_light'])
        self.draw_paw(draw, 26, 58)

        # Tail streaming back
        tail = [(26, 38), (20, 32), (18, 26), (18, 22)]
        for i in range(len(tail) - 1):
            draw.line([tail[i], tail[i+1]], fill=self.colors['outline'], width=4)
            draw.line([tail[i], tail[i+1]], fill=self.colors['white_bright'], width=2)

        draw.polygon([(59, 28), (57, 24), (61, 27)], fill=self.colors['white_dark'], outline=self.colors['outline'])
        draw.ellipse([(63, 30), (65, 32)], fill=self.colors['eye'])
        draw.ellipse([(66, 33), (68, 35)], fill=self.colors['nose'])

        return img

    def create_frame_6_extended(self):
        """Frame 6: Peak of flight, maximum extension"""
        img = Image.new('RGBA', (self.size, self.size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)

        # Body - stretched out
        body = [(24, 36), (36, 32), (48, 34), (54, 40), (50, 46), (38, 48), (26, 44), (22, 40)]
        draw.polygon(body, fill=self.colors['white_mid'], outline=self.colors['outline'], width=2)

        # Head
        neck = [(48, 34), (52, 36), (56, 32), (54, 30)]
        draw.polygon(neck, fill=self.colors['white_mid'], outline=self.colors['outline'], width=1)

        head = [(54, 30), (60, 27), (65, 29), (66, 32), (64, 36), (58, 37), (54, 34)]
        draw.polygon(head, fill=self.colors['white_light'], outline=self.colors['outline'], width=2)

        # Legs extended
        self.draw_leg(draw, [(54, 40), (58, 50), (60, 56)], self.colors['white_mid'])
        self.draw_paw(draw, 60, 58)

        self.draw_leg(draw, [(48, 42), (50, 52), (52, 58)], self.colors['white_light'])
        self.draw_paw(draw, 52, 60)

        self.draw_leg(draw, [(26, 44), (20, 52), (18, 58)], self.colors['white_mid'])
        self.draw_paw(draw, 18, 60)

        self.draw_leg(draw, [(30, 44), (26, 52), (24, 58)], self.colors['white_light'])
        self.draw_paw(draw, 24, 60)

        # Tail
        tail = [(24, 38), (18, 32), (16, 26), (16, 22)]
        for i in range(len(tail) - 1):
            draw.line([tail[i], tail[i+1]], fill=self.colors['outline'], width=4)
            draw.line([tail[i], tail[i+1]], fill=self.colors['white_bright'], width=2)

        draw.polygon([(57, 28), (55, 24), (59, 27)], fill=self.colors['white_dark'], outline=self.colors['outline'])
        draw.ellipse([(61, 30), (63, 32)], fill=self.colors['eye'])
        draw.ellipse([(64, 33), (66, 35)], fill=self.colors['nose'])

        return img

    def create_frame_7_landing(self):
        """Frame 7: Preparing to land, legs extending down"""
        img = Image.new('RGBA', (self.size, self.size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)

        # Body - beginning to compress
        body = [(26, 38), (38, 34), (50, 36), (56, 42), (52, 48), (40, 50), (28, 46), (24, 42)]
        draw.polygon(body, fill=self.colors['white_mid'], outline=self.colors['outline'], width=2)

        # Head
        neck = [(50, 36), (54, 38), (58, 34), (56, 32)]
        draw.polygon(neck, fill=self.colors['white_mid'], outline=self.colors['outline'], width=1)

        head = [(56, 32), (62, 29), (67, 31), (68, 34), (66, 38), (60, 39), (56, 36)]
        draw.polygon(head, fill=self.colors['white_light'], outline=self.colors['outline'], width=2)

        # Front legs reaching down for landing
        self.draw_leg(draw, [(56, 42), (56, 56), (56, 66)], self.colors['white_mid'])
        self.draw_paw(draw, 56, 68)

        self.draw_leg(draw, [(50, 44), (48, 56), (48, 64)], self.colors['white_dark'])
        self.draw_paw(draw, 48, 66)

        # Rear legs coming forward
        self.draw_leg(draw, [(28, 46), (26, 56), (26, 64)], self.colors['white_dark'])
        self.draw_paw(draw, 26, 66)

        self.draw_leg(draw, [(34, 46), (34, 54), (34, 60)], self.colors['white_mid'])
        self.draw_paw(draw, 34, 62)

        # Tail
        tail = [(26, 40), (20, 34), (18, 28), (18, 24)]
        for i in range(len(tail) - 1):
            draw.line([tail[i], tail[i+1]], fill=self.colors['outline'], width=4)
            draw.line([tail[i], tail[i+1]], fill=self.colors['white_bright'], width=2)

        draw.polygon([(59, 30), (57, 26), (61, 29)], fill=self.colors['white_dark'], outline=self.colors['outline'])
        draw.ellipse([(63, 32), (65, 34)], fill=self.colors['eye'])
        draw.ellipse([(66, 35), (68, 37)], fill=self.colors['nose'])

        return img

    def create_frame_8_contact_rear(self):
        """Frame 8: Rear paw contacts, front legs preparing"""
        img = Image.new('RGBA', (self.size, self.size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)

        # Body
        body = [(28, 40), (40, 36), (52, 38), (58, 44), (54, 50), (42, 52), (30, 48), (26, 44)]
        draw.polygon(body, fill=self.colors['white_mid'], outline=self.colors['outline'], width=2)

        # Head
        neck = [(52, 38), (56, 40), (60, 36), (58, 34)]
        draw.polygon(neck, fill=self.colors['white_mid'], outline=self.colors['outline'], width=1)

        head = [(58, 34), (64, 31), (69, 33), (70, 36), (68, 40), (62, 41), (58, 38)]
        draw.polygon(head, fill=self.colors['white_light'], outline=self.colors['outline'], width=2)

        # Front legs bending
        self.draw_leg(draw, [(58, 44), (58, 56), (58, 66)], self.colors['white_mid'])
        self.draw_paw(draw, 58, 68)

        self.draw_leg(draw, [(52, 46), (50, 56), (50, 64)], self.colors['white_dark'])
        self.draw_paw(draw, 50, 66)

        # Rear paw contact
        self.draw_leg(draw, [(30, 48), (28, 58), (28, 68)], self.colors['white_mid'])
        self.draw_paw(draw, 28, 70)

        self.draw_leg(draw, [(36, 48), (36, 56), (36, 62)], self.colors['white_dark'])
        self.draw_paw(draw, 36, 64)

        # Tail
        tail = [(28, 42), (22, 36), (20, 30), (20, 26)]
        for i in range(len(tail) - 1):
            draw.line([tail[i], tail[i+1]], fill=self.colors['outline'], width=4)
            draw.line([tail[i], tail[i+1]], fill=self.colors['white_bright'], width=2)

        draw.polygon([(61, 32), (59, 28), (63, 31)], fill=self.colors['white_dark'], outline=self.colors['outline'])
        draw.ellipse([(65, 34), (67, 36)], fill=self.colors['eye'])
        draw.ellipse([(68, 37), (70, 39)], fill=self.colors['nose'])

        draw.arc([(30, 46), (52, 52)], 180, 360, fill=self.colors['shadow_mid'], width=2)

        return img

    def create_frame_9_push_cycle(self):
        """Frame 9: Completing cycle, pushing forward"""
        img = Image.new('RGBA', (self.size, self.size), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)

        # Body
        body = [(28, 42), (40, 38), (52, 40), (58, 46), (54, 52), (42, 54), (30, 50), (26, 46)]
        draw.polygon(body, fill=self.colors['white_mid'], outline=self.colors['outline'], width=2)

        # Head
        neck = [(52, 40), (56, 42), (60, 38), (58, 36)]
        draw.polygon(neck, fill=self.colors['white_mid'], outline=self.colors['outline'], width=1)

        head = [(58, 36), (64, 33), (69, 35), (70, 38), (68, 42), (62, 43), (58, 40)]
        draw.polygon(head, fill=self.colors['white_light'], outline=self.colors['outline'], width=2)

        # Legs - similar to frame 1 but slightly different
        self.draw_leg(draw, [(58, 46), (62, 56), (64, 66)], self.colors['white_mid'])
        self.draw_paw(draw, 64, 68)

        self.draw_leg(draw, [(52, 48), (52, 58), (52, 66)], self.colors['white_dark'])
        self.draw_paw(draw, 52, 68)

        self.draw_leg(draw, [(30, 50), (26, 60), (24, 68)], self.colors['white_mid'])
        self.draw_paw(draw, 24, 70)

        self.draw_leg(draw, [(36, 50), (38, 56), (40, 60)], self.colors['white_dark'])
        self.draw_paw(draw, 40, 62)

        # Tail
        tail = [(28, 44), (22, 38), (20, 32), (19, 28)]
        for i in range(len(tail) - 1):
            draw.line([tail[i], tail[i+1]], fill=self.colors['outline'], width=4)
            draw.line([tail[i], tail[i+1]], fill=self.colors['white_bright'], width=2)

        draw.polygon([(61, 34), (59, 30), (63, 33)], fill=self.colors['white_dark'], outline=self.colors['outline'])
        draw.ellipse([(65, 36), (67, 38)], fill=self.colors['eye'])
        draw.ellipse([(68, 39), (70, 41)], fill=self.colors['nose'])

        draw.arc([(30, 48), (52, 54)], 180, 360, fill=self.colors['shadow_mid'], width=2)

        return img

def create_all_sprites():
    """Create all 9 frames and export them"""
    sprite = MimiSprite()

    frames = [
        ("Frame 1: Contact", sprite.create_frame_1_contact()),
        ("Frame 2: Recoil", sprite.create_frame_2_recoil()),
        ("Frame 3: Passing", sprite.create_frame_3_passing()),
        ("Frame 4: Lift", sprite.create_frame_4_lift()),
        ("Frame 5: Airborne", sprite.create_frame_5_airborne()),
        ("Frame 6: Extended", sprite.create_frame_6_extended()),
        ("Frame 7: Landing", sprite.create_frame_7_landing()),
        ("Frame 8: Contact Rear", sprite.create_frame_8_contact_rear()),
        ("Frame 9: Push Cycle", sprite.create_frame_9_push_cycle()),
    ]

    # Save individual frames
    output_dir = "/Users/loicdeniel/Dev/Mimigame/sprites/final_sprites"
    import os
    os.makedirs(output_dir, exist_ok=True)

    print("Creating Mimi running sprites...\n")

    for i, (name, frame) in enumerate(frames, 1):
        filename = f"mimi_run_{i:02d}.png"
        filepath = os.path.join(output_dir, filename)
        frame.save(filepath)
        print(f"✓ {name} → {filename}")

    # Create sprite sheet (horizontal strip)
    frame_size = 80
    padding = 2
    sheet_width = (frame_size + padding) * len(frames) - padding
    sheet_height = frame_size

    sprite_sheet = Image.new('RGBA', (sheet_width, sheet_height), (0, 0, 0, 0))

    for i, (_, frame) in enumerate(frames):
        x_pos = i * (frame_size + padding)
        sprite_sheet.paste(frame, (x_pos, 0))

    sheet_path = "/Users/loicdeniel/Dev/Mimigame/sprites/mimi_run_spritesheet.png"
    sprite_sheet.save(sheet_path)

    print(f"\n✓ Sprite sheet created: mimi_run_spritesheet.png")
    print(f"  Size: {sheet_width}x{sheet_height}px")
    print(f"  Frames: 9")
    print(f"  Frame size: 80x80px")
    print(f"  Padding: {padding}px")

    # Create preview with labels
    create_labeled_preview(frames)

    return frames

def create_labeled_preview(frames):
    """Create a preview image with frame numbers"""
    frame_size = 80
    padding = 10
    label_height = 25

    width = (frame_size + padding) * len(frames) + padding
    height = frame_size + label_height + padding * 2

    preview = Image.new('RGB', (width, height), (240, 240, 240))
    draw = ImageDraw.Draw(preview)

    # Title
    draw.text((width // 2 - 100, 5), "Mimi Running Animation - Prince of Persia Style", fill=(0, 0, 0))

    for i, (name, frame) in enumerate(frames):
        x_pos = padding + i * (frame_size + padding)
        y_pos = label_height + padding

        # Paste frame
        preview.paste(frame, (x_pos, y_pos), frame)

        # Frame number
        label = f"F{i+1}"
        draw.text((x_pos + frame_size//2 - 8, y_pos + frame_size + 2), label, fill=(0, 0, 0))

    preview_path = "/Users/loicdeniel/Dev/Mimigame/sprites/mimi_animation_preview.png"
    preview.save(preview_path)
    print(f"✓ Preview created: mimi_animation_preview.png")

if __name__ == "__main__":
    print("="*60)
    print("CREATING MIMI PRINCE OF PERSIA SPRITES")
    print("="*60)
    print()

    create_all_sprites()

    print()
    print("="*60)
    print("✓ ALL SPRITES CREATED SUCCESSFULLY!")
    print("="*60)
    print()
    print("Output files:")
    print("  • final_sprites/ - Individual PNG frames (01-09)")
    print("  • mimi_run_spritesheet.png - Complete sprite sheet")
    print("  • mimi_animation_preview.png - Labeled preview")
    print()
    print("Ready to use in your game!")
    print("="*60)
