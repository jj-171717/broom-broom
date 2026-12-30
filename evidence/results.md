# Evaluation record

## Paired production prompts

[Protocol and scoring](protocol.md) were committed at dc8ffb4 before authoring. Each of six fresh sessions used gpt-6.2-sol at low effort with the same 450-word ceiling and one response. Baselines could only write an answer. Guided runs could read the skill and linked guides/examples. No image, engine, web or external asset tools were used for the answers. Files below are verbatim evidence, including coding mistakes and superseded workflow advice. Do not use them as implementation templates.

| Prompt and answer | Geometry | Motion | UI | Mobile | Code | Coverage | Execution | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A [baseline](raw/ink.md) | 1 | 2 | 1 | 2 | 1 | 2 | 2 | 11 |
| A [Sculta revision](raw/iris.md) | 2 | 2 | 2 | 2 | 1 | 2 | 2 | 13 |
| B [baseline](raw/ash.md) | 1 | 2 | 1 | 2 | 1 | 2 | 2 | 11 |
| B [Sculta revision](raw/umber.md) | 1 | 2 | 2 | 2 | 2 | 2 | 2 | 13 |

A fresh gpt-6.2-sol high reviewer received only the rubric and four aliases. Content can reveal the condition. Scores credit checkable instructions and excerpts. They measure neither pixels nor performance. No game was built in these probes.

- **Ink** (393 words) specified paint, a timed reverse clip, tap guard and low tier. It lacked measurements, a surface test, accessibility and interruption recovery. The inline return broke the statement convention.
- **Iris** (416) supplied dimensions, a reflection sweep, signed hub travel, immediate locking and a thermal fallback. The reviewer withheld a standalone code point because WheelVisual requires an external component. It ships [here](../unity/Runtime/WheelVisual.cs). We kept the conservative score.
- **Ash** (377) specified a timestamped freeze and thermal hysteresis. It lacked dimensions, surface validation and input ownership. Inline guards, unconditional optional effects and a slide that can start under reduced motion weakened the code.
- **Umber** (403) added a fixed-tick capture, full-screen input shield, focus transfer and a staged response to heat. It still omitted a vehicle finish test. A numbered-line recheck corrected the reviewer's initial reading of its guard. The conditional and call occupy separate lines. Both revised answers explicitly selected Sculta and retained editable source.

## Iteration and limits

The first independent reviewer scored A baseline 11 vs [draft](raw/elm.md) 13 and B baseline 10 vs [draft](raw/ochre.md) 12. B was reserved for transfer to a different scenario. The coordinator froze both prompts and inspected the raw baselines. Builders and isolated answer agents received no holdout answer or scoring hints. The second round reuses B after exposure and is a targeted rerun. Treat only the first B run as an unseen scenario for the responding agent. Different reviewers judged the baseline replay clock differently. Compare within each pair only.

The draft missed a fallback trigger and allowed taps through a fading results panel. We required an explicit downgrade and added a shield plus gameplay gate. A later user requirement made Sculta mandatory. We reran both prompts against that revision with the original baselines, then tightened wording and clarified integration. No further scores are claimed for editorial changes. With one answer per condition there is no estimate of variance or general advantage.

## Acceptance review

A separate gpt-6.2-sol high reviewer conditionally accepted the tutorial and found that settling a panel alone could permit pre-GO throttle. The guide now requires both phase and panel ownership plus a fresh touch. Mid-fade tests now step to .5 explicitly, and the shield fixture matches transparent, uncullable UI setup. The GPU Resident Drawer guidance now distinguishes camera-to-camera movement. Three failing validator probes became regression tests. See [verification](checks.md) for what actually ran.
