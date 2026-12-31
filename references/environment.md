# Stage a road the driver can read

Block the [Tideglass route](../briefs/city.md) from the cockpit or chase view. Collect owned references of construction joints, lane paint, drainage, sign heights and window spacing in one district. Derive a modular bay from a real door or storey. Snap kerbs and collision separately from render seams. Drive the greybox before adding buildings.

**Sightline test.** At 30 m/s, one second to react and 6 m/s² deceleration, slowing to 15 m/s takes 30 + (900 − 225)/12 ≈ 86 m from first cue. Add a margin for wet handling and touch latency, then test actual braking. Move trucks and gantries out of the inside sightline. Repeat in grayscale with rain, opponents and HUD. The next direction must read even with emissive signs off.

## Compose in depth

- Near field gets drain cuts, aggregate normals, worn line edges and expansion joints. Place tyre polish on paths and grime where water settles. Use actual geometry for kerbs and silhouettes. Bake displacement into normals elsewhere. Avoid parallax on grazing roads until a moving capture proves stability and cost.
- Middle distance gets rhythmic bays, recessed doors, lit work areas and grouped loading props. A closed gate with a queue of empty pallets suggests the district's use. Vary occupied windows by atlas or vertex colour. Group repeated mesh/material pairs by visibility cell.
- Far skyline gets low-frequency silhouettes and distance fog matched to horizon colour. Use one animated crane beacon or a cloth strip as a wind cue. Freeze distant motion on low. Keep poles out of the centre at the apex.

## Light in passes

1. Set sky, key and exposure with a grey car. Keep tunnel entry dark enough to read as enclosure. Stage several baked pools and progressively brighter wall strips toward the exit. Test both directions. Use probes along the lane for moving diffuse response, separate baked cubemaps inside and outside, and check blending support on the selected renderer.
2. Ground tyres with a small soft alpha patch aligned to each ground hit. Shrink and fade with distance to the surface, hide when airborne. Use baked contact occlusion for buildings and short main-light shadows for moving shapes. Profile SSAO with its depth/normal requirements before enabling it.
3. Paint a wetness mask where pavement dips. Increase smoothness, darken diffuse slightly and break the reflected sky with two scales of normal. Fake lamp streaks with authored road highlights only where the view holds. A planar camera draws the scene again. Default to probes. Screen-space reflections require a compatible implementation and lose offscreen objects.
4. Limit rain to a camera-local pooled volume with wind and wheel spray linked to speed and wetness. Cull spray near the lens. Avoid stacks of transparent mist. Compare with fog only. Bloom should enlarge a lamp core slightly without joining two brake lights or erasing lane paint. Capture a bright exit with bloom disabled as the control.

## Underpass example

![Day chase](../sample/road/chase_day.jpg)
![Wet night chase](../sample/road/chase_night.jpg)

[road.sculta](../models/env/road.sculta) keeps the way through readable with a lit mouth edge, receding wall lamps,
unbroken lane marks and chevrons on the outside of the next bend. Render with `scripts/render_road.py`, then
measure the pixels with `scripts/check_route.py DAY NIGHT`. These are Blender stills: no rain streaks, motion or speed test.
