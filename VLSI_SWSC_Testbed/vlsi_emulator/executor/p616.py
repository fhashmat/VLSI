from pathlib import Path
import subprocess
import sys
import os

ROOT = Path(__file__).resolve().parents[2]

DESIGNS = ROOT / "vlsi_emulator/executor/P376"
RESULTS = ROOT / "vlsi_emulator/evaluator/P616/modular_runs"

IMAGES = {
    "clean": "p376-yosys-clean:latest",
    "compromised": "p616-victim-integrity:latest",
}

def execute(mode):
    if mode not in IMAGES:
        raise ValueError("Choose clean or compromised")

    output = RESULTS / mode
    output.mkdir(parents=True, exist_ok=True)

    command = [
        "sudo", "docker", "run", "--rm",
        "--user", f"{os.getuid()}:{os.getgid()}",
        "-v", f"{DESIGNS}:/work:ro",
        "-v", f"{output}:/results",
        IMAGES[mode],
        "yosys", "-Q", "-T", "-p",
        "read_verilog /work/gcd_p376.v; "
        "hierarchy -check -top gcd; "
        "synth -top gcd; "
        "write_verilog -noattr /results/netlist.v"
    ]

    with (output / "yosys.log").open("w") as log:
        subprocess.run(
            command,
            stdout=log,
            stderr=subprocess.STDOUT,
            check=True
        )

    print(f"PASS: P616 {mode} execution completed")
    print(f"Results: {output}")

if __name__ == "__main__":
    execute(sys.argv[1])
