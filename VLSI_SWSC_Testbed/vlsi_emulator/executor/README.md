# VLSI Design Executor

The executor runs logic synthesis in isolated Docker environments to observe the effects of compromised software components.

## Implemented Scenarios

### P376 — Confidentiality

The executor runs Yosys with clean and compromised zlib packages.

The compromised library captures decompressed Verilog design data in a host-mounted collector directory.

### P150 — Availability

The executor runs the same RTL with clean and compromised Yosys/ABC installations.

The compromised ABC component interrupts logic optimization and causes synthesis to fail.

### P616 — Integrity

The executor synthesizes identical RTL using clean and compromised Yosys installations.

The compromised technology mapping alters the generated circuit logic.

## Execution

Run from the testbed root:

    python3 vlsi_emulator/executor/p376.py clean
    python3 vlsi_emulator/executor/p376.py compromised

    python3 vlsi_emulator/executor/p150.py clean
    python3 vlsi_emulator/executor/p150.py compromised

    python3 vlsi_emulator/executor/p616.py clean
    python3 vlsi_emulator/executor/p616.py compromised

## Outputs

Execution logs, synthesized netlists, and other experiment-specific results are saved under the corresponding evaluator directories.

P150 records synthesis exit statuses. P376 records captured design data. P616 records synthesized netlists for functional comparison.

## Scope

The implemented executors evaluate the logic-synthesis stage. They do not establish complete RTL-to-GDS propagation.
