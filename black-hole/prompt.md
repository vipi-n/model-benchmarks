# Project: Cinematic Interstellar Black Hole Simulation in Blender

Act as an expert Blender developer, astrophysics visualization specialist, procedural 3D artist, and cinematic visual effects engineer.

Your task is to autonomously create a breathtaking, photorealistic, animated black hole scene inspired by the visual quality of Gargantua from the movie Interstellar.

Start with an empty Blender scene and build everything from scratch using Blender Python scripting, procedural geometry, mathematical equations, custom shaders, geometry nodes where appropriate, and cinematic compositing.

Do not simply generate code and stop. Execute the code, build the actual Blender scene, render test frames, inspect the visual results, fix any issues, and finally render a complete cinematic video.

## 1. Black Hole — Event Horizon

- Create a massive, perfectly dark spherical black hole at the center of the scene.
- The event horizon must absorb incoming light visually.
- The central region must remain completely black, with no visible surface texture.
- Create an apparent black hole shadow consistent with the surrounding gravitational lensing effect.
- Add a thin, extremely bright photon ring around the black hole shadow.
- Maintain a convincing sense of astronomical scale.
- Avoid making the black hole look like an ordinary black planet surrounded by Saturn-like rings.

## 2. Gravitational Lensing

This is the most important visual element of the entire project.

- Simulate the bending of light around the black hole using mathematical ray deflection or a custom ray-mapping technique.
- Make the far side of the accretion disk appear to curve over the top and underneath the black hole.
- Create the iconic vertically warped appearance associated with a relativistic black hole.
- Include secondary lensed images where visually appropriate.
- Distort background stars as their apparent positions approach the black hole.
- Create strong but smooth gravitational distortion.
- Ensure the gravitational lensing remains visually consistent throughout the camera animation.
- Avoid relying exclusively on static decorative rings to imitate gravitational lensing.

If computationally feasible, implement numerical ray tracing based on Schwarzschild or Kerr spacetime. Otherwise, implement a convincing mathematical approximation and document its limitations.

## 3. Accretion Disk

Create an extremely detailed, dynamic accretion disk consisting of superheated plasma orbiting the black hole.

The disk must contain:

- Thousands of intricate glowing plasma filaments.
- Procedurally generated turbulent gas patterns.
- Multiple layers of rotating material.
- Differential rotation, with inner regions rotating faster than outer regions.
- Bright white-hot plasma near the inner disk.
- Golden-yellow and orange plasma farther outward.
- Deep red and gradually fading outer regions.
- Fine streaks of glowing material flowing around the black hole.
- Irregular density variations and spiral structures.
- Subtle flickering and evolving turbulence.
- Smooth transitions between bright and dark regions.

Use physically motivated radial temperature gradients, procedural noise, emission shaders, animated textures, and realistic plasma motion.

The accretion disk should feel like an enormous, continuously evolving astrophysical structure, not a simple glowing flat ring.

## 4. Relativistic Doppler Beaming

Simulate relativistic brightness and color asymmetry across the accretion disk.

- Material moving toward the observer should appear brighter and slightly blueshifted.
- Material moving away from the observer should appear dimmer and redshifted.
- Make this effect respond appropriately to the camera viewing angle.
- Include gravitational redshift near the inner regions where feasible.
- Ensure the brightness asymmetry blends naturally into the overall composition.

## 5. Plasma Particles and Gas Dynamics

- Generate thousands of glowing plasma particles around the accretion disk.
- Animate particles along curved orbital trajectories.
- Make selected particles gradually spiral inward toward the black hole.
- Add faint trails of superheated material.
- Create localized turbulent disturbances.
- Introduce subtle plasma wisps extending outward.
- Ensure particles approaching the event horizon disappear naturally.
- Avoid exaggerated explosions, artificial sparks, or unrealistic fire effects.

The motion should feel massive, fluid, continuous, and astrophysically inspired.

## 6. Deep Space Environment

Create a vast, realistic deep-space background entirely procedurally.

Include:

- Thousands of distant stars with varying brightness, size, and temperature.
- Subtle blue, white, yellow, and reddish stars.
- Extremely distant galaxies.
- Faint interstellar dust.
- Very subtle nebula structures.
- Gravitationally distorted background stars near the black hole.
- Deep black negative space that emphasizes the black hole's enormous scale.

Avoid oversaturated purple nebulae, excessive visual clutter, or fantasy-style space backgrounds.

## 7. Cinematic Camera Animation

Create a continuous 30-second cinematic sequence at 24 FPS, totaling 720 frames.

The camera movement must be smooth, stable, and professionally choreographed.

### 0–5 seconds: The Reveal

Begin with a distant wide-angle shot of deep space.

The black hole appears relatively small in the distance. The camera slowly moves forward, revealing the glowing accretion disk and gravitational distortion.

### 5–10 seconds: The Approach

Gradually move closer to the black hole.

Reveal the intricate plasma filaments, turbulent structures, and extreme brightness differences across the accretion disk.

The black hole should increasingly dominate the frame.

### 10–16 seconds: Cinematic Orbit

Perform a slow, sweeping orbital camera movement around the black hole.

Gradually change the viewing angle to showcase the three-dimensional gravitational lensing effect.

Reveal the far side of the accretion disk bending above and below the event horizon.

### 16–23 seconds: Close Encounter

Move closer to the outer accretion disk without crossing the event horizon.

Show glowing plasma flowing at tremendous speeds, intricate turbulence, and the bright photon ring.

Create an overwhelming sense of scale and gravitational power.

### 23–30 seconds: Final Hero Shot

Smoothly transition into an iconic cinematic composition.

Position the camera slightly above the accretion disk plane, allowing the warped accretion disk to be visible both above and below the black hole.

Slowly pull the camera backward while maintaining the black hole at the center of the composition.

End with a breathtaking wide shot of the entire black hole against deep space.

## 8. Lighting and Cinematic Compositing

Use professional film-quality lighting and post-processing.

- Physically inspired emissive plasma lighting.
- High dynamic range.
- Controlled bloom around bright plasma.
- Subtle cinematic glare.
- Smooth highlight roll-off.
- Deep, rich blacks.
- High contrast without losing fine details.
- Subtle optical lens effects.
- Minimal chromatic aberration.
- Natural motion blur.
- Filmic or AgX color management, whichever produces the best visual result.

The glowing plasma must appear extremely hot and luminous without becoming an overexposed white mass.

Do not add excessive lens flares, camera shake, text overlays, logos, or watermarks.

## 9. Visual Quality Target

The final result should resemble a high-budget Hollywood science-fiction movie sequence.

Prioritize:

- Photorealism.
- Physically motivated visual effects.
- Accurate-looking gravitational lensing.
- Exceptional plasma detail.
- Convincing astronomical scale.
- Smooth cinematic animation.
- Temporal consistency.
- Professional composition.
- Realistic brightness and color distribution.

The scene must not resemble a low-poly model, basic particle demonstration, video game asset, or simple glowing torus.

## 10. Technical Implementation

Use Blender's Python API to create and automate the complete project.

- Detect the installed Blender version.
- Detect available CPU and GPU rendering devices.
- Use Cycles where practical, or a high-quality alternative if it provides better performance for the lensing technique.
- Build custom procedural materials and shader node networks.
- Use geometry nodes, instancing, or efficient procedural meshes where necessary.
- Implement deterministic random seeds for reproducibility.
- Organize objects into clearly named collections.
- Optimize geometry, particle counts, shader complexity, and memory consumption.
- Ensure all required assets are packed into the Blender project or generated procedurally.
- Do not download premade black hole models, textures, footage, or external 3D assets.
- Ensure the project can be reopened and rendered independently.

## 11. Autonomous Testing and Refinement

Do not assume the first generated scene is satisfactory.

Follow an iterative development workflow:

1. Generate the initial Blender scene.
2. Render low-resolution preview images.
3. Visually inspect the rendered images using available image inspection capabilities.
4. Evaluate the gravitational lensing, plasma details, composition, lighting, color, and realism.
5. Identify visual artifacts and implementation errors.
6. Modify the Python code, shaders, geometry, or camera settings.
7. Render additional preview frames.
8. Repeat the process until the scene meets the intended visual quality.
9. Render representative frames from the beginning, middle, and end of the animation.
10. Verify camera motion, temporal consistency, and gravitational lensing across different viewing angles.
11. Render a low-resolution preview animation before committing to the final render.
12. Resolve any flickering, clipping, shader errors, or unrealistic movement.

Do not claim that visual inspection has been completed unless you have actually inspected the rendered output.

## 12. Final Rendering Requirements

Once the scene has been built, tested, and refined, render the complete animation.

Target settings:

- Resolution: 3840 × 2160 (4K UHD)
- Aspect ratio: 16:9
- Frame rate: 24 FPS
- Duration: 30 seconds
- Total frames: 720
- Video format: MP4
- Video codec: H.264
- Quality: High or visually lossless intermediate
- Motion blur: Enabled where appropriate
- Denoising: Enabled where appropriate
- Render samples: Adaptively selected based on visual quality and available hardware

Render individual frames to an image sequence first, then encode them into the final MP4 video using FFmpeg or Blender's video encoding capabilities.

This ensures rendering can resume if interrupted without losing previously completed frames.

If hardware limitations make 4K impractical, render the highest achievable quality at 1920 × 1080 rather than abandoning the final video.

## 13. Final Deliverables

Create an organized project folder containing:

- `Interstellar_Black_Hole.blend` — complete editable Blender project.
- `build_black_hole.py` — full Python source code.
- `preview.png` — high-quality cinematic hero frame.
- `preview_animation.mp4` — low-resolution preview animation.
- `Interstellar_Black_Hole_Final.mp4` — fully rendered 30-second cinematic video.
- `README.md` — implementation details, rendering instructions, and any scientific approximations used.
- `frames/` — rendered image sequence.

Verify that the final MP4 exists, is playable, has the intended duration, and contains the complete animation without missing or corrupted frames.

## Final Instruction

Work autonomously through the entire process. Make technical and artistic decisions independently. Debug errors, optimize performance, inspect intermediate renders, and continuously improve the visual quality.

Do not stop after providing a plan, writing Python code, creating geometry, or rendering a single image.

The project is only considered complete when the actual Blender scene has been created and the final cinematic MP4 video has been successfully rendered and verified.

Begin now.
