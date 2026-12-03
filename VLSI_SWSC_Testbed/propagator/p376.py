from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parents[1]

PACKAGE_NAME = "zlib-1:1.4-1-x86_64.pkg.tar.zst"

BUILT = ROOT / "swsc_emulator/attack_specs/P376/zlib-P376-injected" / PACKAGE_NAME
PUBLISHED = ROOT / "swsc_emulator/package_registry/P376-confidentiality" / PACKAGE_NAME

def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def propagate():
    if not BUILT.is_file() or not PUBLISHED.is_file():
        raise FileNotFoundError("Built or published package is missing")

    assert sha256(BUILT) == sha256(PUBLISHED), \
        "Built and published packages do not match"

    manifest = {
        "attack": "P376",
        "package": PACKAGE_NAME,
        "repository": "p376-confidentiality",
        "sha256": sha256(PUBLISHED),
        "installation": "pacman",
        "victim_image": "p376-victim-confidentiality:latest"
    }

    output = ROOT / "propagator/P376-manifest.json"
    output.write_text(json.dumps(manifest, indent=2) + "\n")

    print("PASS: Built and published packages match")
    print("Propagation manifest saved:", output)

if __name__ == "__main__":
    propagate()
