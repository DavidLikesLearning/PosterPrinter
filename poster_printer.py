#!/usr/bin/env python3
"""Split an image into a printable poster PDF, following JPGtoPDFsplitter.ipynb."""

import argparse
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


BACKGROUND = (254, 254, 254)


def positive_dpi(value: str) -> int:
    """Reject DPI values that would produce zero-sized tiles."""
    try:
        dpi = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("DPI must be a positive integer") from exc
    if dpi <= 0:
        raise argparse.ArgumentTypeError("DPI must be a positive integer")
    return dpi


def create_poster(image_path: Path, dpi: int = 300, output_folder: Path = Path('.')) -> Path:
    """Write one multipage PDF with the notebook's landscape tiles and padding."""
    if dpi <= 0:
        raise ValueError("DPI must be positive")

    # Match the notebook: subtract 0.75 inches, then pad each edge by 0.5 inches.
    tile_width = int((11 - 0.75) * dpi)
    tile_height = int((8.5 - 0.75) * dpi)
    padding = int(0.5 * dpi)
    coordinate_font = ImageFont.load_default(size=max(1, round(8 * dpi / 72)))
    pages = []
    try:
        with Image.open(image_path) as source:
            rgba = source.convert("RGBA")
            image = Image.new("RGB", rgba.size, BACKGROUND)
            image.paste(rgba, mask=rgba.getchannel("A"))

        columns = math.ceil(image.width / tile_width)
        rows = math.ceil(image.height / tile_height)
        print(f"Image: {image.width} x {image.height} pixels")
        print(f"DPI: {dpi}")
        print(f"Poster dimensions: {rows} rows by {columns} columns")

        # Preserve column-first page order: top to bottom, then left to right.
        for column in range(columns):
            for row in range(rows):
                left, top = column * tile_width, row * tile_height
                tile = image.crop((
                    left, top,
                    min(left + tile_width, image.width),
                    min(top + tile_height, image.height),
                ))
                page = Image.new(
                    "RGB",
                    (tile_width + 2 * padding, tile_height + 2 * padding),
                    BACKGROUND,
                )
                page.paste(tile, (padding, padding))
                # Coordinates start at 1,1 in the poster's bottom-left corner.
                ImageDraw.Draw(page).text(
                    (padding, tile_height + padding + padding / 2),
                    f"{column + 1},{rows - row}",
                    font=coordinate_font,
                    fill=(80, 80, 80),
                    anchor="lm",
                )
                pages.append(page)

        output_folder.mkdir(parents=True, exist_ok=True)
        output_path = output_folder / f"{image_path.stem}.pdf"
        pages[0].save(
            output_path,
            save_all=True,
            append_images=pages[1:],
            resolution=dpi,
        )
        print(f"Saved {len(pages)} pages to {output_path}")
        return output_path
    finally:
        for page in pages:
            page.close()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path, help="Input PNG (or another Pillow-supported image)")
    parser.add_argument("--dpi", type=positive_dpi, default=300, help="Image and PDF DPI (default: 300)")
    parser.add_argument(
        "-o", "--output-folder", "--output-dir",
        type=Path,
        default=Path('.'),
        help="Output folder, created if needed (default: current directory)",
    )
    args = parser.parse_args()
    try:
        create_poster(args.image, args.dpi, args.output_folder)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"Error: {exc}\n")


if __name__ == "__main__":
    main()
