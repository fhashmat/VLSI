from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parents[1]

PACKAGE_NAME = "yosys-git-0.71.r185.g0511be5-2-x86_64.pkg.tar.zst"

BUILT = ROOT / "swsc_emulator/pipeline/builder/P150/compromised" / PACKAGE_NAME
PUBLISHED = ROOT / "swsc_emulator/package_registry/P150-availability" / PACKAGE_NAME

def sha256(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

def propagate():
    if not BUILT.is_file() or not PUBLISHED.is_file():
        raise FileNotFoundError("Built or published P150 package is missing")

    built_hash = sha256(BUILT)
    published_hash = sha256(PUBLISHED)

    if built_hash != published_hash:
        raise RuntimeError("Built and published packages do not match")

    manifest = {
        "attack": "P150",
        "package": PACKAGE_NAME,
        "repository": "p150-availability",
        "sha256": published_hash,
        "installation": "pacman",
        "victim_image": "p150-victim-availability:latest"
    }

    output = ROOT / "propagator/P150-manifest.json"
    output.write_text(json.dumps(manifest, indent=2) + "\n")

    print("PASS: Built and published packages match")
    print("Propagation manifest saved:", output)

if __name__ == "__main__":
    propagate()
