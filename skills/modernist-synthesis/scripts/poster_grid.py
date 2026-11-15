#!/usr/bin/env python3
"""Content-neutral layout guides for modernist-synthesis (standard library only).

Examples:
  python3 poster_grid.py --width 1080 --height 1350 --cols 6
  python3 poster_grid.py --width 1920 --height 1080 --cols 12 --rows 6 --svg guides.svg

Margin and gutter are fractions of the shorter canvas edge. No subject, artwork,
text positions, or palette are prescribed. Output uses the v2 neutral grid schema.
"""
import argparse
import json
import math
from pathlib import Path


def spans(start, extent, count, gutter):
    size = (extent - (count - 1) * gutter) / count
    if size < 1:
        raise ValueError("grid cells must be at least 1 px; reduce count or gutter")
    return [
        {"start": round(start + i * (size + gutter), 4),
         "end": round(start + i * (size + gutter) + size, 4)}
        for i in range(count)
    ]


def make_grid(width, height, cols=6, rows=0, margin=0.06, gutter=0.02):
    if width < 200 or height < 200:
        raise ValueError("width and height must be at least 200 px")
    if cols < 1 or rows < 0:
        raise ValueError("cols must be positive and rows must be nonnegative")
    if not math.isfinite(margin) or not 0 <= margin < 0.5:
        raise ValueError("margin must be finite and in [0, 0.5)")
    if not math.isfinite(gutter) or gutter < 0:
        raise ValueError("gutter must be finite and nonnegative")
    short = min(width, height)
    inset, gap = short * margin, short * gutter
    usable_w, usable_h = width - 2 * inset, height - 2 * inset
    if min(usable_w, usable_h) < 1:
        raise ValueError("content width and height must be at least 1 px")
    return {
        "schema": "modernist-synthesis-grid-v2",
        "canvas": {"width": width, "height": height},
        "margin": round(inset, 4),
        "gutter": round(gap, 4),
        "content": {"x": round(inset, 4), "y": round(inset, 4),
                    "width": round(usable_w, 4), "height": round(usable_h, 4)},
        "columns": spans(inset, usable_w, cols, gap),
        "rows": spans(inset, usable_h, rows, gap) if rows else [],
        "baseline_step": round(short / 96, 4),
    }


def svg_guides(grid, path):
    width, height = grid["canvas"]["width"], grid["canvas"]["height"]
    c = grid["content"]
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
           f'viewBox="0 0 {width} {height}">',
           '<title>Content-neutral layout guides</title>',
           f'<rect width="{width}" height="{height}" fill="white"/>',
           f'<rect x="{c["x"]}" y="{c["y"]}" width="{c["width"]}" '
           f'height="{c["height"]}" fill="none" stroke="#333"/>']
    for col in grid["columns"]:
        out.append(f'<rect x="{col["start"]}" y="{c["y"]}" '
                   f'width="{round(col["end"] - col["start"], 4)}" height="{c["height"]}" '
                   'fill="#777" fill-opacity="0.08" stroke="#777" stroke-width="0.5"/>')
    for row in grid["rows"]:
        for y in (row["start"], row["end"]):
            out.append(f'<line x1="{c["x"]}" x2="{c["x"] + c["width"]}" '
                       f'y1="{y}" y2="{y}" stroke="#555" stroke-dasharray="5 5"/>')
    out.append('</svg>')
    Path(path).write_text('\n'.join(out) + '\n', encoding='utf-8')


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--width', type=int, required=True)
    parser.add_argument('--height', type=int, required=True)
    parser.add_argument('--cols', type=int, default=6)
    parser.add_argument('--rows', type=int, default=0, help='0 omits horizontal modules')
    parser.add_argument('--margin', type=float, default=0.06,
                        help='outer margin as fraction of shorter edge (default 0.06)')
    parser.add_argument('--gutter', type=float, default=0.02,
                        help='gutter as fraction of shorter edge (default 0.02)')
    parser.add_argument('--svg', help='optional SVG guide output path')
    args = parser.parse_args()
    try:
        grid = make_grid(args.width, args.height, args.cols, args.rows,
                         args.margin, args.gutter)
        if args.svg:
            svg_guides(grid, args.svg)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(grid, indent=2))


if __name__ == '__main__':
    main()
