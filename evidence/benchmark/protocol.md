# Matched modeling benchmark, frozen 2026-12-31 before either run

Same model (Sonnet), same task text, at most 15 tool calls, one attempt each. The only difference: one run reads
this skill first; the other may not read the repository or any skill.

Task: an original mobile-game sports coupe as one Sculta 0.6.0 source with four separately grouped wheels.

Pass criteria, measured from the exported GLB by `scripts/grade_model.py`:
1. Strict Sculta build succeeds.
2. Nodes WheelFrontLeft, WheelFrontRight, WheelRearLeft, WheelRearRight exist.
3. Lowest point within 5 mm of the ground.
4. Front wheels at -32, 0 and +32 degrees do not intersect any non-wheel part.
5. At most 30,000 triangles.

Visual quality is judged separately, is not blind, and is one person's (the grader's) opinion.
