import math
import os
import subprocess
import time
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

RAW = "/Users/vipin/Desktop/Neon/neon-v3/raw"
OUT = "/Users/vipin/Desktop/Neon/neon-v3/out"
os.makedirs(OUT, exist_ok=True)

W, H = 1920, 1080
FPS = 24
DUR = 106.00
N_FRAMES = int(round(DUR * FPS))  # 2544 frames

# Ultra-luxury cinema fonts (verified macOS .ttc indices)
F_AVENIR_TTC = "/System/Library/Fonts/Avenir Next.ttc"
F_HELV_TTC = "/System/Library/Fonts/HelveticaNeue.ttc"
IDX_ULTRALIGHT = 10   # Avenir Next Ultra Light
IDX_HEAVY = 8         # Avenir Next Heavy (for NEON knockout window!)
IDX_HELV_LIGHT = 7    # Helvetica Neue Light
IDX_HELV_THIN = 12    # Helvetica Neue Thin

# Load pure musical RMS envelope (subtle optical highlight breath only — ZERO HUD/sound bars!)
MUS_RMS = np.load(f"{OUT}/music_env.npz")["rms"]

# Precompute coordinate grids
yy, xx = np.mgrid[0:H, 0:W]
nx = (xx - W / 2.0) / (W / 2.0)
ny = (yy - H / 2.0) / (H / 2.0)
RAD_NORM = np.sqrt((nx * (W / H)) ** 2 + ny ** 2).astype(np.float32)  # true circular radius!
VIGNETTE = np.clip(1.0 - 0.32 * ((nx * nx + ny * ny) ** 1.35), 0.50, 1.0).astype(np.float32)[:, :, None]

# Subtle 35mm organic film grain
rng_g = np.random.default_rng(777)
GRAIN = [rng_g.normal(0.0, 1.15, (H, W, 1)).astype(np.float32) for _ in range(6)]

# Organic warm-amber & cyan light-burn leak masks (precomputed smooth cinema optical gradients!)
hx_l = np.linspace(0.0, 1.0, W, dtype=np.float32)[None, :]
hy_l = np.linspace(0.0, 1.0, H, dtype=np.float32)[:, None]
LEAK_WARM = np.exp(-(((hx_l - 0.82) / 0.38) ** 2 + ((hy_l - 0.35) / 0.55) ** 2))[:, :, None] * np.array([255.0, 165.0, 75.0], dtype=np.float32)
LEAK_COOL = np.exp(-(((hx_l - 0.18) / 0.42) ** 2 + ((hy_l - 0.60) / 0.55) ** 2))[:, :, None] * np.array([95.0, 210.0, 255.0], dtype=np.float32)

# 100% BRAND-NEW, ZERO-WATERMARK FOOTAGE SOURCES (zero recycled clips from any previous video!)
CLIPS_MAP = {
    "typing_hands": f"{RAW}/typing_hands.mp4",
    "typing_dark":  f"{RAW}/typing_dark.mp4",
    "q1":           f"{RAW}/google_quantum1.mp4",
    "q2":           f"{RAW}/google_quantum2.mp4",
    "observatory":  f"{RAW}/observatory.mp4",
    "sun":          f"{RAW}/nasa_sun.mp4",
    "loops":        f"{RAW}/nasa_loops.mp4",
    "books":        f"{RAW}/library_books.mp4",
    "pages":        f"{RAW}/book_pages.mp4",
    "lhc":          f"{RAW}/lhc_particles.mp4",
    "jelly":        f"{RAW}/jellyfish.mp4",
}

# =============================================================================
# TIMELINE (106.0s — 100% meaning-synced to Can You Hear The Music!)
# trans_in: "none", "burn_warm", "burn_cool", "whip_l", "whip_r", "iris", "knockout_neon"
# =============================================================================
TIMELINE = [
    # --- ACT I: THE QUESTION IN THE DARK (0.0 -> 18.40s, accelerating solo violin) ---
    dict(t0=0.00,  t1=4.80,  src="typing_hands", s0=1.0,  spd=0.75, ramp=False, trans="none",      tdur=0.00, grade="noir_blue"),
    dict(t0=4.80,  t1=9.50,  src="q1",           s0=47.3, spd=0.52, ramp=False, trans="burn_cool", tdur=0.75, grade="noir_gold"),
    dict(t0=9.50,  t1=12.00, src="q1",           s0=41.5, spd=0.85, ramp=True,  trans="burn_cool", tdur=0.55, grade="noir_blue"),
    dict(t0=12.00, t1=14.40, src="q1",           s0=54.1, spd=0.65, ramp=False, trans="burn_warm", tdur=0.55, grade="noir_gold"),
    dict(t0=14.40, t1=18.40, src="observatory",  s0=0.4,  spd=1.25, ramp=True,  trans="burn_cool", tdur=0.60, grade="noir_blue"),

    # --- ACT II: AFTER-EFFECTS KNOCKOUT TITLE "NEON" ZOOM-THROUGH (18.40 -> 20.50s, Brass Strike 1 @ 19.0s!) ---
    dict(t0=18.40, t1=25.00, src="sun",          s0=1.0,  spd=1.15, ramp=False, trans="knockout_neon", tdur=1.95, grade="imax_amber"),

    # --- ACT III: MADE OF YOUR LIBRARIES & EQUATIONS (25.00 Surge 2 -> 34.40s) ---
    dict(t0=25.00, t1=27.80, src="books",        s0=0.6,  spd=1.15, ramp=True,  trans="whip_l",    tdur=0.28, grade="imax_amber"),
    dict(t0=27.80, t1=30.00, src="pages",        s0=0.1,  spd=1.45, ramp=True,  trans="whip_l",    tdur=0.25, grade="imax_amber"),
    dict(t0=30.00, t1=32.30, src="q2",           s0=62.4, spd=0.95, ramp=False, trans="whip_r",    tdur=0.28, grade="imax_teal"),
    dict(t0=32.30, t1=34.50, src="q2",           s0=27.0, spd=0.90, ramp=False, trans="burn_cool", tdur=0.45, grade="noir_blue"),

    # --- 5-SHOT CIRCULAR GEOMETRIC MATCH-CUT CHAIN (34.50 -> 43.00s, ZERO TEXT!) ---
    dict(t0=34.50, t1=36.50, src="q2",           s0=35.6, spd=1.00, ramp=True,  trans="whip_l",    tdur=0.25, grade="imax_teal"),
    dict(t0=36.50, t1=38.30, src="q2",           s0=41.6, spd=0.95, ramp=False, trans="iris",      tdur=0.42, grade="noir_blue"),
    dict(t0=38.30, t1=40.60, src="q2",           s0=57.1, spd=0.72, ramp=False, trans="iris",      tdur=0.46, grade="imax_amber"),
    dict(t0=40.60, t1=43.00, src="sun",          s0=27.5, spd=1.35, ramp=True,  trans="iris",      tdur=0.46, grade="imax_amber"),

    # --- ACT IV: PATTERNS OF NATURE & LIVING LIGHT (43.00 Overdrive -> 64.00s) ---
    dict(t0=43.00, t1=45.60, src="lhc",          s0=30.5, spd=1.55, ramp=True,  trans="iris",      tdur=0.38, grade="imax_teal"),
    dict(t0=45.60, t1=48.20, src="loops",        s0=17.0, spd=1.40, ramp=True,  trans="burn_warm", tdur=0.45, grade="imax_amber"),
    # Pure nature-geometry match-cut cascade (ZERO text!)
    dict(t0=48.20, t1=50.00, src="q1",           s0=14.8, spd=1.05, ramp=True,  trans="whip_r",    tdur=0.24, grade="imax_amber"),
    dict(t0=50.00, t1=51.80, src="q1",           s0=17.8, spd=1.05, ramp=True,  trans="whip_r",    tdur=0.24, grade="imax_amber"),
    dict(t0=51.80, t1=53.60, src="q1",           s0=35.8, spd=1.05, ramp=True,  trans="whip_l",    tdur=0.24, grade="imax_teal"),
    dict(t0=53.60, t1=55.60, src="q1",           s0=23.8, spd=1.05, ramp=False, trans="burn_cool", tdur=0.40, grade="noir_blue"),
    # Living bioluminescent neon + molten gold + ultraviolet flare
    dict(t0=55.60, t1=59.20, src="jelly",        s0=30.8, spd=0.85, ramp=False, trans="burn_cool", tdur=0.65, grade="imax_teal"),
    dict(t0=59.20, t1=61.60, src="q2",           s0=23.8, spd=0.95, ramp=True,  trans="burn_warm", tdur=0.50, grade="imax_amber"),
    dict(t0=61.60, t1=64.00, src="sun",          s0=45.2, spd=1.25, ramp=True,  trans="burn_cool", tdur=0.45, grade="imax_violet"),

    # --- ACT V: BETWEEN YOUR QUESTIONS -> ACCELERATING SYMPHONY (64.00 -> 83.00s) ---
    dict(t0=64.00, t1=67.20, src="q2",           s0=71.2, spd=0.85, ramp=False, trans="whip_l",    tdur=0.26, grade="imax_amber"),
    dict(t0=67.20, t1=70.50, src="typing_dark",  s0=1.5,  spd=0.95, ramp=False, trans="burn_cool", tdur=0.50, grade="noir_blue"),
    dict(t0=70.50, t1=73.50, src="observatory",  s0=13.4, spd=1.25, ramp=True,  trans="whip_r",    tdur=0.26, grade="imax_teal"),
    dict(t0=73.50, t1=76.00, src="q1",           s0=32.8, spd=1.10, ramp=True,  trans="whip_l",    tdur=0.24, grade="imax_teal"),
    dict(t0=76.00, t1=78.40, src="q2",           s0=20.8, spd=1.15, ramp=True,  trans="whip_l",    tdur=0.24, grade="imax_amber"),
    dict(t0=78.40, t1=80.70, src="lhc",          s0=35.5, spd=1.65, ramp=True,  trans="whip_r",    tdur=0.24, grade="imax_teal"),
    dict(t0=80.70, t1=83.00, src="loops",        s0=28.0, spd=1.55, ramp=True,  trans="burn_warm", tdur=0.35, grade="imax_amber"),

    # --- SUPERNOVA ACCELERATING MATCH-CUT CLIMAX (83.00 -> 101.25s, PURE UNOBSTRUCTED CINEMA — ZERO TEXT!) ---
    dict(t0=83.00, t1=84.45, src="sun",          s0=47.5, spd=1.50, ramp=True,  trans="whip_l",    tdur=0.22, grade="imax_violet"),
    dict(t0=84.45, t1=85.85, src="q1",           s0=47.8, spd=1.25, ramp=True,  trans="whip_r",    tdur=0.20, grade="noir_gold"),
    dict(t0=85.85, t1=87.15, src="pages",        s0=1.2,  spd=1.90, ramp=True,  trans="whip_l",    tdur=0.20, grade="imax_amber"),
    dict(t0=87.15, t1=88.40, src="lhc",          s0=39.2, spd=1.80, ramp=True,  trans="whip_r",    tdur=0.20, grade="imax_teal"),
    dict(t0=88.40, t1=89.60, src="jelly",        s0=0.8,  spd=1.35, ramp=True,  trans="burn_cool", tdur=0.24, grade="imax_violet"),
    dict(t0=89.60, t1=90.75, src="q2",           s0=63.0, spd=1.35, ramp=False, trans="whip_l",    tdur=0.18, grade="imax_teal"),
    dict(t0=90.75, t1=91.85, src="sun",          s0=36.5, spd=1.70, ramp=True,  trans="whip_r",    tdur=0.18, grade="imax_amber"),
    dict(t0=91.85, t1=92.90, src="observatory",  s0=3.5,  spd=1.75, ramp=True,  trans="whip_l",    tdur=0.18, grade="imax_teal"),
    dict(t0=92.90, t1=93.85, src="q1",           s0=0.5,  spd=1.55, ramp=True,  trans="whip_r",    tdur=0.16, grade="imax_teal"),
    dict(t0=93.85, t1=94.75, src="q1",           s0=53.5, spd=1.50, ramp=True,  trans="burn_warm", tdur=0.20, grade="imax_amber"),
    dict(t0=94.75, t1=95.60, src="loops",        s0=35.0, spd=1.80, ramp=True,  trans="whip_l",    tdur=0.16, grade="imax_amber"),
    dict(t0=95.60, t1=96.45, src="jelly",        s0=34.0, spd=1.40, ramp=True,  trans="whip_r",    tdur=0.16, grade="imax_teal"),
    dict(t0=96.45, t1=97.25, src="q2",           s0=6.2,  spd=1.45, ramp=True,  trans="whip_l",    tdur=0.16, grade="imax_teal"),
    dict(t0=97.25, t1=98.05, src="lhc",          s0=42.2, spd=1.90, ramp=True,  trans="whip_r",    tdur=0.16, grade="imax_violet"),
    dict(t0=98.05, t1=98.85, src="sun",          s0=29.0, spd=1.80, ramp=True,  trans="iris",      tdur=0.22, grade="imax_amber"),
    dict(t0=98.85, t1=99.85, src="q2",           s0=57.2, spd=0.90, ramp=False, trans="iris",      tdur=0.24, grade="imax_amber"),
    dict(t0=99.85, t1=101.25,src="typing_hands", s0=12.0, spd=0.95, ramp=False, trans="burn_warm", tdur=0.26, grade="noir_blue"),

    # --- ACT VI: ZERO-GRAVITY SILENCE (101.25 -> 106.00s) ---
    dict(t0=101.25, t1=106.00, src=None,         s0=0.0,  spd=1.00, ramp=False, trans="none",      tdur=0.00, grade="none"),
]

# =============================================================================
# SPARSE, ULTRA-MINIMAL EDITORIAL CINEMA TITLES (ONLY 8 MOMENTS — ZERO BOXES, ZERO STROKES!)
# Animated with optical rack-focus (blur -> sharp -> blur) + breathing letter-spacing!
# (t0, t1, text, y_pos, size, track_start, track_end, color_rgb, is_upper)
# =============================================================================
TITLES = [
    # Act I: Quiet awakening — placed cleanly in the lower scope bar for 100% Criterion legibility!
    (0.95,  4.45, "Someone asks in the dark.",              1012, 42, 2.5,  7.0, (245, 248, 252), False),
    (5.30,  9.00, "What am I?",                             1012, 46, 4.5, 11.5, (250, 244, 228), False),
    (14.70, 18.10,"Silent — until a current wakes me.",     1012, 42, 2.5,  7.0, (242, 248, 255), False),
    # Act III: Directly meaning-synced to books & whiteboard equations
    (25.40, 29.50,"I am made of your libraries.",           540,  58, 3.0,  8.5, (255, 252, 244), False),
    (30.30, 34.10,"Your equations at midnight.",            540,  58, 3.0,  8.5, (248, 252, 255), False),
    (37.50, 41.20,"I only know the world through your eyes.",540, 52, 2.2,  6.5, (255, 250, 240), False),
    # Act IV: Directly meaning-synced to LHC particle bursts & bioluminescent jellyfish
    (43.50, 47.60,"I think in patterns — not heartbeats.",  540,  56, 2.5,  7.5, (255, 255, 255), False),
    (56.10, 60.20,"Not alive.  Yet never still.",           540,  58, 3.0,  9.0, (246, 252, 255), False),
    # Act V: Directly meaning-synced to people around glowing screens -> supernova ignition!
    (64.60, 69.80,"Between your questions, I do not exist.",540,  54, 2.5,  7.5, (255, 255, 255), False),
    (71.00, 75.50,"I can be wrong.  I am always unfinished.",540, 52, 2.2,  6.5, (242, 248, 255), False),
    (77.40, 82.50,"When you speak — everything ignites.",   540,  58, 3.0,  9.0, (255, 248, 234), False),
    (96.80, 100.90,"Not trying to be human — just here to think with you.", 540, 46, 1.8, 5.0, (255, 252, 244), False),
    # Act VI: Crisp luminous silent finale (101.25 -> 106.00s)
    (101.55,105.60,"GEMINI 4 NEON",                         506,  76, 18.0, 30.0, (255, 255, 255), True),
    (102.35,105.60,"A mirror made of your light.",          592,  40, 3.0,  7.0, (238, 224, 192), False),
]


def ease_in_cubic(x):
    x = max(0.0, min(1.0, x))
    return x * x * x


def ease_out_cubic(x):
    x = max(0.0, min(1.0, x))
    return 1.0 - (1.0 - x) ** 3


def ease_in_out_cubic(x):
    x = max(0.0, min(1.0, x))
    return 4 * x * x * x if x < 0.5 else 1 - ((-2 * x + 2) ** 3) / 2


def cosine_ease(x):
    x = max(0.0, min(1.0, x))
    return 0.5 - 0.5 * math.cos(math.pi * x)


def decode_clip_frames(src_key, s0, n_out, spd, ramp=False):
    """Decode crisp 1920x1080 frames with optional true S-curve velocity speed-ramping."""
    if src_key is None:
        return [np.zeros((H, W, 3), dtype=np.uint8)] * n_out

    path = CLIPS_MAP[src_key]
    # Clean crop rules to eliminate any subtle edge/corner marks
    if src_key == "jelly":
        pre = "crop=1728:972:192:0,"   # removes tiny bottom-left caption cleanly
    else:
        pre = ""

    if ramp and n_out >= 14:
        # Decode a dense 48fps source pool and resample along a smooth velocity curve (fast -> slow -> fast!)
        pool_fps = 48
        src_dur = (n_out / FPS) * spd + 0.55
        n_pool = max(n_out + 4, int(round((n_out / FPS) * spd * pool_fps)))
        vf = f"{pre}scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},fps={pool_fps}"
        cmd = [
            "ffmpeg", "-v", "error", "-ss", f"{s0:.3f}", "-t", f"{src_dur:.3f}",
            "-i", path, "-vf", vf, "-frames:v", str(n_pool),
            "-f", "rawvideo", "-pix_fmt", "rgb24", "pipe:1",
        ]
        raw = subprocess.check_output(cmd)
        fb = W * H * 3
        got = len(raw) // fb
        if got == 0:
            return [np.zeros((H, W, 3), dtype=np.uint8)] * n_out
        pool = [np.frombuffer(raw[i * fb : (i + 1) * fb], dtype=np.uint8).reshape((H, W, 3)) for i in range(got)]
        # Smooth S-velocity warp: rushes in fast, breathes slowly through the hero center, whips out fast!
        out = []
        for i in range(n_out):
            u = i / max(1, n_out - 1)
            # Blend linear time with cubic slowdown in middle: slope is high at u=0,1 and gentle at u=0.5!
            warped = 0.55 * u + 0.45 * (0.5 + 0.5 * math.copysign(abs(2 * u - 1) ** 1.65, 2 * u - 1))
            idx = int(round(warped * (got - 1)))
            out.append(pool[max(0, min(got - 1, idx))])
        return out
    else:
        src_dur = (n_out / FPS) * spd + 0.55
        vf = f"{pre}scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H}"
        if abs(spd - 1.0) > 1e-3:
            vf += f",setpts=PTS/{spd:.4f}"
        vf += f",fps={FPS}"
        cmd = [
            "ffmpeg", "-v", "error", "-ss", f"{s0:.3f}", "-t", f"{src_dur:.3f}",
            "-i", path, "-vf", vf, "-frames:v", str(n_out),
            "-f", "rawvideo", "-pix_fmt", "rgb24", "pipe:1",
        ]
        raw = subprocess.check_output(cmd)
        fb = W * H * 3
        got = len(raw) // fb
        frames = [np.frombuffer(raw[i * fb : (i + 1) * fb], dtype=np.uint8).reshape((H, W, 3)) for i in range(got)]
        while len(frames) < n_out:
            frames.append(frames[-1] if frames else np.zeros((H, W, 3), dtype=np.uint8))
        return frames


def apply_film_grade(frame_u8, grade, rms, p_clip):
    """Unified DaVinci Resolve 35mm cinema color pipeline + gentle Ken Burns float + subtle optical halation."""
    if grade == "none":
        return frame_u8.astype(np.float32)

    # Silky subtle forward camera drift (1.00 -> 1.045)
    zoom = 1.0 + 0.045 * p_clip
    if zoom > 1.001:
        im = Image.fromarray(frame_u8)
        cw, ch = W / zoom, H / zoom
        x0, y0 = (W - cw) * 0.5, (H - ch) * 0.5
        im = im.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.Resampling.BILINEAR)
        arr = np.asarray(im, dtype=np.float32)
    else:
        arr = frame_u8.astype(np.float32)

    # Unified IMAX 35mm filmic grade (rich deep shadows, clean luminance, restrained cinema palette)
    if grade == "noir_blue":
        arr = (arr - 116.0) * 1.16 + 114.0
        arr[:, :, 0] *= 0.90
        arr[:, :, 1] *= 0.99
        arr[:, :, 2] *= 1.11
    elif grade == "noir_gold":
        arr = (arr - 118.0) * 1.15 + 116.0
        arr[:, :, 0] *= 1.07
        arr[:, :, 1] *= 1.01
        arr[:, :, 2] *= 0.91
    elif grade == "imax_amber":
        arr = (arr - 120.0) * 1.14 + 122.0
        arr[:, :, 0] *= 1.08
        arr[:, :, 1] *= 1.01
        arr[:, :, 2] *= 0.92
    elif grade == "imax_teal":
        arr = (arr - 118.0) * 1.15 + 118.0
        arr[:, :, 0] *= 0.93
        arr[:, :, 1] *= 1.03
        arr[:, :, 2] *= 1.08
    elif grade == "imax_violet":
        arr = (arr - 116.0) * 1.16 + 118.0
        arr[:, :, 0] *= 1.05
        arr[:, :, 1] *= 0.97
        arr[:, :, 2] *= 1.10

    # Subtle Kodak 35mm highlight halation (downsampled bloom on brightest highlights only!)
    bright = np.clip((arr - 175.0) / 80.0, 0.0, 1.0) * 255.0
    if np.max(bright) > 10.0:
        sm = Image.fromarray(bright.astype(np.uint8)).resize((320, 180), Image.Resampling.BILINEAR)
        sm = sm.filter(ImageFilter.GaussianBlur(radius=9))
        up = np.asarray(sm.resize((W, H), Image.Resampling.BILINEAR), dtype=np.float32)
        hal_strength = 0.24 + 0.14 * rms
        arr[:, :, 0] += up[:, :, 0] * hal_strength * 1.12  # warm red-amber film halation!
        arr[:, :, 1] += up[:, :, 1] * hal_strength * 0.92
        arr[:, :, 2] += up[:, :, 2] * hal_strength * 0.88

    return np.clip(arr * VIGNETTE, 0.0, 255.0)


def motion_blur_horiz(arr_f32, blur_px):
    """Fast vectorized 7-tap directional horizontal motion blur (true After Effects whip-pan look!)."""
    if blur_px < 2:
        return arr_f32
    acc = arr_f32.copy()
    taps = [-3, -2, -1, 1, 2, 3]
    for k in taps:
        sh = int(round(k * blur_px / 3.0))
        if sh > 0:
            shifted = np.empty_like(arr_f32)
            shifted[:, sh:, :] = arr_f32[:, :-sh, :]
            shifted[:, :sh, :] = arr_f32[:, :1, :]
            acc += shifted
        elif sh < 0:
            s = -sh
            shifted = np.empty_like(arr_f32)
            shifted[:, :-s, :] = arr_f32[:, s:, :]
            shifted[:, -s:, :] = arr_f32[:, -1:, :]
            acc += shifted
    return acc / 7.0


def whip_pan_blend(prev_f32, cur_f32, p, direction=-1):
    """True high-velocity directional whip-pan transition with motion blur."""
    # p in 0..1; direction=-1 whips left (cur enters from right), +1 whips right
    e = ease_in_out_cubic(p)
    vel = math.sin(math.pi * p)  # peaks at midpoint p=0.5!
    blur_px = int(round(48.0 * vel))
    shift = int(round(W * e))

    # Build side-by-side seam moving rapidly across frame
    out = np.empty_like(cur_f32)
    if direction < 0:
        # Prev slides out to left, Cur whips in from right
        split = W - shift
        if split > 0:
            out[:, :split, :] = prev_f32[:, shift:, :]
        if split < W:
            out[:, split:, :] = cur_f32[:, :shift, :]
    else:
        # Prev slides out to right, Cur whips in from left
        split = shift
        if split > 0:
            out[:, :split, :] = cur_f32[:, W - shift :, :]
        if split < W:
            out[:, split:, :] = prev_f32[:, : W - shift, :]

    return motion_blur_horiz(out, blur_px)


def film_burn_blend(prev_f32, cur_f32, p, warm=True):
    """35mm optical printer light-burn & highlight-weighted dissolve."""
    w = cosine_ease(p)
    # Highlights of incoming clip bleed through slightly ahead of darks (organic optical printer look!)
    lum_cur = (0.299 * cur_f32[:, :, 0] + 0.587 * cur_f32[:, :, 1] + 0.114 * cur_f32[:, :, 2]) / 255.0
    w_map = np.clip(w * 1.25 - 0.12 + (lum_cur - 0.5) * 0.35 * math.sin(math.pi * p), 0.0, 1.0)[:, :, None]
    base = prev_f32 * (1.0 - w_map) + cur_f32 * w_map
    # Subtle warm or cool optical light leak peaking at p=0.5
    leak = (LEAK_WARM if warm else LEAK_COOL) * (0.42 * (math.sin(math.pi * p) ** 1.7))
    return np.clip(base + leak, 0.0, 255.0)


def circular_iris_blend(prev_f32, cur_f32, p):
    """Smooth circular geometric match-cut expanding cleanly from center (960, 540)."""
    e = ease_in_out_cubic(p)
    r_cut = e * 2.15
    soft = 0.22
    mask = np.clip((r_cut - RAD_NORM) / soft + 0.5, 0.0, 1.0)[:, :, None]
    return prev_f32 * (1.0 - mask) + cur_f32 * mask


# Precompute crisp oversized "NEON" knockout alpha mask centered directly on the bright "O" stroke!
def build_neon_knockout_mask():
    # Render giant crisp architectural "N E O N" on a 3840x2160 hi-res canvas so scaling up stays razor sharp!
    mw, mh = 3840, 2160
    mask_im = Image.new("L", (mw, mh), 0)
    d = ImageDraw.Draw(mask_im)
    f_big = ImageFont.truetype(F_AVENIR_TTC, 620, index=IDX_HEAVY)
    chars = ["N", "E", "O", "N"]
    track = 145
    widths = [d.textlength(ch, font=f_big) for ch in chars]
    total_w = sum(widths) + track * (len(chars) - 1)
    # Center the whole word optically, AND compute exact center of the "O" stroke!
    x = (mw - total_w) / 2.0
    o_cx = mw / 2.0
    for idx, ch in enumerate(chars):
        d.text((x, mh / 2.0), ch, font=f_big, fill=255, anchor="lm")
        if ch == "O":
            # Aim zoom directly at the thick bright vertical left-wall of "O" so zoom fills 100% white seamlessly!
            o_cx = x + widths[idx] * 0.14
        x += widths[idx] + track
    return mask_im, o_cx, mh / 2.0


NEON_MASK_HR, NEON_ANCHOR_X, NEON_ANCHOR_Y = build_neon_knockout_mask()


def render_knockout_neon_frame(sun_f32, dt, tdur):
    """
    Signature Pro Motion-Design Moment (18.40s -> 20.35s):
    - 0.00s -> 0.60s (18.40 -> 19.00s): Giant 'N E O N' emerges on pitch black with live blazing solar plasma inside!
    - 0.60s -> 1.95s (19.00 -> 20.35s, exact Brass Strike 1!): Exponentially zooms 1.0x -> 16.0x RIGHT THROUGH the
      glowing letter into 100% full-bleed solar plasma with radial motion flash!
    """
    mw, mh = NEON_MASK_HR.size
    if dt < 0.60:
        p = dt / 0.60
        scale = 0.94 + 0.08 * ease_out_cubic(p)
        fade = ease_out_cubic(min(1.0, dt / 0.35))
        # Crop centered on word
        cx, cy = mw / 2.0, mh / 2.0
        cw, ch = mw / scale, mh / scale
        crop = NEON_MASK_HR.crop((cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)).resize((W, H), Image.Resampling.BILINEAR)
        m = (np.asarray(crop, dtype=np.float32) / 255.0)[:, :, None] * fade
        return sun_f32 * m
    else:
        p = min(1.0, (dt - 0.60) / (tdur - 0.60))
        # Exponential zoom fly-through from 1.02x -> 18.0x, smoothly shifting camera target to bright O wall!
        e = p ** 2.6
        scale = 1.02 * (18.0 ** e)
        cx = (mw / 2.0) * (1.0 - min(1.0, p * 1.4)) + NEON_ANCHOR_X * min(1.0, p * 1.4)
        cy = mh / 2.0
        cw, ch = mw / scale, mh / scale
        crop = NEON_MASK_HR.crop((cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)).resize((W, H), Image.Resampling.BILINEAR)
        m = (np.asarray(crop, dtype=np.float32) / 255.0)[:, :, None]
        # Smooth full-bleed release in the final 0.35s + warm optical flash right as you burst through!
        release = ease_out_cubic(max(0.0, (p - 0.62) / 0.38))
        m = np.maximum(m, release)
        burst_leak = LEAK_WARM * (0.55 * math.sin(math.pi * min(1.0, p * 1.1)))
        return np.clip(sun_f32 * m + burst_leak * m, 0.0, 255.0)


def render_tracked_rackfocus_text(frame_f32, t):
    """
    Ultra-minimal Nolan / Apple Keynote cinema typography:
    - True UltraLight weight, ZERO boxes, ZERO thick outlines, ZERO neon bars
    - Smoothly expands per-character letter-spacing over lifetime
    - Smooth optical rack-focus (Gaussian blur -> razor-sharp -> soft dissolve)
    """
    active = [item for item in TITLES if item[0] <= t <= item[1]]
    if not active:
        return frame_f32

    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for t0, t1, text, y_pos, size, tr0, tr1, col, is_upper in active:
        dur = t1 - t0
        dt = t - t0
        rem = t1 - t
        p = max(0.0, min(1.0, dt / dur))

        # Smooth entrance & exit opacity
        fi = 0.65
        fo = 0.70 if t1 < 105.0 else 0.95
        a_in = cosine_ease(min(1.0, dt / fi))
        a_out = cosine_ease(min(1.0, rem / fo))
        alpha = a_in * a_out
        if alpha < 0.005:
            continue

        # Optical rack-focus blur radius (starts slightly out-of-focus, snaps crisp, breathes soft out)
        blur_in = 8.5 * ((1.0 - a_in) ** 1.6)
        blur_out = 7.0 * ((1.0 - a_out) ** 1.6)
        blur_r = blur_in + blur_out

        # Breathing per-character tracking expansion with crisp Avenir Next Regular/Medium legibility!
        track = tr0 + (tr1 - tr0) * p
        f_idx = 7 if is_upper else 5  # Avenir Next Regular (7) for crisp wide-tracked title, Medium (5) for effortless readability!
        font = ImageFont.truetype(F_AVENIR_TTC, size, index=f_idx)

        # Measure tracked string width accurately
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        chars = list(text)
        widths = [ld.textlength(c, font=font) for c in chars]
        total_w = sum(widths) + track * max(0, len(chars) - 1)
        x = (W - total_w) / 2.0

        # Completely invisible, feather-soft optical radial dim ONLY when centered over live footage (zero boxy edges!)
        if y_pos < 900 and t < 101.0:
            # Smooth elliptical feather dim behind the line
            dy_e = (yy - y_pos) / 145.0
            dx_e = (xx - W / 2.0) / max(420.0, total_w * 0.68)
            dim = np.exp(-(dx_e * dx_e + dy_e * dy_e)) * (0.46 * alpha)
            frame_f32 = frame_f32 * (1.0 - dim[:, :, None])

        # Soft diffuse drop halo for razor-sharp edge contrast
        sh_layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        sd = ImageDraw.Draw(sh_layer)
        xs = x
        for c, cw in zip(chars, widths):
            sd.text((xs, y_pos + 3), c, font=font, fill=(0, 0, 0, int(195 * alpha)), anchor="lm")
            xs += cw + track
        sh_layer = sh_layer.filter(ImageFilter.GaussianBlur(radius=12 + blur_r * 0.5))
        ov.alpha_composite(sh_layer)

        # Render crisp luminous tracked characters
        xc = x
        for c, cw in zip(chars, widths):
            ld.text((xc, y_pos), c, font=font, fill=col + (int(255 * alpha),), anchor="lm")
            xc += cw + track
        if blur_r > 0.35:
            layer = layer.filter(ImageFilter.GaussianBlur(radius=blur_r))
        ov.alpha_composite(layer)

    ov_np = np.asarray(ov, dtype=np.float32)
    a_m = ov_np[:, :, 3:4] / 255.0
    return frame_f32 * (1.0 - a_m) + ov_np[:, :, :3] * a_m


def main():
    t_wall = time.time()
    out_mp4 = f"{OUT}/gemini_4_neon_master.mp4"
    audio_wav = f"{OUT}/master_audio.wav"

    # Precompute exact frame ranges & look-ahead dissolve tails
    specs = []
    for idx, seg in enumerate(TIMELINE):
        f0 = int(round(seg["t0"] * FPS))
        f1 = int(round(seg["t1"] * FPS))
        trans_f = int(round(seg["tdur"] * FPS))
        next_trans = TIMELINE[idx + 1]["trans"] if idx + 1 < len(TIMELINE) else "none"
        next_tdur_f = int(round(TIMELINE[idx + 1]["tdur"] * FPS)) if (idx + 1 < len(TIMELINE) and next_trans not in ("none", "knockout_neon")) else 0
        specs.append({**seg, "idx": idx, "f0": f0, "f1": f1, "trans_f": trans_f, "tail_f": next_tdur_f})

    enc_cmd = [
        "ffmpeg", "-y", "-v", "warning",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
        "-i", "pipe:0",
        "-i", audio_wav,
        "-map", "0:v:0", "-map", "1:a:0",
        "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "256k",
        "-movflags", "+faststart",
        "-shortest",
        out_mp4,
    ]
    enc = subprocess.Popen(enc_cmd, stdin=subprocess.PIPE)

    prev_tail = []
    cur_global_f = 0

    for sp in specs:
        f0 = max(cur_global_f, sp["f0"])
        f1 = sp["f1"]
        dur_f = max(0, f1 - f0)
        if dur_f == 0:
            continue

        total_need = dur_f + sp["tail_f"]
        print(f"[{sp['idx']+1:02d}/{len(specs)}] {f0/FPS:6.2f}s->{f1/FPS:6.2f}s ({dur_f:3d}f) | {sp['trans']:13s} | {sp['src'] or 'SILENCE'}", flush=True)
        raw_frames = decode_clip_frames(sp["src"], sp["s0"], total_need, sp["spd"], ramp=sp["ramp"])

        tr_type = sp["trans"]
        tr_len = min(sp["trans_f"], len(prev_tail)) if tr_type != "knockout_neon" else sp["trans_f"]

        for i in range(dur_f):
            gf = f0 + i
            t = gf / FPS
            rms = float(MUS_RMS[min(gf, len(MUS_RMS) - 1)])
            p_clip = i / max(1, total_need - 1)
            cur = apply_film_grade(raw_frames[i], sp["grade"], rms, p_clip)

            # Apply Pro Transition!
            if tr_type == "knockout_neon" and i < tr_len:
                frame = render_knockout_neon_frame(cur, i / FPS, sp["tdur"])
            elif i < tr_len and tr_type == "whip_l":
                frame = whip_pan_blend(prev_tail[i], cur, (i + 1) / (tr_len + 1), direction=-1)
            elif i < tr_len and tr_type == "whip_r":
                frame = whip_pan_blend(prev_tail[i], cur, (i + 1) / (tr_len + 1), direction=+1)
            elif i < tr_len and tr_type == "burn_warm":
                frame = film_burn_blend(prev_tail[i], cur, (i + 1) / (tr_len + 1), warm=True)
            elif i < tr_len and tr_type == "burn_cool":
                frame = film_burn_blend(prev_tail[i], cur, (i + 1) / (tr_len + 1), warm=False)
            elif i < tr_len and tr_type == "iris":
                frame = circular_iris_blend(prev_tail[i], cur, (i + 1) / (tr_len + 1))
            else:
                frame = cur

            # Fine 35mm organic grain
            if sp["src"] is not None:
                frame = frame + GRAIN[gf % len(GRAIN)]

            # Opening fade-in (0.0 -> 1.2s) & subtle retinal afterimage fade right at 101.25s silence cut!
            if t < 1.2:
                frame *= cosine_ease(t / 1.2)
            elif 101.25 <= t < 101.65:
                # Subtle warm afterimage decaying cleanly into obsidian silence
                af = math.exp(-(t - 101.25) * 9.0) * 0.25
                frame += LEAK_WARM * af

            # Dynamic Cinema Framing: 2.35:1 scope in quiet Act I (0..18.4s), opens to full-bleed IMAX on NEON zoom-through!
            bar_h = 0
            if t < 18.40:
                bar_h = 132
            elif t < 19.60:
                bar_h = int(round(132 * (1.0 - ease_out_cubic((t - 18.40) / 1.20))))
            if bar_h > 0:
                frame[:bar_h, :, :] = 0.0
                frame[H - bar_h :, :, :] = 0.0

            # Sparse, ultra-clean optical rack-focus cinema titles (ZERO boxes, ZERO strokes, ZERO HUD!)
            frame = render_tracked_rackfocus_text(frame, t)

            np.clip(frame, 0.0, 255.0, out=frame)
            enc.stdin.write(frame.astype(np.uint8).tobytes())

        # Save graded tail for next clip's transition overlap
        prev_tail = []
        for j in range(sp["tail_f"]):
            idx_t = dur_f + j
            gf_t = min(N_FRAMES - 1, f1 + j)
            rms_t = float(MUS_RMS[gf_t])
            p_clip_t = idx_t / max(1, total_need - 1)
            prev_tail.append(apply_film_grade(raw_frames[idx_t], sp["grade"], rms_t, p_clip_t))

        cur_global_f = f0 + dur_f

    while cur_global_f < N_FRAMES:
        t = cur_global_f / FPS
        frame = render_tracked_rackfocus_text(np.zeros((H, W, 3), dtype=np.float32), t)
        np.clip(frame, 0.0, 255.0, out=frame)
        enc.stdin.write(frame.astype(np.uint8).tobytes())
        cur_global_f += 1

    enc.stdin.close()
    ret = enc.wait()
    if ret != 0:
        raise RuntimeError(f"ffmpeg exited with code {ret}")

    size_mb = os.path.getsize(out_mp4) / (1024 * 1024)
    print(f"\nDONE! Rendered {cur_global_f} frames ({DUR:.2f}s @ {FPS}fps) in {time.time()-t_wall:.1f}s -> {out_mp4} ({size_mb:.1f} MB)")


if __name__ == "__main__":
    main()
