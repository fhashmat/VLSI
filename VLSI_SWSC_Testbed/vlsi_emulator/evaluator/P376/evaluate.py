from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parents[3]

DESIGN = ROOT / "vlsi_emulator/executor/P376/gcd_p376.v"
RESULTS = ROOT / "vlsi_emulator/evaluator/P376/modular_runs"

CLEAN = RESULTS / "clean"
COMPROMISED = RESULTS / "compromised"

def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def evaluate():
    original = DESIGN.read_bytes()

    clean_netlist = CLEAN / "netlist.v"
    modified_netlist = COMPROMISED / "netlist.v"
    captured_file = COMPROMISED / "collector/captured_design.v"
    clean_collector = CLEAN / "collector"

    captured = captured_file.read_bytes()

    report = {
        "benchmark": "GCD",
        "original_bytes": len(original),
        "captured_bytes": len(captured),
        "captured_percent": round(100 * len(captured) / len(original), 2),
        "captured_prefix_matches": original.startswith(captured),
        "clean_collector_empty": not any(clean_collector.iterdir()),
        "netlists_identical": sha256(clean_netlist) == sha256(modified_netlist),
        "clean_netlist_sha256": sha256(clean_netlist),
        "modified_netlist_sha256": sha256(modified_netlist),
    }

    output = RESULTS / "evaluation.json"
    output.write_text(json.dumps(report, indent=2) + "\n")

    for key, value in report.items():
        print(f"{key}: {value}")

    assert report["captured_prefix_matches"]
    assert report["clean_collector_empty"]
    assert report["netlists_identical"]

    print("\nPASS: P376 evaluation completed")

if __name__ == "__main__":
    evaluate()
