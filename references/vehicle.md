# From hard points to a Unity prefab

## Choose the tool by the failure it removes

- Start from self-shot long-lens front, side, rear and elevated views or licensed dimensional drawings. Align axle centres and ground line across views. Mark near/far perspective errors. Draw three original roof arcs and lamp signatures over a common wheel package. Use AI for alternative sketches or Blender operator scaffolding when permitted. Lock camera, dimensions and seed for revisions. A generated turnaround can put a different door on each side.
- A local [image-to-mesh model](https://github.com/microsoft/TRELLIS.2) can suggest volume for a distant prop. Check weights, dependencies, VRAM and output rights first. Reject fused wheels, projected highlights and hallucinated backs. Compare time to correct against lofting one fender from scratch. Use [Meshroom](https://alicevision.org/) for owned, diffuse road objects with overlapping views. Moving reflections on paint defeat feature matching. Neither route proves panel continuity.
- Blender curves, Mirror and Subdivision give editable sections and repeatable variants. Sculpt only broad clay masses, then rebuild controlled loops. Script repeated rim sectors, UV checks and pivot reports. A procedural solid works for a barrier. A compound shoulder benefits from hand-placed sections. These are selection rules, no comparative speed test was run.

## Build in metres

1. In Blender use metric unit scale 1, Z up. Lay out [hard points](../briefs/coupe.md) on a locked layer. A 255/40 R19 tyre has diameter 19 × 25.4 + 2 × 255 × .40 = 686.6 mm unloaded. Set hub height from the loaded radius. At 1.60 m track the outer sidewalls span 1.855 m. Sweep steering and bump volumes before drawing the arches.
2. Place transverse sections at bumper, axle peaks, cowl, roof crown, rear glass foot and tail. Connect with continuous sill, belt and shoulder rails. Mirror half a quad cage, maintain even spacing along highlights and move poles into flat recesses. Check at 160 px wide in solid black. Reject a roof that reads as a separate block.
3. On the high master, support real openings with returns and rounded edges. Start panel seams at 3–5 mm, recess seals and add a glass lip. Give headlamps a dark bucket, reflector and focused core. Seat backs, dash top, steering rim and pillars should read through both windows. Build tyre crown, sidewall bulge, recessed barrel, rotor and stationary caliper. Keep lug count believable. Check inside the far arch.
4. Duplicate for the low mesh. Spend loops on silhouette and reflection curvature. Bake tread, grille weave and small seams where they resolve. Split hard edges at UV seams, unwrap large continuous panels, hide seams under sills. Match checker density, allow unique wear and reserve a second non-overlapping UV set for baked static scenery. Start with 16 px dilation at 2K and inspect mip bleed.
5. Freeze low triangulation and normals before [selected-to-active baking](https://docs.blender.org/manual/en/latest/render/cycles/baking.html). Bake isolated part pairs with fitted cages, inspect skew and projection leaks at handles. Use tangent normals, separate AO and [surface maps](materials.md). Compare high and low with a moving white strip. A kink in both needs cage work. A low-only kink suggests split normals, tangents or bake mismatch.

## Hand off and reject bad imports

Save an editable master. Apply scale and rotation before rigging. Parent distinct wheels to hub pivots and keep body motion separate. Export selected meshes and empties as FBX, -Z forward and Y up with unit conversion, no leaf bones. Import in a clean prefab beside a 1 m cube. Verify local +Z nose and +Y roof by driving a metre, correct conversion once at source or wrapper. For GLB use a compatible [glTFast importer](https://github.com/Unity-Technologies/com.unity.cloud.gltfast) and inspect actual shader assignments.

- [ ] Measure world bounds, axle spacing, pivot locations, ground contact and positive unit scales. Check for duplicate faces, unintended open edges, zero area, backfaces and overlapping glass.
- [ ] Import authored normals, calculate MikkTSpace tangents if compatible with bake. Inspect normal direction and seams in URP under neutral and moving light. Verify image channels, colour space, compression and mip residency.
- [ ] Make simple compound colliders. Check all four corners at full bump, rebound, lock and roll. Compare garage, chase and opponent LOD swaps. Reject disappearing tyres, light signatures or cabin holes.
- [ ] Record source revision, licence, triangles per LOD, material slots, map sizes, import settings and screenshots. Test on-device before marking game-ready.
