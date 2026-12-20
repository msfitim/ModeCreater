"""Lunara-only shape sensitivity test. No file writes or rig modification."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
import trimesh
import cv2
from compare_views import AXES, read_mask, score


def probe(path, views):
    if hashlib.sha256(path.read_bytes()).hexdigest() != "942816ae279bb3e403836bd2fea5b6d1edc9a90cf1b7b168899b59c51169230c":
        raise ValueError("This demonstration uses only the archived Lunara_Rig.glb")
    mesh = trimesh.load(str(path), force="mesh", process=False)
    mesh.merge_vertices(merge_tex=True, merge_norm=True)
    v = np.array(mesh.vertices)
    ears = [c for c in trimesh.graph.connected_components(mesh.edges_unique, min_len=10, engine="scipy")
            if v[c, 1].max() > .651]
    if sorted(map(len, ears)) != [554, 554]:
        raise ValueError("Unexpected ear components")
    refs = {k: read_mask(views / (k + ".png")) for k in AXES}
    scale = (np.median([a[1][-1] for a in refs.values()]) - 1) / np.ptp(v[:, 1])
    results = []
    for yaw, offset in [(0, 0), (25, 0), (0, 30), (25, 30)]:
        p = v.copy()
        for c in ears:
            s = np.sign(v[c, 0].mean())
            t = np.clip((v[c, 1] - .610) / .120, 0, 1)
            w = t*t*(3-2*t)
            a = np.radians(yaw) * w * s
            x, z = v[c, 0] - s*.055, v[c, 2] - .080
            p[c, 0] = s*.055 + np.cos(a)*x + np.sin(a)*z
            p[c, 2] = .080 - np.sin(a)*x + np.cos(a)*z - s*w*offset/1000
        trial = {"yaw_deg": yaw, "offset_each_mm": offset}
        for key, (axis, sign) in AXES.items():
            ref, (x, y, width, h) = refs[key]
            # Freeze the baseline camera. Do not fit each new candidate.
            u = sign * (p[:, axis] - (v[:, axis].min()+v[:, axis].max())/2)
            px = u*scale + x+(width-1)/2
            py = y+h-1 - (p[:, 1]-v[:, 1].min())*scale
            coords = np.rint(np.column_stack((px, py))).astype(np.int32)
            if (coords < 0).any() or (coords >= np.array(ref.shape[::-1])).any():
                raise ValueError("Would clip candidate")
            pred = np.zeros_like(ref)
            for tri in coords[mesh.faces]:
                cv2.fillConvexPoly(pred, tri, 1, lineType=cv2.LINE_8)
            urows = slice(y, y+round(.28*h))
            mid = slice(y+round(.10*h), y+round(.22*h))
            part = score(ref[mid], pred[mid])
            trial[key] = {"upper_iou": score(ref[urows], pred[urows])["iou"],
                          "mid": part["model"], "mid_ref": part["ref"]}
        results.append(trial)
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("glb", type=Path)
    parser.add_argument("--views", required=True, type=Path)
    a = parser.parse_args()
    print(json.dumps(probe(a.glb, a.views), indent=2))
