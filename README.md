# model-benchmarks

A curated collection of real-world, end-to-end production prompts, agent skills, and reference pipelines used for **head-to-head AI coding model benchmarks** (e.g., Gemini, Claude Opus, GPT, and more).

Every project in this repository is designed to test what frontier coding models can actually build from scratch — combining architecture, physics, shaders, procedural visuals, offline 3D rendering, cinema compositing, audio mastering, UI craft, and visual QA — rather than synthetic toy puzzles.

---

## Benchmarks & Showcases

| Project | Category | Core Stack | Highlights / Constraints | Entry Point |
| --- | --- | --- | --- | --- |
| **The Last Voyage** | 3D Real-Time Cinematic / Ocean Shaders / Physics | Three.js, GLSL, TypeScript, Vite, GSAP, Web Audio | 100% procedural, zero external assets; 45s sunset First-Rate flagship galleon, 12-station Archimedes buoyancy, 8-wave Gerstner + rogue swell, 3-tier Baroque stern | [`the-last-voyage/prompt.md`](./the-last-voyage/prompt.md) |
| **The Iron Crossing** | 3D Real-Time Cinematic / Kinematics / Physics | Three.js, GLSL, TypeScript, Vite, GSAP, Web Audio | 100% procedural, zero external assets; 45s twilight-to-blue-hour 4-6-2 "Pacific" steam locomotive & 5 Pullman carriages on an 11-arch curved Alpine viaduct, slider-crank kinematics, 7-layer Web Audio symphony | [`iron-crossing-train/prompt.md`](./iron-crossing-train/prompt.md) |
| **Ignition Zero** | 3D Real-Time Cinematic / Aerospace Simulation | Three.js, GLSL, TypeScript, Vite, GSAP, Web Audio | 100% procedural, zero external assets; 45s 70mm IMAX Apollo 11 Saturn V launch from Pad 39A at dawn, Tsiolkovsky ascent physics, Mach-diamond plume, 910 volumetric clouds, stereo N-wave crackle audio | [`rocket-ignition-zero/prompt.md`](./rocket-ignition-zero/prompt.md) |
| **Mark VII — Armor Assembly & Flight** | 3D Real-Time Cinematic / Hard-Surface Kinematics | Three.js, GLSL, TypeScript, Vite, Web Audio (HRTF) | 35.5s rooftop suit-up & night-skyline flight finale, 45 articulated hard-surface modules, 9-state kinematic assembly machine, 3D HRTF hangar reverb audio (bundled CC0 rig & HDRI; procedural armor, VFX & SFX) | [`iron-man-suit-up/prompt.md`](./iron-man-suit-up/prompt.md) |
| **Gemini 4 Neon (55s Unbroken Code Film)** | Custom WebGPU Engine / Single-Shot Cinema | Raw WebGPU (WGSL), Vanilla JS, Synthesized Audio, Chrome + FFmpeg | Zero libraries & zero external assets; 55s (3,300 frames @ 60 FPS) one-take film where live-executed code morphs sea → cathedral → 6,000 boids birds → 2,600-tower city → gravity flip → million-star galaxy; 32 sub-frames/frame, 120 BPM score | [`neon-unbroken-55s/prompt.md`](./neon-unbroken-55s/prompt.md) |
| **Sea to Stars (55s Unbroken Code Film)** | Custom WebGPU Engine / Single-Shot Cinema | Raw WebGPU (WGSL), Vanilla JS, Synthesized Audio, Chrome + FFmpeg | Mirrors the 55s unbroken ocean-to-galaxy WebGPU code-film benchmark prompt in [`neon-unbroken-55s/`](./neon-unbroken-55s/prompt.md) | [`sea-to-stars/prompt.md`](./sea-to-stars/prompt.md) |
| **AK-47 / AKM Assembly & Ballistics** | Offline 3D Rendering / Mechanical & Fracture Physics | Blender 5.2+ (Python `bpy`/`bmesh`, EEVEE Next), FFmpeg | Zero external 3D meshes; 18s (540 frames @ 30 FPS) 17-camera cinematic + 16 Full-HD stills, 23 articulated gunsmith assemblies, fire-mode switching, bullet-time, 38-cell 3D Voronoi watermelon disintegration, voice-free studio foley | [`ak-47/prompt.md`](./ak-47/prompt.md) |
| **Cinematic Seaplane Takeoff** | Offline 3D Rendering / Environment & Water VFX | Blender (Cycles, Geometry Nodes, Python), FFmpeg *(optional Three.js blocking)* | 15s (360 frames @ 24 FPS, 128 samples, AgX) 3-shot mountain-lake floatplane takeoff into a jungle river gorge, dielectric Fresnel/Beer-Lambert water with Kelvin V-wake & spray, natural botanical trees (CC0 assets allowed with provenance) | [`seaplane/prompt.md`](./seaplane/prompt.md) |
| **Gemini 4 Neon Video Editor** | Agent Skill / Cinematic Video Editing & Audio | Python, FFmpeg, NumPy, SciPy, Pillow | Reusable Antigravity video-editing skill, Kodak 2383 film science, tempo-matched audio/cut sync, optical transitions, 24-frame QA + *Gemini 4 Neon* & *Notes on Humanity* pipelines | [`gemini-4-neon-video-editor/README.md`](./gemini-4-neon-video-editor/README.md) |

---

## Repository Structure

```text
model-benchmarks/
├── README.md
├── ak-47/
│   └── prompt.md                 # Blender 5.2 procedural AK-47/AKM assembly, bullet-time & Voronoi watermelon ballistics
├── gemini-4-neon-video-editor/
│   ├── README.md                 # Skill overview, CLI tools, and visual QA documentation
│   ├── skill/                    # Reusable Antigravity skill (SKILL.md, doctrine, patterns, scripts)
│   └── examples/                 # Reference film pipelines (gemini-4-neon, notes-on-humanity)
├── iron-crossing-train/
│   └── prompt.md                 # Three.js 45s Alpine viaduct Pacific steam locomotive & Pullman carriages cinematic
├── iron-man-suit-up/
│   └── prompt.md                 # Three.js 35.5s Mark VII 45-module armor assembly & flight cinematic
├── neon-unbroken-55s/
│   └── prompt.md                 # Raw WebGPU 55s single-shot live-coded ocean-to-galaxy film
├── rocket-ignition-zero/
│   └── prompt.md                 # Three.js 45s 70mm IMAX Apollo 11 Saturn V launch cinematic
├── sea-to-stars/
│   └── prompt.md                 # Raw WebGPU 55s single-shot live-coded ocean-to-galaxy film (same prompt as neon-unbroken-55s)
├── seaplane/
│   └── prompt.md                 # Blender Cycles 15s mountain-lake seaplane takeoff & jungle gorge cinematic
└── the-last-voyage/
    └── prompt.md                 # Three.js 45s sunset First-Rate flagship galleon & ocean physics cinematic
```

---

## Fair Benchmark Protocol

To keep comparisons apples-to-apples across models:

1. **Identical Prompt / Skill:** Feed the exact `prompt.md` (or install the exact `skill/`) unchanged for each model.
2. **Same Environment:** Use the same hardware, dependencies, tool permissions, and asset rules.
3. **Zero External Assets (where specified):** No downloaded 3D models, stock textures, images, video, or prerecorded audio when testing 100% procedural benchmarks (and track CC0 provenance strictly where permitted, such as `seaplane/` or `iron-man-suit-up/`).
4. **Ship Working Output:** Models must deliver runnable code or rendered media (`npm install`, `npm run dev`, `npm run build`, headless Blender/WebGPU renders, or verified `ffprobe`/visual QA passes) with zero errors — not mockups or pseudo-code.
5. **Track Full Metrics:** Compare both visual/functional quality (rubric / frame-by-frame QA) and operational metrics (build time, iterations/interventions, FPS or render time per frame, and errors).

---

## How to Run a Benchmark Yourself

### Real-Time 3D & WebGPU Prompt Benchmarks (`the-last-voyage/`, `iron-crossing-train/`, `rocket-ignition-zero/`, `iron-man-suit-up/`, `neon-unbroken-55s/`, `sea-to-stars/`)
1. Open a prompt folder (for example, [`the-last-voyage/prompt.md`](./the-last-voyage/prompt.md) or [`neon-unbroken-55s/prompt.md`](./neon-unbroken-55s/prompt.md)).
2. Copy the full contents of `prompt.md` into each AI coding agent you want to compare in a fresh workspace.
3. Run and inspect the live output or rendered MP4 side by side using the verification checkpoints, `ffprobe` / FPS checks, and scoring rubrics included in each prompt.

### Offline Blender 3D Cinematic Benchmarks (`ak-47/`, `seaplane/`)
1. Ensure Blender (5.2+ for `ak-47/`, Cycles-capable Blender for `seaplane/`) and `ffmpeg` are available in the workspace environment.
2. Feed the exact `prompt.md` into each model and compare the generated Python scene builders, `.blend` files, hero stills, and final encoded MP4s.

### Agent Skill Benchmarks (`gemini-4-neon-video-editor/`)
1. Copy [`gemini-4-neon-video-editor/skill/`](./gemini-4-neon-video-editor/skill/) into `.agents/skills/cinematic-video-editing/` in your workspace.
2. Give each model the same short creative brief (topic + feel) and compare the rendered 16:9 film, audio sync, transitions, and 24-frame visual QA sheet.
