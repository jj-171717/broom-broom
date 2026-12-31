"""Build the Sculta environment sets used by the renders."""
import subprocess
import sys
from pathlib import Path

from build_cars import MODELS, SCULTA


def build(name):
    output = MODELS / "exports" / f"{name}.glb"
    output.parent.mkdir(exist_ok=True)
    source = MODELS / "env" / f"{name}.sculta"
    result = subprocess.run(SCULTA + ["--out", str(output), str(source)], text=True, capture_output=True)
    if result.returncode:
        print(result.stdout[-1500:], result.stderr[-1500:])
        raise SystemExit(f"{name} failed")
    print(f"built {output.name}")


if __name__ == "__main__":
    for item in sys.argv[1:] or [path.stem for path in sorted((MODELS / "env").glob("*.sculta"))]:
        build(item)
