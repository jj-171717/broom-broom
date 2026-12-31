"""Reimport every GLB and record triangles, bounds and wheel groups.

blender -b -P scripts/check_exports.py
"""
import json
import sys
from pathlib import Path

from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
import render_common as rig  # noqa: E402

CARS = ("vesper", "kronen", "hansa", "alpine")
WHEELS = ("WheelFrontLeft", "WheelFrontRight", "WheelRearLeft", "WheelRearRight")


def triangles(meshes):
    return sum(len(poly.vertices) - 2 for item in meshes for poly in item.data.polygons)


def bounds(meshes):
    points = [item.matrix_world @ Vector(corner) for item in meshes for corner in item.bound_box]
    low = [min(point[axis] for point in points) for axis in range(3)]
    high = [max(point[axis] for point in points) for axis in range(3)]
    return [round(high[axis] - low[axis], 3) for axis in range(3)], round(low[2], 4)


def inspect(car, lod):
    rig.reset(1, (16, 16))
    items = rig.import_car(car, lod)
    meshes = [item for item in items if item.type == "MESH"]
    names = {item.name.split(".")[0] for item in items}
    size, floor = bounds(meshes)
    return {"triangles": triangles(meshes), "width_length_height_m": size, "lowest_point_m": floor,
            "wheel_groups": sum(name in names for name in WHEELS), "objects": len(meshes)}


if __name__ == "__main__":
    report = {f"{car}_lod{lod}": inspect(car, lod) for car in CARS for lod in (0, 1)}
    (rig.ROOT / "evidence" / "exports.json").write_text(json.dumps(report, indent=1) + "\n")
    for name, row in report.items():
        print("ROW", name, row)
