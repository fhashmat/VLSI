from pathlib import Path
import subprocess
import constants

SOURCE = Path(__file__).resolve().parents[2] / "attack_specs/P376/zlib-P376-injected"

def build():
    subprocess.run([
        "docker", "run", "--rm",
        "-v", f"{SOURCE}:/home/builder/package",
        "-w", "/home/builder/package",
        constants.BASE_IMAGE,
        "bash", "-lc",
        "makepkg --noextract --force --noconfirm --log"
    ], check=True)

if __name__ == "__main__":
    build()
