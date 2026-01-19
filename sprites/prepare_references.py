#!/usr/bin/env python3
"""
Prepare reference images for sprite creation in LibreSprite
This script processes the reference frames to make them easier to trace
"""

import os
from PIL import Image, ImageEnhance, ImageFilter

def process_reference(input_path, output_path, target_size=(80, 80)):
    """
    Process a reference image:
    - Crop to focus on Mimi
    - Resize to sprite dimensions
    - Increase contrast for easier tracing
    - Apply edge detection overlay
    """
    img = Image.open(input_path)

    # Crop to center area where Mimi is (adjust as needed)
    width, height = img.size
    # Crop middle section
    crop_box = (width // 4, height // 3, 3 * width // 4, 2 * height // 3)
    img_cropped = img.crop(crop_box)

    # Resize to target sprite size
    img_resized = img_cropped.resize(target_size, Image.Resampling.LANCZOS)

    # Increase contrast
    enhancer = ImageEnhance.Contrast(img_resized)
    img_contrast = enhancer.enhance(1.5)

    # Sharpen for clearer edges
    img_sharp = img_contrast.filter(ImageFilter.SHARPEN)

    # Save
    img_sharp.save(output_path)
    print(f"Processed: {os.path.basename(input_path)} -> {os.path.basename(output_path)}")

def main():
    ref_dir = "/Users/loicdeniel/Dev/Mimigame/sprites"
    output_dir = os.path.join(ref_dir, "processed_refs")
    os.makedirs(output_dir, exist_ok=True)

    # Process all reference frames
    ref_frames = [f for f in os.listdir(ref_dir) if f.startswith("ref_frame_")]

    for ref_frame in sorted(ref_frames):
        input_path = os.path.join(ref_dir, ref_frame)
        output_name = ref_frame.replace("ref_frame_", "sprite_ref_")
        output_path = os.path.join(output_dir, output_name)

        try:
            process_reference(input_path, output_path)
        except Exception as e:
            print(f"Error processing {ref_frame}: {e}")

    print(f"\nProcessed {len(ref_frames)} reference frames")
    print(f"Output directory: {output_dir}")

if __name__ == "__main__":
    main()
