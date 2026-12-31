"""Garage, silhouette and night renders of the exported GLBs.

blender -b -P scripts/render_garage.py -- OUTPUT_DIR day|night|mask [car ...]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import render_common as rig  # noqa: E402

CARS = ("vesper", "kronen", "hansa", "alpine")
VIEWS = {
    "side": ((13.0, 0.0, 0.95), (0, 0, 0.70), 85),
    "front34": ((5.4, -7.0, 2.1), (0, -0.1, 0.58), 68),
    "rear34": ((5.4, 7.0, 2.2), (0, 0.1, 0.62), 68),
}
MOODS = {
    "day": ((0.42, 0.45, 0.50), 0.75, (0.20, 0.21, 0.22), 1.0),
    "night": ((0.05, 0.07, 0.12), 0.6, (0.035, 0.04, 0.05), 0.34),
    "mask": ((1, 1, 1), 1.0, (0.2, 0.2, 0.2), 0.0),
}


def softboxes(level):
    rig.area_light((0, 0, 4.2), (0, 0, 0), 260 * level, 4.5)
    rig.area_light((4.0, -0.5, 1.9), (0, 0, 0.6), 130 * level, 3.0)
    rig.area_light((-4.0, 1.0, 2.4), (0, 0, 0.6), 130 * level, 3.0, (0.75, 0.85, 1.0))
    rig.area_light((2.0, -5.0, 0.8), (0, -1.5, 0.4), 90 * level, 1.5)
    rig.area_light((-1.5, 5.0, 2.2), (0, 1.5, 0.7), 140 * level, 1.5, (1.0, 0.72, 0.45))


def stage(mood):
    color, strength, floor, level = MOODS[mood]
    scene = rig.reset(20 if mood != "mask" else 4, (960, 540))
    rig.world(color, strength)
    if mood == "mask":
        scene.render.film_transparent = True
        return
    gloss = 0.45 if mood == "day" else 0.22
    rig.block("floor", (60, 60, 0.1), (0, 0, -0.05), rig.material("floor", floor, gloss))
    softboxes(level)


def render(car, mood, output):
    stage(mood)
    rig.import_car(car)
    views = ("side",) if mood == "mask" else tuple(VIEWS)
    for view in views:
        position, target, lens = VIEWS[view]
        rig.camera(position, target, lens)
        rig.shoot(output / f"{car}_{view}_{mood}.png")


if __name__ == "__main__":
    args = sys.argv[sys.argv.index("--") + 1:]
    for name in args[2:] or CARS:
        render(name, args[1], Path(args[0]))
