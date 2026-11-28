# Gemini 4 Neon — Top-1% Cinematic Video Editing Skill & Pipelines

An end-to-end **feature-film video editing skill** and pure-Python compositing/audio pipeline built with **Gemini 4 Neon** (using `ffmpeg`, `numpy`, `scipy`, and `Pillow` — zero NLE GUI required).

Designed around Academy Award-caliber film editing craft (**Walter Murch**, **Christopher Nolan / Lee Smith / Jennifer Lame**, **Joe Walker**, **Margaret Sixel**, **Terrence Malick**, and **Steve Yedlin / Kodak 2383** photochemical color science):

- **100% living video only** — zero static photos, zero PowerPoint-style slides.
- **Single-film visual cohesion** — automated uninterrupted shot detection (zero hidden source cuts), per-clip exposure/contrast/white-balance harmonization, continuous time-of-day color curves, and 35mm optical luma-weighted double-exposure dissolves.
- **Music-driven, tempo-matched editing** — spectral-flux onset & RMS analysis (`analyze_audio.py`) maps slow breaths, swells, beat onsets, and climaxes first so clip choice, shot length, playback speed (`0.55x` slow-mo → `48 fps` S-curve speed-ramps), and transitions lock directly to the score.
- **Photochemical Kodak 2383 film science** — sigmoidal H&D toe/shoulder highlight roll-off, luminance-vs-saturation compression, 24fps RMS-reactive physical red-amber halation, and density-modulated organic 35mm grain (`sqrt(Y) * (1 - Y^2)`).
- **Feature-film sonic architecture** — `1–2s` pre-lap J-cuts, trailing L-cuts, frequency-carved real-world ambient & diegetic sound glue, invisible chest-felt cinema sub-bass arrivals, and Shepard tone tension risers.
- **Archival YouTube 16:9 output & mandatory 24-frame QA** — edge-to-edge `1920x1080`, `24 fps`, `libx264 CRF 15`, `48 kHz` stereo AAC (`256 kbps`), verified frame-by-frame via contact sheets and full-resolution hero stills.

---

## Repository Structure

```text
gemini-4-neon-video-editor/
├── README.md
├── skill/                                      # Copy into .agents/skills/cinematic-video-editing/
│   ├── SKILL.md                                # Main Antigravity skill instructions
│   ├── references/
│   │   ├── top1_cinema_editing_doctrine.md     # Murch, Nolan, Walker, Sixel, Malick, Yedlin craft guide
│   │   └── cinema_compositing_patterns.md      # Kodak 2383, halation, optical dissolves, Shepard riser math
│   └── scripts/
│       ├── analyze_audio.py                    # RMS energy, onset density (Hits/s), tempo pacing & music_env.npz
│       ├── detect_shots.py                     # Automated uninterrupted camera-shot detector + contact sheets
│       └── qa_contact_sheet.py                 # ffprobe verifier + 24-frame QA sheet + full-res hero stills
├── examples/
│   ├── gemini-4-neon/                          # Kinetic speed-ramped motion-design cinema
│   │   ├── build_audio.py
│   │   └── render_pro.py
│   └── notes-on-humanity/                      # Poetic 4-chapter cinema essay
│       ├── build_audio.py
│       └── build_video.py
└── previews/
    ├── gemini_4_neon_qa.jpg                    # 24-frame QA sheet (Gemini 4 Neon)
    └── notes_on_humanity_qa.jpg                # 24-frame QA sheet (Notes on Humanity)
```

---

## Installing the Antigravity Skill

Copy the `skill/` directory into your project's `.agents/skills/` folder:

```bash
mkdir -p .agents/skills
cp -r skill .agents/skills/cinematic-video-editing
```

Once installed, Antigravity auto-discovers `cinematic-video-editing`. You only need to give **a topic** and **the feel you want**—music selection, visual world, lighting arc, minimal typography, 16:9 archival rendering, and visual QA run automatically.

### Helper CLI Tools

```bash
# 1. Analyze score tempo, swells, climax & export 24fps RMS + beat onsets
python3 skill/scripts/analyze_audio.py \
  --audio track.wav --start 0 --duration 92 --export-env out/music_env.npz --fps 24

# 2. Detect exact uninterrupted camera shots & render visual vetting sheets
python3 skill/scripts/detect_shots.py \
  --inputs raw/*.mp4 --out-dir sheets --min-dur 2.0

# 3. Verify streams & extract 24-frame QA contact sheet + full-res hero stills
python3 skill/scripts/qa_contact_sheet.py \
  --video out/final.mp4 --out-dir out/review --heroes "12.0,65.0,85.0"
```

---

## Visual QA Previews

### 1. *Gemini 4 Neon* (Kinetic Prestige Motion-Design Cinema)
![Gemini 4 Neon QA Contact Sheet](previews/gemini_4_neon_qa.jpg)

### 2. *Notes on Humanity* (Poetic 4-Chapter Cinema Essay)
![Notes on Humanity QA Contact Sheet](previews/notes_on_humanity_qa.jpg)
