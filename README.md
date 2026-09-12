# Image to PDF Converter

A collection of Python scripts for converting images to PDF files, supporting single image conversion and multi-image merging.

## Features

- **Single image to PDF** — Convert one image to a PDF file
- **Multi-image merge** — Merge multiple images into a single PDF
- **Folder batch conversion** — Convert all images in a folder to a single PDF
- **A4 format fitting** — Automatically fit images onto A4-sized pages (300 DPI)
- **Image enhancement** — Optional image sharpening and denoising before conversion
- **EXIF rotation fix** — Automatically correct image orientation based on EXIF data

## Requirements

Install dependencies:

```bash
pip install pillow
```

Optional (for image enhancement):

```bash
pip install opencv-python numpy reportlab
```

## Scripts Overview

| Script | Description |
|--------|-------------|
| `image2pdf.py` | Basic conversion: single image or multi-image merge with Pillow |
| `image2pdf_modified.py` | A4-fitted conversion at 300 DPI with white canvas padding |
| `images2pdf_3ways.py` | A4-fitted conversion with folder batch support |
| `image2pdf_high.py` | Image enhancement (denoising + sharpening) before PDF conversion |
| `no_rotate_image2pdf.py` | Basic conversion with EXIF-based auto-rotation fix |

## Usage

Edit any script's `main()` function to set your input image paths and output PDF path, then run:

```bash
python image2pdf.py
```

### Single image

```python
from image2pdf import convert_image_to_pdf

convert_image_to_pdf("input.jpg", "output.pdf")
```

### Multiple images

```python
from image2pdf import convert_images_to_pdf

convert_images_to_pdf(["img1.jpg", "img2.jpg"], "merged.pdf")
```

### Folder batch

```python
from images2pdf_3ways import convert_folder_images_to_pdf

convert_folder_images_to_pdf("./images", "output.pdf")
```

## Notes

- `image.jpg` in this directory is a sample placeholder — replace it with your own images before use.
- PDF only supports RGB mode; RGBA images are automatically converted.
- The A4-fitted scripts use 2480×3508 px (300 DPI) as the canvas size.

## License

Released under the MIT License. See [LICENSE](LICENSE) for details.
