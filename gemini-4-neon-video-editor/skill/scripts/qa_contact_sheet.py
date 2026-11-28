#!/usr/bin/env python3
"""
Run ffprobe stream verification, render a labeled 24-frame QA contact sheet
(steady shots + mid-transition merges), and export full-res 1920x1080 hero stills.
"""
import argparse
import os
import subprocess
from PIL import Image, ImageDraw


def probe_video(path):
    out = subprocess.check_output([
        "ffprobe", "-v", "error",
        "-show_entries",
        "format=duration,size,bit_rate:stream=index,codec_type,codec_name,width,height,r_frame_rate,pix_fmt,sample_rate,channels",
        "-of", "default=noprint_wrappers=1", path,
    ]).decode()
    print("=== FFPROBE STREAM VERIFICATION ===")
    print(out.strip())


def parse_stamps(stamps_arg, video_path):
    if stamps_arg:
        pairs = []
        for item in stamps_arg.split(","):
            item = item.strip()
            if not item:
                continue
            if ":" in item:
                ts_s, lbl = item.split(":", 1)
                pairs.append((float(ts_s), lbl.strip()))
            else:
                ts = float(item)
                pairs.append((ts, f"t_{ts:05.2f}"))
        return pairs

    dur = float(subprocess.check_output([
        "ffprobe", "-v", "error", "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1", video_path,
    ]).decode().strip())
    return [(dur * (i + 0.5) / 24.0, f"frame_{i + 1:02d}") for i in range(24)]


def main():
    p = argparse.ArgumentParser(description="Verify video streams and generate QA contact sheet + hero stills.")
    p.add_argument("--video", required=True, help="Path to rendered MP4")
    p.add_argument("--out-dir", required=True, help="Directory for QA sheet and hero stills")
    p.add_argument("--stamps", default="", help="Comma-separated 'sec:label' pairs (default: 24 evenly spaced)")
    p.add_argument("--heroes", default="", help="Comma-separated seconds for full-res 1920x1080 hero stills")
    args = p.parse_args()

    os.makedirs(args.out_dir, exist_ok=True)
    probe_video(args.video)

    stamps = parse_stamps(args.stamps, args.video)
    tw, th = 480, 270
    cols = 4
    rows = (len(stamps) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * tw, rows * th), (12, 12, 14))
    draw = ImageDraw.Draw(sheet)

    for idx, (ts, label) in enumerate(stamps):
        tmp_p = os.path.join(args.out_dir, f"qa_f_{idx:02d}.jpg")
        subprocess.check_call([
            "ffmpeg", "-y", "-v", "error", "-ss", f"{ts:.2f}", "-i", args.video,
            "-frames:v", "1", "-q:v", "2", tmp_p,
        ])
        im = Image.open(tmp_p).resize((tw, th), Image.Resampling.LANCZOS)
        r, c = divmod(idx, cols)
        sheet.paste(im, (c * tw, r * th))
        draw.rectangle([c * tw + 6, r * th + 6, c * tw + 245, r * th + 28], fill=(0, 0, 0))
        draw.text((c * tw + 12, r * th + 10), f"{ts:05.2f}s | {label}", fill=(255, 240, 200))

    sheet_path = os.path.join(args.out_dir, "qa_contact_sheet.jpg")
    sheet.save(sheet_path, quality=90)
    print(f"\nSaved QA sheet: {sheet_path}")

    if args.heroes.strip():
        for i, h_s in enumerate(args.heroes.split(",")):
            ts = float(h_s.strip())
            hero_p = os.path.join(args.out_dir, f"hero_{i + 1:02d}_{ts:05.1f}s.jpg")
            subprocess.check_call([
                "ffmpeg", "-y", "-v", "error", "-ss", f"{ts:.2f}", "-i", args.video,
                "-frames:v", "1", "-q:v", "2", hero_p,
            ])
            print(f"Saved full-res hero: {hero_p}")


if __name__ == "__main__":
    main()
