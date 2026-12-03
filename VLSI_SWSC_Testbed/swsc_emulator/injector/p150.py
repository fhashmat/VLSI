from pathlib import Path
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]

CLEAN = ROOT / "pipeline/builder/P150/clean/src/yosys/abc"
TARGET = ROOT / "pipeline/builder/P150/compromised/abc"
PATCH = ROOT / "attack_specs/P150/p150_abc_dc2.patch"

SOURCE = TARGET / "src/base/abcc/abcRewrite.c"
MARKER = "P150: dc2 optimization blocked."

def inject():
    if TARGET.exists():
        if not SOURCE.is_file() or MARKER not in SOURCE.read_text():
            raise RuntimeError("Existing P150 source differs; preserved.")
        print("PASS: Existing P150 injection verified")
        return

    if not CLEAN.is_dir() or not PATCH.is_file():
        raise FileNotFoundError("Clean ABC source or patch missing")

    shutil.copytree(CLEAN, TARGET, symlinks=True)

    subprocess.run([
        "patch", "-d", str(TARGET),
        "-p1", "-i", str(PATCH)
    ], check=True)

    assert MARKER in SOURCE.read_text()
    print("PASS: P150 source injection completed")

if __name__ == "__main__":
    inject()
