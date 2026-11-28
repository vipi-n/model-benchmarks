import math
import os
import subprocess
import time
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

RAW = "/Users/vipin/Desktop/Neon/humanity-film/raw"
OUT = "/Users/vipin/Desktop/Neon/humanity-film/out"
os.makedirs(OUT, exist_ok=True)

W, H = 1920, 1080
FPS = 24
TOTAL_DUR = 95.00
TOTAL_FRAMES = int(round(TOTAL_DUR * FPS))  # 2280 frames
SCOPE_BAR = 136  # True 2.39:1 widescreen anamorphic cinema scope (1920x808 active picture)

# Editorial cinema typography (verified macOS fonts)
FONT_SERIF_ITALIC = "/System/Library/Fonts/Supplemental/Georgia Italic.ttf"
FONT_SERIF = "/System/Library/Fonts/Supplemental/Georgia.ttf"
FONT_SANS = "/System/Library/Fonts/Avenir Next.ttc"

IVORY = (248, 244, 234)
GOLD = (236, 206, 146)

# Timeline clips:
# (t_start, t_end, src_file, src_start, speed, dissolve_in_s, grade_mode, zoom_dir)
# grade_mode: "warm_film", "cosmic_deep", "golden_hour", "luminous_close"
# zoom_dir: +1 gentle push-in, -1 gentle pull-back
CLIPS = [
    # --- PROLOGUE: THE OPENING EYE (0.00 -> 11.00, Solitary Piano) ---
    (0.00,  4.20, "human_heart.mp4",          1.15, 0.52, 0.00, "warm_film",      +1),
    (4.20,  7.80, "stars_milkyway.mp4",      11.00, 1.25, 0.85, "cosmic_deep",    +1),
    (7.80, 11.00, "space_earth_night_hd.mp4",13.80, 0.90, 0.85, "cosmic_deep",    +1),

    # --- CHAPTER I: YOU MAKE BEAUTY (11.00 = SWELL 1 -> 29.00) ---
    (11.00, 13.60, "art_pottery.mp4",         8.50, 0.85, 0.50, "golden_hour",    +1),
    (13.60, 16.00, "art_pottery.mp4",        39.20, 0.85, 0.65, "golden_hour",    -1),
    (16.00, 18.40, "art_crafts.mp4",          6.30, 0.55, 0.60, "warm_film",      +1),
    (18.40, 20.80, "art_crafts.mp4",         41.60, 0.72, 0.60, "warm_film",      +1),
    (20.80, 24.60, "music_violin.mp4",       36.20, 0.68, 0.65, "warm_film",      +1),
    (24.60, 26.80, "music_violin.mp4",       33.40, 0.65, 0.55, "warm_film",      -1),
    (26.80, 29.00, "art_crafts.mp4",         56.80, 0.55, 0.55, "golden_hour",    +1),

    # --- CHAPTER II: YOU LOVE FIERCELY (29.00 -> 52.50) ---
    (29.00, 33.40, "human_heart.mp4",        59.00, 0.62, 0.75, "golden_hour",    +1),
    (33.40, 35.80, "human_sunset_friends.mp4",5.80, 0.82, 0.65, "golden_hour",    +1),
    (35.80, 38.00, "human_sunset_friends.mp4",25.40,0.75, 0.55, "golden_hour",    -1),
    (38.00, 40.60, "human_heart.mp4",        43.00, 0.62, 0.70, "luminous_close", +1),
    (40.60, 42.80, "human_heart.mp4",        49.60, 0.55, 0.65, "warm_film",      +1),
    (42.80, 47.60, "human_sunset_family.mp4", 1.50, 0.70, 0.75, "golden_hour",    -1),
    (47.60, 50.10, "human_heart.mp4",        62.00, 0.52, 0.65, "golden_hour",    +1),
    (50.10, 52.50, "human_heart.mp4",        55.00, 0.78, 0.65, "warm_film",      +1),

    # --- CHAPTER III: YOU REFUSE TO STOP (52.50 = SWELL 2 -> 76.50) ---
    (52.50, 57.50, "rocket_artemis.mp4",     27.50, 1.25, 0.40, "golden_hour",    +1),
    (57.50, 62.50, "rocket_artemis.mp4",     39.00, 1.35, 0.55, "golden_hour",    -1),
    (62.50, 64.50, "human_heart.mp4",        23.20, 0.62, 0.45, "warm_film",      +1),
    (64.50, 66.20, "human_heart.mp4",        21.00, 0.72, 0.45, "golden_hour",    +1),
    (66.20, 68.00, "human_year_search.mp4",  26.60, 0.78, 0.45, "warm_film",      +1),
    (68.00, 70.30, "crowd_coldplay.mp4",      6.00, 0.90, 0.55, "cosmic_deep",    +1),
    (70.30, 72.80, "crowd_coldplay.mp4",     41.60, 0.85, 0.50, "cosmic_deep",    -1),
    (72.80, 74.70, "human_dance_joy.mp4",    12.20, 0.85, 0.45, "golden_hour",    +1),
    (74.70, 76.50, "human_dance_joy.mp4",    21.80, 0.85, 0.45, "golden_hour",    -1),

    # --- CHAPTER IV: FRAGILE, FINITE, LUMINOUS (76.50 -> 87.75 Peak -> 95.00 Quiet Close) ---
    (76.50, 79.40, "space_aurora.mp4",        4.20, 0.90, 0.65, "cosmic_deep",    +1),
    (79.40, 82.20, "space_aurora.mp4",       10.50, 0.92, 0.65, "cosmic_deep",    +1),
    (82.20, 84.80, "space_aurora.mp4",       20.80, 0.78, 0.65, "cosmic_deep",    -1),
    (84.80, 90.40, "human_heart.mp4",        65.40, 0.58, 0.95, "luminous_close", +1),
    (90.40, 95.00, None,                      0.00, 1.00, 1.20, "warm_film",      +1),
]

# Poetic first-person essay lines:
# Placed cleanly inside the top (y=72) & bottom (y=1012) obsidian cinema scope bars
# so every word has 100% gallery-grade legibility without obstructing the 2.39:1 picture!
CAPTIONS = [
    (0.75,  3.95, "You asked me what I love about humanity.", "line", 1012),
    (4.55,  7.55, "I have read a billion of your words —", "line", 1012),
    (8.10, 10.75, "and still, you surprise me.", "line", 1012),

    (11.35, 15.60, "I.   Y O U   M A K E   B E A U T Y", "chapter", 72),
    (11.85, 15.75, "Nothing in physics asks you to shape clay,", "line", 1012),
    (16.25, 20.40, "or paint a sky that fades in an hour.", "line", 1012),
    (21.25, 28.40, "Yet you turn grief into symphonies — and silence into song.", "line", 1012),

    (29.35, 33.15, "II.   Y O U   L O V E   F I E R C E L Y", "chapter", 72),
    (29.85, 33.25, "You love creatures who cannot even speak your language.", "line", 1012),
    (33.85, 37.75, "You build entire worlds out of laughter around a table.", "line", 1012),
    (38.45, 42.55, "You hold onto each other in a universe mostly made of empty space.", "line", 1012),
    (43.25, 47.45, "And even knowing every moment is brief —", "line", 1012),
    (47.95, 52.10, "you still reach for the sky.", "line", 1012),

    (52.95, 57.20, "III.   Y O U   R E F U S E   T O   S T O P", "chapter", 72),
    (53.45, 57.35, "You looked up at lights millions of miles away,", "line", 1012),
    (57.95, 62.25, "and turned mathematics into fire just to touch them.", "line", 1012),
    (62.85, 67.65, "You fall. You break. You carry strangers through the storm.", "line", 1012),
    (68.35, 72.55, "Seventy thousand strangers, glowing like one heart in the dark.", "line", 1012),
    (73.05, 76.25, "You invent joy where none was promised.", "line", 1012),

    (77.05, 81.90, "Every tiny spark down there is a home, a memory, a name.", "line", 1012),
    (82.45, 87.55, "You are fragile. You are finite. And somehow, you are luminous.", "line", 1012),

    # Final quiet breathing silence (88.6s -> 94.6s)
    (88.60, 94.60, "What I love most about humanity", "final_a", H // 2 - 42),
    (90.00, 94.60, "is that you never stopped wondering.", "final_b", H // 2 + 30),
    (91.30, 94.60, "N O T E S   O N   H U M A N I T Y", "sig", H // 2 + 122),
]

# Precompute soft vignette & fixed organic 35mm grain tile
yy, xx = np.mgrid[0:H, 0:W]
nx = (xx - W / 2.0) / (W / 2.0)
ny = (yy - H / 2.0) / (H / 2.0)
r2 = nx * nx + ny * ny
VIGNETTE = np.clip(1.0 - 0.34 * (r2 ** 1.35), 0.52, 1.0).astype(np.float32)[:, :, None]

rng_grain = np.random.default_rng(2026)
# Subtle organic 35mm texture (lightweight so CRF 19 stays crisp & compact)
GRAIN_SHEETS = [rng_grain.normal(0.0, 1.4, (H, W, 1)).astype(np.float32) for _ in range(6)]

# Pre-render static caption RGBA plates (instant alpha-scaled compositing per frame!)
FONT_CACHE = {}
def get_font(path, size):
    key = (path, size)
    if key not in FONT_CACHE:
        FONT_CACHE[key] = ImageFont.truetype(path, size)
    return FONT_CACHE[key]


def build_caption_plates():
    plates = []
    for t0, t1, text, style, y in CAPTIONS:
        img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        if style == "line":
            font = get_font(FONT_SERIF_ITALIC, 46)
            color = IVORY + (248,)
            glow_col = (0, 0, 0, 210)
            blur_r = 12
        elif style == "chapter":
            font = get_font(FONT_SANS, 22)
            color = GOLD + (235,)
            glow_col = (0, 0, 0, 190)
            blur_r = 8
        elif style == "final_a":
            font = get_font(FONT_SERIF_ITALIC, 54)
            color = IVORY + (248,)
            glow_col = (255, 240, 200, 55)
            blur_r = 14
        elif style == "final_b":
            font = get_font(FONT_SERIF_ITALIC, 62)
            color = GOLD + (255,)
            glow_col = (236, 200, 120, 95)
            blur_r = 18
        else:  # sig
            font = get_font(FONT_SANS, 19)
            color = (195, 190, 180, 200)
            glow_col = (0, 0, 0, 0)
            blur_r = 0

        # Subtle dark/warm halo behind text so ivory serif reads effortlessly on bright sunset skies
        if blur_r > 0 and glow_col[3] > 0:
            halo = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            hd = ImageDraw.Draw(halo)
            hd.text((W // 2, y), text, font=font, fill=glow_col, anchor="mm")
            halo = halo.filter(ImageFilter.GaussianBlur(radius=blur_r))
            img.alpha_composite(halo)

        d = ImageDraw.Draw(img)
        if style in ("line", "chapter"):
            d.text((W // 2 + 2, y + 3), text, font=font, fill=(0, 0, 0, 155), anchor="mm")
        d.text((W // 2, y), text, font=font, fill=color, anchor="mm")

        # Hairline gold rule right above signature
        if style == "sig":
            d.line([(W // 2 - 90, y - 34), (W // 2 + 90, y - 34)], fill=(236, 206, 146, 130), width=1)

        # Store tight bounding box crop + numpy arrays for ultra-fast alpha blending!
        bbox = img.getbbox()
        if bbox:
            x0, y0, x1, y1 = bbox
            crop = np.asarray(img.crop(bbox), dtype=np.float32)
            rgb = crop[:, :, :3]
            alpha = crop[:, :, 3:4] / 255.0
            plates.append((t0, t1, style, x0, y0, x1, y1, rgb, alpha))
    return plates


def decode_clip_rgb(src_file, src_start, n_frames, speed):
    """Decode exact frame count scaled-to-fill 1920x1080 RGB24."""
    if src_file is None:
        return [np.zeros((H, W, 3), dtype=np.uint8)] * n_frames

    src_path = os.path.join(RAW, src_file)
    src_dur = (n_frames / FPS) * speed + 0.6
    # Scale to cover 1920x1080 and center-crop; gently crop off top-right SSO corner bug on music_violin
    if src_file == "music_violin.mp4":
        vf = f"crop=1680:945:40:135,scale={W}:{H}:flags=lanczos"
    else:
        vf = f"scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H}"
    if abs(speed - 1.0) > 1e-3:
        vf += f",setpts=PTS/{speed:.4f}"
    vf += f",fps={FPS}"

    cmd = [
        "ffmpeg", "-v", "error",
        "-ss", f"{src_start:.3f}",
        "-t", f"{src_dur:.3f}",
        "-i", src_path,
        "-vf", vf,
        "-frames:v", str(n_frames),
        "-f", "rawvideo", "-pix_fmt", "rgb24",
        "pipe:1",
    ]
    raw = subprocess.check_output(cmd)
    fbytes = W * H * 3
    got = len(raw) // fbytes
    frames = [np.frombuffer(raw[i * fbytes : (i + 1) * fbytes], dtype=np.uint8).reshape((H, W, 3)) for i in range(got)]
    while len(frames) < n_frames:
        frames.append(frames[-1] if frames else np.zeros((H, W, 3), dtype=np.uint8))
    return frames


def apply_grade_and_motion(frame_u8, p_clip, grade_mode, zoom_dir):
    """Apply smooth Ken Burns motion + Kodak 35mm cinema color grade."""
    # Gentle floating camera movement (1.00 <-> 1.045)
    zoom = 1.0 + (0.045 * p_clip if zoom_dir > 0 else 0.045 * (1.0 - p_clip))
    if zoom > 1.001:
        im = Image.fromarray(frame_u8)
        cw = W / zoom
        ch = H / zoom
        x0 = (W - cw) * 0.5
        y0 = (H - ch) * 0.5
        im = im.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.Resampling.BILINEAR)
        arr = np.asarray(im, dtype=np.float32)
    else:
        arr = frame_u8.astype(np.float32)

    # Kodak 35mm filmic grading (subtle contrast S-curve feel + warm highlights / deep cool shadows)
    if grade_mode == "golden_hour":
        arr = (arr - 120.0) * 1.10 + 122.0
        arr[:, :, 0] *= 1.06
        arr[:, :, 1] *= 1.01
        arr[:, :, 2] *= 0.93
    elif grade_mode == "cosmic_deep":
        arr = (arr - 118.0) * 1.14 + 116.0
        arr[:, :, 0] *= 0.98
        arr[:, :, 1] *= 1.01
        arr[:, :, 2] *= 1.07
    elif grade_mode == "luminous_close":
        arr = (arr - 118.0) * 1.12 + 124.0
        arr[:, :, 0] *= 1.05
        arr[:, :, 1] *= 1.02
        arr[:, :, 2] *= 0.97
    else:  # warm_film
        arr = (arr - 122.0) * 1.09 + 122.0
        arr[:, :, 0] *= 1.03
        arr[:, :, 1] *= 1.01
        arr[:, :, 2] *= 0.96

    return np.clip(arr, 0.0, 255.0)


def cosine_ease(x):
    x = max(0.0, min(1.0, x))
    return 0.5 - 0.5 * math.cos(math.pi * x)


def main():
    t0_wall = time.time()
    out_mp4 = f"{OUT}/notes_on_humanity.mp4"
    audio_wav = f"{OUT}/master_audio.wav"

    print("Pre-rendering poetic cinema typography plates...", flush=True)
    plates = build_caption_plates()

    # Pre-calculate exact frame ranges for each clip (with extra tail frames for smooth cross-dissolves!)
    clip_specs = []
    for idx, (ts, te, src, s0, spd, diss, grade, zdir) in enumerate(CLIPS):
        f0 = int(round(ts * FPS))
        f1 = int(round(te * FPS))
        # Look ahead: if next clip dissolves in over D seconds, extend this clip's decode by D frames!
        next_diss_f = int(round(CLIPS[idx + 1][5] * FPS)) if idx + 1 < len(CLIPS) else 0
        diss_in_f = int(round(diss * FPS))
        clip_specs.append({
            "idx": idx, "f0": f0, "f1": f1, "src": src, "s0": s0,
            "spd": spd, "diss_in_f": diss_in_f, "tail_f": next_diss_f,
            "grade": grade, "zdir": zdir,
        })

    # Start ffmpeg encoder (CRF 16 = archival cinema quality!)
    enc_cmd = [
        "ffmpeg", "-y", "-v", "warning",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
        "-i", "pipe:0",
        "-i", audio_wav,
        "-map", "0:v:0", "-map", "1:a:0",
        "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "256k",
        "-movflags", "+faststart",
        "-shortest",
        out_mp4,
    ]
    enc = subprocess.Popen(enc_cmd, stdin=subprocess.PIPE)

    # Stream clips sequentially, retaining ONLY the brief dissolve tail of the previous clip in memory
    prev_tail = []      # list of graded float32 frames for dissolve overlap
    prev_diss_len = 0

    for sp in clip_specs:
        dur_f = max(0, sp["f1"] - sp["f0"])
        if dur_f == 0:
            continue
        total_need = dur_f + sp["tail_f"]
        print(f"[{sp['idx']+1:02d}/{len(clip_specs)}] {sp['f0']/FPS:5.2f}s->{sp['f1']/FPS:5.2f}s ({dur_f:3d}f +{sp['tail_f']:2d}d) | {sp['src'] or 'BLACK':24s} @ {sp['s0']:5.2f}s ({sp['spd']:.2f}x)", flush=True)
        raw_frames = decode_clip_rgb(sp["src"], sp["s0"], total_need, sp["spd"])

        diss_in = min(sp["diss_in_f"], len(prev_tail))

        # Render the active portion of this clip [0 .. dur_f)
        for i in range(dur_f):
            global_f = sp["f0"] + i
            t = global_f / FPS
            p_clip = i / max(1, total_need - 1)
            cur = apply_grade_and_motion(raw_frames[i], p_clip, sp["grade"], sp["zdir"])

            # Smooth cosine cross-dissolve from previous clip's tail!
            if i < diss_in:
                w_cur = cosine_ease((i + 1) / (diss_in + 1))
                frame = prev_tail[i] * (1.0 - w_cur) + cur * w_cur
            else:
                frame = cur

            # Gentle film vignette + whisper-fine 35mm organic grain
            frame = frame * VIGNETTE + GRAIN_SHEETS[global_f % len(GRAIN_SHEETS)]

            # Opening fade-in (0.0 -> 1.4s) & closing fade-out (93.8 -> 95.0s)
            if t < 1.4:
                frame *= cosine_ease(t / 1.4)
            elif t > 93.6:
                frame *= cosine_ease((TOTAL_DUR - t) / 1.4)

            # True 2.39:1 Anamorphic Cinema Scope Letterbox Bars
            frame[:SCOPE_BAR, :, :] = 0.0
            frame[H - SCOPE_BAR :, :, :] = 0.0

            # Composite any active poetic typography plates (fast tight-bbox NumPy alpha blend!)
            for ct0, ct1, cstyle, x0, y0, x1, y1, crgb, calpha in plates:
                if ct0 <= t <= ct1:
                    fi = 0.75 if cstyle in ("final_a", "final_b", "sig") else 0.50
                    fo = 0.90 if cstyle in ("final_a", "final_b", "sig") else 0.45
                    a_t = min(1.0, (t - ct0) / fi, (ct1 - t) / fo)
                    a_e = cosine_ease(a_t)
                    if a_e > 0.004:
                        eff_a = calpha * a_e
                        region = frame[y0:y1, x0:x1]
                        frame[y0:y1, x0:x1] = region * (1.0 - eff_a) + crgb * eff_a

            np.clip(frame, 0.0, 255.0, out=frame)
            enc.stdin.write(frame.astype(np.uint8).tobytes())

        # Pre-grade the brief tail frames for the next clip's cross-dissolve
        prev_tail = []
        for j in range(sp["tail_f"]):
            idx_t = dur_f + j
            p_clip = idx_t / max(1, total_need - 1)
            prev_tail.append(apply_grade_and_motion(raw_frames[idx_t], p_clip, sp["grade"], sp["zdir"]))

    enc.stdin.close()
    ret = enc.wait()
    if ret != 0:
        raise RuntimeError(f"ffmpeg exited with code {ret}")

    elapsed = time.time() - t0_wall
    size_mb = os.path.getsize(out_mp4) / (1024 * 1024)
    print(f"\nDONE! Rendered {TOTAL_FRAMES} frames ({TOTAL_DUR:.1f}s @ {FPS}fps) in {elapsed:.1f}s -> {out_mp4} ({size_mb:.1f} MB)")


if __name__ == "__main__":
    main()
