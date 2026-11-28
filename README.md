# model-benchmarks

A curated collection of real-world, end-to-end production prompts used for **head-to-head AI coding model benchmarks** (e.g., Gemini, Claude Opus, GPT, and more).

Every prompt in this repository is designed to test what frontier coding models can actually build from scratch — combining architecture, physics, shaders, procedural visuals, audio, UI craft, and visual QA — rather than synthetic toy puzzles.

---

## Benchmarks

| Project | Category | Core Stack | Constraints | Prompt |
| --- | --- | --- | --- | --- |
| **The Last Voyage** | 3D Cinematic / Shaders / Physics | Three.js, GLSL, TypeScript, Web Audio | 100% procedural, zero external models/textures/audio, 45s sunset galleon | [`the-last-voyage/prompt.md`](./the-last-voyage/prompt.md) |

*(More benchmark projects coming soon.)*

---

## Repository Structure

```text
model-benchmarks/
├── README.md
└── <project-name>/
    └── prompt.md       # Exact master prompt used for head-to-head runs
```

---

## Fair Benchmark Protocol

To keep comparisons apples-to-apples across models:

1. **Identical Prompt:** Feed the exact `prompt.md` unchanged to each model.
2. **Same Environment:** Use the same hardware, dependencies, tool permissions, and asset rules.
3. **Zero External Assets (where specified):** No downloaded 3D models, stock textures, images, video, or prerecorded audio.
4. **Ship Working Code:** Models must deliver a runnable project (`npm install`, `npm run dev`, `npm run build`) with zero console/build errors — not mockups or pseudo-code.
5. **Track Full Metrics:** Compare both visual/functional quality (100-point rubric inside each prompt) and operational metrics (build time, iterations/interventions, FPS, and errors).

---

## How to Run a Benchmark Yourself

1. Open any project folder (for example, [`the-last-voyage/prompt.md`](./the-last-voyage/prompt.md)).
2. Copy the full contents of `prompt.md` into each AI coding agent you want to compare in a fresh workspace.
3. Run and inspect the live output side by side using the verification checkpoints and scoring rubric included in the prompt.
