# TOPS | Software & Testing

Conceptual software simulation and reproducible verification.
Document: TOPS-SW-001, 2026-12-05

## Run the model and tests

Python 3.13.5 was used for the recorded execution. The controller, plant, demonstration and tests use the Python standard library. The only test dependency is coverage.py 7.13.3 (see `requirements.txt`). From this Software directory, run:

```sh
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python demo.py
python run_verification.py
```

The wrapper executes and captures the following commands, with exit codes, exact interpreter version and UTC time in `evidence/run_metadata.json`:

```sh
python -m coverage --version
python -m coverage erase
python -m coverage run --branch --source=controller,plant -m unittest discover -s tests -v
python -m coverage report -m
python -m coverage json -o evidence/coverage.json
python demo.py
```

Tests alone can be run without installing coverage: `python -m unittest discover -s tests -v`. The 23 methods use `subTest` or repeated assertions for boundary and fault cases. There is no wall-clock waiting. The wrapper overwrites raw evidence on rerun; retain the released files separately if historical evidence is required. The supplied CSV records the released run; compare it to new results after any code change. To rerun an individual case, for example: `python -m unittest -v tests.test_tops.TOPSTests.test_TC020_budget`.

## Files and interfaces

| File | Role |
|---|---|
| `controller.py` | SW-001 input decoding and validity; SW-003 state/latch and reset/start guards; SW-005 safe outputs/status; SW-006 shutdown monitoring. `Controller.scan(now, Inputs)` returns `Outputs`. |
| `plant.py` | SW-007 plant, BPCS abstraction, virtual time, physical oracle, fault injection harness and timing budget oracle. |
| `demo.py` | Console examples of normal filling, HH trip and latent stuck-dry HH. |
| `tests/test_tops.py` | Requirements-based tests. Each method includes the original TC identifier. |
| `evidence/requirements_test_evidence.csv` | All 27 original TC IDs, 77 TC/SRS links grouped per test, verbatim stimuli and criteria from TRACE; actual observations, EVD IDs and scope. UTF-8 with BOM; comma-delimited. |
| `evidence/test_output.txt` | Actual verbose test output with observed results. |
| `evidence/coverage.txt`, `coverage.json` | Actual coverage text and machine-readable line/branch results. |
| `evidence/demo_output.txt` | Actual console demonstration output. |

## Model conventions

`Rig.scan` takes a sample and applies the returned intent at the same virtual instant. `Plant.advance` advances whole seconds; flow over each interval is integrated before the next endpoint events. The default cycle is 1 s. Controller unit tests can use fractional seconds to check exact boundaries. Supply monotonic virtual times. Inputs carry acquisition timestamps in seconds, boolean quality and explicit fault flags. The two switch currents are independent, and the controller never receives true tank volume, actual actuator positions or actual flow. Feedback is an abstract report of standstill, closed position and no sustained flow; false valid feedback may deceive the controller.

The nominal plant is 10 m³, 10 m³/h, lower threshold 79%, normal BPCS stop 80%, HH 90%. The assumed lower dry upper bound is 79.5%; unknown or >=80% denies reset/start. Start and reset require known release before a fresh request; held inputs on boot are ignored. Normal stop uses Ready with an isolation guard for subsequent start. STOP/CLOSE and trip persist through fault removal until a valid reset. Maintenance test permission is not a physical test actuator command.

Model-only delays: default pump stop 4 s, valve closure 6 s, no command delay or tail. TC-020 sets HH 90.5%, recognition 18 s, command path delay 5 s, physical travel 67 s and finite tail 0.05 m³. Inflow is conservative: full configured flow until both paths have stopped and no sustained flow fault exists. The finite tail is added once at the modeled endpoint. No outflow is credited. SIF command intent is immediate; the separate simulated interface measures effective command latency. `budget_ok` checks the limits externally, not as an online level/flow diagnostic. Loss of SIS power de-energizes both paths without a scan; loss of drive energy or air affects its local path and the sampled SIS energy guard shuts down the other path. Reinitialization after SIS power loss discards held start/reset edges.

No plant component performance is established. Simulation tests exercise the safety software contract; no physical validation, proof-test effectiveness, hardware diagnostic coverage or SIL achievement follows from code coverage. Expected unsafe outcomes are deliberately asserted in TC-006, TC-021 and TC-022.
