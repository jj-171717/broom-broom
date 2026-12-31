"""Alpine chalet scene: blender -b -P scripts/render_winter.py -- OUTPUT_DIR [car]"""
import sys
from pathlib import Path

import bpy

sys.path.insert(0, str(Path(__file__).resolve().parent))
import render_common as rig  # noqa: E402

PINES = [(-9.5, 7, 1.15), (-12, 12, 1.0), (8.5, 9, 1.35), (11.5, 6, 0.9), (13, 15, 1.2),
         (-15, 4, 0.8), (6, 19, 0.85), (-4, 22, 0.9), (17, 10, 1.0), (-19, 16, 1.25)]
SHOTS = {
    "hero": ((5.2, -5.6, 1.45), (-0.15, 0.1, 0.72), 52),
    "tail": ((4.6, 6.4, 1.9), (0.0, 0.3, 0.75), 55),
    "front": ((0.0, -8.0, 1.25), (0, 0, 0.75), 70),
    "profile": ((12.0, 0.0, 1.2), (0, 0, 0.75), 80),
}


def place(name, position, scale=1.0, turn=0.0):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=str(rig.ROOT / "models" / "exports" / f"{name}.glb"))
    items = [item for item in bpy.data.objects if item not in before]
    anchor = bpy.data.objects.new(name, None)
    bpy.context.scene.collection.objects.link(anchor)
    for item in items:
        if item.parent is None:
            item.parent = anchor
    anchor.location, anchor.scale, anchor.rotation_euler.z = position, (scale,) * 3, turn


def winter_light():
    rig.sky_image(rig.ROOT / "renders" / "hdri" / "snowy_field_2k.hdr", 0.6, 1.1)
    sun = bpy.data.lights.new("sun", "SUN")
    sun.energy, sun.color, sun.angle = 2.2, (1.0, 0.93, 0.82), 0.08
    item = bpy.data.objects.new("sun", sun)
    item.rotation_euler = (0.85, 0.15, 0.75)
    bpy.context.scene.collection.objects.link(item)


def stage():
    rig.reset(48, (1600, 1000))
    winter_light()
    place("winter", (0, 0, -0.012))
    place("chalet", (-6.2, 14.5, 0), 1.0, -0.3)
    for index, (x, y, scale) in enumerate(PINES):
        place("pine", (x, y, 0), scale, index * 1.7)


if __name__ == "__main__":
    args = sys.argv[sys.argv.index("--") + 1:]
    stage()
    car = args[1] if len(args) > 1 else "alpine"
    rig.clearcoat(rig.import_car(car))
    for shot, (position, target, lens) in SHOTS.items():
        rig.camera(position, target, lens)
        rig.shoot(Path(args[0]) / f"{car}_{shot}_winter.png")
