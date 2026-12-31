# Parallel modeling team

Sculta is a command, not a studio window, so each helper can run its own copy. Split only when parts are
independent and the user accepts the extra usage.

| Role | Owns one file | Done when |
|---|---|---|
| [Car researcher](../agents/car-researcher.md) | research notes | Dimensions have sources; unknowns are marked |
| Director | art brief and landmarks | Gates and hard points are written |
| Body | `models/cars/NAME.sculta` | Overlay outline follows the reference |
| Wheels | `models/kit/wheels.sculta` and `models/cars/NAME.extra` | Clearance passes at every pose |
| Scenery | `models/env/SET.sculta` | Set builds in strict mode |
| Fresh reviewer | nothing | Opens renders and overlays, lists faults |

Rules: the director fixes hard points before anyone models. One writer per file. The builder script assembles
the parts. Run renders one at a time, because one render already uses every core.

**Measured on a 4-core container:** building one car at both tiers took 2.6 s, four winter shots took 270 s,
and the same shots with `DRAFT=1` took 23 s. Parallel helpers can save authoring time, not render time.
This team layout has not been timed against one agent.
