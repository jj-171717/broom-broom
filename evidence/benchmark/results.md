# Modeling benchmark result, 2026-12-31

![Without the skill, then with it](renders.png)

| Criterion | Without | With |
|---|---|---|
| Strict build | pass | pass |
| Four wheel groups | pass | pass |
| Lowest point | 0.0 mm | 0.0 mm |
| Front-wheel intersections at -32, 0, +32 | 0 | 0 |
| Triangles (limit 30,000) | 12,252 | 13,468 |
| Tool calls used (limit 15) | 12 | 13 |
| Total agent tokens | 103,730 | 115,728 |

**Result: a tie on every frozen criterion.** The skill run used 12% more tokens. Its body looks smoother and more
shaped to the grader, who was not blind. One pair cannot show that the skill makes better cars. It also did not test
the reference-matching method, because the task gave no reference.

Sources: [with](with.sculta) · [without](without.sculta) · [protocol](protocol.md)
