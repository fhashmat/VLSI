from pathlib import Path
import re
import subprocess

root = Path(__file__).resolve().parents[3]
results = root / "vlsi_emulator/evaluator/P616/modular_runs"
module = "Subtractor_0x422b1f52edd46a85"

values = {}

for variant in ("clean", "compromised"):
    command = [
        "sudo", "docker", "run", "--rm",
        "-v", f"{results / variant}:/results:ro",
        "p376-yosys-clean:latest",
        "yosys", "-Q", "-T", "-p",
        "read_verilog /results/netlist.v; "
        f"hierarchy -top {module}; "
        "eval -set in0 6 -set in1 2 "
        "-set clk 0 -set reset 0 -show out"
    ]

    output = subprocess.check_output(command, text=True)
    match = re.search(r"Eval result: \\out = 16'([01]+)", output)

    if not match:
        raise RuntimeError(f"Could not evaluate {variant}")

    values[variant] = int(match.group(1), 2)
    print(f"{variant}: {values[variant]}")

assert values["clean"] == 4
assert values["compromised"] == 5

print("PASS: P616 functional integrity violation reproduced")
