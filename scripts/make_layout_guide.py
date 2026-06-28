#!/usr/bin/env python3
"""Create a deterministic sprite-sheet layout guide for image generation."""

from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--rows", required=True, type=int)
    parser.add_argument("--cols", required=True, type=int)
    parser.add_argument("--cell-width", required=True, type=int)
    parser.add_argument("--cell-height", required=True, type=int)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    width = args.cols * args.cell_width
    height = args.rows * args.cell_height
    img = Image.new("RGB", (width, height), (255, 0, 255))
    draw = ImageDraw.Draw(img)

    grid = (20, 20, 20)
    safe = (255, 230, 0)
    center = (0, 210, 255)
    text = (255, 255, 255)
    font = ImageFont.load_default()

    for row in range(args.rows):
        for col in range(args.cols):
            x0 = col * args.cell_width
            y0 = row * args.cell_height
            x1 = x0 + args.cell_width - 1
            y1 = y0 + args.cell_height - 1
            draw.rectangle((x0, y0, x1, y1), outline=grid, width=4)

            pad_x = round(args.cell_width * 0.12)
            pad_y = round(args.cell_height * 0.12)
            draw.rectangle((x0 + pad_x, y0 + pad_y, x1 - pad_x, y1 - pad_y), outline=safe, width=3)

            cx = x0 + args.cell_width // 2
            cy = y0 + args.cell_height // 2
            draw.line((cx - 12, cy, cx + 12, cy), fill=center, width=3)
            draw.line((cx, cy - 12, cx, cy + 12), fill=center, width=3)

            label = f"{row * args.cols + col + 1}"
            draw.text((x0 + 10, y0 + 8), label, fill=text, font=font)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    img.save(args.output)
    print(args.output.resolve())


if __name__ == "__main__":
    main()
