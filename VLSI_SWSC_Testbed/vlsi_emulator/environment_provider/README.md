# VLSI Environment Provider

The environment provider creates isolated Docker environments for evaluating software supply-chain attacks against VLSI design tools.

## Implemented Scenarios

- P376: Installs a compromised zlib package used by Yosys.
- P150: Installs a Yosys package containing a modified ABC executable.
- P616: Installs a Yosys package containing a modified technology-mapping file.

## Environment Creation

Each scenario uses a dedicated Dockerfile and Python script.

The environment provider:

1. Reads the corresponding propagation manifest.
2. Verifies the published package's SHA-256 checksum.
3. Builds the victim Docker image.
4. Installs the compromised package using pacman.
5. Verifies the installed component where implemented.

## Execution

Run from the testbed root:

    python3 vlsi_emulator/environment_provider/p376.py
    python3 vlsi_emulator/environment_provider/p150.py
    python3 vlsi_emulator/environment_provider/p616.py

Docker access and the locally built packages are required.

## Scope

The victim environments are isolated from the upstream build environments. The installed packages are subsequently used by the executor during logic synthesis.
