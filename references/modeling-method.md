# Match a reference: measure, build volumes, overlay, repeat

Use this whenever someone shows the car they want. A first attempt made from a written description of the
photos had the right parts and the wrong shapes. Measuring the photos fixed stance, lamp position and roof height.

## Gates

Pass each gate before starting the next. Show the person the overlay, not only the clean render.

1. **References.** Get three or more views with different angles (front 3/4, rear 3/4, front or side).
   Keep them private unless you have the right to publish them. Never copy badges, plates or brand lettering.
2. **Measure.** Mark the same points in each photo: wheel hubs, tyre ground contacts, lamp centres, mirror,
   tail lamps, plate, roof peak. Write them to a JSON file like [this one](../method/alpine_landmarks.json), then run
   `python3 scripts/fit_reference.py FILE` (needs NumPy and SciPy). It solves each camera and the car's hard
   points together, with the wheelbase fixed for scale. The error only shows how well the same
   hand-picked points agree. It does not validate the car, and a bad label can hide in a free camera. Judge the
   overlay. In the JSON, x is right, y is negative forwards, z is up. A label starting `-` or `+` mirrors x,
   `pose` is a rough camera position, and `priors` hold a guessed value and how far it may move.
3. **Blockout.** Loft only a narrow core. Sweep each fender and haunch as its own tapered volume and join them
   with `smooth_add(volume, r, voxel_size=0.017)`. Cut wheel wells and intakes after blending, then `decimate`.
   Gate: `scripts/render_match.py`, then `scripts/compare.py`. The outline must follow the photo.
4. **Surface.** Look at the reflections from the matched cameras. Flat patches, ridges and pinches show there first.
5. **Parts.** Glass, arches, lamps, grille, wheels, then luggage. Overlay again after each group.
6. **Light.** Coated paint and an image-based sky. Without both, dark paint reads black.
7. **Prove it fits.** `scripts/check_clearance.py` (samples body and arches only), then `blender -b -P scripts/check_exports.py`.

## What went wrong here, so check for it

| Seen | Cause | Fix |
|---|---|---|
| Arches looked like pipes stuck on | A tube along the arch | Revolve a tapered arch section and blend fenders into the body |
| Lamps disappeared | A rounded fender cap extended past the lamp face | Start the fender sweep behind the lamp |
| Tail lamps and straps vanished | Blended volumes grew past them | Re-check surface depth after changing volumes |
| Front tyres cut the body at full lock | Wheel wells too shallow and narrow | Sample both travel limits and every steering angle |
| Car sat 5 to 7 cm below ground | Full-circle arch liners | Clip liners above the floor, then check the lowest vertex |
| `cyl(..., axis=x)` failed | A variable named `x` shadowed the axis | Quote it: `axis="x"` |
| Scene failed to build | More than 8,192 macro calls | Use coarser grids or instances |

## Limits

- Sculta blends and lofts volumes. It has no sculpt brush or interactive control cage, so crisp character
  lines and panel gaps take explicit geometry. Do not promise photo-real results.
- The matched render is a Blender preview, not Unity URP or a phone.

## Background reading

[Sculta language reference](https://github.com/wrong-nebula/sculta/blob/main/docs/reference/language-and-formats.md) ·
[Camaro body tutorial (hard lines, then panels)](https://s3.amazonaws.com/gc-p/files/12144/2010_Camaro_Body_Tutorial.pdf) ·
[Autodesk Alias surface evaluation](https://help.autodesk.com/cloudhelp/2014/ENU/Alias/files/GUID-9DD73E22-A5EF-4952-BB84-2CEE2109993C.htm)
