# VLSI Software Supply Chain Security Artifact

This repository contains reproducibility artifacts for software supply chain attacks and SWSC-VLSI Attack Taxonomy. 

## Repository Structure

```text
VLSI/

├── VLSI_SWSC_Testbed/
│   └── README.md
│
├── VLSI_SWSC_Attack_Taxonomy/
│   ├── README.md
│   ├── data/
│   │   ├── Asw/
│   │   ├── Avlsi/
│   │   ├── asw_avlsi_bridge_mapping.csv
│   │   ├── model_synthesis_v1/
│   │   └── feasibility_v1/
│   ├── prolog_synthesized_model_version1/
│   ├── prolog_feasibility_model_version1/
│   └── archive/
│
└── README.md
```
# VLSI-SWSC Attack Taxonomy and Prolog Models

The `VLSI_SWSC_Attack_Taxonomy/` directory contains the data and Prolog implementations used to construct and evaluate the VLSI-SWSC attack taxonomy.

The model follows:

`A_sw -> M_sw -> A_vlsi -> Stage -> Outcome`

## Taxonomy Data

The `data/` directory contains:

- `Asw/` — software supply-chain attack-vector extraction and mechanism mappings.
- `Avlsi/` — VLSI-side attack extraction and mechanism mappings.
- `asw_avlsi_bridge_mapping.csv` — mappings connecting software-side mechanisms to VLSI-side attacks.
- `model_synthesis_v1/` — synthesized model outputs, including 717 possible attack paths.
- `feasibility_v1/` — empirical evidence and feasibility results for the synthesized paths.

## Prolog Models

### Synthesized Attack Model

`prolog_synthesized_model_version1/` contains the Prolog implementation used to generate the 717 possible attack paths following:

`A_sw -> M_sw -> A_vlsi -> Stage -> Outcome`

It contains the entity definitions, reviewed relationships, synthesis rules, query helpers, and model execution script.

Run from the repository root:

```bash
./VLSI_SWSC_Attack_Taxonomy/prolog_synthesized_model_version1/run_model_queries.sh
```

Detailed model queries and file descriptions are provided in:

```text
VLSI_SWSC_Attack_Taxonomy/prolog_synthesized_model_version1/README.md
```


### Feasibility Model

`prolog_feasibility_model_version1/` contains the evidence-based feasibility layer used to classify the synthesized attack paths.

- 60 High
- 346 Medium
- 311 Low
- 717 total paths
- 50 evidence facts
- 40 evidence to category mapping

Run from the repository root:

```text
./VLSI_SWSC_Attack_Taxonomy/prolog_feasibility_model_version1/run_feasibility_queries.sh
```

The feasibility labels indicate empirical support and do not imply experimental validation of all paths.

Detailed feasibility rules and file descriptions are provided in:

```text
VLSI_SWSC_Attack_Taxonomy/prolog_feasibility_model_version1/README.md
```

## Experimental Testbed

The `VLSI_SWSC_Testbed/` directory contains the current
software supply-chain attack experiments.

See [VLSI SWSC Testbed](VLSI_SWSC_Testbed/README.md)
for the testbed architecture, implemented scenarios,
experimental results, and reproduction information.
