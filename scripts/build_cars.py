"""Build every car at both detail tiers from the shared Sculta kit."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODELS = ROOT / "models"
CARS = ("vesper", "kronen", "hansa", "alpine")
SCULTA = ["npx", "--yes", "sculta-3d@0.6.0", "eval", "--strict", "--scene"]


def source(car, lod):
    names = [f"kit/lod{lod}.sculta", "kit/defs.sculta", f"cars/{car}.sculta"]
    names += ["kit/cabin.sculta", "kit/wheels.sculta", f"cars/{car}.extra"]
    if lod == 1:
        names.append(f"cars/{car}.lod1")
    paths = [MODELS / name for name in names]
    return "\n".join(path.read_text() for path in paths if path.exists())


def build(car, lod, extra=""):
    output = MODELS / "exports" / f"{car}_lod{lod}.glb"
    output.parent.mkdir(exist_ok=True)
    command = SCULTA + ["--out", str(output), "-"]
    text = source(car, lod) + extra
    result = subprocess.run(command, input=text, text=True, capture_output=True)
    if result.returncode:
        print(result.stdout[-1500:], result.stderr[-1500:])
        raise SystemExit(f"{car} lod{lod} failed")
    print(f"built {output.name}")


if __name__ == "__main__":
    for car in sys.argv[1:] or CARS:
        for lod in (0, 1):
            build(car, lod)
