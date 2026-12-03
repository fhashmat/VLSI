# Attack Injector

The injector implements the injection stage (I_sw) of the software supply-chain attack model. It prepares compromised components while preserving the clean reference artifacts.

## Implemented Scenarios

### P376 — Build/Toolchain Compromise

Script: `p376.py`

The injector copies the clean zlib packaging directory and applies `p376.patch`. The modification targets `gzread()` to capture decompressed Verilog design data during synthesis.

### P150 — Source Repository Compromise

Script: `p150.py`

The injector creates a separate copy of the upstream ABC source and applies `p150_abc_dc2.patch`. The modification targets `Abc_CommandDc2()` and interrupts the `dc2` optimization command.

### P616 — Configuration-Based Design Tampering

Script: `p616.py`

The injector extracts a clean Yosys package and replaces its `techmap.v` file with `techmap_p616.v`. The modified technology mapping alters the synthesized functionality of the internal ALU cell.

## Execution

From the testbed root:

```bash
python3 swsc_emulator/injector/p376.py
python3 swsc_emulator/injector/p150.py
python3 swsc_emulator/injector/p616.py
```

Each scenario requires its corresponding clean source or package to be available locally.

The P376 and P616 injectors preserve existing output directories. The P150 injector verifies an existing compromised source tree when present.
