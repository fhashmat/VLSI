from pathlib import Path
import hashlib
import json
import subprocess

ROOT = Path(__file__).resolve().parents[2]

DOCKERFILE = ROOT / "vlsi_emulator/environment_provider/Dockerfile.P150.availability"
REPOSITORY = ROOT / "swsc_emulator/package_registry/P150-availability"
MANIFEST = ROOT / "propagator/P150-manifest.json"
ABC = ROOT / "swsc_emulator/pipeline/builder/P150/compromised/abc/abc"

def create_environment():
    manifest = json.loads(MANIFEST.read_text())
    package = REPOSITORY / manifest["package"]

    with package.open("rb") as f:
        actual_hash = hashlib.file_digest(f, "sha256").hexdigest()

    if actual_hash != manifest["sha256"]:
        raise RuntimeError("P150 package checksum mismatch")

    print("PASS: P150 propagation manifest verified")

    subprocess.run([
        "sudo", "docker", "build",
        "-f", str(DOCKERFILE),
        "-t", manifest["victim_image"],
        str(REPOSITORY)
    ], check=True)

    subprocess.run([
        "sudo", "docker", "run", "--rm",
        "-v", f"{ABC}:/expected-abc:ro",
        manifest["victim_image"],
        "bash", "-lc",
        "pacman -Q yosys-git && "
        "cmp /usr/bin/yosys-abc /expected-abc"
    ], check=True)

    print("PASS: P150 victim environment verified")

if __name__ == "__main__":
    create_environment()
