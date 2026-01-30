#!/usr/bin/env python3
"""
Image Reflector - Create mirrored versions of images reflected across the y-axis
"""

from PIL import Image
import argparse
import os


def reflect_across_y_axis(input_path, output_path=None, quality=95, crop_percent=100):
    """
    Reflect an image across the y-axis (vertical center line).
    Creates a symmetric image where the left half is mirrored to the right.
    
    Args:
        input_path (str): Path to the input image
        output_path (str): Path to save the output image. If None, saves with '_reflected' suffix
        quality (int): Image quality for output (1-100)
        crop_percent (float): Percentage of width to keep centered (1-100, default: 100)
    
    Returns:
        str: Path to the output image
    """
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"Image not found: {input_path}")
    
    img = Image.open(input_path)
    width, height = img.size
    
    # Create output image with same dimensions
    reflected = Image.new(img.mode, (width, height))
    
    # Get left half and flip it
    left_half = img.crop((0, 0, width // 2, height))
    left_half_flipped = left_half.transpose(Image.FLIP_LEFT_RIGHT)
    
    # Paste the flipped left half to the right side
    reflected.paste(left_half, (0, 0))
    reflected.paste(left_half_flipped, (width // 2, 0))
    
    # Crop to maintain aspect ratio if requested
    if crop_percent < 100:
        crop_width = int(width * (crop_percent / 100))
        left_crop = (width - crop_width) // 2
        right_crop = left_crop + crop_width
        reflected = reflected.crop((left_crop, 0, right_crop, height))
    
    # Determine output path
    if output_path is None:
        base, ext = os.path.splitext(input_path)
        output_path = f"{base}_reflected{ext}"
    
    # Save the reflected image
    if input_path.lower().endswith(('.jpg', '.jpeg')):
        reflected.save(output_path, quality=quality, optimize=True)
    else:
        reflected.save(output_path, optimize=True)
    
    print(f"Reflected image saved to: {output_path}")
    return output_path


def main():
    parser = argparse.ArgumentParser(
        description='Reflect an image across the y-axis (vertical center line)'
    )
    parser.add_argument('image', help='Path to the input image')
    parser.add_argument('-o', '--output', help='Path to save the output image')
    parser.add_argument('-q', '--quality',
                        type=int,
                        default=95,
                        help='Image quality for JPEG output (1-100, default: 95)')
    parser.add_argument('-c', '--crop',
                        type=float,
                        default=100,
                        help='Crop percentage of width to keep centered (1-100, default: 100)')
    
    args = parser.parse_args()
    reflect_across_y_axis(args.image, args.output, args.quality, args.crop)


if __name__ == '__main__':
    main()
