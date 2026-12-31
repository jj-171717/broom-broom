---
name: mobile-racing-art
description: Use when designing, implementing or reviewing realistic street-racing vehicles, environments, driving animation, garage flows, HUDs or graphics performance in Unity 6 URP for Android and iOS.
---

# Direct a mobile race

**Model exclusively in [Sculta](references/sculta.md), never Blender.** Retain editable .sculta source and a strict scene export. If the CLI is unavailable, install the pinned free version when authorized or deliver source with the export marked unverified.

1. Inspect project versions, renderer, axes, UI stack and target phones. Preserve working systems. Name the player's first action, road cue and measurable failure.
2. Lock original proportions, finish, lighting and one UI accent. Record input rights. Example briefs cover the [coupe](briefs/coupe.md), [city](briefs/city.md) and [interface](briefs/interface.md).
3. Open only relevant guides. Test the risky case first. Deliver working files with dependency paths, scene wiring and an entry point. Separate rules from visuals, name units and keep functions ≤15 physical lines excluding brace-only lines. Put each statement on its own line, including guard returns.
4. Compare fixed garage, chase and worst-case views at phone size before and after a targeted fix. Check clay, moving reflections and final lighting. Try interrupted fades with held touches, reduced motion and a cheaper thermal fallback with an explicit trigger.
5. Report reproduction steps, expected and actual outcomes, and gaps. Separate offline math, Unity import, Play Mode, visual judgment and sustained device measurements.

| Task | Open | Gate |
|---|---|---|
| Match a shown car | [Method](references/modeling-method.md) · [Alpine guide](references/alpine-restomod.md) | Overlay follows the reference |
| Split the work | [Team](references/team.md) | One writer per file, renders in turn |
| Shape and import | [Vehicle](references/vehicle.md) | Measured wheel fit and clean reflection sweep |
| Paint and optics | [Materials](references/materials.md) | Readable in shade and glare |
| Route | [Environment](references/environment.md) | Exit readable before commitment |
| Rig and feedback | [Motion](references/motion.md) · [Unity examples](unity/README.md) | Direction, full travel, pause and recovery |
| Garage to results | [Interface](references/ui.md) | One destination and input owner |
| Cost | [Mobile](references/mobile.md) | Repeatable hot run with recorded percentiles |
| Precedents | [Research](references/research.md) | Distinguish documented techniques from proposals |

When using a team, the director decides the brief and accepts the actual views. A scout checks sources, counts and device logs. A builder owns one bounded change with a failing case and rerun. A fresh reviewer tries the entry point, checks the diff and flags severity, reproduction and missing evidence before acceptance. Use available equivalents transparently. With one agent disclose self-review. Keep one writer per file and heavy runs sequential.
