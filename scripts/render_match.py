"""Render a car from the cameras solved by fit_reference.py, for overlay comparison.

blender -b -P scripts/render_match.py -- method/alpine_fit.json alpine OUTPUT_DIR
"""
import json
import sys
from pathlib import Path

import bpy
from mathutils import Matrix

sys.path.insert(0, str(Path(__file__).resolve().parent))
import render_common as rig  # noqa: E402

SKY = rig.ROOT / "renders" / "hdri" / "snowy_field_2k.hdr"


def matched_camera(spec, size):
    angle = sum(value * value for value in spec["rotvec"]) ** 0.5
    rows = Matrix.Rotation(angle, 3, [value / angle for value in spec["rotvec"]])
    flip = Matrix(((1, 0, 0), (0, -1, 0), (0, 0, -1)))
    data = bpy.data.cameras.new("match")
    data.sensor_fit, data.sensor_width = "HORIZONTAL", 36
    data.lens = spec["focal_px"] * 36 / size[0]
    item = bpy.data.objects.new("match", data)
    item.matrix_world = Matrix.Translation(spec["position"]) @ (rows.transposed() @ flip).to_4x4()
    bpy.context.scene.collection.objects.link(item)
    bpy.context.scene.camera = item


def add_sun():
    sun = bpy.data.lights.new("sun", "SUN")
    sun.energy, sun.angle = 2.0, 0.15
    item = bpy.data.objects.new("sun", sun)
    item.rotation_euler = (0.8, -0.35, -0.5)
    bpy.context.scene.collection.objects.link(item)


def render(fit, car, output):
    size = fit["image_size"]
    for name, spec in fit["cameras"].items():
        scene = rig.reset(64, (size[0] * 2 // 3, size[1] * 2 // 3))
        scene.render.film_transparent = True
        rig.sky_image(SKY, 0.0, 1.0)
        rig.clearcoat(rig.import_car(car))
        add_sun()
        matched_camera(spec, size)
        bpy.context.view_layer.update()
        rig.shoot(output / f"{car}_{name}_match.png")


if __name__ == "__main__":
    args = sys.argv[sys.argv.index("--") + 1:]
    render(json.loads(Path(args[0]).read_text()), args[1], Path(args[2]))
