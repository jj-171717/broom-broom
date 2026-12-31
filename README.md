# Mobile Racing Art

A Codex skill for directing and implementing original Unity 6 URP street racers on Android and iOS. Start with a player action and a road cue. End with the same view at speed, an interruption test and a device budget.

**Sculta is mandatory for all 3D modeling.** See the [Sculta workflow](references/sculta.md) for the pinned CLI and [Cinder S brief](briefs/coupe.md) for the design.

[Cinder S model and views](sample/README.md) · [Evaluation results](evidence/results.md) · [Checks and limitations](evidence/checks.md)

![Cinder S in four Sculta views](sample/preview.png)

## Cars and method

![Alpine widebody restomod](sample/alpine/hero.jpg)

[Alpine reference and step-by-step guide](references/alpine-restomod.md) · [Match-a-reference method](references/modeling-method.md) · [Modeling team](references/team.md)

Four cars (Vesper R, Kronen CS, Hansa Touring, Alpine) build from [one shared kit](models/kit/defs.sculta) with `python3 -B scripts/build_cars.py`.

## Install

Use a fresh destination and Python 3.10+ for checks. The repository is named broom-broom. The skill directory must match its activation name.

```sh
mkdir -p "$HOME/.agents/skills"
git clone https://github.com/jj-171717/broom-broom.git "$HOME/.agents/skills/mobile-racing-art"
cd "$HOME/.agents/skills/mobile-racing-art"
python3 -B scripts/validate.py
python3 -B -m unittest discover -s scripts
```

For a project-only install, copy the same directory into the project's .agents/skills/mobile-racing-art instead. Start a fresh Codex session and select $mobile-racing-art. No other skill is required. Install Node 18+ for Sculta. Use a project with Unity 6, URP, uGUI, TMP essentials and Unity Test Framework for the [C# samples](unity/README.md). Copy only the unity directory into Assets/RacingArt.

## Try it

- “$mobile-racing-art Design an original 2+2 for this existing chassis. Build one Sculta body and wheel set. Show the strict export, UVs and full-lock clearance before detailing.”
- “$mobile-racing-art Review my wet tunnel chase capture. Preserve turn visibility on the minimum Android. Propose one measured experiment with a rollback threshold.”
- “$mobile-racing-art Wire my wheel telemetry and garage panels. Test reverse over a crest, tapping Race twice, reducing motion mid-fade and resuming from background.”

## Find the work

- [Skill entry point](SKILL.md) · [Research and source links](references/research.md) · [Mobile budget worksheet](references/mobile.md)
- [Car](briefs/coupe.md) · [Tideglass at dusk](briefs/city.md) · [Garage and race layout](briefs/interface.md) · [State transitions](references/ui.md)
- [Frozen rubric](evidence/protocol.md) · [Checkpoint](CHECKPOINT.md)

## Scope and evidence

This is a skill, an asset study and integration examples. Supply the game's physics, UI artwork, controls, scene loading and platform telemetry. Treat all budgets as proposed experiments. Do not infer native performance from editor or offline checks. The lightweight validator understands this repository's two-line metadata, relative Markdown links and conventional Allman C# layout. It skips raw benchmark answers. For a separate syntax check install tree-sitter 0.27.0 and tree-sitter-c-sharp 0.25.1 and run `python3 scripts/check_csharp.py`. Neither check compiles C#.

The [self-improving game development skill](https://github.com/jj-171717/self-improving-game-dev/tree/bc1cf64/skills/self-improving-game-dev) informed three checks here — bounded pools, identical runs across frame rates and crash-camera recovery. Its earlier web game did not establish phone results. Keep new lessons in the project's own log with build, reproduction and evidence. See [realistic 3D assets](https://github.com/jj-171717/self-improving-game-dev/tree/bc1cf64/skills/realistic-3d-assets) for upstream inspection practices. Referenced games and third-party tools remain their owners' work. No commercial game assets are bundled.
