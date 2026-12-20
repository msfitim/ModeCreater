"""Compare the opaque rest mesh of a +Z-facing, Y-up GLB to registered RGBA views.
No file writes. Region coordinates run from the top to the bottom of each reference.
Requires numpy, opencv-python and trimesh. Use only trusted self-contained assets.
"""
import argparse
import json
import sys
from pathlib import Path

import cv2
import numpy as np
import trimesh

# The historical three-view mapping is also imported by ear_probe.py.
AXES = {"front": (0, 1), "left": (2, -1), "back": (0, -1)}


def view_axes(side):
    """Map model coordinates to screen X; screen up is always +Y."""
    if side not in ("left", "right", "both"):
        raise ValueError("Expected side left, right or both")
    axes = {"front": AXES["front"]}
    if side in ("left", "both"):
        axes["left"] = AXES["left"]
    if side in ("right", "both"):
        axes["right"] = (2, 1)
    axes["back"] = AXES["back"]
    return axes


def read_mask(path):
    a = cv2.imdecode(np.fromfile(path, dtype=np.uint8), cv2.IMREAD_UNCHANGED)
    if a is None or a.ndim != 3 or a.shape[2] != 4 or a.dtype != np.uint8:
        raise ValueError(f"Need 8-bit RGBA: {path}")
    mask = (a[:, :, 3] >= 128).astype(np.uint8)
    if not mask.any() or mask[0].any() or mask[-1].any() or mask[:, 0].any() or mask[:, -1].any():
        raise ValueError(f"Empty, opaque background or cropped figure: {path}")
    return mask, cv2.boundingRect(mask)


def score(ref, pred):
    union = int(np.count_nonzero(ref | pred))
    both = int(np.count_nonzero(ref & pred))
    # Translation-independent outer width and occupied width, robust to sparse tips.
    valid = np.any(ref, axis=1) & np.any(pred, axis=1)
    def spans(mask):
        rows = mask[valid]
        if not len(rows):
            return None
        width = rows.shape[1] - rows.argmax(axis=1) - rows[:, ::-1].argmax(axis=1)
        return {"median_span_px": float(np.median(width)),
                "median_occupied_px": float(np.median(rows.sum(axis=1)))}
    return {"common_rows": int(valid.sum()), "ref": spans(ref), "model": spans(pred),
            "iou": round(both / union, 5) if union else None,
            "missing_px": int(ref.sum()) - both, "extra_px": int(pred.sum()) - both}


def band(spec):
    name, a, b = spec.split(":")
    a, b = float(a), float(b)
    if not name or not 0 <= a < b <= 1:
        raise ValueError("Expected name:start:end, with 0 <= start < end <= 1")
    return name, a, b


def evaluate(glb, views, bands, side="left"):
    if glb.suffix.lower() != ".glb":
        raise ValueError("Use one self-contained GLB")
    axes = view_axes(side)
    paths = {k: views / (k + ".png") for k in axes}
    missing = [str(path) for path in paths.values() if not path.is_file()]
    if missing:
        raise ValueError(f"Missing reference for --side {side}: " + ", ".join(missing))
    refs = {k: read_mask(path) for k, path in paths.items()}
    if len({r[0].shape for r in refs.values()}) != 1:
        raise ValueError("Register views to a common canvas and scale first")
    if len({b[0] for b in bands}) != len(bands):
        raise ValueError("Duplicate band name")
    mesh = trimesh.load(str(glb), force="mesh", process=False)
    v, faces = np.asarray(mesh.vertices), np.asarray(mesh.faces)
    if not len(faces) or not np.isfinite(v).all() or np.ptp(v[:, 1]) <= 0:
        raise ValueError("Invalid mesh or vertical axis")
    heights = [ref[1][3] for ref in refs.values()]
    scale = (np.median(heights) - 1) / np.ptp(v[:, 1])
    if scale <= 0:
        raise ValueError("Reference is too small")
    out = {"file": glb.name, "triangles": len(faces), "pixels_per_unit": round(float(scale), 4),
           "alignment": "median height, bottom and horizontal bbox centre, no rotation",
           "reference_height_spread_px": max(heights) - min(heights), "views": {}}
    for key, (axis, sign) in axes.items():
        ref, (x, y, w, h) = refs[key]
        u = sign * v[:, axis]
        px = (u - (u.min() + u.max()) / 2) * scale + x + (w-1)/2
        py = y + h - 1 - (v[:, 1] - v[:, 1].min()) * scale
        coords = np.rint(np.column_stack([px, py])).astype(np.int32)
        low, high = coords.min(axis=0), coords.max(axis=0)
        # Expand both arrays equally to count overhang in the global score.
        l, t = max(0, -int(low[0])), max(0, -int(low[1]))
        r, b = max(0, int(high[0])+1-ref.shape[1]), max(0, int(high[1])+1-ref.shape[0])
        if max(l, t, r, b) > 2 * max(ref.shape):
            raise ValueError("Extreme projected size. Check model orientation and scene props")
        ref = np.pad(ref, ((t, b), (l, r)))
        coords += (l, t)
        pred = np.zeros_like(ref)
        for tri in coords[faces]:
            cv2.fillConvexPoly(pred, tri, 1, lineType=cv2.LINE_8)
        region = {}
        for name, start, end in bands:
            rows = slice(y + t + round(start*h), y + t + round(end*h))
            region[name] = score(ref[rows], pred[rows])
        out["views"][key] = {"reference_bbox_px": [x, y, w, h], "padding_ltrb": [l, t, r, b],
                             "whole": score(ref, pred), "bands": region}
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("glb", type=Path, nargs="+")
    p.add_argument("--views", required=True, type=Path,
                   help="Directory with front.png, back.png and the selected side PNGs")
    p.add_argument("--side", choices=("left", "right", "both"), default="left",
                   help="left.png (screen X = -Z, default), right.png (+Z), or both. "
                        "Each requested reference must exist. No views are synthesized.")
    p.add_argument("--band", action="append", type=band, default=[], metavar="NAME:START:END")
    args = p.parse_args()
    try:
        result = [evaluate(f, args.views, args.band, side=args.side) for f in args.glb]
    except (OSError, ValueError, cv2.error) as exc:
        p.error(str(exc))
    json.dump(result, sys.stdout, indent=2, allow_nan=False)
    print()


if __name__ == "__main__":
    main()

