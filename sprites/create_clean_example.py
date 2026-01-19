#!/usr/bin/env python3
"""
Create a clean, hand-crafted example frame showing the Prince of Persia style
"""

from PIL import Image, ImageDraw

def draw_clean_dog_frame(pose="running"):
    """Draw a clean example dog sprite in Prince of Persia style"""

    size = 80
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    colors = {
        'outline': (32, 32, 32, 255),
        'white_bright': (255, 255, 255, 255),
        'white_mid': (220, 220, 220, 255),
        'white_dark': (180, 180, 180, 255),
        'shadow': (140, 140, 140, 255),
        'shadow_dark': (100, 100, 100, 255),
        'nose': (80, 50, 40, 255),
        'eye': (50, 30, 20, 255)
    }

    # Running pose: body extended, front legs forward, rear legs back
    # Ground level at y=70

    # === BODY (main torso) ===
    body_points = [
        (25, 40),  # rear top
        (45, 35),  # mid back
        (55, 38),  # shoulder
        (58, 48),  # chest bottom
        (45, 52),  # belly
        (30, 50),  # rear bottom
        (25, 45)   # rear mid
    ]
    draw.polygon(body_points, fill=colors['white_mid'], outline=colors['outline'], width=2)

    # === HEAD ===
    # Neck connection
    draw.polygon([(55, 38), (58, 42), (62, 38), (60, 35)],
                 fill=colors['white_mid'], outline=colors['outline'], width=1)

    # Head (rounded)
    head_points = [
        (60, 35),  # back of head
        (68, 32),  # top
        (73, 35),  # muzzle top
        (74, 40),  # nose
        (72, 43),  # muzzle bottom
        (65, 42),  # jaw
        (60, 40)   # neck
    ]
    draw.polygon(head_points, fill=colors['white_bright'], outline=colors['outline'], width=2)

    # === LEGS ===

    # Front leg 1 (extended forward) - outline
    front_leg1 = [(58, 48), (64, 62), (66, 70)]
    for i in range(len(front_leg1) - 1):
        draw.line([front_leg1[i], front_leg1[i+1]], fill=colors['outline'], width=4)

    # Front leg 1 - inner (lighter)
    for i in range(len(front_leg1) - 1):
        draw.line([front_leg1[i], front_leg1[i+1]], fill=colors['white_mid'], width=2)

    # Paw
    draw.ellipse([(64, 68), (68, 72)], fill=colors['shadow'], outline=colors['outline'], width=1)

    # Front leg 2 (back, bent)
    front_leg2 = [(54, 48), (52, 58), (54, 68)]
    for i in range(len(front_leg2) - 1):
        draw.line([front_leg2[i], front_leg2[i+1]], fill=colors['outline'], width=4)
    for i in range(len(front_leg2) - 1):
        draw.line([front_leg2[i], front_leg2[i+1]], fill=colors['white_dark'], width=2)
    draw.ellipse([(52, 66), (56, 70)], fill=colors['shadow'], outline=colors['outline'], width=1)

    # Rear leg 1 (extended back)
    rear_leg1 = [(30, 50), (22, 62), (20, 70)]
    for i in range(len(rear_leg1) - 1):
        draw.line([rear_leg1[i], rear_leg1[i+1]], fill=colors['outline'], width=4)
    for i in range(len(rear_leg1) - 1):
        draw.line([rear_leg1[i], rear_leg1[i+1]], fill=colors['white_mid'], width=2)
    draw.ellipse([(18, 68), (22, 72)], fill=colors['shadow'], outline=colors['outline'], width=1)

    # Rear leg 2 (lifting)
    rear_leg2 = [(28, 50), (32, 58), (34, 62)]
    for i in range(len(rear_leg2) - 1):
        draw.line([rear_leg2[i], rear_leg2[i+1]], fill=colors['outline'], width=4)
    for i in range(len(rear_leg2) - 1):
        draw.line([rear_leg2[i], rear_leg2[i+1]], fill=colors['white_dark'], width=2)
    draw.ellipse([(32, 60), (36, 64)], fill=colors['shadow'], outline=colors['outline'], width=1)

    # === TAIL ===
    tail_points = [(25, 42), (18, 35), (15, 30), (14, 26)]
    for i in range(len(tail_points) - 1):
        draw.line([tail_points[i], tail_points[i+1]], fill=colors['outline'], width=5)
    for i in range(len(tail_points) - 1):
        draw.line([tail_points[i], tail_points[i+1]], fill=colors['white_bright'], width=3)

    # === FACIAL FEATURES ===
    # Ear (flopped down)
    draw.polygon([(62, 32), (60, 28), (65, 32)],
                 fill=colors['white_dark'], outline=colors['outline'], width=1)

    # Eye
    draw.ellipse([(66, 36), (69, 38)], fill=colors['eye'])

    # Nose
    draw.ellipse([(72, 39), (75, 42)], fill=colors['nose'], outline=colors['outline'], width=1)

    # === SHADING (add volume) ===
    # Belly shadow
    draw.arc([(30, 48), (56, 54)], 180, 360, fill=colors['shadow'], width=2)

    # Chest shadow
    draw.arc([(54, 40), (60, 50)], 90, 270, fill=colors['shadow'], width=1)

    return img

def create_multiple_example_poses():
    """Create a few key example poses"""

    poses = {
        'contact': "Front paw touching ground",
        'extended': "Body stretched, mid-air",
        'compressed': "Body compressed on landing"
    }

    # For now, just create one clean example
    example = draw_clean_dog_frame('running')
    example.save('/Users/loicdeniel/Dev/Mimigame/sprites/EXAMPLE_clean_frame.png')

    print("✓ Created clean example frame: EXAMPLE_clean_frame.png")
    print("\nThis shows:")
    print("  • Clean outlines (2-4px thick)")
    print("  • Limited colors (5-6 shades)")
    print("  • Simple shapes (geometric dog)")
    print("  • Prince of Persia style")
    print("\nUse this as your quality target!")

if __name__ == "__main__":
    create_multiple_example_poses()
