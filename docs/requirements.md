# Safety Requirements Specification

## 1. Application and integrity objective

TOPS protects an atmospheric industrial tank against hazardous overfill during batch filling. The equipment under control (EUC) comprises the tank, liquid, inlet pump, isolation valve and connected piping. The basic process control system (BPCS) performs routine filling. The safety instrumented system (SIS) independently detects a high-high level and overrides routine commands. The controlled outlet is outside SIF-001.

**Table 1 – Application and safety function**

| Attribute | Specification |
| --- | --- |
| Process and environment | Aqueous NaOH, 1 mol/L; indoor, ventilated, ambient-temperature installation. Actual material and environmental suitability remain unverified. |
| Volume and flow | 10 m³ nominal capacity; maximum inlet flow 10 m³/h; no credited outflow during filling. Level is percentage of nominal volume. |
| Levels | 80% normal stop (8 m³); 90% HH (9 m³); 95% maximum permitted (9.5 m³); 100% nominal overflow (10 m³). |
| SIF-001 | Detect dangerous level; stop inlet pump and close inlet isolation valve; latch trip; inhibit filling if protection is unavailable. |
| Physical safe state | Pump stopped, inlet valve closed and no sustained inflow. Finite post-response residual inflow is bounded separately. |
| Integrity / demand mode | Conditional required SIL 2; candidate low demand, 0.3 demands/year. PFDavg &lt; 10⁻² for the entire SIF, with architectural and systematic integrity criteria. |
| Risk basis | RG-01/02: C_B/F_B/P_B → X4; W2 → SIL 2. Shared aggregate frequency, not additive. No BPCS or independent safeguard credit. [HARA; academic methodology] |

The 0.3/year estimate assumes 100 fill/restart opportunities per year and 0.003 potential demands per opportunity. It is not measured. Demand mode, proof-test interval and risk calibration remain conditional. Confirm the applicable low-demand definition and integrity constraints. PFH is not a substitute for PFDavg. (original academic methodology)

### 1.1 Safety goals

**Table 2 – Goal allocation**

| Goal | Objective | Hazards / allocation |
| --- | --- | --- |
| SG-001 | Prevent hazardous overflow by terminating and isolating inflow on a dangerous level demand. | HAZ-001; HAZ-002; SIF-001; Conditional SIL 2 |
| SG-002 | Prevent unintended refill while tripped, faulted or in maintenance; controlled reset and separate start. | HAZ-001; HAZ-002; SIF-001; Within SIF-001 integrity target |
| SG-003 | Prevent exposure from retained liquid or other loss of containment. | HAZ-003; HAZ-005; No SIF allocated; Separate assessment needed |
| SG-004 | Avoid hazardous effects of stopping inflow; verify hydraulic and downstream safety. | HAZ-004; No SIF allocated; Separate assessment needed |

SG-003 and SG-004 are process constraints with separate assessments. They are not assigned SIL 2. The detailed hazard analysis and sensitivity cases remain in TOPS-HARA-001.

## 2. Functional interfaces and signal validity

**Table 3 – Interfaces and functional limits**

| Interface | Required information / action |
| --- | --- |
| IF-01 \| Process | Liquid supply through pump and inlet valve; controlled outlet. Net inflow ≤10 m³/h in the scenario. Isolation must prevent sustained inflow, including siphon/backflow. |
| IF-02 \| BPCS | Normal level measurement; routine start/stop and valve commands. BPCS stops filling at 80%. SIS permission and override dominate; BPCS is not credited for safety. |
| IF-03 \| HH sensing | Independent HH and restart point switches; dry/wet codes, acquisition validity and age. See signal limits. |
| IF-04 \| Final elements | Functional STOP/CLOSE and RUN/OPEN permission; stopped/closed feedback with validity. Isolation confirmation requires evidence beyond commands or position bits alone. |
| IF-05 \| Operator | Deliberate start/stop, reset, maintenance request; availability, trip, fault, shutdown failure and maintenance/bypass status. Acknowledgement is not reset. |
| IF-06 \| Energy | External energy to BPCS, SIS and final elements. Loss of required protection energy must drive or maintain physical safe state; restoration cannot restart filling. |

### 2.1 Validity and reset level model

**Table 4 – Signal validity and reset limits**

| Quantity | Functional criterion |
| --- | --- |
| Threshold states and age | Both safety threshold states valid dry/wet; acquisition age ≤2 s. Missing/invalid quality, nonfinite or invalid code, age >2 s: invalid. Feedback age ≤2 s while energized. |
| Maximum physical rise | Maximum physical rise = 0.02778 pp/s at Qmax; used for the volume budget, not an online plausibility check. |
| Disagreement / detectability | HH wet with lower dry is contradictory and invalid. Fresh unchanged codes cannot establish sensor movement. Stuck valid states remain latent unless independently detected; proof tests and integrity analysis required. |
| Reset and start level | Both switches dry; independently validated lower dry upper bound &lt;80%. Nominal lower switch at 79%; physical hysteresis, geometry and uncertainty included. Unknown bound inhibits. |
| Signal realization | Nominal model: lower wet ≥79%, HH wet ≥90%. Independent true-volume oracle supplies model stimuli, not SIS input. Physical latest HH wet ≤90.5%; recognize within 18 s. |

The discrete interface retains the HH timing/volume allocation and conservative reset bound. Continuous rise-rate plausibility is not required in this realization. The maximum inflow remains a process assumption. Invalid acquisition and contradictory threshold states trip; latent valid-code failures remain in the integrity analysis.

## 3. Response-time and volume allocation

At maximum net inflow, q = 10/3600 = 0.002778 m³/s. The available volume from true HH to the maximum permitted level is (0.95 − 0.90) × 10 = 0.50 m³. The idealized time is 0.50/q = 180 s.

**Table 5 – Response budget (assumed allocations)**

| Term | Value | Basis |
| --- | --- | --- |
| Static level uncertainty | 0.05 m³ | 0.5 pp of 10 m³; maximum late threshold crossing due to under-reading. |
| Dynamic detection allowance | 0.05 m³ | 18 s at q; includes sensing, acquisition and logic recognition lag after threshold condition is available. |
| Verror (total) | 0.10 m³ | Static and dynamic combined; no additional detection allowance. |
| Vresidual | 0.05 m³ | Finite inflow after response endpoint, e.g. trapped downstream volume. No double counting with travel or coast-down. |
| Vmargin | 0.10 m³ | Reserved engineering margin for model uncertainty, not available for nominal response. |
| Available response time | 90 s | (0.50 − 0.10 − 0.05 − 0.10)/q. |
| Specified response time | 72 s | 5 s for safe commands; up to 67 s additional if all 5 s used. 0.20 m³ at q. |
| Unallocated reserve | 0.05 m³ / 18 s | 0.50 − (0.10 + 0.20 + 0.05 + 0.10). |

Timing reference: t₀ is true HH crossing (9.0 m³); t₁ is recognized HH or detected protection fault; t₂ is effective STOP/CLOSE output; t₃ is pump stopped, valve closed and sustained inflow ceased. At continuous maximum inflow, static threshold error consumes at most 18 s and dynamic detection another 18 s: t₁ − t₀ ≤36 s, t₂ − t₁ ≤5 s and t₃ − t₁ ≤72 s. Thus t₃ − t₀ ≤108 s at maximum inflow. At lower flows, static under-reading is a volume allowance rather than a universal elapsed-time bound. If protection energy is lost, t₁ for the physical limit is the instant of loss, not a delayed software recognition.

The model conservatively charges maximum inflow throughout t₁ to t₃, including actuator travel and coast-down. Only a finite tail after t₃ is charged to Vresidual. No continuing leakage or siphon is allowed. At allocated limits, 9.0 + 0.10 + 0.20 + 0.05 = 9.35 m³ (93.5%). Including the 0.10 m³ engineering margin gives 9.45 m³, leaving 0.05 m³ reserve to 9.5 m³. The inequality is: Qmax × t/3600 + Verror + Vresidual + Vmargin ≤0.50 m³.

The limit applies to the defined envelope, with demand recognized no later than 9.10 m³ and flow ≤10 m³/h. A fault recognized outside that envelope still requires immediate safe action; prevention of overflow is not assured. The allocations are requirements assumptions (ASM-008/009), not measured equipment characteristics. Confirm real geometry, uncertainty, detection delay, travel time, hydraulic effects and tail volume before accepting the design. A depleted reserve requires revised allocation or design.

## 4. Operating states and transition rules

**Table 6 – State semantics**

| State | Entry / transition | Output intent |
| --- | --- | --- |
| Inhibited / initialization | Power-up, reinitialization, unavailable protection or return from maintenance. Remain until valid reset. | STOP/CLOSE; latch set. |
| Ready / idle | Valid reset or normal stop; protection healthy, isolated before start. Fresh start with both valid dry switches and confirmed lower dry bound &lt;80% permits Filling. | STOP/CLOSE; no automatic start. |
| Filling | Fresh start and valid permission. Normal BPCS stop at 80%; manual stop or demand/fault overrides run. | BPCS may RUN/OPEN subject to SIS. |
| Normal stop / emptying | Normal or manual stop. Inlet remains isolated; controlled emptying outside SIF. New valid start only after isolation and with both valid dry switches and confirmed lower dry bound &lt;80%. | STOP/CLOSE; no SIS trip solely at 80%. |
| Tripped / fault | HH, diagnosed loss of protection or invalid input. Latch remains even if cause clears. | STOP/CLOSE; inhibit; indicate. |
| Failed shutdown | Physical shutdown unconfirmed by 72 s, or diagnosed contradictory feedback. Remain inhibited; invoke site emergency response. | Maintain STOP/CLOSE; failed-shutdown indication. |
| Maintenance / proof test | Request forces stop and inhibit; disable protection only after verified isolation and managed energy. Restoration returns to inhibited. | No fill permission; controlled test actions only under isolation. |

Priority: energy loss / protection fault / HH and maintenance inhibition take precedence over reset and start. Stop takes precedence over start. A reset is deliberate, clears the latch only, and never opens the valve or starts the pump. A start request held through boot or reset is not a new request. Require release and a fresh deliberate request. No operational bypass or manual override of SIS is permitted. If feedback cannot confirm shutdown, maintain safe commands and request separate emergency response; no operator action is credited to achieve SIL.

The lower threshold guards reset and new starts, not continuation of permitted filling. Normal control stops at 80%; independent HH protection remains active. A nominal 79% restart threshold is conservative relative to the required true upper bound <80%.

## 5. Safety requirements and acceptance criteria

Each SRS identifier is stable. SG-001/002 are allocated to SIF-001 under its conditional SIL 2 target; SG-003/004 are separate constraints. TOPS-TRACE-001 provides hazard, goal, requirement, design and planned verification links.

### 5.1 Detection, trip and physical isolation

**Table 7 – Requirements – Detection, trip and physical isolation**

| ID / goal | Requirement | Acceptance criterion |
| --- | --- | --- |
| SRS-001; SG-001 | The SIS shall recognize a high-high demand from an independent HH threshold switch with nominal switching level 90%. | Nominal model: 89.99% dry; 90.00% and 90.01% wet. Physical latest wet transition ≤90.5%; recognition ≤18 s after transition; combined late detection volume ≤0.10 m³ at Qmax. |
| SRS-002; SG-001 / SG-002 | On a recognized HH demand or detected protection fault, the SIS shall impose pump STOP and valve CLOSE with priority over all routine or manual fill requests. | With protection energy available, both safe commands effective at the SIS output within 5 s of recognition; conflicting BPCS requests cannot override them. Energy-loss response follows SRS-009. Physical command-path independence requires design evidence. |
| SRS-003; SG-001 | The protection chain shall achieve the physical safe state within 72 s of demand recognition, including loss of protection energy during filling. | Pump stopped, valve closed and sustained inflow ceased within 72 s of recognition (or actual energy loss); no separate addition of actuator travel. Finite residual inflow is bounded by SRS-004. |
| SRS-004; SG-001 | The shutdown shall keep the true tank volume at or below 9.5 m³ within the defined demand envelope, including bounded residual inflow. | At maximum inflow, Verror ≤0.10 m³, post-response residual ≤0.05 m³, design margin ≥0.10 m³; total allocated volume ≤0.50 m³. Verify actual flow and geometry. |
| SRS-005; SG-001 / SG-002 | The SIS shall latch an HH trip or detected protection fault until a valid deliberate reset. | After HH clears or a fault disappears, STOP/CLOSE and fill inhibit persist; no automatic unlatch. |
| SRS-006; SG-001 / SG-002 | The SIS shall classify invalid safety acquisition, contradictory threshold states or diagnosed protection faults as a protection fault. | Both threshold channels have valid dry/wet codes and acquisition age ≤2 s. Missing, invalid quality, nonfinite/out-of-band code, age >2 s, or HH wet with lower dry: fault within 2 s of observable invalidity. Fresh unchanged codes do not prove sensor movement; latent stuck signals require proof testing and integrity analysis. |
| SRS-007; SG-001 / SG-002 | The protection chain shall detect safety-relevant faults to the extent required by the integrity target and treat any diagnosed loss of reliable protection as a trip. | Injected diagnosed sensing, logic, output or shared-resource fault produces SRS-002 and SRS-005 behavior; undetectable faults remain in integrity analysis. Detection intervals and coverage require evidence. |
| SRS-008; SG-001 / SG-002 | After a shutdown request, the SIS shall detect an unconfirmed or failed shutdown and prevent reset or a new start until isolation is confirmed. | By 72 s after recognition, missing or contradictory stop/closed/isolation confirmation raises failed-shutdown status; maintain STOP/CLOSE and inhibit. Invalid feedback is a fault upon recognition. Valid running feedback during permitted filling is not a shutdown failure. Feedback alone is not proof of isolation. |
| SRS-009; SG-001 / SG-002 | The protection chain shall force or maintain the physical safe state upon loss of energy necessary for reliable protection. | SRS-003 physical limit applies from energy loss even when no logic output can be emitted. No unsafe output on restoration. Verify behavior of control and final-element energy paths. |

### 5.2 Startup, reset and operational inhibition

**Table 8 – Requirements – Startup, reset and operational inhibition**

| ID / goal | Requirement | Acceptance criterion |
| --- | --- | --- |
| SRS-010; SG-002 | On power-up or reinitialization, the SIS shall begin inhibited with safe output intent until protection is available and the reset conditions are met. | First observable outputs STOP/CLOSE; no run/open pulse; latch set. Held reset/start inputs at boot are not new requests. |
| SRS-011; SG-001 / SG-002 | The SIS shall deny filling whenever tripped, faulted, unavailable, bypassed or in maintenance. | Each inhibit condition independently blocks valve OPEN and pump RUN, including manual requests; valid HH overrides any permission. Normal active filling below HH is not tripped solely by crossing 80%. |
| SRS-012; SG-002 | The SIS shall accept a deliberate reset only if both level switches are valid and dry, the lower dry state guarantees true level &lt;80%, the cause is resolved, protection is healthy, maintenance has ended, no bypass exists and isolation is confirmed. | Nominal lower switch at 79%: dry at 78.99%; wet at 79.00% and above. Any guard false/unknown denies reset. Physical dry upper bound must be strictly &lt;80% including hysteresis, installation and process uncertainty. |
| SRS-013; SG-002 | An accepted reset shall clear only the trip latch and leave the inlet in the safe state. | No RUN or OPEN on reset, including simultaneous start or a held start request. A new start is required after reset. |
| SRS-014; SG-002 | The filling control shall require a new deliberate start after reset, startup, normal or manual stop, or return from maintenance, subject to valid SIS permission. | After release and a fresh start, Ready permits filling only with both switches valid and dry, lower dry upper bound &lt;80%, protection healthy and initial isolation confirmed. Stop/HH/fault dominates. Held or simultaneous requests do not start filling. |
| SRS-015; SG-002 | The SIS shall inhibit filling throughout maintenance, proof test or any active bypass that disables protection. | Entry while filling demands STOP/CLOSE; test mode is permitted only with verified process isolation and managed energy. No fill command accepted while disabled. No operational bypass permitted. |
| SRS-016; SG-002 | The SIS shall remain inhibited after maintenance or proof test until restoration of all protection paths is confirmed. | Bypass removed, valid inputs and outputs, no fault, restoration check complete; then reset and separate start per SRS-012–014. Any failed or unknown restoration blocks operation. |
| SRS-017; SG-001 / SG-002 | The SIS shall provide distinguishable indications of protection availability, trip, diagnosed fault, failed shutdown and maintenance/bypass to the operator. | While indication service is powered, status reflects each condition within 2 s of recognition; concurrent conditions remain identifiable. On restoration indicate actual status within 2 s of recognition. Acknowledgement does not clear trip or permit filling. Loss of indication is not credited as protection. |

### 5.3 Integrity and proof testing

**Table 9 – Requirements – Integrity and proof testing**

| ID / goal | Requirement | Acceptance criterion |
| --- | --- | --- |
| SRS-018; SG-001 / SG-002 | SIF-001 shall meet the conditional required SIL 2 for the defined low-demand scenario, including its restart inhibition functions. | PFDavg &lt;0.01 for the entire SIF, with applicable architectural constraints and systematic integrity demonstrated separately. Confirm demand mode, independence and assumptions before claiming SIL. |
| SRS-019; SG-001 / SG-002 | The protection chain shall have a documented proof-test interval and procedure justified by integrity analysis. | Procedure covers sensing, logic, final elements, feedback and restoration; interval, coverage and repair assumptions supported by evidence. Overdue or failed test renders protection unavailable until resolved. No numerical interval assumed. |

### 5.4 External process and hydraulic constraints

**Table 10 – Requirements – External process and hydraulic constraints**

| ID / goal | Requirement | Acceptance criterion |
| --- | --- | --- |
| SRS-020; SG-003 | The plant design and operating procedure shall address retained liquid, unintended energization and loss of containment independently of SIF-001. | Separate assessment covers HAZ-003 (isolation, draining, energy control, PPE) and HAZ-005 (compatibility, venting, containment, inspection). No operation or intrusive maintenance without applicable controls justified. No SIL assigned here. |
| SRS-021; SG-004 | The plant design shall ensure that stopping inflow does not create an unacceptable hydraulic or downstream hazard. | Review pump deadhead, valve closure transients, trapped pressure, siphon/backflow and downstream dependency; justify stop/close coordination within SRS-003. Separate assessment required; no SIL assigned here. |

Process/occupational safety and maintenance functions must supply the separate SG-003 assessment and procedures. Process/mechanical engineering must supply the SG-004 hydraulic and downstream assessment. These are functional responsibilities; individual assignments are not established. No residual risk for HAZ-003–005 has been accepted.

## 6. Verification and validation criteria

The requirements register specifies planned verification and expected results. Tests use independent initialization, discrete switch codes, a true-volume oracle and monotonic virtual time. Record inputs, state transitions, commands, timestamps, expected/observed results and evidence. Test nominal threshold equality and false/unknown reset guards.

**Table 11 – Planned evidence by verification scope**

| Scope / test IDs | Acceptance basis |
| --- | --- |
| Functional simulation \| TC-001–019 | Boundary, invalid input, diagnosed faults, command priority, feedback deadline, power cycle, reset guard matrix, separate start, maintenance and status. Expected output and state transitions match the SRS; no forbidden RUN/OPEN. |
| Timing model \| TC-020 | Virtual timestamps demonstrate command ≤5 s, physical-state model ≤72 s and stated volume allocations. Model parameters are assumptions; physical timing not proven. |
| Architecture and energy \| TC-021 | Review independence, common resources, diagnosed and undetected failures, output-path and loss-of-energy response against the SRS. |
| Physical/hydraulic \| TC-022 | Future representative plant verification of flow, isolation, travel, leakage, energy-loss behavior, residual volume and actual time budget. No physical testing in academic scope. |
| Integrity \| TC-023 | Reliability data, PFDavg, HFT/architectural limits, systematic integrity, diagnostics and proof-test justification. No claim based on software coverage. |
| Proof test / process \| TC-024–027 | Procedure review, retained liquid, containment and shutdown consequences. Separate risk assessments and physical verification needs. |

The 27 cases are assessed in the Verification and Validation report: 20 simulation passes, three partial cases, one conditional numerical integrity assessment and three conceptual process assessments. Simulation can verify modeled behavior and software timing under defined inputs. It cannot establish physical isolation, real response time, diagnostic coverage, PFDavg or achieved SIL. Design analysis and future physical verification require separate evidence. Traceability records requirement coverage; actual execution and code coverage are documented in the software evidence.

## 7. Engineering constraints and unresolved evidence

**Table 12 – Technical constraints**

| Issue / assumption | Evidence required |
| --- | --- |
| OI-01/02; ASM-001–005 | Confirm medium, exposure, demand frequency, risk calibration and site tolerability. Reassess required SIL and demand mode if conditions change. |
| OI-03; ASM-008/009/010 | Confirm volume-to-level relationship, maximum inlet flow, HH error, recognition delay, actual response and residual inflow. Verify all allocations with margin. |
| OI-04; ASM-09/007 | Justify independence, energy-loss behavior, physical isolation, dependent failures, fault detectability and hydraulics. Component configuration and feedback qualification remain open. |
| OI-05; ASM-011/012 | Confirm reset evidence, isolation and restoration method, proof-test interval, repair assumptions, access control and maintenance procedures. |
| OI-06; SG-003/004 | Separate chemical, environmental, mechanical, occupational and hydraulic assessments. No independent protection layer credit. |
| Installation and environmental limits | Specify ambient envelope, electrical safety, EMC, grounding/isolation, protection class, corrosion and chemical suitability from actual installation/component data. Confirm commissioning and maintenance checks. No numeric ratings assumed. |

IEC 61508 provides the course framework; IEC 61511 gives the process-industry context [SRC-011/012]. Full normative texts have not been consulted. Applicable installation, electrical and environmental standards and component suitability require confirmation. Functional independence is required; no physical implementation or certification is implied.

## External references

[SRC-009] Merck KGaA, SDS: sodium hydroxide solution 1 mol/L, 109137, v7.6, 07 Oct 2026. Sections 1–2 (pp. 1–2), 7.2 (p. 6); 6, 10, 12; accessed 04 Dec 2026.

[SRC-010] Torres-Echeverría, On the Use of LOPA and Risk Graphs for SIL Determination (2014 proceedings). Figure 4, pp. 1075–1076; Table 2, pp. 1076–1077 (accessed 2026-12-04).

[SRC-011] IEC 61508-5:2010, official catalogue. Scope only; accessed 04 Dec 2026.

[SRC-012] IEC 61511-1:2016+A1:2017, official catalogue. Process-sector scope only; accessed 04 Dec 2026.
