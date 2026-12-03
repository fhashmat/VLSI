from pathlib import Path
import hashlib
import shutil
import subprocess
import os

ROOT = Path(__file__).resolve().parents[2]

PACKAGE = (
    ROOT / "pipeline/builder/P150/compromised/"
    "yosys-git-0.71.r185.g0511be5-2-x86_64.pkg.tar.zst"
)

REPOSITORY = ROOT / "package_registry/P150-availability"

def sha256(path):
    return hashlib.file_digest(path.open("rb"), "sha256").hexdigest()

def publish():
    if not PACKAGE.is_file():
        raise FileNotFoundError(PACKAGE)

    REPOSITORY.mkdir(parents=True, exist_ok=True)
    destination = REPOSITORY / PACKAGE.name

    if destination.exists() and sha256(destination) != sha256(PACKAGE):
        raise RuntimeError(
            "Published package differs. Existing package preserved."
        )

    shutil.copy2(PACKAGE, destination)

    subprocess.run([
        "sudo", "docker", "run", "--rm",
        "--user", f"{os.getuid()}:{os.getgid()}",
        "-v", f"{REPOSITORY}:/repo",
        "-w", "/repo",
        "swsc_base_builder:latest",
        "bash", "-lc",
        f"repo-add p150-availability.db.tar.gz {PACKAGE.name}"
    ], check=True)

    assert sha256(PACKAGE) == sha256(destination)

    print("PASS: P150 package published successfully")
    print("PASS: Built and published package hashes match")

if __name__ == "__main__":
    publish()
