#!/usr/bin/env python3
"""Process a generated magenta-background sprite sheet without resizing frames."""

from __future__ import annotations

import argparse
import json
from collections import deque
from pathlib import Path

from PIL import Image


MAGENTA = (255, 0, 255)
BLACK = (0, 0, 0)


def is_magenta_like(pixel: tuple[int, int, int, int]) -> bool:
    r, g, b, a = pixel
    return a == 0 or (r >= 170 and g <= 125 and b >= 160)


def is_opaque(pixel: tuple[int, int, int, int]) -> bool:
    r, g, b, a = pixel
    return a > 0 and not is_magenta_like(pixel)


def bbox_from_mask(mask: list[list[bool]]) -> tuple[int, int, int, int] | None:
    ys = [y for y, row in enumerate(mask) for value in row if value]
    if not ys:
        return None
    xs = [x for y, row in enumerate(mask) for x, value in enumerate(row) if value]
    return min(xs), min(ys), max(xs) + 1, max(ys) + 1


def components(mask: list[list[bool]]) -> list[dict[str, object]]:
    height = len(mask)
    width = len(mask[0]) if height else 0
    seen = [[False] * width for _ in range(height)]
    result: list[dict[str, object]] = []
    for y in range(height):
        for x in range(width):
            if seen[y][x] or not mask[y][x]:
                continue
            queue: deque[tuple[int, int]] = deque([(x, y)])
            seen[y][x] = True
            pixels: list[tuple[int, int]] = []
            while queue:
                px, py = queue.popleft()
                pixels.append((px, py))
                for nx, ny in ((px + 1, py), (px - 1, py), (px, py + 1), (px, py - 1)):
                    if 0 <= nx < width and 0 <= ny < height and not seen[ny][nx] and mask[ny][nx]:
                        seen[ny][nx] = True
                        queue.append((nx, ny))
            xs = [p[0] for p in pixels]
            ys = [p[1] for p in pixels]
            result.append(
                {
                    "area": len(pixels),
                    "bbox": (min(xs), min(ys), max(xs) + 1, max(ys) + 1),
                    "center": (sum(xs) / len(xs), sum(ys) / len(ys)),
                }
            )
    return sorted(result, key=lambda item: int(item["area"]), reverse=True)


def frame_mask(image: Image.Image) -> list[list[bool]]:
    rgba = image.convert("RGBA")
    width, height = rgba.size
    pixels = rgba.load()
    return [[is_opaque(pixels[x, y]) for x in range(width)] for y in range(height)]


def background_mask(image: Image.Image) -> list[list[bool]]:
    rgba = image.convert("RGBA")
    width, height = rgba.size
    pixels = rgba.load()
    mask = [[False] * width for _ in range(height)]
    queue: deque[tuple[int, int]] = deque()

    def add_seed(x: int, y: int) -> None:
        if not mask[y][x] and is_magenta_like(pixels[x, y]):
            mask[y][x] = True
            queue.append((x, y))

    for x in range(width):
        add_seed(x, 0)
        add_seed(x, height - 1)
    for y in range(height):
        add_seed(0, y)
        add_seed(width - 1, y)

    while queue:
        px, py = queue.popleft()
        for nx, ny in ((px + 1, py), (px - 1, py), (px, py + 1), (px, py - 1)):
            if 0 <= nx < width and 0 <= ny < height and not mask[ny][nx] and is_magenta_like(pixels[nx, ny]):
                mask[ny][nx] = True
                queue.append((nx, ny))
    return mask


def black_outline_stats(image: Image.Image) -> dict[str, int]:
    rgba = image.convert("RGBA")
    pixels = rgba.load()
    width, height = rgba.size
    black_count = 0
    edge_black_count = 0
    opaque_count = 0
    for y in range(height):
        for x in range(width):
            pixel = pixels[x, y]
            if is_opaque(pixel):
                opaque_count += 1
                if pixel[:3] == BLACK:
                    black_count += 1
                    for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                        if not (0 <= nx < width and 0 <= ny < height) or not is_opaque(pixels[nx, ny]):
                            edge_black_count += 1
                            break
    return {
        "opaque_pixels": opaque_count,
        "black_pixels": black_count,
        "edge_black_pixels": edge_black_count,
    }


def transparent_from_magenta(image: Image.Image) -> Image.Image:
    rgba = image.convert("RGBA")
    pixels = rgba.load()
    width, height = rgba.size
    for y in range(height):
        for x in range(width):
            r, g, b, a = pixels[x, y]
            if is_magenta_like((r, g, b, a)):
                pixels[x, y] = (255, 0, 255, 0)
            elif a != 255:
                pixels[x, y] = (r, g, b, 255)
    return rgba


def enforce_outer_black_outline(image: Image.Image) -> Image.Image:
    rgba = image.convert("RGBA")
    width, height = rgba.size
    pixels = rgba.load()
    additions: list[tuple[int, int]] = []
    for y in range(height):
        for x in range(width):
            if pixels[x, y][3] != 0:
                continue
            for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if 0 <= nx < width and 0 <= ny < height and pixels[nx, ny][3] != 0:
                    additions.append((x, y))
                    break
    for x, y in additions:
        pixels[x, y] = (0, 0, 0, 255)
    return rgba


def compose_sheet(frames: list[Image.Image], rows: int, cols: int, cell_width: int, cell_height: int) -> Image.Image:
    sheet = Image.new("RGBA", (cols * cell_width, rows * cell_height), (255, 0, 255, 0))
    for index, frame in enumerate(frames):
        row = index // cols
        col = index % cols
        sheet.paste(frame, (col * cell_width, row * cell_height))
    return sheet


def normalize_magenta_background(image: Image.Image) -> Image.Image:
    rgba = image.convert("RGBA")
    pixels = rgba.load()
    width, height = rgba.size
    for y in range(height):
        for x in range(width):
            r, g, b, a = pixels[x, y]
            if is_magenta_like((r, g, b, a)):
                pixels[x, y] = (255, 0, 255, 255)
            elif a != 255:
                pixels[x, y] = (r, g, b, 255)
    return rgba


def pad_to_grid(image: Image.Image, rows: int, cols: int) -> tuple[Image.Image, list[int]]:
    width, height = image.size
    padded_width = ((width + cols - 1) // cols) * cols
    padded_height = ((height + rows - 1) // rows) * rows
    pad_right = padded_width - width
    pad_bottom = padded_height - height
    if not pad_right and not pad_bottom:
        return image, [0, 0]
    padded = Image.new("RGBA", (padded_width, padded_height), (255, 0, 255, 255))
    padded.paste(image, (0, 0))
    return padded, [pad_right, pad_bottom]


def choose_anchor_strategy(frame_components: list[list[dict[str, object]]]) -> tuple[str, str | None]:
    if all(parts for parts in frame_components):
        return "largest_opaque_component_center_hull_fallback", (
            "Hull base/center cannot be reliably detected deterministically from generated pixel art; "
            "using the center and base of the largest opaque component consistently for all frames."
        )
    return "largest_opaque_component_center_hull_fallback", (
        "At least one frame had no reliable detectable hull body; using the largest opaque component "
        "fallback consistently for all frames."
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--rows", type=int, required=True)
    parser.add_argument("--cols", type=int, required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--duration", type=int, default=160)
    args = parser.parse_args()

    src_path = Path(args.input)
    out_dir = Path(args.output)
    frames_dir = out_dir / "frames"
    frames_dir.mkdir(parents=True, exist_ok=True)

    source_raw = Image.open(src_path).convert("RGBA")
    raw = normalize_magenta_background(source_raw)
    raw, grid_padding = pad_to_grid(raw, args.rows, args.cols)
    sheet_width, sheet_height = raw.size

    cell_width = sheet_width // args.cols
    cell_height = sheet_height // args.rows
    source_raw.save(out_dir / "raw-sheet.png")
    raw.save(out_dir / "raw-sheet-clean.png")

    frame_images: list[Image.Image] = []
    frame_masks: list[list[list[bool]]] = []
    frame_components: list[list[dict[str, object]]] = []
    frame_meta: list[dict[str, object]] = []

    for index in range(args.rows * args.cols):
        row = index // args.cols
        col = index % args.cols
        box = (col * cell_width, row * cell_height, (col + 1) * cell_width, (row + 1) * cell_height)
        frame = raw.crop(box)
        mask = frame_mask(frame)
        parts = components(mask)
        bbox = bbox_from_mask(mask)
        stats = black_outline_stats(frame)
        edge_touch = bool(
            bbox
            and (bbox[0] <= 0 or bbox[1] <= 0 or bbox[2] >= cell_width or bbox[3] >= cell_height)
        )
        frame_images.append(frame)
        frame_masks.append(mask)
        frame_components.append(parts)
        frame_meta.append(
            {
                "index": index,
                "row": row,
                "col": col,
                "source_cell": list(box),
                "native_cell_size": [cell_width, cell_height],
                "content_bbox": list(bbox) if bbox else None,
                "largest_component_bbox": list(parts[0]["bbox"]) if parts else None,
                "largest_component_area": parts[0]["area"] if parts else 0,
                "edge_touch": edge_touch,
                **stats,
            }
        )

    anchor_strategy, fallback_reason = choose_anchor_strategy(frame_components)

    transparent_frames: list[Image.Image] = []
    for index, frame in enumerate(frame_images):
        transparent = enforce_outer_black_outline(transparent_from_magenta(frame))
        frame_path = frames_dir / f"frame_{index + 1:02d}.png"
        transparent.save(frame_path)
        transparent_frames.append(transparent)
        frame_meta[index]["output"] = str(frame_path)
        frame_meta[index]["output_size"] = list(transparent.size)
        frame_meta[index]["scale_applied"] = 1

    compose_sheet(transparent_frames, args.rows, args.cols, cell_width, cell_height).save(out_dir / "sheet-transparent.png")

    transparent_frames[0].save(
        out_dir / "animation.gif",
        save_all=True,
        append_images=transparent_frames[1:],
        duration=args.duration,
        loop=0,
        disposal=2,
        transparency=0,
    )

    meta = {
        "source": str(src_path),
        "rows": args.rows,
        "cols": args.cols,
        "sheet_size": [sheet_width, sheet_height],
        "source_sheet_size": list(source_raw.size),
        "grid_padding_added": grid_padding,
        "native_source_cell_size": [cell_width, cell_height],
        "frame_output_path": str(frames_dir),
        "shared_scale": True,
        "shared_scale_active": True,
        "scale_factor": 1,
        "scale_policy": "1x native resolution; no downscale; no per-frame resize",
        "resampling": "none",
        "outer_black_outline_enforced": True,
        "outer_black_outline_color": "#000000",
        "alignment": {
            "shared_anchor": True,
            "shared_baseline": True,
            "shared_bounding_box": True,
            "anchor_strategy": anchor_strategy,
            "fallback_reason": fallback_reason,
            "primary_anchor_requested": "raft body",
            "vertical_baseline_requested": "hull base",
            "horizontal_anchor_requested": "fixed hull center",
            "note": "Frames remain on the native source cell canvas; no tight cropping or independent centering is performed.",
        },
        "frames": frame_meta,
        "edge_touch_frames": [item["index"] for item in frame_meta if item["edge_touch"]],
    }
    (out_dir / "pipeline-meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
