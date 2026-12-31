"""Chase views of the road set: blender -b -P scripts/render_road.py -- OUTPUT_DIR [car]"""
import sys
from pathlib import Path

import bpy

sys.path.insert(0, str(Path(__file__).resolve().parent))
import render_common as rig  # noqa: E402
from render_winter import place  # noqa: E402

LAMPS_Y = (6, -22, -78, -106)


def day_light():
    rig.world((0.55, 0.68, 0.90), 0.9)
    sun = bpy.data.lights.new("sun", "SUN")
    sun.energy, sun.angle = 3.0, 0.05
    item = bpy.data.objects.new("sun", sun)
    item.rotation_euler = (0.8, 0.3, 0.5)
    bpy.context.scene.collection.objects.link(item)


def night_light():
    rig.world((0.045, 0.07, 0.14), 0.9)
    for y in LAMPS_Y:
        rig.area_light((5.5, y, 6.3), (0, y, 0), 420, 1.2, (1.0, 0.72, 0.42))
    for y in (-39, -49, -60):
        rig.area_light((0, y, 4.8), (0, y, 0), 160, 2.0, (1.0, 0.80, 0.55))
    rig.area_light((-3.0, 4.0, 2.4), (0, 0, 0.6), 110, 1.0, (0.55, 0.70, 1.0))


def wet_road():
    for name in ("Asphalt",):
        shader = bpy.data.materials[name].node_tree.nodes["Principled BSDF"]
        shader.inputs["Roughness"].default_value = 0.17


def stage(mood, car):
    rig.reset(40, (1280, 590))
    day_light() if mood == "day" else night_light()
    bpy.context.scene.view_settings.exposure = 0.45 if mood == "day" else 0.0
    place("road", (0, 0, 0))
    rig.clearcoat(rig.import_car(car))
    if mood == "night":
        wet_road()
    rig.camera((0.0, 10.4, 3.3), (0.0, -10.0, 0.35), 35)


if __name__ == "__main__":
    args = sys.argv[sys.argv.index("--") + 1:]
    car = args[1] if len(args) > 1 else "alpine"
    for mood in ("day", "night"):
        stage(mood, car)
        rig.shoot(Path(args[0]) / f"chase_{mood}.png")
