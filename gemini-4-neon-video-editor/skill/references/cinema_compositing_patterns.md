# Cinematic Compositing, Photochemical Color & Sound Patterns

Battle-tested Python (`numpy`, `pillow`, `scipy`, `ffmpeg`) patterns uniting
**Kodak 2383 / Steve Yedlin film science**, **Nolan / Zimmer psychoacoustic
sound design**, **Gemini 4 Neon**, **Notes on Humanity**, and **The Last Time**.

---

## 1. Crisp Video Decoding & True 48fps S-Curve Velocity Speed-Ramping

### Standard High-Detail Decode (Lanczos + Luminance Micro-Detail)
```python
def decode_clip_rgb(src_path, src_start, n_frames, speed, w=1920, h=1080, fps=24, pre_crop=""):
    src_dur = (n_frames / fps) * speed + 0.9
    vf = (
        f"{pre_crop}scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,"
        f"crop={w}:{h},unsharp=5:5:0.45:5:5:0.0"
    )
    if abs(speed - 1.0) > 1e-3:
        vf += f",setpts=PTS/{speed:.4f}"
    vf += f",fps={fps}"
    cmd = [
        "ffmpeg", "-v", "error",
        "-ss", f"{src_start:.3f}", "-t", f"{src_dur:.3f}", "-i", src_path,
        "-vf", vf, "-frames:v", str(n_frames),
        "-f", "rawvideo", "-pix_fmt", "rgb24", "pipe:1",
    ]
    raw = subprocess.check_output(cmd)
    fb = w * h * 3
    got = len(raw) // fb
    frames = [np.frombuffer(raw[i * fb:(i + 1) * fb], dtype=np.uint8).reshape((h, w, 3)) for i in range(got)]
    while len(frames) < n_frames:
        frames.append(frames[-1] if frames else np.zeros((h, w, 3), dtype=np.uint8))
    return frames
```

### True 48fps S-Curve Velocity Speed-Ramp (Mode B — *Gemini 4 Neon*)
Decodes a dense `48 fps` frame pool and resamples along a cubic velocity curve
(fast entry → slow breathing hero center → fast exit):

```python
def decode_speed_ramp(src_path, src_start, n_out, spd, w=1920, h=1080, fps=24, pool_fps=48):
    src_dur = (n_out / fps) * spd + 0.55
    n_pool = max(n_out + 4, int(round((n_out / fps) * spd * pool_fps)))
    vf = (
        f"scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,"
        f"crop={w}:{h},unsharp=5:5:0.42:5:5:0.0,fps={pool_fps}"
    )
    cmd = [
        "ffmpeg", "-v", "error", "-ss", f"{src_start:.3f}", "-t", f"{src_dur:.3f}",
        "-i", src_path, "-vf", vf, "-frames:v", str(n_pool),
        "-f", "rawvideo", "-pix_fmt", "rgb24", "pipe:1",
    ]
    raw = subprocess.check_output(cmd)
    fb = w * h * 3
    got = len(raw) // fb
    pool = [np.frombuffer(raw[i * fb:(i + 1) * fb], dtype=np.uint8).reshape((h, w, 3)) for i in range(got)]
    out = []
    for i in range(n_out):
        u = i / max(1, n_out - 1)
        warped = 0.55 * u + 0.45 * (0.5 + 0.5 * math.copysign(abs(2 * u - 1) ** 1.65, 2 * u - 1))
        idx = int(round(warped * (got - 1)))
        out.append(pool[max(0, min(got - 1, idx))])
    return out
```

---

## 2. Shot Matching + True Kodak 2383 Photochemical Print Pipeline

### Step A: Per-Clip Exposure, Contrast & White-Balance Harmonization
```python
def compute_clip_stats(frames):
    sample = np.stack(
        [f[::8, ::8].astype(np.float32) for f in frames[::max(1, len(frames) // 6)]],
        axis=0,
    )
    rgb_mean = sample.mean(axis=(0, 1, 2))
    luma = 0.299 * sample[:, :, :, 0] + 0.587 * sample[:, :, :, 1] + 0.114 * sample[:, :, :, 2]
    return rgb_mean, float(luma.mean()), float(luma.std()) + 1e-5


def harmonize_clip_frame(arr, clip_stats, target_luma=116.0):
    rgb_mean, l_mean, l_std = clip_stats
    avg_c = float(rgb_mean.mean()) + 1e-5
    wb_corr = np.clip(avg_c / (rgb_mean + 1e-5), 0.86, 1.16)
    arr = arr * (1.0 + 0.42 * (wb_corr - 1.0))[None, None, :]
    exp_shift = np.clip((target_luma - l_mean) * 0.35, -18.0, 18.0)
    contrast_scale = np.clip(1.0 + (50.0 / l_std - 1.0) * 0.25, 0.94, 1.14)
    return (arr - l_mean) * contrast_scale + l_mean + exp_shift
```

### Step B: Photochemical Toe/Shoulder Roll-Off, Lum-vs-Sat & Cool/Warm Print Crossover
Models real Kodak 2383 emulsion physics: smooth asymptotic highlight shoulder
(no harsh digital clipping), creamy desaturated highs, subtly cool shadow toe,
and rich protected midtones:

```python
def apply_kodak_2383_print(arr_f32, warm_highlights=0.05, cool_shadows=0.04, contrast=1.10):
    """Apply smooth H&D film shoulder/toe + luminance-vs-saturation compression."""
    x = np.clip(arr_f32 / 255.0, 0.0, 1.0)

    # 1. Smooth sigmoidal H&D toe & highlight shoulder roll-off (asymptotic soft clip!)
    mid = 0.48
    x_c = np.tanh((x - mid) * (2.15 * contrast)) / math.tanh(0.52 * 2.15 * contrast)
    x = np.clip(mid + 0.50 * x_c, 0.0, 1.0)

    # 2. Luminance-vs-Saturation curve (desaturate extreme shadow toe & bright highlight shoulder)
    y = (0.299 * x[:, :, 0] + 0.587 * x[:, :, 1] + 0.114 * x[:, :, 2])[:, :, None]
    sat_scale = 1.0 - 0.32 * (y ** 3.0) - 0.28 * ((1.0 - y) ** 3.2)
    x = y + (x - y) * sat_scale

    # 3. Subtle 2383 print split-toning crossover (warm creamy highlights, cool slate toe)
    hi = y ** 1.4
    sh = (1.0 - y) ** 1.8
    x[:, :, 0] += hi[:, :, 0] * warm_highlights - sh[:, :, 0] * (cool_shadows * 0.35)
    x[:, :, 1] += hi[:, :, 0] * (warm_highlights * 0.45)
    x[:, :, 2] += sh[:, :, 0] * cool_shadows - hi[:, :, 0] * (warm_highlights * 0.45)

    return np.clip(x * 255.0, 0.0, 255.0)
```

### Step C: Physical 35mm Halation (Optional RMS Breathing) + Density-Modulated Grain
```python
def apply_physical_halation(arr, rms=0.0, base_strength=0.20, rms_gain=0.14, warm=0.5, threshold=178.0):
    h, w = arr.shape[:2]
    q = arr[::4, ::4]
    q_luma = 0.299 * q[:, :, 0] + 0.587 * q[:, :, 1] + 0.114 * q[:, :, 2]
    spec = np.clip((q_luma - threshold) / (255.0 - threshold), 0.0, 1.0)[:, :, None] * q
    spec[:, :, 0] *= (1.04 + 0.20 * warm)
    spec[:, :, 1] *= (0.96 + 0.02 * warm)
    spec[:, :, 2] *= (0.94 - 0.30 * warm)
    bloom_im = Image.fromarray(np.clip(spec, 0, 255).astype(np.uint8)).filter(
        ImageFilter.GaussianBlur(radius=7)
    )
    bloom = np.asarray(bloom_im.resize((w, h), Image.Resampling.BILINEAR), dtype=np.float32)
    return np.clip(arr + bloom * (base_strength + rms_gain * rms), 0.0, 255.0)


def apply_density_grain(arr_f32, grain_sheet):
    """Organic silver-halide grain: silent in pure blacks & blown whites, rich in midtones."""
    y = np.clip((0.299 * arr_f32[:, :, 0] + 0.587 * arr_f32[:, :, 1] + 0.114 * arr_f32[:, :, 2]) / 255.0, 0.0, 1.0)
    weight = (np.sqrt(y + 1e-4) * (1.0 - y * y) * 1.45)[:, :, None]
    return np.clip(arr_f32 + grain_sheet * weight, 0.0, 255.0)
```

> **Continuity Rule:** Pre-grade transition tail frames using their **future
> timeline timestamps** (`t_fut = (f0 + dur_f + j) / fps`) and future `rms`
> indices so color curves and halation remain 100% seamless across every seam.

---

## 3. Pro Optical & Kinetic Transitions

### A. 35mm Optical Luma-Weighted Double-Exposure Dissolve (Mode A Default)
```python
def luma_double_exposure_merge(prev_f, cur_f, w, fade_to_black=False):
    we = 0.5 - 0.5 * math.cos(math.pi * max(0.0, min(1.0, w)))
    if fade_to_black:
        return prev_f * (1.0 - we)
    l_prev = (0.299 * prev_f[:, :, 0] + 0.587 * prev_f[:, :, 1] + 0.114 * prev_f[:, :, 2]) / 255.0
    l_cur = (0.299 * cur_f[:, :, 0] + 0.587 * cur_f[:, :, 1] + 0.114 * cur_f[:, :, 2]) / 255.0
    mid_bell = math.sin(math.pi * w)
    w_map = np.clip(we + (l_cur - l_prev) * 0.26 * mid_bell, 0.0, 1.0)[:, :, None]
    merged = prev_f * (1.0 - w_map) + cur_f * w_map
    if mid_bell > 0.05:
        kiss = (mid_bell ** 1.8) * 9.0
        merged[:, :, 0] += kiss * 1.12
        merged[:, :, 1] += kiss * 0.72
        merged[:, :, 2] += kiss * 0.28
    return np.clip(merged, 0.0, 255.0)
```

### B. 35mm Film-Burn Light Leak, Circular Iris & 7-Tap Whip-Pan (Mode B — *Neon*)
```python
# Precompute:
# LEAK_WARM = exp(-(((hx - 0.82)/0.38)^2 + ((hy - 0.35)/0.55)^2)) * [255, 165, 75]
# LEAK_COOL = exp(-(((hx - 0.18)/0.42)^2 + ((hy - 0.60)/0.55)^2)) * [95, 210, 255]
# RAD_NORM  = sqrt((nx * (W / H))^2 + ny^2)

def film_burn_blend(prev_f32, cur_f32, p, leak_mask):
    w = 0.5 - 0.5 * math.cos(math.pi * p)
    lum_cur = (0.299 * cur_f32[:, :, 0] + 0.587 * cur_f32[:, :, 1] + 0.114 * cur_f32[:, :, 2]) / 255.0
    w_map = np.clip(w * 1.25 - 0.12 + (lum_cur - 0.5) * 0.35 * math.sin(math.pi * p), 0.0, 1.0)[:, :, None]
    base = prev_f32 * (1.0 - w_map) + cur_f32 * w_map
    return np.clip(base + leak_mask * (0.42 * (math.sin(math.pi * p) ** 1.7)), 0.0, 255.0)


def circular_iris_blend(prev_f32, cur_f32, p, rad_norm):
    e = 4 * p * p * p if p < 0.5 else 1 - ((-2 * p + 2) ** 3) / 2
    mask = np.clip((e * 2.15 - rad_norm) / 0.22 + 0.5, 0.0, 1.0)[:, :, None]
    return prev_f32 * (1.0 - mask) + cur_f32 * mask


def motion_blur_horiz(arr_f32, blur_px):
    if blur_px < 2:
        return arr_f32
    acc = arr_f32.copy()
    for k in (-3, -2, -1, 1, 2, 3):
        sh = int(round(k * blur_px / 3.0))
        shifted = np.empty_like(arr_f32)
        if sh > 0:
            shifted[:, sh:, :] = arr_f32[:, :-sh, :]
            shifted[:, :sh, :] = arr_f32[:, :1, :]
        elif sh < 0:
            s = -sh
            shifted[:, :-s, :] = arr_f32[:, s:, :]
            shifted[:, -s:, :] = arr_f32[:, -1:, :]
        else:
            shifted[:] = arr_f32
        acc += shifted
    return acc / 7.0
```

### C. Signature Knockout Title Fly-Through & Dynamic IMAX Reveal (Mode B)
1. Render heavy letterforms onto a `3840x2160` grayscale (`"L"`) canvas and
   record a bright-stroke anchor `(anchor_x, anchor_y)` (e.g., left vertical
   wall of `"O"`).
2. Multiply live hero video (`cur_f32`) by the scaled mask `m`: hold `0.60s`
   at `0.94x -> 1.02x`, then exponentially zoom `scale = 1.02 * (18.0 ** (p ** 2.6))`
   steering `(cx, cy)` onto `(anchor_x, anchor_y)` and releasing smoothly to
   `1.0` with a warm optical flash.
3. Pair with dynamic scope expansion (`bar_h = 132 -> 0` eased out over `1.2s`)
   so Act I's intimate `2.35:1` frame opens into full-bleed `16:9` IMAX.

---

## 4. Zero-Vibration Premium Cinema Typography (Pillow, 2x Supersampled)

**Strict Anti-Vibration Rule:** Never re-draw text frame-by-frame with shifting
per-character tracking (`tr0 -> tr1`) in Pillow—`ImageDraw.text()` snaps glyphs
to integer pixels, producing visible letter jitter/vibration. Always pre-render
each text card **once** onto a **2x-supersampled canvas (`3840px` wide)** with
fixed tracking/kerning and downsample via `Image.Resampling.LANCZOS` to `1920px`,
then animate **only smooth cosine opacity (`0 -> 1 -> 0`)**.

- **When Explanation Is Needed (Visual Essays / Perspective Films):** Space
  `10–16` concise 1- or 2-line editorial cards across the acts (breaking longer
  lines into two balanced centered lines so horizontal width stays `<= 1560px`,
  giving `>= 180px` breathing room per side) while leaving peak orchestral
  climaxes completely text-free.
- **When Mood Alone Speaks:** Use zero text, a quiet closing title only, or
  `3–5` sparse lines.

1. **Poetic Editorial Serif (Mode A — *Humanity* / *The Last Time* / *Because It Ends*):**
   - 2x-supersampled `Georgia Italic` (`38–42px` effective size, auto-shrunk if
     any line exceeds `1560px`), warm ivory `(252, 248, 240)` + 2x soft Gaussian
     dark halo (`radius=20` at 2x) over an edge-less bottom gradient feather
     (`y = 730..1080`, max darkening `0.54 * alpha`).
   - Closing breath: warm-gold italic line + `1px` gold hairline rule +
     fixed wide-tracked `Avenir Next Medium` (`19–20px`) film signature.
2. **Architectural Clean Sans (Mode B — *Neon* / Machine Vantage):**
   - 2x-supersampled `Avenir Next Medium` (`26–36px` effective size) with
     **fixed, static letter-spacing** (`5.5–7.0px` effective, NEVER animated
     per frame) + soft dark optical halo (`radius=18` at 2x), backed by an
     invisible elliptical radial dim (`exp(-(dx_e^2 + dy_e^2)) * 0.36 * alpha`)
     when placed over upper/center picture—smooth cosine opacity fade only.

---

## 5. Psychoacoustic Sound Design Patterns (Nolan · Zimmer · Walker)

### A. Pre-Lap J-Cuts, L-Cuts & Frequency-Carved Diegetic Extraction
- Start incoming scene ambience or swell `1.2s–1.8s` **before** the visual cut
  (pre-lap) and trail outgoing ambience `1.2s–1.8s` **past** the cut (L-cut).
- Extract real clip audio (`ffmpeg -vn -ac 2 -ar 48000`) and carve clean lanes
  with Butterworth filters (`scipy.signal.butter` + `filtfilt`):
  - Warm low-end rumble (rocket, surf, thunder): `lowpass(sig, 290)` @ `0.05` RMS
  - Upper texture / chorus shimmer / air: `bandpass(sig, 320, 2800)` @ `0.025` RMS

### B. Invisible Cinema Sub-Bass Arrival & Dynamic Silence Cut
```python
def synth_warm_sub(sr=48000, dur=2.6, f0=68.0, f1=30.0, amp=0.18):
    t = np.linspace(0, dur, int(dur * sr), endpoint=False)
    freq = f1 + (f0 - f1) * np.exp(-t * 2.4)
    phase = 2 * np.pi * np.cumsum(freq) / sr
    env = (1.0 - np.exp(-t * 22.0)) * np.exp(-t * 1.15)
    sig = np.sin(phase) * env * amp
    return np.stack([sig, sig], axis=1)


def apply_dynamic_silence_dip(mix, sr, t_start, t_end, floor=0.02, ramp_s=0.06):
    """Strip audio floor cleanly right before a pivotal impact or climax reveal."""
    i0, i1 = int(t_start * sr), int(t_end * sr)
    r = max(1, int(ramp_s * sr))
    env = np.ones(len(mix), dtype=np.float64)
    env[i0:i1] = floor
    if i0 - r >= 0:
        env[i0 - r : i0] = np.linspace(1.0, floor, r)
    if i1 + r <= len(mix):
        env[i1 : i1 + r] = np.linspace(floor, 1.0, r)
    return mix * env[:, None]
```

### C. Shepard Tone Infinite Tension Riser (*Dunkirk* / *Dark Knight* Technique)
```python
def synth_shepard_riser(sr=48000, dur=12.0, base_hz=55.0, rate_oct_per_s=0.12, amp=0.06):
    """Subtle octave-fading rising Shepard tone tucked beneath accelerating cuts."""
    n = int(round(dur * sr))
    t = np.linspace(0.0, dur, n, endpoint=False)
    sig = np.zeros(n, dtype=np.float64)
    n_oct = 6
    for k in range(n_oct):
        # Phase position in octave space wraps smoothly from 0 -> n_oct
        oct_pos = (k + t * rate_oct_per_s) % n_oct
        freq = base_hz * (2.0 ** oct_pos)
        # Bell-shaped spectral window fades top octave out & bottom octave in seamlessly!
        bell = np.exp(-0.5 * ((oct_pos - n_oct * 0.5) / (n_oct * 0.22)) ** 2)
        phase = 2.0 * np.pi * np.cumsum(freq) / sr
        sig += np.sin(phase) * bell
    sig = sig / (np.max(np.abs(sig)) + 1e-9) * amp
    # Slow fade-in and crisp release on climax cut
    env = np.clip(t / 2.5, 0.0, 1.0) * np.clip((dur - t) / 0.15, 0.0, 1.0)
    out = sig * env
    return np.stack([out, out], axis=1)
```

---

## 6. Archival FFmpeg Pipe

```python
enc_cmd = [
    "ffmpeg", "-y", "-v", "warning",
    "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1920x1080", "-r", "24",
    "-i", "pipe:0",
    "-i", audio_wav,
    "-map", "0:v:0", "-map", "1:a:0",
    "-c:v", "libx264", "-preset", "medium", "-crf", "15", "-pix_fmt", "yuv420p",
    "-c:a", "aac", "-b:a", "256k",
    "-movflags", "+faststart",
    "-shortest",
    out_mp4,
]
```
