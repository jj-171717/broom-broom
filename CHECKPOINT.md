# Checkpoint (2026-12-31)

Branch `claude/wonderful-noether-l71on7`. `main` is unchanged.

## Recovery
Codex's reported cars, GLBs, UI and tests were not found on GitHub, in Drive search or in the container.
Its numbers are unverified. Everything below was built new. Cinder S is unchanged.

## Done, with evidence
| Item | Evidence | Kind |
|---|---|---|
| Four cars, two tiers, shared Sculta kit | `evidence/exports.json` | Blender reimport |
| 864 sampled tyre clearance queries, 0 failed | `evidence/clearance.json` | Sculta geometry |
| Alpine matched to measured photos | `method/`, `references/alpine-restomod.md` | Blender render |
| Lit underpass and bend, day and wet night | `evidence/route.json`, `sample/road/` | Blender stills |
| Garage, race, results prototype, 32 of 32 checks | `evidence/ui.json` | Chromium |
| With and without benchmark: tie | `evidence/benchmark/results.md` | One pair |

## Remaining
- Alpine still differs from the reference: glasshouse, face and grille, surface flow, tail, ski rack.
- Kronen looks generic and Hansa plain. Neither has had a reference-matching pass.
- Race tiers: Alpine 26,548 and Hansa 14,600 triangles. No texture or normal maps.
- Garage pictures are recolored by hue rotation, not real paint materials.
- No animation clips, rain streaks, garage render per paint, Unity import, Play Mode or phone test.
- The reference-matching method has not been benchmarked.

## Next action
Run one reference-matching pass on the Alpine face and glasshouse: add landmarks on the windscreen frame and grille,
re-fit, rebuild, overlay.
