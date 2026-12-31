# From hard points to a Unity prefab

## Choose references and author in [Sculta](sculta.md)

- Start from self-shot long-lens front, side, rear and elevated views or licensed dimensional drawings. Align axle centres and ground line across views. Mark near/far perspective errors. Draw three original roof arcs and lamp signatures over a common wheel package. Use AI for alternative sketches or Sculta source scaffolding when permitted. Lock camera, dimensions and seed for revisions. A generated turnaround can put a different door on each side.
- Treat AI reconstructions and scans as reference research only. Never import generated geometry as a shortcut. Measure how long one corrected wheel arch takes before automating the other three. Review the [tool comparison](research.md) for limitations.
- Name every panel, glass insert, lamp and hub. Design sections from measurements. Script repeated rim sectors, UV checks and pivot reports. A procedural solid works for a barrier. A compound shoulder benefits from hand-placed sections.

## Likeness before detail

Block out the body as solid black and flat clay first, at 160 px wide, beside the reference at the same camera angle. Tick each brief feature only if someone who has not seen the brief could name it. Redo proportions before adding seams, interiors or textures. Clean measurements on a shape nobody recognises are a fail.

## Build in metres

1. In Sculta set units("m"), Z up. Lay out [hard points](../briefs/coupe.md) in a dimension table. A 255/40 R19 tyre has diameter 19 × 25.4 + 2 × 255 × .40 = 686.6 mm unloaded. Set hub height from the loaded radius. At 1.60 m track the outer sidewalls span 1.855 m. Sweep steering and bump volumes before drawing the arches.
2. Place transverse sections at bumper, axle peaks, cowl, roof crown, rear glass foot and tail. Connect with continuous sill, belt and shoulder rails. Mirror profile coordinates across the centreline. Use equal vertex counts with consistent winding and corresponding corners in each loft section. Check at 160 px wide in solid black. Reject a roof that reads as a separate block.
3. On the high master, support real openings with returns and rounded edges. Start panel seams at 3–5 mm, recess seals and add a glass lip. Give headlamps a dark bucket, reflector and focused core. Seat backs, dash top, steering rim and pillars should read through both windows. Build tyre crown, sidewall bulge, recessed barrel, rotor and stationary caliper. Keep lug count believable. Check inside the far arch.
4. Derive a low variant from the same section table with fewer stations and ring segments. Spend loops on silhouette and reflection curvature. Bake tread, grille weave and small seams where they resolve. Split hard edges at UV seams, unwrap large continuous panels, hide seams under sills. Match checker density, allow unique wear and reserve a second non-overlapping UV set for baked static scenery. Start with 16 px dilation at 2K and inspect mip bleed.
5. Freeze low triangulation and normals before high-to-low map baking in a texture-only utility such as [xNormal](https://xnormal.net/). Bake isolated part pairs with fitted cages, inspect skew and projection leaks at handles. Use tangent normals, separate AO and [surface maps](materials.md). Compare high and low with a moving white strip. A kink in both needs section work. A low-only kink suggests split normals, tangents or bake mismatch.

## Hand off and reject bad imports

Keep the Sculta source. Export the complete GLB scene, inspect in a clean prefab beside a 1 m cube with a compatible [glTFast importer](https://github.com/Unity-Technologies/com.unity.cloud.gltfast). Inspect shader assignments. Verify local +Z nose and +Y roof by driving a metre, correct conversion once at source or wrapper. Set distinct hub pivots in Unity from measured centres. Keep body motion separate.

- [ ] Measure world bounds, axle spacing, pivot locations, ground contact and positive unit scales. Check for duplicate faces, unintended open edges, zero area, backfaces and overlapping glass.
- [ ] Import authored normals, calculate MikkTSpace tangents if compatible with bake. Inspect normal direction and seams in URP under neutral and moving light. Verify image channels, colour space, compression and mip residency.
- [ ] Make simple compound colliders. Check all four corners at full bump, rebound, lock and roll. Compare garage, chase and opponent LOD swaps. Reject disappearing tyres, light signatures or cabin holes.
- [ ] Record source revision, licence, triangles per LOD, material slots, map sizes, import settings and screenshots. Test on-device before marking game-ready.
