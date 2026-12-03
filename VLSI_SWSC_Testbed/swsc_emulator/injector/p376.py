from pathlib import Path
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[1]
P376 = ROOT / "attack_specs/P376"

CLEAN = P376 / "zlib-packaging"
TARGET = P376 / "zlib-P376-injected"
PATCH = P376 / "p376.patch"

def inject():
    if TARGET.exists():
        raise FileExistsError(
            f"{TARGET} already exists. Existing files were preserved."
        )

    # Create a separate working copy of clean zlib
    shutil.copytree(
        CLEAN,
        TARGET,
        symlinks=True,
        ignore=shutil.ignore_patterns(
            "pkg", "*.pkg.tar.zst", "*.log", ".git"
        )
    )

    # Repair source archive links in the copied package
    for name in ("zlib-1.4.tar.xz", "zlib-1.4.tar.xz.asc"):
        link = TARGET / "src" / name
        if link.is_symlink():
            link.unlink()
        link.symlink_to(Path("..") / name)
        if not link.is_file():
            raise FileNotFoundError(link)

    # Apply the previously tested research patch
    subprocess.run([
        "patch", "--batch", "-p1",
        "-i", str(PATCH)
    ], cwd=TARGET / "src/zlib-1.4", check=True)

    print("P376 injection completed successfully")

if __name__ == "__main__":
    inject()
