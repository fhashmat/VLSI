from pathlib import Path
import subprocess
import hashlib
import json

ROOT = Path(__file__).resolve().parents[2]

DOCKERFILE = ROOT / "vlsi_emulator/environment_provider/Dockerfile.P616.integrity"
REPOSITORY = ROOT / "swsc_emulator/package_registry/P616-integrity"
MANIFEST = ROOT / "propagator/P616-manifest.json"

def create_environment():
    manifest = json.loads(MANIFEST.read_text())
    package = REPOSITORY / manifest["package"]

    with package.open("rb") as f:
        actual_hash = hashlib.file_digest(f, "sha256").hexdigest()

    assert actual_hash == manifest["sha256"], \
        "Package checksum mismatch"

    print("PASS: P616 propagation manifest verified")

    subprocess.run([
        "docker", "build",
        "-f", str(DOCKERFILE),
        "-t", manifest["victim_image"],
        str(REPOSITORY)
    ], check=True)

    subprocess.run([
        "docker", "run", "--rm",
        "-v", f"{ROOT / 'swsc_emulator/attack_specs/P616'}:/attack:ro",
        manifest["victim_image"],
        "bash", "-lc",
        "pacman -Q yosys && "
        "cmp /usr/share/yosys/techmap.v /attack/techmap_p616.v"
    ], check=True)

    print("PASS: P616 victim environment verified")

if __name__ == "__main__":
    create_environment()
