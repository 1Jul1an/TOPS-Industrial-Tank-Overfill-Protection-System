# TOPS — Industrial Tank Overfill Protection System

A conceptual functional safety engineering case study with requirements traceability, reliability calculations and an executable Python simulation. The public edition is adapted from an academic team project; it is not an industrial product, a certified safety function or a complete safety assessment.

## At a glance

| Project metric | Result |
|---|---|
| Tank and process | 10 m³ atmospheric tank, aqueous NaOH (1 mol/L), maximum inflow 10 m³/h |
| Safety function | Independent high-high trip; pump STOP **and** inlet valve CLOSE; latched restart inhibition |
| Hazard analysis | 5 hazards, 4 safety goals, 21 safety requirements |
| Traceability | 27 defined verification cases, 77 requirement-to-test links |
| Executed software tests | 23/23 test methods passed |
| Coverage | 255/255 statements (100%), 67/68 branch arcs (98.53%) |
| Integrity objective | Conditional SIL 2, low demand |
| Modelled PFDavg | 0.009681699, conditional numerical pass against 0.01 |
| Integrated SIL achievement | Not demonstrated |

## Safety architecture

```mermaid
flowchart LR
    B[BPCS / operator] --> S[Independent safety controller]
    H[HH point switch · 90%] --> I[Safety analogue inputs]
    R[Restart point switch · 79%] --> I
    I --> S
    S --> P[Pump STOP / dual STO]
    S --> V[Inlet valve CLOSE / fail-close assembly]
    P -. reported standstill .-> S
    V -. reported closure and flow .-> S
```

The BPCS stops normal filling at 80%. The maximum permitted level is 95%, below physical overflow at 100%. The 79% switch supports restart inhibition, not redundant high-high detection. Both shutdown paths are required; the model takes no redundant risk-reduction credit. The reported feedback remains conditional at the physical interface.

The model allocates 0.10 m³ for detection uncertainty, 0.20 m³ for a 72-second response (including a 5-second command budget), 0.05 m³ for residual inflow, 0.10 m³ for margin and 0.05 m³ of free reserve. The boundary test reaches 9.35 m³. These are engineering allocations and simulated delays, not physical measurements.

## Documentation

| Area | Technical report | Supporting artifacts |
|---|---|---|
| System definition | [System definition](docs/system.md) | [Context diagram](diagrams/TOPS-SYS-001_System_Context.drawio) |
| Hazard analysis | [Risk assessment](docs/hazard-analysis.md) | [Hazard data](data/hazards/) |
| Requirements | [Safety requirements](docs/requirements.md) | [Traceability datasets](data/traceability/) |
| Architecture | [Safety concept](docs/architecture.md) | [Architecture diagrams](diagrams/TOPS-ARCH-001_System_Architecture.drawio) |
| Reliability | [Safety calculations](docs/reliability.md) | [Inputs, sensitivity and original formulas](data/reliability/), [reproduction script](calculations/reproduce_pfd.py) |
| Software | [Software verification](docs/software-verification.md) | [Controller, plant, tests and evidence](software/) |
| V&V | [Verification and validation](docs/validation.md) | [Recorded evidence CSV](software/evidence/requirements_test_evidence.csv) |
| Safety management | [Safety plan](docs/safety-management.md) | [Lifecycle phase records](docs/lifecycle/) |

See the [data guide](data/README.md) for the source register, data formats and evidence boundaries. Draw.io files can be opened in diagrams.net.

## Reproduce the results

Python 3.13.5 was used for the original recorded software run. The controller and unit tests use the standard library; coverage.py is the only test dependency.

```sh
cd software
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python demo.py
python -m unittest discover -s tests -v
python run_verification.py
```

The verification runner overwrites the local evidence files. Use a separate working copy if you want to preserve the original release logs. A passing test may reproduce an **expected unsafe fault outcome**. The test record includes a stuck-dry HH sensor exceeding the 95% limit.

From the repository root, reproduce the low-demand base-case arithmetic and the sensitivity totals:

```sh
python calculations/reproduce_pfd.py
```

## Interpretation and limitations

The numerical PFD result is a union-bound model under documented component applicability, residual failure probability bounds, dependency assumptions, annual partial proof testing and two-year full restoration. The arithmetic headroom is only 0.000318301. Several sensitivity cases exceed 0.01, including one extra digital-input allowance or doubled residual bounds. Manufacturer component evidence does not establish integrated architecture suitability, physical response or systematic capability. The simulated software must not be used to control real safety equipment.

The original assessment used a course-provided risk graph; the public edition retains the selected risk classification and its assumptions, but does not distribute the full course lookup or university materials. It does not independently qualify that method or recreate every workbook formula. Historical software evidence is preserved even where later reliability analysis supersedes an earlier assessment; the [V&V report](docs/validation.md) gives the consolidated disposition.

## Publication scope

This edition contains technical project artifacts without the original assessment submission, institutional templates, presentation, student identifiers or internal team records. External manufacturer and methodological sources remain attributed through public links; their source documents are not bundled. AI tools assisted the original project with research, drafting, calculations, implementation, testing and documentation. Recorded execution evidence is distinguished from scenario assumptions.

No open-source license is granted by this package. Third-party materials and names remain subject to their respective rights.
