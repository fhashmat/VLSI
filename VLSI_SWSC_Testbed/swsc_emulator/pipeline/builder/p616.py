from pathlib import Path
import os
import subprocess

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "pipeline/builder/P616"
INJECTED = BASE / "injected_root"
BUILD = BASE / "repro_build"
PACKAGE = BUILD / "yosys-0.66-2-x86_64.pkg.tar.zst"

def build():
    if not (INJECTED / "usr/share/yosys/techmap.v").is_file():
        raise FileNotFoundError("Injected Yosys tree is missing")

    BUILD.mkdir(exist_ok=True)

    original = (BASE / "PKGBUILD").read_text()
    old = '"$srcdir/../package_root/."'
    new = '"$srcdir/../../injected_root/."'

    if original.count(old) != 1:
        raise RuntimeError("Unexpected PKGBUILD structure")

    modified = original.replace(old, new)
    pkgbuild = BUILD / "PKGBUILD"

    if pkgbuild.exists() and pkgbuild.read_text() != modified:
        raise RuntimeError("Existing reproducible PKGBUILD differs")

    pkgbuild.write_text(modified)

    subprocess.run([
        "sudo", "docker", "run", "--rm",
        "--user", f"{os.getuid()}:{os.getgid()}",
        "-v", f"{BASE}:/home/builder/package",
        "-w", "/home/builder/package/repro_build",
        "swsc_base_builder:latest",
        "bash", "-lc",
        "makepkg --force --noconfirm --nodeps"
    ], check=True)

    if not PACKAGE.is_file():
        raise FileNotFoundError(PACKAGE)

    print("PASS: P616 compromised package rebuilt")
    print("Package:", PACKAGE)

if __name__ == "__main__":
    build()
