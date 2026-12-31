# Reference model: Alpine widebody restomod

![Front three-quarter in the snow set](../sample/alpine/hero.jpg)
![Rear three-quarter with skis](../sample/alpine/tail.jpg)

Editable source: [alpine.sculta](../models/cars/alpine.sculta) and [wheel extras](../models/cars/alpine.extra).
Exports: `models/exports/alpine_lod0.glb` (garage) and `alpine_lod1.glb` (race).

The direction comes from a look the project owner likes, seen in another artist's renders (credited on the post
as onb.artdesign). Those images are not included. This is an original build with no badges or brand lettering.
It is close in stance and layout, not a match in surface quality or realism.

**Keep this look:** long low nose, short cabin set back, deep green coated paint, bolt-on wide arches, gold lace
wheels with polished lips and studs, two large and two small front lamps, side pipes, four skis and leather straps.

## How to make it, step by step

Run commands from the repository root. Needs Node 18+, Blender 4.x, Python 3.10+ with NumPy, SciPy and Pillow.

**You can rebuild this car from the repository. You cannot repeat its measurement or overlay:** those used private
photos that are not included. For your own car, supply three or more photos and write your own landmark file.
Steps 2 to 10 explain the finished source, so copy `alpine.sculta` as the starting template.

Before step 1, download the CC0 [snowy_field sky](https://polyhaven.com/a/snowy_field) 2K HDR to
`renders/hdri/snowy_field_2k.hdr`. The match and snow renders both load it.

**The outline gate is not passed yet.** The glasshouse, face, body surface, tail and ski rack visibly differ.

1. **Measure the photos.** Follow [the method](modeling-method.md). The solver gave track ±0.878 m and tyre radius
   0.329 m. The model uses ±0.862 and 0.335, adjusted by hand. Wheelbase is assumed to be 2.40 m, not measured.
2. **Set hard points** at the top of the car file: paint, wheel size, track, axle, wheel style, seats, mirror.
3. **Loft the narrow core** from `stations`: (forward position, half-width, floor, shoulder, crest, centre).
4. **Add fenders and haunches** with `sweep` along a `bezier`, using `scales` for thickness, joined by `smooth_add`.
5. **Cut** the four wheel wells, the mouth and the flat floor, then `decimate(ratio=body_keep)`.
6. **Glaze** with `glass_st`; paint the rear hardtop with `roof_st`; frame the windscreen along `a_path`.
7. **Arches.** Revolve one tapered section, keep the upper part, mirror it to four corners.
8. **Face.** Lamp pods, then reflector, flutes, cover and emitter. Grille: recess, bars, chrome surround, centre bar.
9. **Wheels** come from the [shared kit](../models/kit/wheels.sculta) with `lace = 1`; lips, stripes and studs are extras.
10. **Tail and luggage.** Lamps, straps, plate, then four skis leaned about 23° on two rails.
11. **Build** both tiers: `python3 -B scripts/build_cars.py alpine`
12. **Compare:** `blender -b -P scripts/render_match.py -- method/alpine_fit.json alpine renders/match`, then
    `python3 scripts/compare.py PHOTO renders/match/alpine_front34_match.png renders/overlay.png`
13. **Check:** `python3 -B scripts/check_clearance.py alpine`
14. **Show it in snow:** `python3 -B scripts/build_env.py`, then
    `blender -b -P scripts/render_winter.py -- renders/winter`. Set `DRAFT=1` while iterating.

## Still to improve

Panel gaps and vents, lamp and lace depth, a real snow surface and trees, texture maps, and race triangles
(26,548 is high for a phone grid; 64,976 is for the garage only).
