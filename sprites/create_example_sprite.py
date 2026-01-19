#!/usr/bin/env python3
"""
Create an example sprite to demonstrate the style
"""

from PIL import Image, ImageDraw

def create_example_dog_sprite():
    """Create a simple example of a running dog sprite in PoP style"""

    # Create 80x80 canvas with transparency
    img = Image.new('RGBA', (80, 80), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Define color palette
    colors = {
        'outline': (32, 32, 32, 255),
        'white_base': (255, 255, 255, 255),
        'white_light': (232, 232, 232, 255),
        'white_mid': (208, 208, 208, 255),
        'white_dark': (184, 184, 184, 255),
        'shadow': (136, 136, 136, 255),
        'nose': (64, 32, 16, 255)
    }

    # Simple dog shape (running pose - extended)
    # Body (ellipse)
    body_box = [(25, 30), (65, 50)]
    draw.ellipse(body_box, fill=colors['white_mid'], outline=colors['outline'], width=2)

    # Head (circle)
    head_box = [(55, 20), (75, 40)]
    draw.ellipse(head_box, fill=colors['white_light'], outline=colors['outline'], width=2)

    # Legs (running pose)
    # Front leg extended forward
    draw.line([(60, 50), (65, 65)], fill=colors['outline'], width=3)
    draw.line([(65, 65), (68, 70)], fill=colors['outline'], width=3)

    # Front leg back
    draw.line([(50, 50), (48, 65)], fill=colors['outline'], width=3)
    draw.line([(48, 65), (45, 70)], fill=colors['outline'], width=3)

    # Rear leg extended back
    draw.line([(30, 48), (20, 60)], fill=colors['outline'], width=3)
    draw.line([(20, 60), (18, 65)], fill=colors['outline'], width=3)

    # Rear leg lifted
    draw.line([(35, 45), (35, 55)], fill=colors['outline'], width=3)
    draw.line([(35, 55), (38, 60)], fill=colors['outline'], width=3)

    # Tail (curved up)
    tail_points = [(25, 40), (20, 35), (22, 28)]
    for i in range(len(tail_points) - 1):
        draw.line([tail_points[i], tail_points[i+1]], fill=colors['outline'], width=3)

    # Ear
    draw.polygon([(62, 22), (58, 18), (64, 20)], fill=colors['white_dark'], outline=colors['outline'])

    # Eye
    draw.ellipse([(67, 27), (70, 30)], fill=colors['nose'])

    # Nose
    draw.ellipse([(73, 32), (76, 35)], fill=colors['nose'])

    # Add some shading
    # Body shading
    draw.arc([(27, 38), (63, 50)], 180, 360, fill=colors['shadow'], width=2)

    return img

def create_running_cycle_examples():
    """Create multiple frames showing different poses"""

    poses = ['contact', 'passing', 'airborne', 'landing']

    # For now, create just the contact pose as example
    example = create_example_dog_sprite()
    example.save('/Users/loicdeniel/Dev/Mimigame/sprites/example_sprite_template.png')
    print("Created example sprite template: example_sprite_template.png")
    print("This shows the style and level of detail to aim for.")

if __name__ == "__main__":
    create_running_cycle_examples()
