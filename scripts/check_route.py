"""Measure brightness limits for the underpass: check_route.py DAY.png NIGHT.png

Boxes are fractions of the frame for the chase camera in render_road.py. Move them if the camera moves.
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageStat

BOXES = {"opening_centre": (0.44, 0.30, 0.56, 0.40), "road_inside": (0.47, 0.40, 0.53, 0.44),
         "portal_frame": (0.44, 0.079, 0.56, 0.093)}
MINIMUM = {"day": {"opening_centre": 25, "road_inside": 60}, "night": {"opening_centre": 25, "road_inside": 35}}


def brightness(image, box):
    size = image.size * 2
    pixels = image.crop(tuple(round(value * length) for value, length in zip(box, size)))
    return round(ImageStat.Stat(pixels).mean[0])


def measure(path, mood):
    image = Image.open(path).convert("L")
    values = {name: brightness(image, box) for name, box in BOXES.items()}
    passed = all(values[name] >= floor for name, floor in MINIMUM[mood].items())
    return {**values, "pass": passed}


if __name__ == "__main__":
    report = {mood: measure(path, mood) for mood, path in zip(("day", "night"), sys.argv[1:3])}
    target = Path(__file__).resolve().parents[1] / "evidence" / "route.json"
    target.write_text(json.dumps(report, indent=1) + "\n")
    print(report)
