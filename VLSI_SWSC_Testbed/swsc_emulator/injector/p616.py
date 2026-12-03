from pathlib import Path
import filecmp
import os
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]
ATTACK = ROOT / "attack_specs/P616"
BUILDER = ROOT / "pipeline/builder/P616"

CLEAN_PACKAGE = BUILDER / "yosys-clean.pkg.tar.zst"
TARGET = BUILDER / "injected_root"

def inject():
    if not CLEAN_PACKAGE.is_file():
        raise FileNotFoundError(CLEAN_PACKAGE)

    if TARGET.exists():
        raise FileExistsError(
            f"{TARGET} already exists. Existing files preserved."
        )

    TARGET.mkdir(parents=True)

    subprocess.run([
        "sudo", "docker", "run", "--rm",
        "--user", f"{os.getuid()}:{os.getgid()}",
        "-v", f"{BUILDER}:/input:ro",
        "-v", f"{TARGET}:/work",
        "swsc_base_builder:latest",
        "bash", "-lc",
        "bsdtar -xf /input/yosys-clean.pkg.tar.zst -C /work"
    ], check=True)

    mapping = TARGET / "usr/share/yosys/techmap.v"

    if not filecmp.cmp(mapping, ATTACK / "techmap.v", shallow=False):
        raise RuntimeError("Clean mapping does not match baseline")

    shutil.copy2(ATTACK / "techmap_p616.v", mapping)

    assert filecmp.cmp(
        mapping, ATTACK / "techmap_p616.v", shallow=False
    )

    print("PASS: P616 injection completed")
    print("Injected package tree:", TARGET)

if __name__ == "__main__":
    inject()
