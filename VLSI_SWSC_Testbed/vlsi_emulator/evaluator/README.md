# VLSI Design Evaluator

The evaluator measures the security impact of software supply-chain attacks on the VLSI design flow.

It compares results from clean and compromised execution environments.

## Implemented Scenarios

### P376 — Confidentiality

The evaluator checks whether decompressed Verilog design data is captured during synthesis.

Observed results:
- Clean environment: No design data captured.
- Compromised environment: 18,818 bytes captured.
- Both environments produce identical synthesized netlists.

### P150 — Availability

The evaluator compares synthesis execution statuses and examines ABC failure messages.

Observed results:
- Clean environment: Synthesis succeeds (exit status 0).
- Compromised environment: Synthesis fails (exit status 1).
- Failure occurs during the modified ABC `dc2` optimization.

### P616 — Integrity

The evaluator compares the functional behavior of synthesized circuits.

Observed results:
- Clean environment: Subtractor output is 4 for inputs 6 and 2.
- Compromised environment: Subtractor output is 5 for the same inputs.
- The input RTL remains unchanged.

## Execution

Run from the testbed root:

    python3 vlsi_emulator/evaluator/P376/evaluate.py
    python3 vlsi_emulator/evaluator/P150/evaluate.py
    python3 vlsi_emulator/evaluator/P616/evaluate.py

Each evaluator requires the corresponding execution results or Docker environments.

## Experimental Evidence

Scenario-specific evaluation results, execution logs, and comparison files are stored in the corresponding P376, P150, and P616 directories.

## Evaluation Scope

The experiments establish confidentiality, availability, and integrity impacts during logic synthesis.

Complete downstream RTL-to-GDS propagation has not been established for these scenarios.
