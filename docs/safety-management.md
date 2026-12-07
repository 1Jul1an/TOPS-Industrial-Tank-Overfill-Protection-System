# Safety Plan

## 1. Scope and safety objectives

TOPS protects a 10 m³ atmospheric tank containing aqueous sodium hydroxide (1 mol/L). The maximum inflow is 10 m³/h. Normal process control stops filling at 80%. Independent high-high protection trips at 90%; the maximum permitted level is 95%. The safety lifecycle follows an IEC 61508-based lifecycle framework with IEC 61511 process-industry context. The project comprises a conceptual hardware design and an executable software simulation. No plant is installed or commissioned.

**Table 1 – Safety objectives and criteria**

| Objective | Safety measure and criterion |
| --- | --- |
| SG-001 / SIF-001 | Terminate and isolate inflow. Issue effective pump STOP and valve CLOSE within 5 s of recognition when energized. Achieve physical safe state within 72 s; both paths required, no sustained inflow. |
| SG-002 / SIF-001 | Latch trip; prohibit unintended refill. Both switches valid dry, true-level upper bound &lt;80%, healthy protection and confirmed isolation; deliberate reset followed by separate fresh start. |
| SG-003 | Prevent exposure from retained liquid and loss of containment (HAZ-003/005). Separate process/occupational controls; no SIF risk credit. |
| SG-004 | Prevent unacceptable hydraulic or downstream effects of stopping inflow (HAZ-004). Separate assessment; no SIF risk credit. |
| Integrity target | Conditional SIL 2, candidate low demand 0.3/year. PFDavg &lt;0.01 plus architectural and systematic constraints. The conditional PFDavg model gives 0.009681699; the numerical target is met under the model assumptions. |

## 2. Team and responsibilities

Project responsibilities cover functional safety and risk assessment, hardware and reliability, software, process management, V&V and shared integration. Individual assignments and internal coordination records are not included in this public edition.

## 3. Safety lifecycle and verification

The project records map 16 lifecycle phases from concept and scope to decommissioning. See the [lifecycle records](lifecycle/) for the technical activities and evidence scope.

**Table 3 – Lifecycle activities and verification approach**

| Phases | Primary activities and outputs | Verification measure |
| --- | --- | --- |
| 01–05 | Scope / HARA; requirements and allocation. SYS/HARA; SRS/SC/ARCH; TRACE. | Check scope, risk graph, goals, measurable requirements and allocated design/test links. |
| 06–08 | Operation, validation and installation planning. PLAN/VV. | Check proof-test, maintenance, installation and scenario acceptance criteria. |
| 09 | Hardware concept and software realization. CALC/SW. | Review manufacturer applicability and calculation assumptions; execute unit, integration, boundary and fault tests. |
| 10–11 | Other technology and external measures. SC and VV. | Check pneumatic and external controls; no unsupported protection credit. |
| 12–14 | Installation, overall validation, operation and maintenance. Conceptual plans in PLAN/VV. | Physical checks are planned only; assess model evidence and unresolved hardware/process criteria. |
| 15–16 | Change and decommissioning. REG and PLAN. | Impact assessment, affected re-verification, safe isolation/disposal concept. |

Verification compares each phase output with its input requirements. Validation evaluates the intended safety function and process hazards in representative use. The V&V report consolidates both model results and intended physical checks. Existing 27 TC IDs and 77 SRS/test links define the verification basis. No simulation coverage is credited as hardware diagnostic coverage.

## 4. Configuration and change management

The [documentation index](../README.md#documentation) identifies the public technical artifacts. Stable document IDs are retained for traceability. Internal management records are not distributed.

**Table 4 – Configuration management**

| Step | Change control |
| --- | --- |
| Identify | Record the affected hazard, goal, requirement, design item, calculation or test ID; describe the reason and proposed change. |
| Assess impact | Check downstream and upstream links in TRACE; review timing, safety integrity, assumptions, dependencies and applicable cases. |
| Implement and check | Revise the affected source, update the version/history, re-run affected calculations or software tests, and record actual evidence. |
| Preserve | Retain the previous baseline and raw evidence. Update the register and lifecycle record. No change to a requirement or safety target without documenting its rationale. |

Use stable requirement and test identifiers in change records. Preserve test evidence and link changes to affected requirements.

## 5. Operation, maintenance and proof-test plan

The following steps describe the intended operating concept, not executed maintenance. The BPCS performs routine filling and emptying control. The SIS overrides fill requests at HH, detected protection faults or energy loss. The system must remain in STOP/CLOSE when protection is unavailable. No operational bypass is permitted.

**Table 5 – Conceptual operating and maintenance controls**

| Activity | Planned control / acceptance |
| --- | --- |
| Before filling | Check valid dry switches, lower dry bound &lt;80%, healthy energy and protection, isolation confirmation and valid proof-test/restoration status. Separate fresh start after reset. |
| Demand / fault | Hold STOP/CLOSE. Indicate trip or failed shutdown; prevent refill. Verify standstill, closure and no sustained inflow before reset. Investigate any failure; do not rely solely on reported feedback. |
| Proof preparation | Stop filling. Verify isolation, drainage where needed, controlled energy and safe handling of NaOH. Permit disabling protection only under verified isolation; no filling. |
| Proof test | Exercise both switches wet/dry, including valid stuck-code challenge; inject out-of-band codes; check logic, commands, actual standstill/closure, leakage/flow and air/power loss. Follow applicable manuals; record stimulus, observed response and coverage boundary. |
| Repair and restore | Repair or replace affected item. Repeat relevant tests. Restore protection, check no bypass, valid signals, isolation and test status. Failed, overdue or unknown proof status blocks refill. Reset clears latch only; fresh start separate. |

The safety calculation uses 8,760 h/year, annual proof testing and assumed complete two-year restoration (ASM-014) for its screening calculation. For the static clean valve case, proof coverage is 15%; residual dangerous failures are not removed by the partial proof. The pilot has no proof-coverage credit in the screen. The actual intervals, repair times, coverage and renewal effectiveness depend on the qualified assembly, application and manufacturer procedure. Do not equate the assumed two-year renewal with demonstrated full restoration.

## 6. Installation, commissioning and end-of-life concept

**Table 6 – Planned installation and disposal controls**

| Activity | Planned evidence |
| --- | --- |
| Installation | Confirm tank geometry and level reference, HH latest wet ≤90.5%, lower dry upper bound &lt;80%, NaOH compatibility, pressure/flow envelope, valve orientation and tight shutoff. Check independent SIS/BPCS interfaces, wiring, energy sources and safe output polarity. |
| Commissioning | Under controlled isolation, verify input codes, calibration, fault/energy loss, STOP/CLOSE and feedback integrity. Measure recognition, command and physical endpoints at representative maximum inflow, including residual inflow and hydraulic consequences. Apply TC-021/022/024–027 criteria. |
| Decommissioning | If equipment exists, stop and isolate inflow; secure electrical, pneumatic and hydraulic energy; drain/decontaminate retained NaOH; handle waste under applicable chemical procedures. Preserve configuration and test records. No physical activities are in the academic scope. |

## Source and evidence notes

Public manufacturer and methodological sources are listed in the [source datasets](../data/README.md). Original course-only material is not redistributed. The technical report retains project-specific results and assumptions.
