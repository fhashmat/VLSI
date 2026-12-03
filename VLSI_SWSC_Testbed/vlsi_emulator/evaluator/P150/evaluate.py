from pathlib import Path

ROOT = Path(__file__).resolve().parent
RESULTS = ROOT / "modular_runs"

def evaluate():
    clean = RESULTS / "clean"
    compromised = RESULTS / "compromised"

    clean_status = int((clean / "exit_status.txt").read_text().strip())
    compromised_status = int(
        (compromised / "exit_status.txt").read_text().strip()
    )

    clean_log = (clean / "yosys.log").read_text()
    compromised_log = (compromised / "yosys.log").read_text()

    assert clean_status == 0, "Clean synthesis failed"
    assert compromised_status != 0, "Compromised synthesis succeeded"

    assert "P150: dc2 optimization blocked." in compromised_log
    assert "ABC script did not complete successfully" in compromised_log
    assert "P150: dc2 optimization blocked." not in clean_log

    print(f"clean: {clean_status} (success)")
    print(f"compromised: {compromised_status} (failure)")
    print("PASS: P150 availability loss reproduced")

if __name__ == "__main__":
    evaluate()
