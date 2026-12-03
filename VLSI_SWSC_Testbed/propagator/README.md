# Software Supply-Chain Propagator

The propagator represents the propagation stage (P_sw) of the software supply-chain attack model.

It verifies that the compromised package produced by the builder matches the package published to the local software repository.

## Implemented Scenarios

- P376: Compromised zlib package (confidentiality).
- P150: Compromised Yosys package containing modified ABC (availability).
- P616: Compromised Yosys package containing modified technology mapping (integrity).

## Package Verification

Each propagator performs the following operations:

1. Locates the built and published software packages.
2. Computes their SHA-256 checksums.
3. Verifies that the packages are identical.
4. Generates a JSON propagation manifest.

The manifest records the attack identifier, package name, repository, checksum, installation mechanism, and victim Docker image.

## Execution

Run the appropriate script from the testbed root:

- python3 propagator/p376.py
- python3 propagator/p150.py
- python3 propagator/p616.py

## Scope

The propagator verifies package consistency and records distribution metadata. Package installation is performed separately by the victim environment provider using pacman.
