#!/usr/bin/env python3
"""Process a generated sprite grid without downscaling or tight-cropping frames."""

from __future__ import annotations

import argparse
import json
import math
from collections import deque
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops


MAGENTA = (255, 0, 255, 255)


def grid_bounds(total: int, count: int) -> list[int]:
    return [round(i * total / count) for i in range(count + 1)]


def magenta_to_alpha(img: Image.Image) -> Image.Image:
    arr = np.array(img.convert("RGBA"))
    r = arr[:, :, 0]
    g = arr[:, :, 1]
    b = arr[:, :, 2]
    a = arr[:, :, 3]
    mask = (r > 80) & (g < 50) & (b > 70) & (a > 10)
    arr[mask, 3] = 0
    arr[mask, :3] = 0
    arr[~mask, 3] = 255
    return Image.fromarray(arr)


def bbox_from_alpha(img: Image.Image) -> tuple[int, int, int, int] | None:
    return img.getchannel("A").getbbox()


def connected_components(img: Image.Image, min_area: int) -> list[dict[str, object]]:
    alpha = img.getchannel("A")
    pix = alpha.load()
    width, height = img.size
    seen = [[False] * width for _ in range(height)]
    out: list[dict[str, object]] = []
    for y in range(height):
        for x in range(width):
            if seen[y][x] or pix[x, y] == 0:
                continue
            queue: deque[tuple[int, int]] = deque([(x, y)])
            seen[y][x] = True
            area = 0
            min_x = max_x = x
            min_y = max_y = y
            while queue:
                cx, cy = queue.popleft()
                area += 1
                min_x = min(min_x, cx)
                min_y = min(min_y, cy)
                max_x = max(max_x, cx)
                max_y = max(max_y, cy)
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nx, ny = cx + dx, cy + dy
                    if 0 <= nx < width and 0 <= ny < height and not seen[ny][nx] and pix[nx, ny] > 0:
                        seen[ny][nx] = True
                        queue.append((nx, ny))
            if area >= min_area:
                out.append({"area": area, "bbox": [min_x, min_y, max_x + 1, max_y + 1]})
    out.sort(key=lambda item: int(item["area"]), reverse=True)
    return out


def anchor_from_bbox(bbox: tuple[int, int, int, int] | None) -> tuple[float, float] | None:
    if bbox is None:
        return None
    x0, y0, x1, y1 = bbox
    return ((x0 + x1) / 2.0, float(y1))


def shift_image(img: Image.Image, dx: int, dy: int) -> Image.Image:
    if dx == 0 and dy == 0:
        return img
    return ImageChops.offset(img, dx, dy)


def clear_wrapped_edges(img: Image.Image, dx: int, dy: int) -> Image.Image:
    if dx == 0 and dy == 0:
        return img
    out = img.copy()
    blank = Image.new("RGBA", img.size, (0, 0, 0, 0))
    if dx > 0:
        out.paste(blank.crop((0, 0, dx, img.height)), (0, 0))
    elif dx < 0:
        out.paste(blank.crop((0, 0, -dx, img.height)), (img.width + dx, 0))
    if dy > 0:
        out.paste(blank.crop((0, 0, img.width, dy)), (0, 0))
    elif dy < 0:
        out.paste(blank.crop((0, 0, img.width, -dy)), (0, img.height + dy))
    return out


def apply_shared_integer_scale(img: Image.Image, scale: int) -> Image.Image:
    if scale == 1:
        return img
    return img.resize((img.width * scale, img.height * scale), Image.Resampling.NEAREST)


def edge_touch(bbox: tuple[int, int, int, int] | None, width: int, height: int, margin: int) -> bool:
    if bbox is None:
        return False
    x0, y0, x1, y1 = bbox
    return x0 <= margin or y0 <= margin or x1 >= width - margin or y1 >= height - margin


def save_gif(frames: list[Image.Image], path: Path, duration: int) -> None:
    key = (255, 0, 254)
    rgb_frames = []
    for frame in frames:
        rgb = Image.new("RGB", frame.size, key)
        rgb.paste(frame.convert("RGB"), mask=frame.getchannel("A"))
        rgb_frames.append(rgb.convert("P", palette=Image.Palette.ADAPTIVE, colors=256, dither=Image.Dither.NONE))
    rgb_frames[0].save(path, save_all=True, append_images=rgb_frames[1:], duration=duration, loop=0, transparency=0, disposal=2)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, type=Path)
    parser.add_argument("--output-dir", required=True, type=Path)
    parser.add_argument("--rows", required=True, type=int)
    parser.add_argument("--cols", required=True, type=int)
    parser.add_argument("--label-prefix", default="idle")
    parser.add_argument("--threshold", type=int, default=24)
    parser.add_argument("--min-component-area", type=int, default=32)
    parser.add_argument("--edge-touch-margin", type=int, default=0)
    parser.add_argument("--duration", type=int, default=140)
    parser.add_argument("--shared-scale", action="store_true")
    parser.add_argument("--integer-upscale", type=int, default=1)
    parser.add_argument("--output-canvas-width", type=int)
    parser.add_argument("--output-canvas-height", type=int)
    args = parser.parse_args()
    if args.integer_upscale < 1:
        raise SystemExit("--integer-upscale must be >= 1")

    out_dir = args.output_dir
    frames_dir = out_dir / "frames"
    frames_dir.mkdir(parents=True, exist_ok=True)

    raw = Image.open(args.input).convert("RGBA")
    raw.save(out_dir / "raw-sheet.png")

    x_bounds = grid_bounds(raw.width, args.cols)
    y_bounds = grid_bounds(raw.height, args.rows)
    cell_width = int(math.ceil(raw.width / args.cols))
    cell_height = int(math.ceil(raw.height / args.rows))

    padded_raw = Image.new("RGBA", (args.cols * cell_width, args.rows * cell_height), MAGENTA)
    padded_raw.paste(raw, (0, 0))
    padded_raw.save(out_dir / "raw-sheet-native-grid.png")

    cleaned_sheet = magenta_to_alpha(padded_raw)
    cleaned_sheet.save(out_dir / "raw-sheet-clean.png")

    extracted: list[Image.Image] = []
    frame_info: list[dict[str, object]] = []
    anchors: list[tuple[float, float] | None] = []
    for row in range(args.rows):
        for col in range(args.cols):
            source_box = (x_bounds[col], y_bounds[row], x_bounds[col + 1], y_bounds[row + 1])
            source = raw.crop(source_box)
            frame = Image.new("RGBA", (cell_width, cell_height), (0, 0, 0, 0))
            frame.paste(magenta_to_alpha(source), (0, 0))
            scale_factor = args.integer_upscale if args.shared_scale else 1
            frame = apply_shared_integer_scale(frame, scale_factor)
            components = connected_components(frame, args.min_component_area)
            largest_bbox = tuple(components[0]["bbox"]) if components else None
            bbox = bbox_from_alpha(frame)
            anchor = anchor_from_bbox(largest_bbox)
            anchors.append(anchor)
            extracted.append(frame)
            frame_info.append(
                {
                    "grid": [row, col],
                    "source_box": list(source_box),
                    "source_cell_size": [source.width, source.height],
                    "output_canvas_size": [frame.width, frame.height],
                    "component_count": len(components),
                    "largest_component_bbox": list(largest_bbox) if largest_bbox else None,
                    "largest_component_area": int(components[0]["area"]) if components else None,
                    "opaque_bbox_before_alignment": list(bbox) if bbox else None,
                    "anchor_before_alignment": list(anchor) if anchor else None,
                }
            )

    valid_anchors = [anchor for anchor in anchors if anchor is not None]
    if len(valid_anchors) == len(extracted):
        strategy = "largest_opaque_component_center_with_component_base_baseline"
        fallback_reason = (
            "Hull-specific visual detection is not implemented in this deterministic processor; "
            "used center of the largest opaque component consistently for all frames."
        )
    else:
        strategy = "none"
        fallback_reason = "One or more frames had no detectable opaque component."

    target_anchor = None
    if valid_anchors:
        xs = sorted(anchor[0] for anchor in valid_anchors)
        ys = sorted(anchor[1] for anchor in valid_anchors)
        target_anchor = [xs[len(xs) // 2], ys[len(ys) // 2]]

    aligned_native: list[Image.Image] = []
    native_cell_width = extracted[0].width if extracted else cell_width
    native_cell_height = extracted[0].height if extracted else cell_height
    final_cell_width = args.output_canvas_width or native_cell_width
    final_cell_height = args.output_canvas_height or native_cell_height
    if final_cell_width < native_cell_width or final_cell_height < native_cell_height:
        raise SystemExit("--output-canvas dimensions must be >= the native extracted frame size")
    pad_x = (final_cell_width - native_cell_width) // 2
    pad_y = (final_cell_height - native_cell_height) // 2

    for index, frame in enumerate(extracted):
        anchor = anchors[index]
        dx = dy = 0
        if target_anchor and anchor:
            dx = int(round(target_anchor[0] - anchor[0]))
            dy = int(round(target_anchor[1] - anchor[1]))
        shifted = clear_wrapped_edges(shift_image(frame, dx, dy), dx, dy)
        bbox_after = bbox_from_alpha(shifted)
        frame_info[index]["alignment_shift"] = [dx, dy]
        frame_info[index]["opaque_bbox_after_alignment"] = list(bbox_after) if bbox_after else None
        final_bbox = None
        if bbox_after:
            x0, y0, x1, y1 = bbox_after
            final_bbox = (x0 + pad_x, y0 + pad_y, x1 + pad_x, y1 + pad_y)
        frame_info[index]["output_canvas_offset"] = [pad_x, pad_y]
        frame_info[index]["opaque_bbox_final_canvas"] = list(final_bbox) if final_bbox else None
        frame_info[index]["edge_touch"] = edge_touch(final_bbox, final_cell_width, final_cell_height, args.edge_touch_margin)
        frame_info[index]["resampling"] = "nearest_neighbor" if args.shared_scale and args.integer_upscale > 1 else "none"
        frame_info[index]["scale_factor_applied"] = args.integer_upscale if args.shared_scale else 1
        aligned_native.append(shifted)

    aligned: list[Image.Image] = []
    for frame in aligned_native:
        canvas = Image.new("RGBA", (final_cell_width, final_cell_height), (0, 0, 0, 0))
        canvas.paste(frame, (pad_x, pad_y), frame)
        aligned.append(canvas)

    for index, frame in enumerate(aligned):
        label = f"{args.label_prefix}-{index + 1:02d}"
        frame.save(frames_dir / f"{label}.png")

    transparent_sheet = Image.new("RGBA", (args.cols * final_cell_width, args.rows * final_cell_height), (0, 0, 0, 0))
    for index, frame in enumerate(aligned):
        row, col = divmod(index, args.cols)
        transparent_sheet.paste(frame, (col * final_cell_width, row * final_cell_height), frame)
    transparent_sheet.save(out_dir / "sheet-transparent.png")
    magenta_sheet = Image.new("RGBA", transparent_sheet.size, MAGENTA)
    magenta_sheet.paste(transparent_sheet, (0, 0), transparent_sheet)
    magenta_sheet.convert("RGB").save(out_dir / "sheet.png")
    save_gif(aligned, out_dir / "animation.gif", args.duration)

    metadata = {
        "input": str(args.input),
        "rows": args.rows,
        "cols": args.cols,
        "raw_size": [raw.width, raw.height],
        "chroma_key_rule": "remove pixels where R > 80, G < 50, B > 70, and alpha > 10",
        "threshold_argument_ignored": args.threshold,
        "native_cell_size_detected": [cell_width, cell_height],
        "frame_output_path": str(frames_dir),
        "preserve_native_source_resolution": True,
        "downscale_used": False,
        "resampling": "nearest_neighbor" if args.shared_scale and args.integer_upscale > 1 else "none",
        "shared_scale": bool(args.shared_scale),
        "shared_scale_active": bool(args.shared_scale),
        "shared_scale_factor": args.integer_upscale if args.shared_scale else 1,
        "scaling_policy": "shared integer scale is applied during extraction; preferred 1x; no downscale; no resize unless --integer-upscale > 1; unequal source grid cells padded to native cell canvas; final canvas may be padded transparently without resizing sprite content",
        "final_frame_canvas": [final_cell_width, final_cell_height],
        "final_canvas_padding_offset": [pad_x, pad_y],
        "crop_final_frames_to_tight_bbox": False,
        "anchor_strategy": strategy,
        "anchor_fallback_reason": fallback_reason,
        "target_anchor": target_anchor,
        "baseline_reference": "largest opaque component base",
        "horizontal_anchor_reference": "largest opaque component center",
        "frames": frame_info,
        "edge_touch_frames": [info["grid"] for info in frame_info if info["edge_touch"]],
    }
    (out_dir / "pipeline-meta.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")
    print(out_dir.resolve())


if __name__ == "__main__":
    main()
