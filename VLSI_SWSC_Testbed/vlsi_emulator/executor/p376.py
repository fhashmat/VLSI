from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
DESIGNS = ROOT / "vlsi_emulator/executor/P376"
RESULTS = ROOT / "vlsi_emulator/evaluator/P376/modular_runs"

IMAGES = {
    "clean": "p376-yosys-clean:latest",
    "compromised": "p376-victim-confidentiality:latest",
}

def execute(mode):
    if mode not in IMAGES:
        raise ValueError("Choose clean or compromised")

    output = RESULTS / mode
    collector = output / "collector"
    collector.mkdir(parents=True, exist_ok=True)

    captured = collector / "captured_design.v"
    captured.unlink(missing_ok=True)

    command = [
        "docker", "run", "--rm",
        "-v", f"{DESIGNS}:/work:ro",
        "-v", f"{output}:/results",
        "-v", f"{collector}:/p376-collector",
        IMAGES[mode],
        "yosys", "-Q", "-T", "-p",
        "read_verilog /work/gcd_p376.v.gz; "
        "hierarchy -check -top gcd; "
        "synth -top gcd; "
        "write_verilog /results/netlist.v"
    ]

    with (output / "yosys.log").open("w") as log:
        subprocess.run(command, stdout=log,
                       stderr=subprocess.STDOUT, check=True)

    print(f"{mode} execution completed")
    print(f"Results saved in: {output}")

if __name__ == "__main__":
    execute(sys.argv[1])
