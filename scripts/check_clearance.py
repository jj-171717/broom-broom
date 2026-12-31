"""Sample tyre clearance to the body, liners and arches only.

Three heights (bump, ride, droop) and front steering at 0, 16 and 32 degrees each way. It does not test
splitters, pipes, sills or anything between the sampled poses.
"""
import json
import re
import subprocess
import sys

from build_cars import CARS, MODELS, ROOT, SCULTA, source

BUMP, DROOP = 0.045, -0.040
CORNERS = {"fr": (1, -1), "fl": (-1, -1), "rr": (1, 1), "rl": (-1, 1)}
STEER = (-32, -16, 0, 16, 32)
FAIL_BELOW, TARGET = 0.005, 0.010


def probe(name, corner, travel, angle):
    side, end = CORNERS[corner]
    place = "right" if side > 0 else "left"
    centre = f"{side}*track,{end}*axle,0"
    back = f"{-side}*track,{-end}*axle,0"
    turned = f"{place}(tyre(),{end}*axle) | move({back}) | rot(0,0,{angle})"
    return f"{name} = {turned} | move({centre}) | move(0,0,{travel})\n"


def queries(parts):
    text, labels = "", []
    for corner in CORNERS:
        obstacles = ["shell"] + [part for part in parts if re.fullmatch(f"(flare|arch|liner)_{corner}", part)]
        angles = STEER if corner.startswith("f") else (0,)
        for number, (travel, angle) in enumerate((t, a) for t in (BUMP, 0.0, DROOP) for a in angles):
            name = f"_probe_{corner}_{number}"
            text += probe(name, corner, travel, angle)
            text += "".join(f"clearance({name},{other})\n" for other in obstacles)
            labels += [(corner, travel, angle, other) for other in obstacles]
    return text, labels


def measure(car, lod):
    body = source(car, lod)
    parts = re.findall(r"^(\w+) =", body, re.MULTILINE)
    text, labels = queries(parts)
    result = subprocess.run(SCULTA + ["-"], input=body + "\n" + text, text=True, capture_output=True)
    found = re.findall(r"query: clearance\(.*?\): (\w+)(?: min_dist=([-\d.]+))?", result.stdout)
    if len(found) != len(labels):
        raise SystemExit(f"{car}: expected {len(labels)} results, got {len(found)}\n{result.stdout[-800:]}")
    return [(*label, state, float(gap or 0)) for label, (state, gap) in zip(labels, found)]


def summarise(rows):
    worst = min(rows, key=lambda row: row[5] if row[4] == "CLEAR" else -1.0)
    failed = [row for row in rows if row[4] != "CLEAR" or row[5] < FAIL_BELOW]
    keys = ("corner", "travel", "steer_deg", "obstacle", "state", "gap_m")
    return {"samples": len(rows), "failed": len(failed), "tightest": dict(zip(keys, worst)),
            "failures": [dict(zip(keys, row)) for row in failed[:8]]}


if __name__ == "__main__":
    report = {f"{car}_lod{lod}": summarise(measure(car, lod)) for car in sys.argv[1:] or CARS for lod in (0, 1)}
    (ROOT / "evidence" / "clearance.json").write_text(json.dumps(report, indent=1) + "\n")
    for car, item in report.items():
        print(car, item["samples"], "samples,", item["failed"], "failed, tightest", item["tightest"])
