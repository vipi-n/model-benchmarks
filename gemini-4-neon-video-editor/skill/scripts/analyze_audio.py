#!/usr/bin/env python3
"""
Analyze a music track's energy curve, local beat/onset speed (tempo intensity),
quiet valleys, swells, drops, and climax peak so clip selection, cut lengths,
playback speed, and transitions sync tightly to how slow or fast the music feels.
Optionally exports a per-frame normalized RMS envelope (.npz) for subtle
music-reactive optical highlight halation breathing (zero HUD/sound bars).
"""
import argparse
import os
import subprocess
import numpy as np


def decode_mono_float(path, start=0.0, duration=None, sr=22050):
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{start:.3f}"]
    if duration is not None:
        cmd += ["-t", f"{duration:.3f}"]
    cmd += ["-i", path, "-ac", "1", "-ar", str(sr), "-f", "f32le", "pipe:1"]
    raw = subprocess.check_output(cmd)
    return np.frombuffer(raw, dtype=np.float32), sr


def detect_onsets(y, sr, frame_ms=23.2, hop_ms=11.6):
    """Lightweight spectral-flux onset detector (no external librosa needed)."""
    n_fft = int(round(sr * frame_ms / 1000.0))
    hop = int(round(sr * hop_ms / 1000.0))
    n_frames = max(1, (len(y) - n_fft) // hop)
    win = np.hanning(n_fft).astype(np.float32)

    # Compute positive half-wave rectified spectral flux
    prev_mag = None
    flux = np.zeros(n_frames, dtype=np.float32)
    for i in range(n_frames):
        seg = y[i * hop : i * hop + n_fft] * win
        mag = np.abs(np.fft.rfft(seg))
        if prev_mag is not None:
            diff = mag - prev_mag
            flux[i] = float(np.sum(diff[diff > 0]))
        prev_mag = mag

    # Adaptive local threshold peak picking
    k = max(5, int(round(0.35 / (hop / sr))))
    kernel = np.ones(k, dtype=np.float32) / k
    local_mean = np.convolve(flux, kernel, mode="same")
    thresh = local_mean * 1.55 + float(np.percentile(flux, 60)) * 0.35
    min_gap = max(1, int(round(0.18 / (hop / sr))))

    onsets = []
    last_i = -min_gap
    for i in range(1, n_frames - 1):
        if flux[i] > thresh[i] and flux[i] >= flux[i - 1] and flux[i] >= flux[i + 1]:
            if i - last_i >= min_gap:
                onsets.append((i * hop) / sr)
                last_i = i
    return np.array(onsets, dtype=np.float32)


def main():
    p = argparse.ArgumentParser(description="Map music energy, beat/onset speed, pacing recommendations, and RMS envelope.")
    p.add_argument("--audio", required=True, help="Path to audio file (.wav/.mp3/.m4a)")
    p.add_argument("--start", type=float, default=0.0, help="Start offset in seconds")
    p.add_argument("--duration", type=float, default=None, help="Duration window in seconds")
    p.add_argument("--step", type=float, default=4.0, help="Summary step in seconds")
    p.add_argument("--export-env", default="", help="Optional output .npz path for per-frame normalized RMS envelope")
    p.add_argument("--fps", type=int, default=24, help="Frame rate for exported RMS envelope (default: 24)")
    args = p.parse_args()

    y, sr = decode_mono_float(args.audio, start=args.start, duration=args.duration)
    total_s = len(y) / sr
    if total_s < 1.0:
        raise RuntimeError("Audio too short to analyze.")

    onsets = detect_onsets(y, sr)

    hop = int(sr * 0.5)
    win = int(sr * 1.0)
    times, rms_vals = [], []
    for i in range(0, len(y) - win, hop):
        seg = y[i : i + win]
        times.append(i / sr)
        rms_vals.append(float(np.sqrt(np.mean(seg * seg) + 1e-12)))

    times = np.array(times)
    rms = np.array(rms_vals)
    rms_norm = rms / (rms.max() + 1e-12)

    peak_idx = int(np.argmax(rms))
    quiet_idx = int(np.argmin(rms[2:-2])) + 2 if len(rms) > 6 else int(np.argmin(rms))

    d_rms = np.diff(rms_norm, prepend=rms_norm[0])
    swells = [times[i] for i in range(1, len(d_rms)) if d_rms[i] > 0.14]
    drops = [times[i] for i in range(1, len(d_rms)) if d_rms[i] < -0.14]

    print(f"=== AUDIO & TEMPO STRUCTURE MAP ({total_s:.2f}s from track @{args.start:.1f}s) ===")
    print(f"Peak Climax    : t = {times[peak_idx]:6.2f}s (track {args.start + times[peak_idx]:.2f}s)")
    print(f"Quietest Breath: t = {times[quiet_idx]:6.2f}s (track {args.start + times[quiet_idx]:.2f}s)")
    print(f"Detected Hits  : {len(onsets)} musical onsets (avg {len(onsets) / total_s:.2f} hits/s)")
    if swells:
        print("Major Swells   :", ", ".join(f"{t:.1f}s" for t in swells[:8]))
    if drops:
        print("Major Drops    :", ", ".join(f"{t:.1f}s" for t in drops[:8]))

    print("\nTime   | Energy | Hits/s | Edit Pacing & Clip Guidance")
    print("-------+--------+--------+------------------------------------------------------")
    step_bins = max(1, int(round(args.step / 0.5)))
    half_w = max(1.5, args.step * 0.5)
    for i in range(0, len(times), step_bins):
        t = times[i]
        e = rms_norm[i]
        local_hits = int(np.sum((onsets >= t - half_w) & (onsets < t + half_w)))
        hits_per_s = local_hits / (2.0 * half_w)
        intensity = 0.62 * e + 0.38 * min(1.0, hits_per_s / 3.0)

        if intensity < 0.30:
            guide = "SLOW / INTIMATE  -> 4.0-6.0s calm clips, 0.6-0.8x, long luma dissolves"
        elif intensity < 0.62:
            guide = "BUILDING / FLOW  -> 2.2-3.6s moving clips, 0.9-1.2x, film-burn/match"
        else:
            guide = "FAST / KINETIC   -> 0.8-1.8s rapid clips, 1.2-1.8x or speed-ramps"
        print(f"{t:5.1f}s | {e:6.2f} | {hits_per_s:6.2f} | {guide}")

    if args.export_env:
        n_frames = int(round(total_s * args.fps))
        f_hop = sr / args.fps
        f_rms = np.zeros(n_frames, dtype=np.float32)
        for fi in range(n_frames):
            i0 = int(round(fi * f_hop))
            i1 = min(len(y), max(i0 + 1, int(round((fi + 1) * f_hop))))
            seg = y[i0:i1]
            f_rms[fi] = float(np.sqrt(np.mean(seg * seg) + 1e-12))
        f_rms /= (float(np.max(f_rms)) + 1e-9)
        os.makedirs(os.path.dirname(os.path.abspath(args.export_env)), exist_ok=True)
        np.savez(args.export_env, rms=f_rms, onsets=onsets, fps=args.fps)
        print(f"\nExported {n_frames}-frame RMS envelope + {len(onsets)} beat onsets -> {args.export_env}")


if __name__ == "__main__":
    main()
