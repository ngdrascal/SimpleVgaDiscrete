#!/usr/bin/env python3
"""Generate an SVG chip symbol from a JSON component specification file.

Usage:
    gen_component_svg.py <spec.json> <output.svg>

JSON spec fields:
    size.width   : component width in 20-px grid cells
    size.height  : component height in 20-px grid cells
    label        : (optional) text displayed above the rectangle; defaults to "label"
    pins[]       : list of pins, each with:
        name      : pin label string
        direction : "in" (blue) or "out" (red)
        side      : "left" | "right" | "top" | "bottom"
        position  : 1-based grid position along the side
                    left/right: y = (position-1)*20  (position 1 is the top corner)
                    top/bottom: x = position*20       (position 1 is one cell from the corner)

Coordinate system
-----------------
The rectangle occupies (0,0) to (width_px, height_px).
top/bottom pin labels use transform="rotate(-90)" so they read bottom-to-top.
  rotate(-90): local(lx, ly) -> screen(ly, -lx)
  bottom: lx = -height_px  (inside = lx + gap, more positive = higher on screen)
  top:    lx =  0           (inside = lx - gap, text-anchor="end" so text flows inward)
"""

import argparse
import json

CELL = 20
FONT_SIZE = 18
LABEL_FONT_SIZE = 24
PIN_RADIUS = 3
LABEL_GAP = 4        # gap between circle edge and start of label text
BASELINE_OFFSET = 6  # shift from circle cy to text baseline (vertical centering)

COLOR_IN = "#0000b2"
COLOR_OUT = "#b20000"
COLOR_TEXT = "#808080"
COLOR_LABEL = "#000000"

RECT_FILL = "#CCCCFF"
RECT_FILL_OPACITY = "0.78431374"
RECT_STROKE = "black"
RECT_STROKE_WIDTH = "4"

PADDING = 60  # viewBox padding around the component on all sides


def _pin_color(direction: str) -> str:
    return COLOR_IN if direction == "in" else COLOR_OUT


def generate_svg(spec: dict) -> str:
    size = spec["size"]
    w = size["width"] * CELL
    h = size["height"] * CELL
    comp_label = spec.get("label", "label")
    pins = spec.get("pins", [])

    vb = f"{-PADDING} {-PADDING} {w + 2 * PADDING} {h + 2 * PADDING}"

    parts = [
        '<?xml version="1.0" encoding="UTF-8" standalone="no"?>',
        f'<svg viewBox="{vb}" version="1.1" xmlns="http://www.w3.org/2000/svg">',
        "  <defs/>",
        f'  <rect stroke="{RECT_STROKE}" stroke-width="{RECT_STROKE_WIDTH}"',
        f'    fill="{RECT_FILL}" fill-opacity="{RECT_FILL_OPACITY}"',
        f'    x="0" y="0" width="{w}" height="{h}" id="rect1"/>',
        f'  <text id="label" fill="{COLOR_LABEL}" font-size="{LABEL_FONT_SIZE}"',
        f'    text-anchor="middle" x="{w // 2}" y="-10">{comp_label}</text>',
    ]

    for i, pin in enumerate(pins):
        name = pin["name"]
        color = _pin_color(pin["direction"])
        side = pin["side"]
        pos = pin["position"]
        gid = f"g{i + 1}"
        tid = f"text{i + 1}"
        pid = f"pin:{name}"

        if side in ("left", "right"):
            # ── left/right: no transform needed ────────────────────────────
            cx = 0 if side == "left" else w
            cy = (pos - 1) * CELL
            if side == "left":
                tx, anchor = cx + LABEL_GAP, "start"
            else:
                tx, anchor = cx - LABEL_GAP, "end"
            ty = cy + BASELINE_OFFSET
            parts += [
                f'  <g id="{gid}">',
                f'    <circle fill="{color}" id="{pid}" cx="{cx}" cy="{cy}" r="{PIN_RADIUS}"/>',
                f'    <text fill="{COLOR_TEXT}" font-size="{FONT_SIZE}"',
                f'      text-anchor="{anchor}" x="{tx}" y="{ty}" id="{tid}">{name}</text>',
                "  </g>",
            ]

        elif side == "bottom":
            # ── bottom: rotate(-90) so text reads bottom-to-top ────────────
            # Screen position: (pos*CELL, h)
            # rotate(-90) local coords: lx = -h, ly = pos*CELL
            # Label inside (above bottom edge): lx + LABEL_GAP  (more positive lx → higher on screen)
            lx = -h
            ly = pos * CELL
            parts += [
                f'  <g id="{gid}" transform="rotate(-90)">',
                f'    <circle fill="{color}" id="{pid}" cx="{lx}" cy="{ly}" r="{PIN_RADIUS}"/>',
                f'    <text fill="{COLOR_TEXT}" font-size="{FONT_SIZE}"',
                f'      x="{lx + LABEL_GAP}" y="{ly + BASELINE_OFFSET}" id="{tid}">{name}</text>',
                "  </g>",
            ]

        elif side == "top":
            # ── top: rotate(-90) so text reads bottom-to-top ───────────────
            # Screen position: (pos*CELL, 0)
            # rotate(-90) local coords: lx = 0, ly = pos*CELL
            # Label inside (below top edge): text-anchor="end" at lx - LABEL_GAP
            #   → last char at screen y=LABEL_GAP (near pin), first char deeper inside
            lx = 0
            ly = pos * CELL
            parts += [
                f'  <g id="{gid}" transform="rotate(-90)">',
                f'    <circle fill="{color}" id="{pid}" cx="{lx}" cy="{ly}" r="{PIN_RADIUS}"/>',
                f'    <text fill="{COLOR_TEXT}" font-size="{FONT_SIZE}"',
                f'      text-anchor="end" x="{lx - LABEL_GAP}" y="{ly + BASELINE_OFFSET}" id="{tid}">{name}</text>',
                "  </g>",
            ]

    parts.append("</svg>")
    return "\n".join(parts)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate an SVG chip symbol from a JSON specification."
    )
    parser.add_argument("spec", help="Path to the JSON specification file")
    parser.add_argument("output", help="Path for the output SVG file")
    args = parser.parse_args()

    with open(args.spec, encoding="utf-8") as f:
        spec = json.load(f)

    svg_content = generate_svg(spec)

    with open(args.output, "w", encoding="utf-8") as f:
        f.write(svg_content)

    print(f"Written: {args.output}")


if __name__ == "__main__":
    main()
