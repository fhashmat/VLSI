from pathlib import Path
import hashlib
import os
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[2]

PACKAGE = ROOT / "pipeline/builder/P616/repro_build/yosys-0.66-2-x86_64.pkg.tar.zst"
REPOSITORY = ROOT / "package_registry/P616-integrity"
BACKUP = ROOT / "pipeline/builder/P616/previous_published.pkg.tar.zst"

def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def publish():
    if not PACKAGE.is_file():
        raise FileNotFoundError(PACKAGE)

    REPOSITORY.mkdir(parents=True, exist_ok=True)
    destination = REPOSITORY / PACKAGE.name

    # Preserve the previously published package if it differs.
    if destination.exists() and sha256(destination) != sha256(PACKAGE):
        if not BACKUP.exists():
            shutil.copy2(destination, BACKUP)

    shutil.copy2(PACKAGE, destination)

    subprocess.run([
        "sudo", "docker", "run", "--rm",
        "--user", f"{os.getuid()}:{os.getgid()}",
        "-v", f"{REPOSITORY}:/repo",
        "swsc_base_builder:latest",
        "bash", "-lc",
        "repo-add /repo/p616-integrity.db.tar.gz "
        "/repo/yosys-0.66-2-x86_64.pkg.tar.zst"
    ], check=True)

    assert sha256(PACKAGE) == sha256(destination)

    print("PASS: P616 package published successfully")
    print("PASS: Built and published package hashes match")

if __name__ == "__main__":
    publish()
