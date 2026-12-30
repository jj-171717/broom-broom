# Cinder S · original Sculta study

[Textured GLB](cinder.glb) · [Editable geometry](cinder.sculta) · [Raw export](cinder-source.glb) · [Rebuild instructions](../references/sculta.md)

![Front, side, top and isometric](preview.png)
![Rear lamp and diffuser view](rear.png)

These are Sculta geometry previews before the grain map is attached. They show the stance, arch openings, cabin and split lamp signature. The dark shoulder line and roof pillars need a moving reflection check in Unity. The interior and brake assemblies are simplified. No sourced car mesh, image or logo was used.

## Integration

The static GLB has four wheel groups at X ±0.80, Y 0.34 and Z ±1.34 m. Use [neutral wrappers](../unity/README.md) at those centres. Preserve world pose when parenting. Put each corresponding caliper under steering and each wheel group under spin. Start with .34 m radius, .045 m bump, .040 m rebound and ±32° steering for the tested front envelope. The generic component defaults allow more travel. Check chassis roll, shadows, collider alignment and opposite corners in Unity.

## Measured offline

- Sculta 0.6.0 strict export passed for 81 parts. Body bounds 4.46 × 1.89 m in plan, roof 1.29 m above ground. The hull unwrap reported 49 charts and zero inverted triangles.
- 50 mesh definitions, 15,402 unique triangles, **27,762 triangles with instances** and 17 materials. This exceeds the proposed low-tier hero count. Merge static parts by compatible material and derive LODs before racing a full grid.
- The GLB contains a 256 × 256 RGB base-colour grain texture on the hull. Other surfaces use material factors. Khronos gltf-validator 2.0.0-dev.3.10 reported zero errors and warnings and one informational unused tangent because no normal map is bound.
- The first Sculta views exposed open fender tops and later a detached sill. Raised crowns and extended sill returns corrected those issues. The caliper intersected the rotating assembly. Reducing its depth and moving it in the wheel now leaves front-right static gaps of 6 mm to spokes, 10.4 mm to rim and 3 mm to disc. Trim, lighting and shell parts intentionally overlap at assembly seams. Strict per-part validity does not guarantee assembly clearance.

To repeat the sampled checks, append [queries](clearance.sculta) to the source from this directory.

```sh
cat cinder.sculta clearance.sculta | npx --yes sculta-3d@0.6.0 eval --strict --scene -
```

At the front right, nine samples per direction through ±32° at bump and rebound gave a minimum tyre-to-shell distance of 27.1 mm. At bump the minimum liner distance was 30.1 mm. The rear-right liner gap was 113 mm at both travel limits. The rocker should overlap the body. These are discrete checks. No animation clips, physics, baked detail set, LODs or native phone validation are included.
