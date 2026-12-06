# Cinematic Seaplane Takeoff — Finished 15-Second Video

## Goal
Create and render a polished, photorealistic 15-second cinematic sequence of a small seaplane accelerating across a mountain lake, lifting off from the water, and flying into a lush jungle river valley. Show mountains, dense natural forest, bridges, and physically realistic reflective water beneath the aircraft. The visual target is a carefully art-directed adventure-film sequence, with believable scale, movement, light, and atmosphere.

Produce the finished video and editable project. A plan, script, browser demo, or collection of still images alone does not fulfill this task.

## Tools and Workflow
Use Blender with Cycles for the final scene and rendered video. You may use Three.js for a lightweight interactive preview of terrain layout, aircraft trajectory, and camera blocking if it helps. Three.js is optional: prioritize the final Blender render over building an additional application.

If using both:
- Define scene scale, timing, aircraft motion, and camera blocking in one shared `scene_spec.json`.
- Use meters and seconds. Document coordinate-system and camera conversions explicitly.
- Let both implementations read the same specification. Keep the final Blender animation consistent with this blocking.
- Keep the browser preview lightweight; do not recreate every final shader and effect twice.
- A Three.js screen recording must not replace the final Blender render.

Inspect the available Blender version, Python environment, rendering devices, and video encoder before implementation. Use APIs supported by the installed versions. Use the available compatible GPU; fall back to CPU if necessary and report it.

Follow applicable project instructions. Work inside the current project folder, keep assets and renders organized, and preserve unrelated files. If controlling Blender through a bridge or MCP connection, verify the target instance and project before changing it. A dedicated background Blender process is a suitable alternative.

Make sensible artistic and technical decisions without asking me to choose minor details. Build, inspect, refine, and render the result.

## Visual Direction
Create a believable tropical mountain lake opening into a winding river gorge. Aim for a naturalistic cinematic image, with rich but restrained greens, detailed rock formations, layered blue-green mountains, and warm early-morning sunlight.

Use thin mist between mountain layers and a little atmospheric haze above the water. Keep foreground detail clear. Avoid uniformly fogging the entire scene or hiding weak geometry with bloom.

The aircraft is the hero; the environment should feel expansive, beautiful, and geographically coherent. Avoid a tiny airplane lost in an empty panorama. Avoid a toy-like or generic low-poly result.

## Aircraft
Use a convincing small single-engine, high-wing floatplane with two separate pontoons. A cream or silver fuselage with restrained deep-red accents would suit the landscape. Keep the same aircraft appearance throughout all shots.

Include:
- A properly shaped fuselage and engine cowling.
- Cockpit glass with believable reflections and a readable cabin silhouette.
- Correctly attached wings, wing struts, tailplane, and vertical stabilizer.
- A propeller with convincing rotation and motion blur.
- Two detailed floats, their support struts, and visible separation from the fuselage.
- Appropriate material variation, panel divisions, subtle weathering, and softened edges.

Use realistic dimensions, approximately 11–13 meters in wingspan. Establish consistent scale relative to trees, bridge decks, ripples, and the lake.

Use a detailed, legally reusable aircraft asset when one is available. Otherwise create a carefully shaped procedural aircraft with sufficient detail for the chosen camera distance. Do not settle for a box fuselage, triangular wings, and featureless cylinders.

## Assets, Natural Botanical Trees, and Materials
You may use free, appropriately licensed aircraft, vegetation, rocks, PBR textures, and lighting assets (such as CC0 Poly Haven scans). Prefer assets available without payment, sign-in, or manual intervention. Record source URLs, authors when available, licenses, and local filenames in `asset_sources.txt`.

Download assets into this project and make the final scene self-contained. Do not spend the whole task on asset acquisition.

### Critical Vegetation Requirement — Natural Trees Only
- All trees, shrubs, and shoreline foliage must look 100% like real, natural botanical trees with authentic branching structure, bark, and individual alpha-cutout leaves with translucent chlorophyll backlighting.
- Never use procedural blob, sphere, icosphere, or cone trees anywhere in the foreground, shoreline, or mountain canopy. Use real photoscanned botanical tree and plant models with proper root grounding on slopes so no trunks or roots float above terrain.

No generated video, stock footage, or image-based imitation of aircraft action. Build the visible action as a genuine 3D animation. Environment maps may support lighting, but the surrounding terrain and nearby vegetation must have real depth and parallax.

Use physically plausible materials:
- Aircraft paint with controlled roughness, panel seams, and subtle imperfections.
- Cockpit glass with realistic Fresnel reflection and transparency.
- Metal details with believable brushed/anodized roughness.
- Bark, foliage, rocks, riverbanks, and bridge surfaces with believable scale, leaf translucency, and color variation.
- Physical water with true dielectric Fresnel reflections (IOR 1.333) and Beer-Lambert depth-dependent absorption from clear shallows to deep emerald-teal water.

## Environment
Construct a coherent location large enough for the plane's full flight path at plausible speeds.

Include:
1. A broad takeoff area on a calm mountain lake with natural bathymetry.
2. A connected river channel or gorge extending ahead into the landscape.
3. Dense natural jungle along banks and mountain slopes, using multiple real scanned tree and understory species with varied height, rotation, silhouette, and foliage tone.
4. Several mountain layers, with weathered rocky cliffs and forested ridges.
5. One clearly readable arch bridge spanning a side channel or gorge.
6. A second, more distant suspension bridge that helps establish scale in the final wide view.
7. Irregular shorelines, mossy boulders, exposed rocks, and visibly clearer shallow water near the banks.

Place bridges naturally within the geography and give them visible structure: decks, supports, arches or cables, and connections to the land. Keep both bridges safely clear of the aircraft's trajectory. The plane does not need to perform an under-bridge stunt.

Use Geometry Nodes instanced vegetation and appropriate detail levels. Avoid identical cone/blob trees, perfectly repeated spacing, floating plants, or forest scattered across the water.

The location must remain consistent between shots. Do not replace the environment or teleport the aircraft at a camera cut.

## Natural Water, Wake, and Spray
This is a key quality requirement — the water must look completely natural and physically grounded:
- Use true physical dielectric Fresnel water (IOR 1.333) with depth-dependent Beer-Lambert optical absorption, sky/mountain mirror reflections at grazing angles, and clear rocky shallows near shore.
- Build multi-scale organic wind-driven ripples and capillary normal detail using non-periodic noise/Voronoi fields. Never use periodic striped wave bands that create artificial corduroy patterns on the lake.

While the floats contact the water:
- Both floats should sit at a convincing depth and attitude.
- Generate a dispersive Kelvin V-wake originating at the actual float contact locations.
- Add organic lacy cellular foam trails that expand and dissipate naturally behind the moving aircraft.
- Create fine glistening ballistic spray that responds to speed and float contact rather than remaining at a constant intensity.
- Give spray droplets natural arcs, gravity, drag, motion-blurred streaks, and gradual fading.
- Preserve the wake on the lake surface behind the aircraft rather than moving the wake rigidly with the plane.

During liftoff:
- Let the floats separate from the surface smoothly.
- Reduce new spray as contact ends.
- Leave a short residual trail of glistening falling droplets from the keels.
- Let the existing wake continue to spread and fade on the lake.
- Stop spawning water-contact effects once the plane is airborne.

Use an efficient localized simulation, baked effect, particles, animated geometry, or a combination that renders reliably while holding up cleanly at camera distance. Avoid spray that looks like opaque white snowballs, static smoke, giant beads, or a permanent jet attached to an airborne plane.

## Aircraft Motion
Animate one continuous physical trajectory through the entire sequence.

At the opening, the aircraft is already moving briskly along its takeoff run. This allows a plausible takeoff and several seconds of flight within 15 seconds.

- Accelerate smoothly across the lake, with restrained vibration and float movement.
- Transition naturally into a small nose-up attitude near takeoff speed.
- Lift off around seconds 6–7.
- Continue into a gradual climb over the river channel.
- Add a gentle coordinated bank where the river gorge curves.
- Keep enough terrain, canopy, and bridge clearance for the complete wingspan.
- Keep propeller motion continuous.

Choose speeds, acceleration, pitch, bank, and climb rate appropriate for a small floatplane. Do not make it hover, leap vertically, slide sideways, make sharp impossible turns, or fly like a slow toy.

The aircraft's altitude, attitude, and float contact must agree. It must not be buried in the lake, visually floating above it during the takeoff run, or clipping through trees.

## 15-Second Shot Plan
Use three coordinated cinematic shots with deliberate cuts. Aircraft motion and world time continue through both cuts.

### Shot 1 — Water Run
- **Time:** 0–5 seconds | **Frames:** 1–120
- A low three-quarter tracking view alongside and slightly ahead of the plane. Show the aircraft accelerating, both floats contacting the lake, a widening Kelvin wake, and sunlit spray. Mountains and natural forest move smoothly in the background. Preserve enough distance to read the aircraft as a whole.

### Shot 2 — Liftoff
- **Time:** 5–8 seconds | **Frames:** 121–192
- Cut to a compatible side/rear three-quarter tracking view. Clearly show the nose rising gently and both floats leaving the water. Falling droplets and the wake make separation unmistakable. The horizon and camera remain stable; do not hide the liftoff behind the wing or spray.

### Shot 3 — Flight and Landscape Reveal
- **Time:** 8–15 seconds | **Frames:** 193–360
- Follow from a slightly elevated rear three-quarter angle as the aircraft climbs over the river. Ease the camera outward and upward to reveal the winding water, natural jungle canopy, mountains, and bridges below and alongside the flight path.
- The plane stays large enough to recognize in the final composition. Finish with a strong landscape-and-aircraft hero frame, while flight continues naturally. Do not freeze the last seconds, fade to black, or insert an end card.

## Camera and Lighting
Use plausible cinematic lenses, approximately 35–70 mm depending on the shot. Avoid extreme wide-angle distortion and excessive telephoto compression that flattens the setting.

Use smooth position and orientation curves, stable tracking targets, and intentional framing. No random shaking, camera roll, abrupt acceleration, unintended zooming, or camera intersections.

Use restrained depth of field. The plane and the main water-contact action must remain readable. Distant atmospheric depth should come from lighting and haze as well as focus.

Light the scene with one consistent early-morning sun direction and balanced sky illumination. Favor soft warm highlights on the aircraft and spray, cooler distant mountains, and visible detail in shaded foliage. Avoid clipped white water, crushed jungle shadows, overly orange light, or extreme saturation.

## Final Render Settings
- **Duration:** exactly 15.000 seconds
- **Frame rate:** constant 24 fps
- **Frame range:** 1–360 inclusive
- **Resolution:** 1920 × 1080, rendered at 100%
- **Aspect ratio:** 16:9
- **Final renderer:** Blender Cycles
- **Final samples:** 128, with denoising enabled
- **Color management:** AgX when supported by the installed version
- **Motion blur:** enabled, with a starting shutter value around 0.5 frame; adjust only if needed to prevent distracting propeller artifacts
- **Procedural variation seed:** 42
- Render an image sequence first, then encode the MP4.
- **Final encoding:** H.264, high quality, constant 24 fps, `yuv420p`, web-friendly playback
- No titles, captions, logos, watermarks, or UI overlays.

Preview renders may use reduced resolution and sampling. Restore the specified final settings before rendering the complete animation. Do not upscale a low-resolution preview and present it as the final render.

## Implementation and Project Structure
Produce an organized, reproducible project:
- `build_scene.py`: creates or assembles the complete Blender scene.
- `seaplane_scene.blend`: editable final scene with configured cameras, animation, effects, and rendering.
- `scene_spec.json`: timing and layout specification, required if a Three.js preview is used.
- `assets/`: downloaded assets and textures.
- `preview/`: inspected preview images.
- `renders/frame_0001.png` through `frame_0360.png`.
- `output/seaplane_takeoff_15s.mp4`: finished encoded video.
- `output/hero_frame.png`: a full-resolution image from the final flight shot.
- `asset_sources.txt`: asset provenance and licenses.
- `README.txt`: concise build, resume-render, and encoding instructions.

Make scripts safe to rerun. Do not delete completed renders when rebuilding or resuming. Embed or correctly package textures and assets so the final project reopens without missing dependencies.

## Visual Review and Completion
1. Confirm the scene scale, route, camera cuts, and asset availability.
2. Build the complete animation before committing to the full render.
3. Render previews around frames 1, 73, 121, 157, 193, 289, and 360. Include views before and after float separation.
4. Open and visually inspect the previews using available image-viewing tools. Verify that trees look completely natural (real botanical leaves and branches, zero blob/cone geometry) and water looks physically natural (organic ripples, realistic Fresnel reflections, clean foam and spray). Correct any visible issues before full rendering.
5. Check motion with a low-cost preview animation. Ensure the plane continues smoothly through camera cuts and the wake stays on the water.
6. Restore final settings and render all 360 frames.
7. Monitor the render process until it exits. A running background job is not a completed video.
8. Retry failed or missing frames without re-rendering every successful frame.
9. Encode the finished MP4 and verify it decodes correctly.
10. Check dimensions, constant frame rate, decoded frame count, and 15-second duration using `ffprobe`.
11. Inspect representative final frames and report verified specs.

## Final Response
Lead with the finished MP4 path when it exists. Also provide the hero frame, `.blend`, source scripts, and concise run instructions. State the verified duration, dimensions, frame rate, frame count, renderer, and render device.

Begin implementation now.
