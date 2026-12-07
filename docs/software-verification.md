# Software & Testing

## 1. Model boundary and software design

SIF-001 interrupts inflow to a 10 m³ atmospheric tank containing aqueous sodium hydroxide (1 mol/L). The normal BPCS stop is 80%; the independent high-high (HH) trip is 90%. The maximum permitted level is 95%. The safety function requires pump STOP, valve CLOSE, and no sustained inflow. The lower 79% switch guards reset and restart. The required SIL 2 remains conditional; The modeled PFDavg is 0.009681699; complete SIL achievement is not demonstrated.

The Python model implements the discrete input and safe-output contract of SRS. It does not replace the safety PLC, drive STO or pneumatic valve. The plant oracle tracks true volume and actual pump, valve and flow states independently from the controller. Only sampled current codes, feedback and explicit status flags enter the controller.

**Table 1 – Software allocation and interfaces**

| Design ID | Implementation | Purpose / representative tests |
| --- | --- | --- |
| SW-001 | controller.py: decode(), feedback_valid() | Decode independent HH/lower codes and acquisition age; detect invalid data and contradiction. TC-005–008. |
| SW-003 | Controller.scan() | State, priority, trip latch, reset/start guards. TC-001–004, 009–018. |
| SW-005 | Outputs, Status | Both safe commands, permission and distinct indication flags. TC-004, 010, 015, 019, 020. |
| SW-006 | Shutdown supervision in scan() | Confirmation, elapsed deadline and failure latch. TC-008/009/020/022. |
| SW-007 | plant.py: Plant, Rig, budget_ok() | Virtual time, physical oracle, BPCS and injected interface failures. TC-001–020, selected TC-021/022/024. |

The existing TOPS-ARCH-001 remains applicable. The model combines the normal-stop/emptying and Ready behavior because both require STOP/CLOSE and confirmed isolation before a new start. Failed shutdown is an explicit state and latched indication. No hardware allocation or safety requirement has changed.

### 1.1 Interfaces and parameter assumptions

**Table 2 – Input and output contract**

| Interface | Model representation | Acceptance / interpretation |
| --- | --- | --- |
| HH and lower | Signal(ma, stamp, quality) | Dry 5.5–10.5 mA; wet 13.5–18.5 mA, inclusive. Age 0–2 s; unknown, nonfinite, invalid quality and other codes rejected. HH wet/lower dry faults. |
| Feedback | Feedback(stopped, closed, no_sustained_flow, stamp, quality, contradictory) | All three booleans required; age ≤2 s. Invalid data faults; valid running values allowed during filling. Closure is not proof of flow cessation. |
| Protection | Power, drive energy, air, protection health, diagnosed fault, cause resolved | Unknown permissives deny start/reset. Detected protection loss trips. Energy-loss flags are modeled, not measured. |
| Operation | Reset, BPCS/manual start and stop, maintenance, bypass, managed energy, proof/restored, ACK | Fresh request after known release; STOP dominates. Proof failed/overdue/unknown or restoration incomplete inhibits. |
| Output | run, open, permission, latch, state, status, test_permitted | True RUN/OPEN only during permitted filling. Powered status reflects concurrent conditions. No operational bypass. |

## 2. State and priority model

One controller scan evaluates input validity and energy, supervises the previous stop, applies state transitions and returns safe-output intent. The state machine uses known false input states to establish command release. Held or unknown requests cannot act as fresh edges.

**Table 3 – State transitions and priority**

| Condition / state | Required transition and output |
| --- | --- |
| Boot / Inhibited | Latch set; STOP/CLOSE. First scan ignores held requests. Loss of SIS power de-energizes both paths; restoration reinitializes the controller. |
| Maintenance / bypass | Latch set; STOP/CLOSE. Test permission only after confirmed isolation with managed energy and powered logic; no physical test action generated. |
| HH or fault / Tripped | Latch set; STOP/CLOSE regardless of routine or manual requests. Cause removal alone does not clear the latch. |
| Unconfirmed at deadline / Failed shutdown | At elapsed 72 s, any missing stop/closed/no-sustained-flow confirmation raises failure. Safe intent remains; reset requires restored guards and isolation. |
| Valid reset / Ready | Both valid dry, documented lower dry upper bound &lt;80%, healthy protection, resolved cause, confirmed isolation, no maintenance/bypass, restored and proof valid. Reset clears latch only; STOP/CLOSE. |
| Fresh start / Filling | Ready and same guards; no reset or stop concurrent. Both outputs permitted. Lower wet alone does not interrupt active filling. |
| Normal or manual stop / Ready | STOP/CLOSE without an HH latch solely for normal stop. No held start; require fresh start and confirmed isolation. ACK cannot unlatch. |

The controller receives a documented lower dry upper bound, not an actual continuous level. The nominal model assumes 79.5%; unknown or ≥80% denies both reset and start. Fresh unchanged switch codes do not demonstrate sensor movement. No automatic detection of a latent valid-code stuck fault is claimed.

## 3. Virtual plant and response budget

The harness samples the plant and applies controller output intent at the same simulated instant. The cycle is 1 s; fractional timestamps are used in controller boundary tests. No wall-clock delays occur. The BPCS requests a normal stop at its first sample at or above 80%; it is disabled in demand tests to represent failed routine control. No credited outflow is modeled.

Flow is integrated as ΔV = Q × Δt/3600. The model conservatively allows full inflow until pump stop, valve closure and no sustained-flow fault. The finite tail is added once at the physical endpoint. Default pump and valve delays are assumed 4 s and 6 s, respectively, with zero command delay and zero tail. Loss of SIS energy drives both local paths independently of execution; loss of drive energy or air affects its local path and the sampled SIS guard commands the other path. Physical timing during power loss is evaluated by the plant oracle from the loss event; controller supervision restarts on reinitialization.

**Table 4 – TC-020 worst-case allocation and measured model output**

| Parameter | Allocated / acceptance | Observed model |
| --- | --- | --- |
| Latest HH wet transition | ≤90.5% (9.05 m³) | 90.5% assumed |
| Recognition after transition | ≤18 s; volume ≤9.10 m³ | 18 s; 9.100000 m³ |
| Effective command | ≤5 s after recognition | 5 s |
| Physical endpoint | ≤72 s after recognition (includes command) | 72 s; pump and valve each 67 s after command |
| Finite tail | ≤0.05 m³ | 0.050 m³ |
| Final modeled volume | ≤9.35 m³ at allocated limit; ≤9.50 m³ permitted | 9.350000 m³ |
| Engineering margin / reserve | 0.10 / 0.05 m³ | 9.35 + 0.10 + 0.05 = 9.50 m³ |

The 0.50 m³ budget corresponds to 180 s at Qmax = 10 m³/h. Static late switching adds 0.05 m³; 18 s recognition lag adds 0.05 m³; 72 s response adds 0.20 m³; tail adds 0.05 m³. Total modeled addition from nominal HH is 0.35 m³. The controller emits STOP/CLOSE at recognition. The separate simulated output interface exercises the 5 s limit; the external oracle checks effective command, recognition and physical timing without giving the SIS true volume or actuator state.

## 4. Verification method and actual results

The suite follows the existing TRACE acceptance criteria. Unit tests check decoding, guards, state transitions and exact timing. Integration tests connect the controller to the plant and BPCS. Boundary-value and equivalence-class tests exercise valid and invalid current bands, level thresholds and acquisition ages. Fault injection changes signals, feedback, energy, diagnosed flags or modeled physical paths. The expected behavior follows SRS and the testing methods of VL07. [2]

Execution: 05 December 2026, 15:58 UTC; Python 3.13.5, unittest, coverage.py 7.13.3. The final clean-directory run executed 23 test methods, including repeated parameterized assertions. All 23 passed; 0 failures and 0 errors. The test command returned exit code 0. Detailed observations and test IDs are in the raw log and evidence CSV.

**Table 5 – Selected actual test results**

| Case(s) | Observed result | Software result |
| --- | --- | --- |
| TC-001–004 | Lower wet at 79.01778% during fill: RUN. BPCS stops at 80.01778%. HH dry at 89.99%; wet at 90.00/90.01%; both commands immediate and latched. | Pass |
| TC-005–007 | 10 current boundary/adjacent values; 22 invalid channel injections; age 2 s valid, 2.001 s stale. Contradiction and four diagnosed fault classes trip. | Pass |
| TC-008/009 | Valid running feedback accepted. Six invalid variants fault. Each missing confirmation fails at 72 s, not 71.999 s. Full confirmation at 72 s accepted. | Pass |
| TC-010–015 | Three energy-loss variants stop in the model by 6 s; no-scan loss and held-command reboot safe. 25 false/unknown reset guards denied. Held/simultaneous/unknown requests cannot start. | Pass |
| TC-016–019 | Maintenance disablement guarded by isolation/managed energy. Restoration/proof interlocks, dry-bound cases and concurrent status tested. ACK cannot reset. | Pass |
| TC-020 | Boundary output 5 s, physical endpoint 72 s, final 9.35 m³. Late recognition/command/actuation, excessive tail and flow rejected. At 20 m³/h final 9.60 m³. | Pass |
| TC-021/022/024 | Independent pump/valve/flow failures; misleading feedback; modeled proof interlocks. Physical and procedural acceptance not tested. | Pass (partial scope) |

### 4.1 Dangerous outcomes and fault-injection interpretation

**Table 6 – Model failures observed during passing tests**

| Injected fault | Observed controller and plant outcome |
| --- | --- |
| TC-006: stuck-valid HH dry | Fresh 8 mA code with lower wet remains plausible. No fault; RUN persists; true volume 9.512222 m³ exceeds 9.5 m³. |
| TC-021: pump failed / valve failed / sustained flow fault | Each separate case holds STOP/CLOSE, reports failed shutdown at deadline; physical oracle unsafe; final 9.690000 m³. |
| TC-022: false safe feedback | Valve remains open while all reported confirmations appear safe. No failed-shutdown indication; oracle unsafe at 9.690000 m³. |

A passing test means the actual result matched the expected result, including expected unsafe outcomes. It does not mean the injected fault was successfully controlled. The tests deliberately retain latent and misleading-feedback failure paths from the hardware failure model. No diagnostic coverage is inferred from the number of injected cases.

## 5. Coverage and traceability

Coverage.py records executable statement lines and source-level branch arcs for controller.py and plant.py only. The test code, console demonstration, runner and standard library are excluded. Statement coverage = executed statement lines / executable statement lines. Branch coverage = traversed branch arcs / measurable branch arcs. No path or condition/MC/DC coverage is claimed. [2]

**Table 7 – Measured coverage**

| Source | Statements | Statement coverage | Branches | Branch coverage |
| --- | --- | --- | --- | --- |
| controller.py | 146/146 | 100.00% | 34/34 | 100.00% |
| plant.py | 109/109 | 100.00% | 33/34 | 97.06% |
| Total | 255/255 | 100.00% | 67/68 | 98.53% |

No executable lines or controller branches are uncovered. The plant has one uncovered branch: plant.py line 96, false path of the tail-added guard (coverage arc 96 → function exit). The safe endpoint is recorded once and the tail flag resets when a new fill is permitted. No artificial state mutation was used to force this defensive branch. The JSON report records exact line and branch counts.

**Table 8 – Disposition of all 27 planned cases**

| Cases | Count | Evidence status |
| --- | --- | --- |
| TC-001–020 | 20 | Executed; simulation pass. Hardware-specific limits remain unvalidated. |
| TC-021, TC-022, TC-024 | 3 | Executed software subset passed. Actual physical independence, hydraulics and proof procedure remain Not run. |
| TC-023, TC-025–027 | 4 | Outside the executed software scope. TC-023: conditional numerical target met; complete integrity not demonstrated. TC-025–027: conceptual process assessments in V&V. |

The authoritative TRACE contains the requirement and design links. software/evidence/requirements_test_evidence.csv preserves all 27 original criteria and the 77 TC/SRS links. EVD-001–023 identify the executed tests. Each row gives the executable method, actual observations, software result and untested scope. There is no physical test evidence.

### 5.1 Reproduction

From software/, install coverage==7.13.3 from requirements.txt and run python run_verification.py. The runner captures unedited unittest output, coverage text/JSON, console demo, interpreter version, timestamps and each exit code. For a minimal demonstration run python demo.py. The README contains environment setup and individual-test commands.

## 6. Scope of the verification result

The model verifies the specified software behavior for the tested inputs. Physical level tolerances and delays, signal reliability, qualified shutdown feedback, pump/valve response, hydraulic constraints, energy dependencies and proof-test effectiveness remain unvalidated. Neither code coverage nor simulated fault response demonstrates hardware DC, architecture suitability or SIL 2 achievement. The conditional PFDavg model meets the numerical target; complete SIL achievement is not demonstrated.

## Source and evidence notes

Public manufacturer and methodological sources are listed in the [source datasets](../data/README.md). Original course-only material is not redistributed. The technical report retains project-specific results and assumptions.
