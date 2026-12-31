# Verification scope

| Check | Observation |
|---|---|
| Entry point | Local install copy, front matter, relative links and Unity assembly JSON checked by scripts/validate.py |
| Python 3 | 16 passing cases covering the checker, independent motion arithmetic and texture finish |
| C# | 50 methods parsed by tree-sitter with no syntax errors or length/statement violations. This checks source structure only. |
| Unity | 11 EditMode and 5 PlayMode cases supplied. No Unity editor or licensed player runner available. C# compilation, import, rendering and test discovery remain unverified. |
| Mobile | No connected Android or iOS device. No frame rates, energy, heat, memory, touch or accessibility results measured. |
| Art | See [sample evidence](../sample/README.md) for export and view limits. |

## Run again

From a clean copy run the [README checks](../README.md), then follow the [integration tests](../unity/README.md) in a licensed Unity 6 URP project. Save Test Runner XML and console output. Capture a neutral strip sweep, front/side/chase, a full-lock bump and a transition interrupted by reduced motion. Fill in the [device worksheet](../references/mobile.md) and attach the build identifier before making runtime claims.

## Provenance

Codex coordinated. GPT-6.3-Astra set the art direction and wrote the briefs. GPT-6-Luna checked existing work, lessons and technical sources. GPT-6.2-Sol built the Sculta model and Unity components. Separate fresh Sol sessions scored paired answers and reviewed source. The named models ran through scoped agents, with the coordinator handling integration, checks and release. A discarded earlier study was excluded when Sculta became mandatory. The final model was authored from Sculta source.

Used Astra Team dedfa66, self-improving-game-dev and realistic-3d-assets bc1cf64, installed Mobile Games and Unity Testing, and Superpowers writing-skills and test-driven-development. No phone measurements were transferred from those references. See [evaluation](results.md) for prompts, raw outputs and limitations.

## Release installation

GitHub reported the public main branch at jj-171717/broom-broom. A fresh clone of e02817f into a temporary .agents/skills/mobile-racing-art directory passed the structural validator, 15 offline tests and the parser check on 50 C# methods. The pinned Sculta CLI and finish script rebuilt the textured GLB and quad preview byte for byte. Automatic skill discovery in a newly launched Codex client remains unverified.
