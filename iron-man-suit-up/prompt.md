# MARK VII // Cinematic Armor Assembly & Flight

A real-time browser-based 3D WebGL cinematic built with **Three.js**, **TypeScript**, and **Web Audio API** featuring an unarmored adult hero transforming into a red-and-gold powered armored suit via **45 individually staged, articulated hard-surface mechanical modules**, followed by a synchronized repulsor liftoff and night-skyline flight finale.

## Quick Start

```bash
cd iron-man-suit-up
npm install
npm run dev
```

Open the local URL printed by Vite (e.g. `http://localhost:5175`), wait for shader pre-compilation, and click **START EXPERIENCE · ENABLE SOUND**.

### Production Build & Preview

```bash
npm run build
npm run preview
```

## Architecture & Project Structure

```text
iron-man-suit-up/
├── index.html                        # Full-viewport canvas + minimal glassmorphic overlays
├── package.json                      # Vite 8 + TypeScript + Three.js
├── src/
│   ├── main.ts                       # WebGLRenderer, HDR EffectComposer, UnrealBloomPass, main loop
│   ├── styles.css                    # Letterbox bars, start/end cards, subtle HUD hairline
│   ├── utils/math.ts                 # Quintic/cubic easings, damped recoil, bell pulses
│   ├── audio/
│   │   └── AudioDirector.ts          # 3D HRTF spatial Web Audio, hangar convolution reverb, procedural SFX
│   ├── ui/
│   │   └── UIController.ts           # Start/Replay/Inspect controls, mute/volume, optional score, quality
│   └── scene/
│       ├── Materials.ts              # Procedural PBR textures (brushed gold, candy-apple red, carbon weave, skin, iris, steel deck, skyline windows)
│       ├── Environment.ts            # Rooftop launch bay, 6 physical storage stations, animated clamps/LEDs, night skyline & landmark tower, PMREM studio map
│       ├── HeroRig.ts                # Anatomically sculpted rigged hero + full 35.5s biomechanical acting & flight curve
│       ├── ArmorGeometry.ts          # 45 detailed CAD-style hard-surface modules with hinges, flaps, pistons, bolts & Arc Reactor latches
│       ├── ArmorAssemblyController.ts# 9-state kinematic machine (stored -> released -> traveling -> decelerating -> aligning -> hinging -> contacting -> locking -> attached)
│       ├── VFXSystem.ts              # Custom GLSL volumetric thruster plumes, sparks, seal puffs, dust downwash, loose papers, air-wake streaks
│       ├── CinematicCamera.ts        # Director-controlled 8-beat cinematography + post-sequence Inspect OrbitControls
│       └── Timeline.ts               # Deterministic 35.5s central timeline & beat markers
└── previews/                         # Captured 1440x900 live WebGL verification screenshots
```

## Render Stack & Technical Highlights

- **Rendering**: `THREE.WebGLRenderer` with `ACESFilmicToneMapping`, `PCFSoftShadowMap` (2048px key shadows), custom HDR `PMREMGenerator` studio/hangar reflection map, `HalfFloatType` MSAA render target, and selective `UnrealBloomPass` (high HDR threshold so only energy cores, eye slits, sparks, and thruster plumes bloom).
- **Kinematics**: Every armor piece starts physically docked on a hangar gantry, ceiling rail, rear bay, or recessed floor pod, flies along an asymmetrical 3D Catmull-Rom trajectory with nose-leading banking and mass-scaled magnetic damping, articulates hinged clamshells/flaps/tooth latches, settles with damped recoil, and seamlessly locks into live bone-relative world transforms.
- **Spatial Audio**: 100% original procedural Web Audio synthesis routed through `DynamicsCompressorNode`, a generated 2.6s metallic hangar `ConvolverNode` reverb, and `PannerNode` (HRTF) synchronized to the active Three.js camera and moving armor/thruster coordinates. Unlocked cleanly on user click; full reset on Replay.

## Asset Attribution & Licenses

All runtime assets are bundled locally inside `public/assets/` (zero external runtime dependencies):
- **Anatomical Rigged Male Character (`cc_body.glb`, `cc_hair.glb`, `cc_shirt.glb`, `cc_pants.glb`, `cc_boots.glb`, `cc_joints.json`)**: Derived from MakeHuman / MPFB open-source assets via [kblood/CharacterCreator](https://github.com/kblood/CharacterCreator) (**CC0 Public Domain**).
- **32-Bit Industrial Hangar HDRI (`hangar.hdr`)**: *Industrial Workshop Foundry* from [Poly Haven](https://polyhaven.com/a/industrial_workshop_foundry) (**CC0 Public Domain**).
- **45 Compound-Curved Armor Modules, Hangar Architecture, Skyline Shaders, Volumetric Plumes & Spatial Web Audio SFX**: 100% original procedural Three.js / GLSL / Web Audio synthesis.
- **Core Engine**: [Three.js](https://threejs.org/) (MIT License).
