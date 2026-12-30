# Mandatory model workflow

AI may suggest dimensions, source text or reference sketches. Limit companion tools to texture work, inspection, rendering, import, rigging and animation.

## Reproduce the sample

Use Node 18+ and the official MIT package. From the repository root, with network permission for the first install, run

```sh
npx --yes sculta-3d@0.6.0 eval --unit m --strict --scene --out cinder-check.glb --render check.png --view quad --size 1024 sample/cinder.sculta
```

[CLI reference](https://github.com/wrong-nebula/sculta/blob/main/docs/reference/cli.md) · [Language and formats](https://github.com/wrong-nebula/sculta/blob/main/docs/reference/language-and-formats.md)

1. Define metre hard points and axle orientation in Z-up source. Put station profiles at extrema and inflections. Sculta lofts along Z. Rotate the finished loft onto the longitudinal axis before cutting wheel wells. Keep corresponding profile indices aligned. Inspect the quad view for twisted strips.
2. Build one arch with a transverse cylinder cutter and a darker return. Check thickness with a section. Keep each wheel separate. Use named materials and unwrap the surfaces that take maps. Reuse section definitions for simplified variants. Avoid destructive cleanup of the only master.
3. Evaluate after each major operation. Fix strict failures at the offending operation. Inspect bevel warnings, contact overlaps, shading and silhouette even when strict passes. Export with --scene so earlier parts survive. Sculta checks do not prove tyre clearance, UV density or correct scale in Unity.
4. GLB converts to metres and Y up. Inspect accumulated node transforms and mesh instances. Verify actual TEXCOORD_0, material indices and image bytes. Material factors are linear. A colour factor alone is untextured. Attach texture images after final geometry export, keeping original position and index buffers unchanged. Inspect packed maps again after any re-export.
5. [Import and measure](vehicle.md). Keep a native source, the exact exporter version, a front/side/chase inspection and any separate map recipe. Budget the visible assembly, including repeated parts.

## Texture pass

From the same directory run

```sh
python3 scripts/finish.py cinder-check.glb cinder-finished.glb "Vermilion hull metallic"
```

This standard-library step adds a deterministic 256 × 256 sRGB grain map to the unwrapped hull. The paint factor tints the map. It rejects missing UVs or an absent material. Keep a fresh source export because this utility expects one binary buffer and no pre-existing images. It does not generate geometry, baked normals or a full texture set.
