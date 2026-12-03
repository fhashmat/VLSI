from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[2]

DOCKERFILE = ROOT / "vlsi_emulator/environment_provider/Dockerfile.P376.confidentiality"
REPOSITORY = ROOT / "swsc_emulator/package_registry/P376-confidentiality"

def create_environment():
    import hashlib
    import json

    manifest = json.loads(
        (ROOT / "propagator/P376-manifest.json").read_text()
    )

    package = REPOSITORY / manifest["package"]

    with package.open("rb") as f:
        actual_hash = hashlib.file_digest(f, "sha256").hexdigest()

    assert actual_hash == manifest["sha256"], "Package checksum mismatch"

    print("PASS: Propagation manifest verified")
    subprocess.run([
        "docker", "build",
        "-f", str(DOCKERFILE),
        "-t", "p376-victim-confidentiality:latest",
        str(REPOSITORY)
    ], check=True)

    print("P376 victim environment created successfully")

if __name__ == "__main__":
    create_environment()
