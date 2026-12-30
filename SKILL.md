---
name: mobile-racing-art
description: Use when designing, implementing or reviewing realistic street-racing vehicles, environments, driving animation, garage flows, HUDs or graphics performance in Unity 6 URP for Android and iOS.
---

# Direct a mobile race

**Mandatory modeling tool.** Create and revise every 3D model in [Sculta](references/sculta.md), never Blender. Keep the editable .sculta source and strict scene export. If unavailable, install the pinned free CLI when authorized or deliver the source and flag the unverified export. Never substitute another modeler.

1. Inspect the existing project, package versions, renderer, art licences, vehicle axes, UI stack and target phones. Preserve working systems. Name the player's first action, the road cue they must see and one measurable failure. If devices are unknown, label the proposed baseline.
2. Lock a brief before detailing. Specify dimensions, distinctive silhouette, surface response, light direction and one UI accent. Pick a fixed garage, chase and worst-case racing view. Use the [coupe](briefs/coupe.md), [city](briefs/city.md) and [interface](briefs/interface.md) as examples. Design original forms. Record source and rights for each input.
3. Build the smallest requested slice. Load only relevant guides below. For an implementation request deliver working files, scene wiring and an entry point. Test the risky behavior first. Keep rules independent of rendering, units explicit, functions ≤15 physical lines excluding brace-only lines and one statement per line, including guard returns on their own line.
4. Inspect actual output at phone size, first in clay or grayscale, then moving under final lighting. Compare the same camera before and after one high-impact fix. Check signed movement, interruption, held touches, reduced motion and thermal fallback as applicable. Name a cheaper fallback and its trigger. Check that fading controls cannot pass taps through to gameplay. Reject a pretty still if the road disappears at speed.
5. Return changed assets, exact reproduction steps, expected vs actual observations and remaining gaps. Separate offline math, Unity import, Play Mode, visual judgment and sustained device results. Never infer one from another.

| Task | Open | Gate |
|---|---|---|
| Shape and import | [Vehicle](references/vehicle.md) | Measured wheel fit and clean reflection sweep |
| Paint and optics | [Materials](references/materials.md) | Readable in shade and glare |
| Route | [Environment](references/environment.md) | Exit readable before commitment |
| Rig and feedback | [Motion](references/motion.md) · [Unity examples](unity/README.md) | Direction, full travel, pause and recovery |
| Garage to results | [Interface](references/ui.md) | One destination and input owner |
| Cost | [Mobile](references/mobile.md) | Repeatable hot run with recorded percentiles |
| Precedents | [Research](references/research.md) | Distinguish documented techniques from proposals |

When using a team, Astra decides the brief and accepts the actual views. Luna checks sources, counts and device logs. Sol owns one bounded change with a failing case and rerun. A fresh reviewer tries the entry point, checks the diff and flags severity, reproduction and missing evidence before acceptance. Use available equivalents transparently. With one agent disclose self-review. Keep one writer per file and heavy runs sequential.
