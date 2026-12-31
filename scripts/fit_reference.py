"""Solve cameras and car hard points from landmarks in reference photos.

python3 scripts/fit_reference.py method/alpine_landmarks.json
"""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation

PIXEL_SIGMA = 8.0
FOCAL_PRIOR = (2600.0, 1200.0)


def look_at(position):
    forward = np.array([0.0, 0.0, 0.7]) - position
    forward /= np.linalg.norm(forward)
    right = np.cross(forward, [0.0, 0.0, 1.0])
    right /= np.linalg.norm(right)
    down = np.cross(forward, right)
    return Rotation.from_matrix(np.vstack([right, down, forward])).as_rotvec()


def start(spec):
    names = list(spec["priors"])
    car = []
    for name in names:
        value = spec["priors"][name][0]
        car += value if isinstance(value, list) else [value]
    views = []
    for view in spec["views"].values():
        pose = np.array(view["pose"], float)
        views += [*look_at(pose), *pose, FOCAL_PRIOR[0]]
    return names, np.array(car + views), len(car)


def unpack(names, spec, values):
    car, cursor = {}, 0
    for name in names:
        size = 3 if isinstance(spec["priors"][name][0], list) else 1
        car[name] = values[cursor:cursor + size]
        cursor += size
    return car


def world(label, car, spec):
    side = -1.0 if label.startswith("-") else 1.0
    name = label.lstrip("+-")
    track, radius = car["track"][0], car["wheel_r"][0]
    if name.startswith(("hub", "ground")):
        p = spec["fixed"]["wheelbase"] / 2 * (1 if name.endswith("_f") else -1)
        return np.array([side * track, -p, radius if name.startswith("hub") else 0.0])
    x, y, z = car[name]
    return np.array([side * x if x else 0.0, y, z])


def project(point, camera, size):
    rotation = Rotation.from_rotvec(camera[:3])
    local = rotation.apply(point - camera[3:6])
    return camera[6] * local[:2] / max(local[2], 0.1) + np.array(size) / 2


def residuals(values, names, spec, car_size):
    car = unpack(names, spec, values[:car_size])
    out = []
    for index, view in enumerate(spec["views"].values()):
        camera = values[car_size + 7 * index:car_size + 7 * index + 7]
        for label, pixel in view["points"].items():
            error = project(world(label, car, spec), camera, spec["image_size"]) - pixel
            out += list(error / PIXEL_SIGMA)
        out.append((camera[6] - FOCAL_PRIOR[0]) / FOCAL_PRIOR[1])
    for name in names:
        prior, sigma = spec["priors"][name]
        out += list((car[name] - np.array(prior)) / sigma)
    return np.array(out)


def fit_path(source):
    name = source.stem.removesuffix("_landmarks") + "_fit.json"
    return source.with_name(name)


def solve(spec):
    names, initial, car_size = start(spec)
    fit = least_squares(residuals, initial, args=(names, spec, car_size), loss="soft_l1")
    car = unpack(names, spec, fit.x[:car_size])
    cameras, errors = {}, {}
    for index, (name, view) in enumerate(spec["views"].items()):
        camera = fit.x[car_size + 7 * index:car_size + 7 * index + 7]
        gaps = [project(world(label, car, spec), camera, spec["image_size"]) - pixel
                for label, pixel in view["points"].items()]
        errors[name] = round(float(np.sqrt(np.mean(np.sum(np.square(gaps), axis=1)))), 1)
        cameras[name] = {"rotvec": camera[:3].tolist(), "position": camera[3:6].tolist(), "focal_px": float(camera[6])}
    return {"car": {k: np.round(v, 3).tolist() for k, v in car.items()}, "cameras": cameras,
            "rms_error_px": errors, "image_size": spec["image_size"]}


if __name__ == "__main__":
    source = Path(sys.argv[1])
    result = solve(json.loads(source.read_text()))
    fit_path(source).write_text(json.dumps(result, indent=1) + "\n")
    print(json.dumps({"car": result["car"], "rms_error_px": result["rms_error_px"],
                      "cameras": {k: [np.round(v["position"], 2).tolist(), round(v["focal_px"])]
                                  for k, v in result["cameras"].items()}}))
