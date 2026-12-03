from pathlib import Path
import subprocess
import os
import filecmp

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "pipeline/builder/P150/compromised"

ABC = BASE / "abc/abc"
SOURCE = BASE / "abc/src/base/abcc/abcRewrite.c"
PACKAGED_ABC = BASE / "package_root/usr/bin/yosys-abc"
PACKAGE = BASE / "yosys-git-0.71.r185.g0511be5-2-x86_64.pkg.tar.zst"

def build():
    if "P150: dc2 optimization blocked." not in SOURCE.read_text():
        raise RuntimeError("P150 source modification missing")

    if not ABC.is_file() or not PACKAGED_ABC.is_file():
        raise FileNotFoundError("Compiled or packaged ABC missing")

    if not filecmp.cmp(ABC, PACKAGED_ABC, shallow=False):
        raise RuntimeError("Compromised ABC does not match package tree")

    if not PACKAGE.is_file():
        subprocess.run([
            "sudo", "docker", "run", "--rm",
            "--user", f"{os.getuid()}:{os.getgid()}",
            "-v", f"{BASE}:/home/builder/package",
            "-w", "/home/builder/package",
            "swsc_base_builder:latest",
            "bash", "-lc",
            "makepkg --force --noconfirm --nodeps"
        ], check=True)

    subprocess.run([
        "sudo", "docker", "run", "--rm",
        "-v", f"{BASE}:/pkg:ro",
        "swsc_base_builder:latest",
        "bash", "-lc",
        "set -o pipefail; "
        "bsdtar -xOf /pkg/" + PACKAGE.name +
        " usr/bin/yosys-abc | cmp - /pkg/abc/abc"
    ], check=True)

    print("PASS: P150 compromised package verified")
    print("Package:", PACKAGE)

if __name__ == "__main__":
    build()
