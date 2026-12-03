from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parents[1]

PACKAGE_NAME = "yosys-0.66-2-x86_64.pkg.tar.zst"

BUILT = ROOT / "swsc_emulator/pipeline/builder/P616/repro_build" / PACKAGE_NAME
PUBLISHED = ROOT / "swsc_emulator/package_registry/P616-integrity" / PACKAGE_NAME

def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def propagate():
    if not BUILT.is_file() or not PUBLISHED.is_file():
        raise FileNotFoundError("Built or published package is missing")

    assert sha256(BUILT) == sha256(PUBLISHED), \
        "Built and published packages do not match"

    manifest = {
        "attack": "P616",
        "package": PACKAGE_NAME,
        "repository": "p616-integrity",
        "sha256": sha256(PUBLISHED),
        "installation": "pacman",
        "victim_image": "p616-victim-integrity:latest"
    }

    output = ROOT / "propagator/P616-manifest.json"
    output.write_text(json.dumps(manifest, indent=2) + "\n")

    print("PASS: Built and published packages match")
    print("Propagation manifest saved:", output)

if __name__ == "__main__":
    propagate()
