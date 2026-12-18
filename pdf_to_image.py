import os
from typing import List
from PIL import Image
from tqdm.auto import tqdm
from glob import glob
from pdf2image import convert_from_path
from PIL import ImageEnhance

def preprocess_image(image: Image.Image, max_width:int = 600, grayscale: bool = True) -> Image.Image:
    
    gray_image = image.convert('L' if grayscale else 'RGB')
    if gray_image.width > max_width:
        acpect_ratio = max_width / gray_image.width
        new_height = int(acpect_ratio * gray_image.height)
        resized_image = gray_image.resize([max_width, new_height])
    else:
        resized_image = gray_image
        
    enhancer = ImageEnhance.Contrast(resized_image)
    
    enhanced_image = enhancer.enhance(1.5)
    return enhanced_image
    
    


def convert_pdf_to_image(
    pdf_file_path: str, output_base_dir: str, max_width: int = 600, grayscale: bool = True
) -> List[str]:
    """
    Convert a PDF file to a set of preprocessed images.

    Args:
        pdf_file_path: Path to the PDF file
        output_base_dir: Base directory to save images
        max_width: Maximum width for output images (default: 600px)
        grayscale: Convert pages to grayscale (default: True)
    """

    # Get PDF filename without extension
    pdf_name = os.path.splitext(os.path.basename(pdf_file_path))[0]

    # Create output directory for this PDF
    output_dir = os.path.join(output_base_dir, pdf_name)
    os.makedirs(output_dir, exist_ok=True)

    print(f"Converting {pdf_name}.pdf...")

    images = convert_from_path(pdf_file_path, dpi=200)
    generated_paths: List[str] = []

    # Process and save each page
    for page_num, image in enumerate(tqdm(images, desc=pdf_name, unit="page"), start=1):

        # Preprocess the image
        processed_image = preprocess_image(image, max_width, grayscale)

        # Save as JPEG with optimization
        output_path = os.path.join(output_dir, f"page_{page_num:03d}.jpg")
        processed_image.save(output_path, 'JPEG', quality=85, optimize=True)

        generated_paths.append(output_path)

    return generated_paths


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Convert a PDF to preprocessed page images.")
    parser.add_argument("pdf_file_path", help="Path to the PDF file")
    parser.add_argument("output_dir", help="Base directory to save images")
    parser.add_argument("--width", type=int, default=600, help="Max image width in px (default: 600)")
    parser.add_argument("--grayscale", action=argparse.BooleanOptionalAction, default=True,
                        help="Convert to grayscale (default: on; use --no-grayscale for color)")
    args = parser.parse_args()

    convert_pdf_to_image(args.pdf_file_path, args.output_dir, args.width, args.grayscale)
