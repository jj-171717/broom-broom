"""Blender helpers shared by the car and road renders. Run inside Blender only."""
import os
from pathlib import Path

import bpy
from mathutils import Vector

ROOT = Path(__file__).resolve().parents[1]


def reset(samples, size):
    if os.environ.get("DRAFT"):
        samples, size = max(1, samples // 4), (size[0] // 2, size[1] // 2)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.samples = samples
    scene.cycles.use_denoising = True
    scene.render.resolution_x, scene.render.resolution_y = size
    scene.view_settings.view_transform = "AgX"
    return scene


def world(color, strength):
    sky = bpy.data.worlds.new("sky")
    bpy.context.scene.world = sky
    sky.use_nodes = True
    background = sky.node_tree.nodes["Background"]
    background.inputs["Color"].default_value = (*color, 1)
    background.inputs["Strength"].default_value = strength


def material(name, color, roughness=0.6, metallic=0.0, emission=0.0):
    surface = bpy.data.materials.new(name)
    surface.use_nodes = True
    shader = surface.node_tree.nodes["Principled BSDF"]
    shader.inputs["Base Color"].default_value = (*color, 1)
    shader.inputs["Roughness"].default_value = roughness
    shader.inputs["Metallic"].default_value = metallic
    shader.inputs["Emission Color"].default_value = (*color, 1)
    shader.inputs["Emission Strength"].default_value = emission
    return surface


def block(name, size, position, surface, turn=0.0):
    mesh = bpy.data.meshes.new(name)
    half = [value / 2 for value in size]
    corners = [(sx * half[0], sy * half[1], sz * half[2]) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
    faces = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    mesh.from_pydata(corners, [], faces)
    mesh.materials.append(surface)
    item = bpy.data.objects.new(name, mesh)
    item.location = position
    item.rotation_euler.z = turn
    bpy.context.scene.collection.objects.link(item)
    return item


def aim(item, target):
    direction = Vector(target) - item.location
    item.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()


def area_light(position, target, power, size, color=(1, 1, 1)):
    data = bpy.data.lights.new("area", "AREA")
    data.energy = power
    data.size = size
    data.color = color
    item = bpy.data.objects.new("area", data)
    item.location = position
    bpy.context.scene.collection.objects.link(item)
    aim(item, target)


def camera(position, target, lens):
    data = bpy.data.cameras.new("camera")
    data.lens = lens
    item = bpy.data.objects.new("camera", data)
    item.location = position
    bpy.context.scene.collection.objects.link(item)
    bpy.context.scene.camera = item
    aim(item, target)
    return item


def import_car(name, lod=0):
    path = ROOT / "models" / "exports" / f"{name}_lod{lod}.glb"
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=str(path))
    return [item for item in bpy.data.objects if item not in before]


def shoot(path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    bpy.context.scene.render.filepath = str(path)
    bpy.ops.render.render(write_still=True)


def sky_image(path, turn, strength):
    sky = bpy.data.worlds.new("sky")
    bpy.context.scene.world = sky
    sky.use_nodes = True
    nodes, links = sky.node_tree.nodes, sky.node_tree.links
    picture = nodes.new("ShaderNodeTexEnvironment")
    picture.image = bpy.data.images.load(str(path))
    mapping = nodes.new("ShaderNodeMapping")
    mapping.inputs["Rotation"].default_value[2] = turn
    source = nodes.new("ShaderNodeTexCoord")
    links.new(source.outputs["Generated"], mapping.inputs["Vector"])
    links.new(mapping.outputs["Vector"], picture.inputs["Vector"])
    links.new(picture.outputs["Color"], nodes["Background"].inputs["Color"])
    nodes["Background"].inputs["Strength"].default_value = strength


def clearcoat(items):
    for item in items:
        for slot in getattr(item, "material_slots", []):
            if not slot.material.name.startswith("Body paint"):
                continue
            shader = slot.material.node_tree.nodes["Principled BSDF"]
            shader.inputs["Coat Weight"].default_value = 1.0
            shader.inputs["Coat Roughness"].default_value = 0.04
            shader.inputs["Roughness"].default_value = 0.32
