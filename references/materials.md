# Make reflections describe curvature

Work in linear lighting with fixed exposure and a neutral grey reference. Capture the same camera under overcast, hard sun and a moving strip. If the fender reads flat, check the reflected environment, surface normals and bevel width before increasing gloss.

| Surface | Initial URP Lit treatment | Failure check |
|---|---|---|
| Painted shell | Dielectric coloured base, smoothness .78–.9. Sample a subtle flake normal only in garage. Try Complex Lit clear coat on hero paint only. | At distance remove flake shimmer. A wet-looking plastic car needs broader environment bands. |
| Exposed alloy | Metallic 1, smoothness .55–.8, rougher recesses | Check rim lip against tyre in shade. |
| Rubber and seals | Metallic 0, smoothness .18–.32, lifted dark albedo | Read sidewall against arch without white outlines. |
| Glass | One tinted exterior shell over actual dark cabin in garage. Opaque probe approximation for distant cars. | Orbit against bright sky, check depth sorting, pillars and overdraw. |
| Lamps | Opaque reflector, small emissive core and optional lens. Keep a distinct brighter brake state. | Disable bloom. Tail, brake and indicator states must still be distinct. |

Values are art starting points. Pigment over metal behaves differently from bare metal. Avoid painting white highlights into base colour. Use a baked box-projected probe around the garage where supported. Place one long bright card overhead and dark flags alongside for shape contrast. Sweep the car past the probe boundary to expose reflection pops.

## Map contract

glTF metallic-roughness stores roughness in G and metal in B. Occlusion can share R. For a manually rebuilt [URP Lit](https://docs.unity3d.com/Packages/com.unity.render-pipelines.universal@17.0/manual/lit-shader.html) material, repack metal to R, occlusion to G and 1 − roughness to alpha. Assign the packed texture to **both** metallic and occlusion slots, smoothness source metallic alpha and scale 1. Preserve alpha on import. Do not invert again if an importer already converted it.

Use sRGB for base colour and colour emission, linear for scalar masks, Normal Map import for tangent normals. A test texel with AO .7, roughness .25 and metal 0 should become (0, .7, unused, .75). Verify green-channel orientation with a known raised bump. Test ASTC endpoints on-device. Drop a costly coat pass or variant before losing the shoulder line.
