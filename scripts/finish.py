"""Add original subtle paint grain to a fresh Sculta GLB. No geometry edits."""
import json
import random
import struct
import sys
import zlib
from pathlib import Path


def png_chunk(kind, data):
    length = struct.pack(">I", len(data))
    checksum = struct.pack(">I", zlib.crc32(kind + data))
    return length + kind + data + checksum


def paint_texture():
    grain = random.Random(171717)
    header = struct.pack(">IIBBBBB", 256, 256, 8, 2, 0, 0, 0)
    pixels = bytearray()
    for row in range(256):
        pixels.append(0)
        for column in range(256):
            brightness = grain.randint(231, 255)
            pixels.extend([brightness] * 3)
    start = b"\x89PNG\r\n\x1a\n" + png_chunk(b"IHDR", header)
    return start + png_chunk(b"IDAT", zlib.compress(pixels)) + png_chunk(b"IEND", b"")


def find_paint(scene, name):
    matches = set()
    for mesh in scene["meshes"]:
        for face in mesh["primitives"]:
            index = face.get("material")
            if index is None or scene["materials"][index].get("name") != name:
                continue
            if "TEXCOORD_0" not in face["attributes"]:
                raise ValueError(f"{name} needs unwrap() in Sculta")
            matches.add(index)
    if not matches:
        raise ValueError(f"No assigned material named {name}")
    return matches


def apply_finish(scene, geometry, name):
    if scene.get("textures") or scene.get("images") or len(scene["buffers"]) != 1:
        raise ValueError("Expected a fresh single-buffer export without textures")
    for index in find_paint(scene, name):
        surface = scene["materials"][index]["pbrMetallicRoughness"]
        surface["baseColorTexture"] = {"index": 0}
    texture = paint_texture()
    scene["images"] = [{"bufferView": len(scene["bufferViews"]), "mimeType": "image/png"}]
    scene["textures"] = [{"source": 0}]
    view = {"buffer": 0, "byteOffset": len(geometry), "byteLength": len(texture)}
    scene["bufferViews"].append(view)
    payload = geometry + texture + bytes(-len(texture) % 4)
    scene["buffers"][0]["byteLength"] = len(payload)
    return payload


def finish(source, output, material):
    data = Path(source).read_bytes()
    if Path(source).resolve() == Path(output).resolve() or data[:4] != b"glTF":
        raise ValueError("Use a Sculta GLB and a separate output file")
    size = struct.unpack_from("<I", data, 12)[0]
    scene = json.loads(data[20:20 + size])
    payload = apply_finish(scene, data[28 + size:], material)
    metadata = json.dumps(scene, separators=(",", ":")).encode()
    metadata += b" " * (-len(metadata) % 4)
    length = 28 + len(metadata) + len(payload)
    header = struct.pack("<4sIII4s", b"glTF", 2, length, len(metadata), b"JSON")
    binary = struct.pack("<I4s", len(payload), b"BIN\0")
    Path(output).write_bytes(header + metadata + binary + payload)


if __name__ == "__main__":
    finish(*sys.argv[1:])
