#!/usr/bin/env python3
"""
Detect exact uninterrupted camera shots inside raw video files and render
labeled contact sheets so zero edit clips or dissolve tails cross hidden cuts.
"""
import argparse
import glob
import os
import subprocess
import numpy as np
from PIL import Image, ImageDraw


def probe_duration(path):
    out = subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", path,
    ]).decode().strip()
    return float(out)


def detect_video_shots(path, max_t=None, min_dur=2.0, diff_thresh=22.0, sample_fps=5.0):
    dur = probe_duration(path)
    if max_t is not None:
        dur = min(dur, max_t)

    cmd = [
        "ffmpeg", "-v", "error", "-t", f"{dur:.2f}", "-i", path,
        "-vf", f"fps={sample_fps},scale=96:54",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "pipe:1",
    ]
    raw = subprocess.check_output(cmd)
    fbytes = 96 * 54 * 3
    n = len(raw) // fbytes
    if n < 2:
        return []
    arr = np.frombuffer(raw[:n * fbytes], dtype=np.uint8).reshape((n, 54, 96, 3)).astype(np.float32)
    diffs = np.abs(arr[1:] - arr[:-1]).mean(axis=(1, 2, 3))

    cuts = [0.0]
    for i, d in enumerate(diffs):
        t = (i + 1) / sample_fps
        if d > diff_thresh and (t - cuts[-1]) > 0.6:
            cuts.append(t)
    cuts.append(dur)

    shots = []
    for a, b in zip(cuts[:-1], cuts[1:]):
        if b - a >= min_dur:
            shots.append((round(a, 2), round(b, 2), round(b - a, 2)))
    return shots


def render_sheets(candidates, out_dir, per_sheet=36):
    os.makedirs(out_dir, exist_ok=True)
    tw, th = 320, 180
    saved = []
    for s_idx in range(0, len(candidates), per_sheet):
        batch = candidates[s_idx:s_idx + per_sheet]
        cols = 6
        rows = (len(batch) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * tw, rows * th), (10, 10, 12))
        draw = ImageDraw.Draw(sheet)
        for idx, (name, path, s0, s1, dur) in enumerate(batch):
            mid = s0 + dur * 0.45
            cmd = [
                "ffmpeg", "-v", "error", "-ss", f"{mid:.2f}", "-i", path,
                "-frames:v", "1",
                "-vf", f"scale={tw}:{th}:force_original_aspect_ratio=increase,crop={tw}:{th}",
                "-f", "rawvideo", "-pix_fmt", "rgb24", "pipe:1",
            ]
            raw = subprocess.check_output(cmd)
            im = Image.frombytes("RGB", (tw, th), raw)
            r, c = divmod(idx, cols)
            sheet.paste(im, (c * tw, r * th))
            draw.rectangle([c * tw + 2, r * th + 2, c * tw + 316, r * th + 22], fill=(0, 0, 0))
            short = os.path.splitext(name)[0][:14]
            draw.text((c * tw + 5, r * th + 5), f"{short} {s0:.1f}-{s1:.1f} ({dur:.1f}s)", fill=(255, 235, 160))
        out_p = os.path.join(out_dir, f"clean_shots_{s_idx // per_sheet + 1}.jpg")
        sheet.save(out_p, quality=88)
        saved.append(out_p)
    return saved


def main():
    p = argparse.ArgumentParser(description="Detect uninterrupted shots and render contact sheets.")
    p.add_argument("--inputs", nargs="+", required=True, help="Input video paths or glob patterns")
    p.add_argument("--out-dir", required=True, help="Output directory for clean_shots_*.jpg")
    p.add_argument("--min-dur", type=float, default=2.2, help="Minimum shot duration in seconds")
    p.add_argument("--thresh", type=float, default=22.0, help="Mean RGB diff threshold for cut detection")
    p.add_argument("--max-dur", type=float, default=None, help="Optional max seconds per file to scan")
    args = p.parse_args()

    paths = []
    for pat in args.inputs:
        expanded = sorted(glob.glob(pat))
        paths.extend(expanded if expanded else [pat])

    cands = []
    for path in paths:
        if not os.path.exists(path):
            print(f"[SKIP] Not found: {path}")
            continue
        name = os.path.basename(path)
        shots = detect_video_shots(path, max_t=args.max_dur, min_dur=args.min_dur, diff_thresh=args.thresh)
        print(f"\n=== {name} ({len(shots)} uninterrupted shots >= {args.min_dur:.1f}s) ===")
        for s0, s1, dur in shots:
            print(f"  {s0:6.2f}s -> {s1:6.2f}s  (dur {dur:5.2f}s)")
            cands.append((name, path, s0, s1, dur))

    print(f"\nTotal uninterrupted shots: {len(cands)}")
    for sheet_path in render_sheets(cands, args.out_dir):
        print(f"Saved sheet: {sheet_path}")


if __name__ == "__main__":
    main()
