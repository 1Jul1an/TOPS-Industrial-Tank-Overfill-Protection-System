# Verification and Validation Plan and Report

## 1. Scope, methods and acceptance basis

Verification checks lifecycle outputs against specified inputs. Validation evaluates the intended safety function in its application. TOPS uses document checks, risk and reliability analysis and automated tests against SRS. Physical installation and hardware validation are outside scope.

**Table 1 – Verification and validation measures**

| Object / phase | Method and acceptance basis | Recorded result / evidence |
| --- | --- | --- |
| Concept and HARA (01–03) | Review boundary, five hazards, four goals and C/F/P/W graph; recalculate time margin. | SYS/HARA: X4/W2 → conditional SIL 2; 180 s ideal margin. Risk calibration conditional. |
| Requirements and allocation (04–05) | Compare requirement texts and trace links; check measurable criteria and all design/test allocations. | SRS, TRACE: 21 requirements, 61 upstream links, 136 design links and 77 verification links. |
| Planning and realization (06–09) | Assess proof/test plan, architecture, reliability and software model against SRS. | PLAN/VV; SC/ARCH; CALC conditional numerical model; SW, 23 tests pass. |
| Validation and other phases (10–16) | Scenario assessment; plan physical installation/operation checks and external hazard controls. | REG phases 10–16; model evidence only; TC-021–027 outstanding scope described below. |

The authoritative planned criteria are in TRACE, Planned Verification and Verification Links. The actual executed observations and EVD identifiers are in software/evidence/requirements_test_evidence.csv (SW). Both contain 27 TC IDs and 77 unique links. Example: HAZ-001 → SG-001 → SIF-001 → SRS-001 → HW-001 / SW-001 → TC-002 → EVD-002. SRS-020/021 and TC-025–027 are separate process constraints, not SIL 2 allocations.

## 2. Software execution and coverage

The 5 December 2026 run (15:58:42 UTC) used Python 3.13.5, unittest and coverage.py 7.13.3. All 23 methods passed, including repeated boundary and fault assertions; no failures or errors. The reproduction record dated 5 December confirms matching counts. No new test execution is required.

**Table 2 – Measured coverage**

| Module | Statements | Branches | Scope |
| --- | --- | --- | --- |
| controller.py | 146/146 (100%) | 34/34 (100%) | Safety logic |
| plant.py | 109/109 (100%) | 33/34 (97.06%) | Plant model and oracle |
| Combined | 255/255 (100%) | 67/68 (98.53%) | One uncovered branch: plant.py 96 → exit (tail guard) |

Reproduction: in software/, install requirements.txt, then run python run_verification.py. The runner invokes python -m coverage run --branch --source=controller,plant -m unittest discover -s tests -v and exports the text and JSON reports. Raw evidence: test_output.txt, coverage.json, coverage.txt, demo_output.txt, run_metadata.json. Preserve released logs before rerunning. The text coverage report mixes lines and branches; the JSON counts distinguish both metrics. Coverage indicates exercised program structure, not hardware diagnostic effectiveness.

## 3. Executed test results and trace evidence

**Table 3 summarizes the observed software outcomes. Full setup, original acceptance criterion, linked SRS IDs and exact observations are retained in the software evidence CSV. Pass refers only to the executed test assertion. Physical criteria are not marked passed.**

**Table 3 – Executed cases (* partial planned scope)**

| TC / evidence | Verification focus | Observed result (software pass) |
| --- | --- | --- |
| TC-001; EVD-001 | Normal fill / BPCS stop | Lower wet permits filling; BPCS stops at 80.01778%; 89.99% RUN without BPCS stop; lower wet denies new start. |
| TC-002; EVD-002 | HH equality and latch | 89.99% dry; 90.00% wet; STOP/CLOSE at 0 s; latch persists. |
| TC-003; EVD-003 | Above HH | 90.01% wet; both safe commands at 0 s. |
| TC-004; EVD-004 | Command priority | 7 conflicting request scans; 0 unsafe output scans. |
| TC-005; EVD-005 | Invalid input / current bands | 10 boundary cases and 22 invalid injections; fault and latched STOP/CLOSE. |
| TC-006; EVD-006 | Age / contradiction / stuck | 2 s valid; 2.001 s stale; contradiction faults. Stuck-dry remains latent; 9.512222 m³. |
| TC-007; EVD-007 | Diagnosed faults | 4 abstract fault sources plus contradiction trip; clearing flag alone does not reset. |
| TC-008; EVD-008 | Feedback validity | Running feedback accepted; 6 invalid variants fault and block reset. |
| TC-009; EVD-009 | Shutdown deadline | 71.999 s not timed out; failure at 72 s if confirmation missing; latch holds. |
| TC-010; EVD-010 | Energy loss / restoration | Each modeled energy loss safe by 6 s; no-scan loss tested; held commands inhibited. |
| TC-011; EVD-011 | Reset and latch | Clearing HH does not unlatch; valid reset only clears latch. |
| TC-012; EVD-012 | Reset guards | 78.99% accepted; 79/79.01/80% and 25 false/unknown guards deny reset. |
| TC-013; EVD-013 | Held or simultaneous requests | Boot/held commands denied; reset cannot start; release then fresh start succeeds. |
| TC-014; EVD-014 | Separate start | Fresh start only with Ready guards; wet/unknown/unhealthy cases denied. |
| TC-015; EVD-015 | Stop priority | Stop overrides start; manual start only with permission. |
| TC-016; EVD-016 | Maintenance / bypass | STOP/CLOSE; only isolated managed test permission; no fill/reset in bypass. |
| TC-017; EVD-017 | Reset level bound | 79.5/79.999% accepted; ≥80%, unknown, nonfinite or negative denied. |
| TC-018; EVD-018 | Restoration / proof status | Six incomplete states deny reset; fresh start required after restoration. |
| TC-019; EVD-019 | Indications | Concurrent flags visible in same scan; timeout at 72 s; restored status current; ACK cannot reset. |
| TC-020; EVD-020 | Timing and volume | Boundary: 18 s, 5 s, 72 s, 0.05 m³ tail; final 9.35 m³. Over-budget cases rejected. |
| TC-021; EVD-021 * | Independence / energy response | Failed pump, valve or forced flow: deadline fault; 9.69 m³. No-scan power loss modeled safe. |
| TC-022; EVD-022 * | Physical feedback | Falsely safe reports mask failed valve; 9.69 m³; no controller timeout (expected limitation). |
| TC-024; EVD-023 * | Proof-test interlocks | Permission only isolated/managed; failed proof and incomplete restoration block filling. |

Disposition: TC-001–020 pass in simulation scope; TC-021/022/024 pass for the software subset only. TC-023 is assessed separately by calculation. TC-025–027 have no software execution. No physical acceptance criterion is closed by this table.

## 4. Timing and scenario-level validation

The process safety envelope allows 0.50 m³ between 90% and 95%. At 10 m³/h this is 180 s. With late-detection volume ≤0.10 m³, finite tail ≤0.05 m³ and reserved margin 0.10 m³, 90 s remains. The specified 72 s leaves an additional 18 s reserve.

**Table 4 – Timing boundary evidence (EVD-020)**

| TC-020 boundary criterion | Model observation | Disposition |
| --- | --- | --- |
| Latest HH wet ≤90.5%; recognition ≤18 s and ≤9.10 m³ at Qmax | 90.5%; 18 s; 9.100000 m³ | Pass (model) |
| Effective STOP/CLOSE ≤5 s from recognition | 5 s | Pass (model) |
| Physical safe state ≤72 s from recognition | 72 s (including 5 s command) | Pass (model) |
| Tail ≤0.05 m³; final modeled volume ≤9.35 m³ | 0.050 m³; 9.350000 m³ | Pass (model) |
| Flow ≤10 m³/h; over-budget cases rejected | 20 m³/h → 9.60 m³; rejected. Lower-flow 19 s recognition also rejected. | Pass (oracle) |

The controller receives reported discrete states and feedback, not true volume or actual actuator state. The independent model oracle evaluates physical outcome. TC-006, TC-021 and TC-022 show that an expected unsafe outcome can pass a test: stuck-dry HH leaves RUN at 9.512222 m³, failed physical paths or falsely safe feedback reach 9.69 m³. These exceed the maximum permitted 9.50 m³. A diagnostic alarm is not proof of risk reduction. The model supports SG-001/002 command and restart behavior for healthy and observable-fault cases. It does not show successful physical isolation for failed paths or latent faults.

## 5. Integrity assessment and remaining acceptance scope

TC-023 requires complete SIF PFDavg <0.01 plus architectural and systematic criteria. CALC retains the core screen 0.004857999 and adds restart, feedback, I/O and explicit residual/dependency bounds. The complete conditional model gives 0.009681699 (margin 0.000318301); severe service or increased bounds fail. Bürkert 0331/2031 Type A SC3 certificates permit SIL 2 at HFT0 via Route 2H in low demand. Assembly/application suitability and systematic evidence remain conditional. TC-023: numerical scenario passes; full integrity assessment not demonstrated.

**Table 5 – Partially covered physical and procedural cases**

| Case / scope | Intended verification or validation | Acceptance criterion / current status |
| --- | --- | --- |
| TC-021; Independence and energy | Review wiring and shared resources; inject electrical/air loss, BPCS conflict and individual output failure in representative conditions. | No unassessed BPCS dependency; both paths safe ≤72 s from recognition/energy loss. Identify unobservable faults. Partial model evidence; physical Not run. |
| TC-022; Physical shutdown | Calibrate switches; measure time at Qmax, pump coast/backdrive, valve travel and tight shutoff, flow resolution/dwell and tail; check siphon and energy losses. | HH recognition ≤9.10 m³, STOP/CLOSE/no sustained inflow ≤72 s; tail ≤0.05 m³; final ≤9.50 m³; lower dry bound &lt;80%. Physical Not run. |
| TC-024; Proof and maintenance | Review manuals and isolated proof/renewal procedure. Exercise switches, invalid signals, both paths, closure/leakage and feedback; verify restoration. | No fill while disabled; coverage only for applicable procedure; failed/overdue proof blocks operation. Interlock model pass; procedure effectiveness Not run. |

### 5.1 Separate process safety constraints

HAZ-003–005 are retained hazards outside SIF-001 integrity allocation. The following conceptual controls address their initiating mechanisms. They do not establish tolerable residual risk or verified risk reduction.

**Table 6 – Conceptual process hazard assessment**

| Case / hazard | Conceptual control and verification | Acceptance criterion / status |
| --- | --- | --- |
| TC-025; HAZ-003 / SG-003; SRS-020 | Retained NaOH can expose personnel during intrusive work. Isolate tank and lines, control energy, drain/decontaminate, verify isolation and absence of hazardous retained liquid; select chemical PPE from risk assessment. | Separate documented risk assessment and verified isolation, drainage, energy control and PPE before work. Conceptual only; physical/procedural verification Not run. |
| TC-026; HAZ-005 / SG-003; SRS-020 | Loss of containment may arise from incompatible materials, leakage or blocked vent. Check wetted material compatibility, venting, containment capacity, inspection and spill response. | Demonstrate compatible equipment, adequate containment/venting and controls for credible spill and exposure paths; no unsupported layer credit. Conceptual only; actual checks Not run. |
| TC-027; HAZ-004 / SG-004; SRS-021 | STOP/CLOSE may cause pressure surge, trapped pressure, pump deadhead or downstream interruption. Analyze maximum flow, pump/valve coordination, backflow/siphon and downstream constraints. | Separate hydraulic/downstream assessment; actual coordination meets 72 s endpoint and avoids unacceptable pressure or downstream hazards. Conceptual only; quantitative hydraulic validation Not run. |

## 6. Evidence conclusion

The academic model satisfies the executed software assertions, including expected dangerous outcomes. CALC supports a conditional numerical SIL 2 scenario, not an achieved SIL. OI-01–06 remain relevant to risk calibration, physical response, feedback/dependency bounds, proof effectiveness and separate process hazards. Physical validation is outside scope.

Project evidence: requirements, design allocations and verification links are in the Requirements Traceability workbook.

Recorded test evidence: software/evidence/requirements_test_evidence.csv, test_output.txt, coverage.json, coverage.txt, run_metadata.json and demo_output.txt (05.12.2026).

Quantitative evidence: Safety Calculations report and workbook. Document inventory and lifecycle records are maintained in the Project and Lifecycle Register.

## Source and evidence notes

Public manufacturer and methodological sources are listed in the [source datasets](../data/README.md). Original course-only material is not redistributed. The technical report retains project-specific results and assumptions.
