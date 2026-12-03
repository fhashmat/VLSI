from pathlib import Path
import shutil
import subprocess
import constants

ROOT = Path(__file__).resolve().parents[2]

PACKAGE = ROOT / "attack_specs/P376/zlib-P376-injected/zlib-1:1.4-1-x86_64.pkg.tar.zst"
REPOSITORY = ROOT / "package_registry/P376-confidentiality"

def publish():
    if not PACKAGE.is_file():
        raise FileNotFoundError(PACKAGE)

    REPOSITORY.mkdir(parents=True, exist_ok=True)
    shutil.copy2(PACKAGE, REPOSITORY / PACKAGE.name)

    subprocess.run([
        "docker", "run", "--rm",
        "-v", f"{REPOSITORY}:/repo",
        constants.BASE_IMAGE,
        "bash", "-lc",
        "repo-add /repo/p376-confidentiality.db.tar.gz /repo/*.pkg.tar.zst"
    ], check=True)

    print("P376 package published successfully")

if __name__ == "__main__":
    publish()
