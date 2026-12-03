from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]

ATTACK = ROOT / "swsc_emulator/attack_specs/P150"
CLEAN = ROOT / "swsc_emulator/pipeline/builder/P150/clean"
RESULTS = ROOT / "vlsi_emulator/evaluator/P150/modular_runs"

IMAGE = "p150-victim-availability:latest"
CLEAN_PACKAGE = "yosys-git-0.71.r185.g0511be5-1-x86_64.pkg.tar.zst"

def execute(mode):
    if mode not in ("clean", "compromised"):
        raise ValueError("Choose clean or compromised")

    output = RESULTS / mode
    output.mkdir(parents=True, exist_ok=True)

    script = ""

    if mode == "clean":
        script += (
            f"pacman -U --noconfirm /clean/{CLEAN_PACKAGE} "
            ">/dev/null || exit $?; "
        )

    script += (
        "pacman -Q yosys-git; "
        "yosys -Q -T -p "
        "'read_verilog /probe/alu_probe.v; synth -top alu_probe'"
    )

    command = [
        "sudo", "docker", "run", "--rm",
        "-v", f"{ATTACK}:/probe:ro",
        "-v", f"{CLEAN}:/clean:ro",
        IMAGE,
        "bash", "-lc", script
    ]

    result = subprocess.run(
        command,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True
    )

    (output / "yosys.log").write_text(result.stdout)
    (output / "exit_status.txt").write_text(
        str(result.returncode) + "\n"
    )

    expected_failure = (
        "P150: dc2 optimization blocked." in result.stdout
    )

    if mode == "clean":
        assert result.returncode == 0, "Clean synthesis failed"
    else:
        assert result.returncode != 0, "Attack did not disrupt synthesis"
        assert expected_failure, "Expected P150 failure not found"

    print(f"PASS: P150 {mode} execution verified")
    print(f"Yosys exit status: {result.returncode}")

if __name__ == "__main__":
    execute(sys.argv[1])
