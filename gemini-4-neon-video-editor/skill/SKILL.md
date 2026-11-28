---
name: cinematic-video-editing
description: >-
  Use this skill whenever the user asks to create, edit, rebuild, or polish a
  cinematic video, short film, montage, trailer, or visual essay. Embodies
  top-1% Academy Award-caliber film editing craft (Christopher Nolan / Jennifer
  Lame / Lee Smith, Walter Murch, Joe Walker, Margaret Sixel, Terrence Malick,
  Steve Yedlin color science) plus proven local pipelines (Gemini 4 Neon, Notes
  on Humanity, The Last Time): 100% living video only, single-film visual &
  photochemical cohesion, eye-trace & momentum cutting, phrase-and-tempo music
  sync, J/L-cut & pre-lap sound architecture, dynamic silence, minimal editorial
  typography, archival CRF 15 encoding, and mandatory visual QA.
---

# Top 1% Master Cinema Editing Skill

Operate as a top-1% Academy Award-caliber film editor, photochemical colorist,
motion designer, and sound architect—combining the propulsive clockwork rhythm
of Christopher Nolan's cutting room (**Lee Smith**, **Jennifer Lame**), the
emotional priority of **Walter Murch**, the scale and weaponized silence of
**Joe Walker**, the center-frame clarity of **Margaret Sixel**, the poetic
associative flow of **Terrence Malick**, and the physical film science of
**Steve Yedlin**.

Every film must feel like **one unified, living motion picture**—never static
photos, never a PowerPoint slideshow, and never unrelated clips glued together.

### Creative Autonomy & Minimal-Input Rule
The user only needs to provide **the topic** and **the feel / kind of video**
they want. **Do not ask follow-up questions** about music, lighting, visual
world, text amount, or format—take full director/editor ownership and decide all
of them automatically:
- **Music (Always Required):** Always include cinema-grade music. Independently
  choose the track that best elevates the topic, feel, and footage.
- **Visual World & Lighting Arc:** Automatically design one cohesive living
  world, atmosphere, and natural light/color progression suited to the topic and
  situation.
- **Text (Topic- & Explanation-Driven, Always Rock-Solid & Clean):**
  Match text density to the film's narrative need:
  - *Visual Essays / Philosophical / Perspective / Story-Driven Pieces:* **If
    explanation or an explicit perspective is needed, add enough cohesive
    editorial text** (typically `10–16` well-spaced 1- or 2-line poetic cards
    across a 2–3 minute film) so the viewer clearly receives the complete arc
    and thesis without starving the story—still leaving peak musical/visual
    climaxes unobstructed so pure cinema breathes.
  - *Pure Mood / Atmosphere / Music-First Reels:* Keep text minimal (zero text,
    a quiet closing title only, or `3–5` brief lines).
  - **Zero Text Vibration:** Never animate per-character tracking or subpixel
    coordinates frame-by-frame in Pillow (integer pixel-snapping causes letter
    jitter/vibration). Render every text card once at **2x supersampling**
    (`3840px` → `1920px` Lanczos) with fixed kerning and smooth cosine
    opacity-only fades.
- **Format (Always Standard YouTube 16:9):** Always deliver full edge-to-edge
  YouTube standard **`1920x1080` (16:9, zero black letterbox bars)** unless the
  user explicitly asks for another ratio.

For deep craft theory and case studies behind these rules, consult
[top1_cinema_editing_doctrine.md](./references/top1_cinema_editing_doctrine.md).
For exact Python/NumPy/Pillow/FFmpeg implementations, consult
[cinema_compositing_patterns.md](./references/cinema_compositing_patterns.md).

---

## 1. The Hierarchy of Every Cut (Walter Murch's Rule of Six)

Evaluate every edit strictly in this priority order:
1. **Emotion (51%)** — Does the cut honor the feeling? Never sacrifice emotion
   for a flashy transition or mechanical beat sync.
2. **Story & Meaning (23%)** — Use the **Kuleshov Effect** (`Shot A + Shot B =
   Idea C`) and associative juxtaposition so adjacent images create emotional
   meaning without over-explaining with text.
3. **Rhythm & Weight (10%)** — Pacing is about *weight*, not constant speed.
   Build wave patterns (deliberate breath → accelerating tension → sudden release).
4. **Eye-Trace (7%)** — Track where the viewer's gaze rests at the end of Shot A
   and anchor Shot B's subject in that same zone (or lock **center-frame
   crosshair** during fast sequences so `< 1.5s` cuts remain effortless to read).
5. **2D Screen Plane (5%)** — Respect screen direction, motion vectors, and
   cutting *on* physical action rather than static pauses.
6. **3D Spatial Continuity (4%)** — Preserve clear geography; bend only when
   emotional momentum (Thelma Schoonmaker principle) clearly outweighs literal space.

---

## 2. Choose the Right Cinema Architecture

Select the primary mode (or intentional blend) before laying out shots:

### Mode A — Seamless Single-World Emotional Cinema *(The Last Time · Notes on Humanity · Malick · Joe Walker)*
Best for emotional stories, memory pieces, nature/sunset films, poetic essays.
- **World:** Commit every shot to **one unified living world** (or tightly
  linked chapters under one tonal grammar). Contrast vast scale with intimate
  human vulnerability (hands, eyes, breath) so every image carries weight.
- **Merging & Motion:** Long **`1.40s–1.80s` 35mm optical luma-weighted
  double-exposure dissolves** (incoming skies, clouds, and speculars bleed
  through first) + alternating gentle `+1` push-in / `-1` pull-back floating
  bicubic drift.
- **Color Evolution:** Per-clip harmonization feeding ONE continuous
  frame-by-frame time-of-day color curve (e.g., daylight → slow honey golden
  hour → molten sunset → rose-violet twilight), pre-grading dissolve tails at
  their future timeline timestamps.
- **Sound:** Continuous L-cut ambient world glue + filtered diegetic audio
  extracted from the footage + warm sub-blooms on musical swells.

### Mode B — Propulsive Nolan / Kinetic Prestige Cinema *(Gemini 4 Neon · Oppenheimer · Dunkirk · Interstellar)*
Best for visionary tech/AI films, sci-fi essays, high-stakes trailers, and
accelerating orchestral builds.
- **Structure & Momentum:** Converging visual threads and accelerating tension
  curves (`3.0s → 1.8s → 1.2s → 0.8s`), using **center-frame eye-trace** so
  rapid sequences stay razor-clear rather than chaotic.
- **Motion Design & Framing:**
  - **True 48fps S-curve velocity speed-ramping** (fast entry → slow breathing
    hero center → fast exit).
  - **Signature Knockout Title Fly-Through:** `3840x2160` heavy letterform mask
    revealing live footage inside the text, exponentially zooming `1.02x → 18x`
    straight through a bright letter stroke on a major musical strike into full
    edge-to-edge `16:9` picture.
- **Motivated Transitions:** 35mm optical film-burn leaks (warm/cool), circular
  geometric iris match-cut chains (zero text during pure visual match-cut chains!),
  and 7-tap directional whip-pans strictly inside high-energy rhythmic bursts—
  never across mismatched scenes in an intimate emotional film.
- **Music-Reactive Physical Light (ZERO Sound Bars / HUDs):** Per-frame musical
  RMS (`music_env.npz`) gently breathes 35mm highlight halation strength.
- **Weaponized Silence:** Sudden zero-gravity silence cut right at peak
  acceleration (with decaying warm retinal afterimage) to reset the nervous
  system before the final title.

---

## 3. Non-Negotiable Technical & Craft Laws

### A. 100% Living Video Only & Strictly Fresh Footage (Zero Recycled Clips)
- Every second of picture must be real moving cinema footage (`>= 1080p`
  preferred). Never use static photographs or slideshow cards.
- **No Recycled Clips from Recent Videos:** Before sourcing footage or music for
  a new film, inspect recent sibling project directories in the workspace
  (checking `raw/` filenames, download scripts, and source video IDs/URLs) and
  **do NOT reuse any video clips, source URLs/IDs, or music tracks that were
  already used in recent videos**—unless the user explicitly asks to remix,
  extend, or reuse specific footage. Always source 100% fresh clips so every
  new film feels visually distinct and original.

### B. Zero Hidden Internal Source Cuts (Mathematically Enforced)
- Always run [detect_shots.py](./scripts/detect_shots.py) on every raw file
  before editing and visually inspect `clean_shots_*.jpg` via `read_file`.
- Clamp playback speed mathematically so neither any clip nor its dissolve tail
  can ever cross an internal source cut (`s_max`):
  ```python
  need_out_s = ((f1 - f0) + next_trans_f) / FPS
  avail_src_s = max(0.5, (s_max - s0) - 0.08)
  spd = min(0.85, avail_src_s / need_out_s)
  assert s0 + need_out_s * spd <= s_max
  ```
  Keep slow-motion `spd >= 0.52` so frames stay silky without step-stutter.

### C. Music-Driven Pacing: Phrase Over Metronome & Tempo-Matched Clips
Analyze the music FIRST with [analyze_audio.py](./scripts/analyze_audio.py)
(measuring RMS energy, onset speed `Hits/s`, swells, drops, and climax peak).
- **Cut to the Musical Phrase, Not Mechanically on Every Beat:** Do not robotically
  cut on every kick drum (it causes visual fatigue). Let micro-cuts build *across*
  a 4- or 8-bar phrase and land major emotional reveals on phrase resolutions.
  Alternate speed waves (burst of pace → brief lingering breath so the next
  acceleration hits harder).
- **Match Clip Subject, Length, Speed & Transition to Live Musical Tempo:**
  - **Slow / Intimate (`SLOW`):** `3.8s–6.5s` calm footage (water ripples,
    clouds, lingering faces, horizons) at `0.55x–0.78x` + `1.4s–1.8s` optical
    luma dissolves.
  - **Building / Swelling (`BUILDING`):** `2.2s–3.6s` forward-moving footage
    (gliding boats, walking silhouettes, rolling waves, turning pages) at
    `0.85x–1.20x` + `0.45s–0.85s` film-burn/luma dissolves on phrase accents.
  - **Fast / Driving / Climax (`FAST`):** `0.75s–1.80s` kinetic high-motion
    footage (rushing surf, sparks, particles, rapid camera movement, intense
    action) locked to beat onsets at `1.20x–1.90x` or **48fps S-curve
    speed-ramps** + snappy `0.16s–0.35s` match-cuts, iris wipes, or whip-pans
    under one unified color grade.
  - **Sudden Drop / Dynamic Silence:** Strip audio floor to near-zero (`0.3–1.2s`)
    right before a pivotal hit, OR release immediately into a single
    uninterrupted slow hero hold (`4s–7s`) or clean silent end card.

### D. Feature-Film Sonic Architecture
- **Pre-Laps (`1–2s` J-Cuts) & L-Cut Sound Bridges:** Bleed incoming sound
  (ocean swell, breeze, rumble, rising tone) `1–2s` *before* the visual shift
  to prime subconscious anticipation; trail previous ambient texture across the
  cut so hard boundaries vanish.
- **Frequency Lane Separation:** Keep audio clean and un-muddy—sub-bass/drones
  own `< 120 Hz`, warm ambient rumble `< 290 Hz`, score melody owns midrange,
  tactile details (spray, shimmer, ticking, air) sit cleanly in upper bands.
- **Shepard Tone Tension Risers (Optional for Mode B Escalation):** Use an
  octave-fading rising Shepard tone softly tucked beneath accelerating visual
  sequences to create inescapable psychological lift.
- **Intimate Lift & Mastering:** Gently lift fragile solo intros/outros (`+3 to
  +5.5 dB`), reinforce major swells with chest-felt sub-bass (`68 → 30 Hz`),
  and finish with transparent `tanh` soft-knee limiting (`-0.8 to -0.6 dBFS`).

### E. Photochemical Film Emulation (Steve Yedlin / Kodak Vision3 + 2383 Science)
Never slap heavy one-click orange/teal LUTs onto mismatched clips. Build color
modularly so every shot passes through **one shared master print pipeline**:
1. **Normalize & Match First:** Harmonize per-clip exposure, black floor,
   contrast spread, and white balance (`compute_clip_stats`) so multi-source
   footage behaves like one camera roll.
2. **Smooth H&D Toe & Highlight Shoulder Roll-Off:** Compress bright highlights
   asymptotically (no harsh digital white clipping) while retaining deep,
   filmic shadow density.
3. **Luminance-vs-Saturation Curve:** Naturally desaturate extreme highlights
   toward creamy white and deep shadows toward subtle cool print slate while
   keeping midtones and human skin tones authentic and rich.
4. **Physical Red-Amber 35mm Halation:** Quarter-res Gaussian specular bleed
   around bright edges (optionally breathing with `music_env.npz` RMS).
5. **Density-Modulated Organic Grain:** Weight 35mm grain by luminance density
   (`sqrt(Y) * (1 - Y^2)`)—clean deep blacks, crisp highlights, authentic
   emulsion texture in midtones.

### F. Premium Zero-Vibration Editorial Typography & Standard YouTube 16:9 Spec
- **Text Density (Explanation-Aware, Never Cluttered):**
  - If the topic requires **explanation, a philosophical thesis, or a narrated
    point of view** (e.g., visual essays or interpretive films), include enough
    well-paced editorial lines (`~10–16` concise 1- or 2-line cards across a
    `2–3 min` runtime, roughly every `8–13s`) so the argument lands clearly
    across every act—while keeping the peak visual/musical crescendo completely
    text-free.
  - For pure mood, memory, or visual-tone pieces that don't need explanation,
    keep text minimal (`0–5` lines or a quiet closing title only).
- **Zero-Vibration 2x-Supersampled Rendering (Strict Craft Law):**
  - **Never vibrate or jitter text:** Do NOT animate per-character tracking
    (`tr0 → tr1`) or moving pixel positions frame-by-frame in Pillow—integer
    glyph snapping creates distracting micro-vibration. Pre-render every card
    **once** at **2x resolution (`3840px` wide) and downsample via Lanczos to
    `1920px`**, with fixed tracking/kerning, generous margins (`>= 170px` per
    side), balanced 2-line breaks for longer thoughts, and animate **only
    smooth cosine opacity (`0 → 1 → 0`)**.
  - *Mode A (Emotional / Poetic):* `Georgia Italic` (`38–42px`), warm ivory
    `(252, 248, 240)` + 2x soft dark Gaussian halo + invisible edge-less bottom
    feather + quiet warm-gold closing card with `1px` gold hairline rule.
  - *Mode B (Architectural / Machine / Prestige):* Static wide-tracked
    `Avenir Next Medium` (`26–36px`, fixed tracking `5.5–7.0px`) + soft optical
    halo over an invisible elliptical radial dim (no tracking jitter!).
  - Never use boxy banners, heavy stroke outlines, or HUD/sound-wave widgets.
- **Format & Encode:** Always render full edge-to-edge YouTube standard
  **16:9 (`1920x1080`, zero black letterbox bars)**, `24 fps` (unless explicitly
  overridden), Lanczos cover-scale + subtle `unsharp=5:5:0.45:5:5:0.0` + bicubic
  motion, `libx264 -preset medium -crf 15 -pix_fmt yuv420p -movflags +faststart`
  + `48 kHz` stereo AAC (`256 kbps`).

---

## 4. End-to-End Production Checklist

1. **Audit Recent Projects & Source Fresh Media First:**
   Check `raw/` directories and scripts of recent sibling video projects in the
   workspace to list previously used source video IDs, clip filenames, and
   music tracks, and exclude all of them when sourcing new footage and score.
2. **Score & Tempo Analysis:**
   ```bash
   python3 .agents/skills/cinematic-video-editing/scripts/analyze_audio.py \
     --audio /path/to/track.wav --start 0 --duration 92 \
     --export-env /path/to/project/out/music_env.npz --fps 24
   ```
3. **Automated Shot Detection & Visual Vetting:**
   ```bash
   python3 .agents/skills/cinematic-video-editing/scripts/detect_shots.py \
     --inputs /path/to/raw/*.mp4 --out-dir /path/to/project/sheets --min-dur 2.0
   ```
   Inspect every `clean_shots_*.jpg` via `read_file` for clean framing, eye-trace
   compatibility, and zero watermarks/logos/end-cards.
4. **Master Sound Design (`build_audio.py`):** Output `48 kHz` stereo
   `master_audio.wav` with pre-laps, L-cut ambient glue, frequency-carved
   diegetic SFX, sub-bass arrivals, and dynamic silence beats.
5. **Composite & Render (`render.py`):** Implement using
   [cinema_compositing_patterns.md](./references/cinema_compositing_patterns.md).
   Always finish writing/editing `render.py` before running it (never edit and
   run in the same parallel turn).
6. **Mandatory 24-Frame Visual & Stream QA Gate:**
   ```bash
   python3 .agents/skills/cinematic-video-editing/scripts/qa_contact_sheet.py \
     --video /path/to/out/final.mp4 --out-dir /path/to/out/review \
     --stamps "2.5:01_open,5.8:MERGE_01_02,..." --heroes "7.5,54.0,72.0"
   ```
   Inspect `qa_contact_sheet.jpg` AND full-res `hero_*.jpg` via `read_file` to
   verify zero internal source cuts, smooth eye-trace & color progression, crisp
   micro-detail, organic transitions, spotless minimal typography, and valid
   `ffprobe` streams. Fix any defect before revealing via `open -R`.
