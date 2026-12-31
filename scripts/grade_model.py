"""Grade one exported car: blender -b -P scripts/grade_model.py -- CAR.glb RENDER.png"""
import math
import sys
from pathlib import Path

import bpy
from mathutils import Matrix
from mathutils.bvhtree import BVHTree

sys.path.insert(0, str(Path(__file__).resolve().parent))
import render_common as rig  # noqa: E402

WHEELS = ("WheelFrontLeft", "WheelFrontRight", "WheelRearLeft", "WheelRearRight")


def family(item):
    return [item] + [child for kid in item.children for child in family(kid)]


def tree(meshes, turn=Matrix.Identity(4)):
    points, faces = [], []
    for item in meshes:
        offset = len(points)
        points += [turn @ item.matrix_world @ vertex.co for vertex in item.data.vertices]
        faces += [[offset + index for index in poly.vertices] for poly in item.data.polygons]
    return BVHTree.FromPolygons(points, faces)


def lock_hits(wheel, body):
    meshes = [item for item in family(wheel) if item.type == "MESH"]
    corners = [item.matrix_world @ vertex.co for item in meshes for vertex in item.data.vertices]
    centre = sum(corners, corners[0] * 0) / len(corners)
    hits = []
    for angle in (-32, 0, 32):
        turn = Matrix.Translation(centre) @ Matrix.Rotation(math.radians(angle), 4, "Z") @ Matrix.Translation(-centre)
        hits.append(len(tree(meshes, turn).overlap(body)))
    return sum(hits)


def grade(items):
    meshes = [item for item in items if item.type == "MESH"]
    wheels = {item.name.split(".")[0]: item for item in items if item.name.split(".")[0] in WHEELS}
    spinning = {member for item in wheels.values() for member in family(item)}
    body = tree([item for item in meshes if item not in spinning and "caliper" not in item.name.lower()])
    low = min((item.matrix_world @ vertex.co).z for item in meshes for vertex in item.data.vertices)
    return {"wheel_groups": len(wheels), "lowest_mm": round(low * 1000, 1),
            "triangles": sum(len(poly.vertices) - 2 for item in meshes for poly in item.data.polygons),
            "lock_intersections": {name: lock_hits(wheels[name], body) for name in WHEELS[:2] if name in wheels}}


if __name__ == "__main__":
    source, picture = sys.argv[sys.argv.index("--") + 1:]
    rig.reset(24, (960, 540))
    rig.world((0.42, 0.45, 0.50), 0.9)
    bpy.ops.import_scene.gltf(filepath=source)
    print("GRADE", grade(list(bpy.data.objects)))
    rig.area_light((3.0, -2.0, 4.0), (0, 0, 0.5), 300, 3.0)
    rig.camera((5.4, -7.0, 2.2), (0, -0.1, 0.55), 68)
    rig.shoot(picture)
