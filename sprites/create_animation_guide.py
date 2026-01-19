#!/usr/bin/env python3
"""
Create a comprehensive animation reference guide showing all key poses
"""

from PIL import Image, ImageDraw, ImageFont
import os

def create_animation_reference_sheet():
    """Create a reference sheet showing all 9 key poses in sequence"""

    # Load all processed reference images
    ref_dir = "/Users/loicdeniel/Dev/Mimigame/sprites/processed_refs"
    refs = sorted([f for f in os.listdir(ref_dir) if f.endswith('.png')])

    # Create large canvas for reference sheet
    # 9 images in a row, plus spacing
    img_size = 80
    padding = 20
    label_height = 30

    width = (img_size + padding) * len(refs) + padding
    height = img_size + label_height + padding * 2

    sheet = Image.new('RGB', (width, height), (240, 240, 240))
    draw = ImageDraw.Draw(sheet)

    # Add title
    title = "Mimi Running Cycle - Key Poses Reference"
    draw.text((width // 2 - 150, 10), title, fill=(0, 0, 0))

    # Place each reference image
    x_pos = padding
    y_pos = label_height + padding

    for i, ref_file in enumerate(refs):
        ref_path = os.path.join(ref_dir, ref_file)
        ref_img = Image.open(ref_path)

        # Paste reference
        sheet.paste(ref_img, (x_pos, y_pos))

        # Add frame number label
        frame_num = ref_file.replace('sprite_ref_', '').replace('.png', '')
        label = f"F{i+1}"
        draw.text((x_pos + img_size//2 - 10, y_pos + img_size + 5),
                 label, fill=(0, 0, 0))

        # Add frame number from source
        draw.text((x_pos + img_size//2 - 15, y_pos - 15),
                 f"#{frame_num}", fill=(100, 100, 100))

        x_pos += img_size + padding

    # Save reference sheet
    output_path = "/Users/loicdeniel/Dev/Mimigame/sprites/animation_reference_sheet.png"
    sheet.save(output_path)
    print(f"Created animation reference sheet: {output_path}")
    print(f"Size: {width}x{height}px")
    return output_path

def create_blank_animation_template():
    """Create a template with guide grid for drawing"""

    img_size = 80

    # Create template with grid
    template = Image.new('RGBA', (img_size, img_size), (255, 255, 255, 255))
    draw = ImageDraw.Draw(template)

    # Draw grid (every 10 pixels)
    grid_color = (200, 220, 255, 128)
    for i in range(0, img_size, 10):
        # Vertical lines
        draw.line([(i, 0), (i, img_size)], fill=grid_color, width=1)
        # Horizontal lines
        draw.line([(0, i), (img_size, i)], fill=grid_color, width=1)

    # Center cross (stronger)
    center = img_size // 2
    draw.line([(center, 0), (center, img_size)], fill=(180, 200, 255, 200), width=2)
    draw.line([(0, center), (img_size, center)], fill=(180, 200, 255, 200), width=2)

    # Ground line (where paws touch)
    ground_y = 70
    draw.line([(0, ground_y), (img_size, ground_y)], fill=(255, 200, 200, 200), width=2)

    output_path = "/Users/loicdeniel/Dev/Mimigame/sprites/blank_frame_template.png"
    template.save(output_path)
    print(f"Created blank frame template: {output_path}")
    return output_path

def create_combined_guide():
    """Create a guide showing reference + blank template side by side"""

    ref_dir = "/Users/loicdeniel/Dev/Mimigame/sprites/processed_refs"
    refs = sorted([f for f in os.listdir(ref_dir) if f.endswith('.png')])

    img_size = 80
    padding = 10

    # 3 rows: reference, template, reference+template overlay
    width = (img_size + padding) * len(refs) + padding
    height = (img_size + padding) * 3 + padding

    guide = Image.new('RGB', (width, height), (250, 250, 250))

    # Load blank template
    blank_template = Image.open("/Users/loicdeniel/Dev/Mimigame/sprites/blank_frame_template.png")

    for i, ref_file in enumerate(refs):
        ref_path = os.path.join(ref_dir, ref_file)
        ref_img = Image.open(ref_path).convert('RGBA')

        x_pos = padding + i * (img_size + padding)

        # Row 1: Reference
        guide.paste(ref_img, (x_pos, padding))

        # Row 2: Blank template
        guide.paste(blank_template, (x_pos, padding * 2 + img_size))

        # Row 3: Reference with template overlay
        combined = Image.alpha_composite(ref_img, blank_template)
        guide.paste(combined, (x_pos, padding * 3 + img_size * 2))

    output_path = "/Users/loicdeniel/Dev/Mimigame/sprites/complete_drawing_guide.png"
    guide.save(output_path)
    print(f"Created complete drawing guide: {output_path}")
    return output_path

if __name__ == "__main__":
    print("Creating animation guides...\n")
    create_animation_reference_sheet()
    print()
    create_blank_animation_template()
    print()
    create_combined_guide()
    print("\n✓ All guides created successfully!")
    print("\nYou now have:")
    print("1. animation_reference_sheet.png - All poses in sequence")
    print("2. blank_frame_template.png - Grid template for drawing")
    print("3. complete_drawing_guide.png - References + templates")
