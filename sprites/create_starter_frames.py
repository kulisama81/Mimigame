#!/usr/bin/env python3
"""
Create basic starter frames to give you a head start on the animation
This creates simplified silhouettes based on the references
"""

from PIL import Image, ImageDraw, ImageFilter
import os

def extract_silhouette(ref_image_path, threshold=128):
    """Extract a rough silhouette from reference image"""
    img = Image.open(ref_image_path).convert('L')  # Grayscale

    # Find the dog by looking for darker pixels
    pixels = img.load()
    width, height = img.size

    # Create binary mask
    mask = Image.new('L', (width, height), 0)
    mask_pixels = mask.load()

    for y in range(height):
        for x in range(width):
            # If pixel is dark enough, it's probably the dog
            if pixels[x, y] < threshold:
                mask_pixels[x, y] = 255

    # Clean up with morphological operations
    mask = mask.filter(ImageFilter.MinFilter(3))  # Erode
    mask = mask.filter(ImageFilter.MaxFilter(3))  # Dilate

    return mask

def create_simple_sprite_from_silhouette(mask, colors):
    """Convert silhouette mask to a simple colored sprite"""
    width, height = mask.size
    sprite = Image.new('RGBA', (width, height), (0, 0, 0, 0))

    mask_pixels = mask.load()
    sprite_pixels = sprite.load()

    # Fill silhouette with white color
    for y in range(height):
        for x in range(width):
            if mask_pixels[x, y] > 128:
                sprite_pixels[x, y] = colors['white_base']

    # Add simple outline
    draw = ImageDraw.Draw(sprite)

    # Find edges for outline
    for y in range(1, height-1):
        for x in range(1, width-1):
            if mask_pixels[x, y] > 128:
                # Check if neighbor is background (edge detection)
                if (mask_pixels[x-1, y] < 128 or
                    mask_pixels[x+1, y] < 128 or
                    mask_pixels[x, y-1] < 128 or
                    mask_pixels[x, y+1] < 128):
                    sprite_pixels[x, y] = colors['outline']

    return sprite

def create_all_starter_frames():
    """Create starter frames for all 9 key poses"""

    colors = {
        'outline': (32, 32, 32, 255),
        'white_base': (255, 255, 255, 255),
        'white_mid': (208, 208, 208, 255),
        'shadow': (136, 136, 136, 255)
    }

    ref_dir = "/Users/loicdeniel/Dev/Mimigame/sprites/processed_refs"
    output_dir = "/Users/loicdeniel/Dev/Mimigame/sprites/starter_frames"
    os.makedirs(output_dir, exist_ok=True)

    refs = sorted([f for f in os.listdir(ref_dir) if f.endswith('.png')])

    print("Creating starter sprite frames...\n")

    for i, ref_file in enumerate(refs, 1):
        ref_path = os.path.join(ref_dir, ref_file)

        # Extract silhouette
        mask = extract_silhouette(ref_path, threshold=150)

        # Create simple sprite
        sprite = create_simple_sprite_from_silhouette(mask, colors)

        # Save
        output_name = f"starter_frame_{i:02d}.png"
        output_path = os.path.join(output_dir, output_name)
        sprite.save(output_path)

        print(f"✓ Created {output_name} from {ref_file}")

    print(f"\n✓ All {len(refs)} starter frames created!")
    print(f"Location: {output_dir}/")
    print("\nThese are ROUGH starter silhouettes.")
    print("Import them into LibreSprite as a starting point,")
    print("then refine, clean up, and add details!")

    # Create a sprite sheet preview
    create_starter_spritesheet(output_dir)

def create_starter_spritesheet(starter_dir):
    """Create a sprite sheet from starter frames"""
    frames = sorted([f for f in os.listdir(starter_dir) if f.startswith('starter_frame_')])

    if not frames:
        return

    frame_size = 80
    padding = 2

    # Horizontal strip
    sheet_width = (frame_size + padding) * len(frames)
    sheet_height = frame_size

    sheet = Image.new('RGBA', (sheet_width, sheet_height), (0, 0, 0, 0))

    for i, frame_file in enumerate(frames):
        frame_path = os.path.join(starter_dir, frame_file)
        frame_img = Image.open(frame_path)

        x_pos = i * (frame_size + padding)
        sheet.paste(frame_img, (x_pos, 0))

    output_path = "/Users/loicdeniel/Dev/Mimigame/sprites/starter_spritesheet_preview.png"
    sheet.save(output_path)
    print(f"\n✓ Preview sprite sheet: starter_spritesheet_preview.png")

if __name__ == "__main__":
    create_all_starter_frames()
    print("\n" + "="*50)
    print("NEXT STEPS:")
    print("1. Open LibreSprite")
    print("2. Create new 80x80 sprite with 9 frames")
    print("3. Import starter frames one by one")
    print("4. Clean up and refine the rough silhouettes")
    print("5. Add colors, shadows, and details")
    print("="*50)
