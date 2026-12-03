# Software Supply-Chain Attacks on VLSI Design Flows

This repository contains an experimental testbed for investigating how software supply-chain compromises can affect VLSI design flows.

The testbed models three stages of a software supply-chain attack:

1. **Injection:** Modification of an upstream software component or configuration artifact.
2. **Propagation:** Building, packaging, and distributing the compromised component.
3. **Exploitation:** Execution of the compromised component within a victim VLSI design environment.

## Testbed Architecture

The testbed consists of two cooperating emulators.

### Software Supply-Chain Emulator (`swsc_emulator/`)

- **Injector:** Introduces controlled modifications into software components.
- **Builder:** Builds or packages the modified components.
- **Publisher:** Publishes compromised packages to a local package repository.

### VLSI Design Emulator (`vlsi_emulator/`)

- **Environment Provider:** Creates isolated victim environments using Docker.
- **Executor:** Runs synthesis using clean and compromised environments.
- **Evaluator:** Compares execution results and identifies security impacts.

The `propagator/` component verifies package consistency using SHA-256 hashes and records package delivery information.

## Implemented Attack Scenarios

| Attack | Compromised Component | Targeted Operation | Security Impact |
|---|---|---|---|
| P376 | zlib (`gzread()`) | Reading compressed Verilog | Confidentiality |
| P150 | ABC (`Abc_CommandDc2()`) | Logic optimization | Availability |
| P616 | Yosys (`techmap.v`) | Technology mapping | Integrity |

### P376 — Confidentiality

A modified zlib package intercepts decompressed Verilog design data when Yosys processes compressed RTL files.

The compromised environment captured 18,818 bytes of design data. The clean environment produced no captured data. Both environments generated identical synthesized netlists.

### P150 — Availability

An upstream ABC source modification interrupts the `dc2` optimization command used during Yosys synthesis.

The clean environment completed synthesis with exit status 0. The compromised environment failed with exit status 1.

### P616 — Integrity

A modified Yosys technology-mapping file changes the implementation of an internal ALU cell.

Both environments completed synthesis. Functional evaluation of a synthesized Subtractor showed that inputs 6 and 2 produced 4 in the clean environment and 5 in the compromised environment.

## Implementation

The experiments use Docker-based build and victim environments, Arch Linux packages, local package repositories, and the Yosys synthesis toolchain.

Attack modifications and modular scripts are organized by scenario in the `swsc_emulator/`, `propagator/`, and `vlsi_emulator/` directories.

The attack source patches and modified source files are included in this repository. Compiled packages and large intermediate build artifacts are not required to inspect the attack implementations and are not committed.

Some workflow scripts use locally generated source trees, compiled packages, or Docker images. Consequently, the current scripts do not constitute a fully self-contained, one-command reproduction workflow.

## Evaluation Scope

The experiments demonstrate three distinct security impacts at the logic-synthesis stage.

The reported results do not establish complete RTL-to-GDS propagation for all three attacks. Physical-design outcomes, including timing, routing, and final GDS verification, are outside the scope of these validated experiments.

## Research Use

All attacks are implemented in isolated research environments using controlled design inputs and local software repositories.
