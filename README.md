# model-benchmarks

A curated collection of real-world, end-to-end production prompts, agent skills, and reference pipelines used for **head-to-head AI coding model benchmarks** (e.g., Gemini, Claude Opus, GPT, and more).

Every project in this repository is designed to test what frontier coding models can actually build from scratch — combining architecture, physics, shaders, procedural visuals, cinema compositing, audio mastering, UI craft, and visual QA — rather than synthetic toy puzzles.

---

## Benchmarks & Showcases

| Project | Category | Core Stack | Highlights / Constraints | Entry Point |
| --- | --- | --- | --- | --- |
| **The Last Voyage** | 3D Cinematic / Shaders / Physics | Three.js, GLSL, TypeScript, Web Audio | 100% procedural, zero external models/textures/audio, 45s sunset galleon | [`the-last-voyage/prompt.md`](./the-last-voyage/prompt.md) |
| **Gemini 4 Neon Video Editor** | Agent Skill / Cinematic Video Editing & Audio | Python, FFmpeg, NumPy, SciPy, Pillow | Reusable Antigravity video-editing skill, Kodak 2383 film science, tempo-matched audio/cut sync, optical transitions, 24-frame QA + *Gemini 4 Neon* & *Notes on Humanity* pipelines | [`gemini-4-neon-video-editor/README.md`](./gemini-4-neon-video-editor/README.md) |

*(More benchmark projects coming soon.)*

---

## Repository Structure

```text
model-benchmarks/
├── README.md
├── the-last-voyage/
│   └── prompt.md                 # Exact master prompt used for head-to-head runs
└── gemini-4-neon-video-editor/
    ├── README.md                 # Skill overview, CLI tools, and visual QA previews
    ├── skill/                    # Reusable Antigravity skill (SKILL.md, doctrine, patterns, scripts)
    ├── examples/                 # Reference film pipelines (gemini-4-neon, notes-on-humanity)
    └── previews/                 # 24-frame visual QA contact sheets
```

---

## Fair Benchmark Protocol

To keep comparisons apples-to-apples across models:

1. **Identical Prompt / Skill:** Feed the exact `prompt.md` (or install the exact `skill/`) unchanged for each model.
2. **Same Environment:** Use the same hardware, dependencies, tool permissions, and asset rules.
3. **Zero External Assets (where specified):** No downloaded 3D models, stock textures, images, video, or prerecorded audio when testing procedural benchmarks.
4. **Ship Working Output:** Models must deliver runnable code or rendered media (`npm install`, `npm run dev`, `npm run build`, or verified `ffprobe`/visual QA passes) with zero errors — not mockups or pseudo-code.
5. **Track Full Metrics:** Compare both visual/functional quality (rubric / frame-by-frame QA) and operational metrics (build time, iterations/interventions, FPS, and errors).

---

## How to Run a Benchmark Yourself

### Prompt Benchmarks (e.g., *The Last Voyage*)
1. Open a prompt folder (for example, [`the-last-voyage/prompt.md`](./the-last-voyage/prompt.md)).
2. Copy the full contents of `prompt.md` into each AI coding agent you want to compare in a fresh workspace.
3. Run and inspect the live output side by side using the verification checkpoints and scoring rubric included in the prompt.

### Agent Skill Benchmarks (e.g., *Gemini 4 Neon Video Editor*)
1. Copy [`gemini-4-neon-video-editor/skill/`](./gemini-4-neon-video-editor/skill/) into `.agents/skills/cinematic-video-editing/` in your workspace.
2. Give each model the same short creative brief (topic + feel) and compare the rendered 16:9 film, audio sync, transitions, and 24-frame visual QA sheet.
