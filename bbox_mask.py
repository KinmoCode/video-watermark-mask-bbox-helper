#!/usr/bin/env python3
"""Compute pixel and normalized watermark mask coordinates for 16:9 / 9:16 video clips."""
import json, sys

PRESETS = {
    "bottom_right_1080p": (1920, 1080, 0.82, 0.88, 0.16, 0.09),
    "vertical_shorts_1080x1920": (1080, 1920, 0.70, 0.84, 0.26, 0.08),
}

def calc_bbox(preset: str = "bottom_right_1080p") -> dict:
    w, h, rx, ry, rw, rh = PRESETS.get(preset, PRESETS["bottom_right_1080p"])
    x, y, bw, bh = int(w * rx), int(h * ry), int(w * rw), int(h * rh)
    area_pct = round((bw * bh) / (w * h) * 100, 2)
    return {"resolution": f"{w}x{h}", "x": x, "y": y, "w": bw, "h": bh, "mask_area_pct": area_pct}

if __name__ == "__main__":
    p = sys.argv[1] if len(sys.argv) > 1 else "bottom_right_1080p"
    print(json.dumps(calc_bbox(p), indent=2))
