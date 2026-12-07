# System Definition

## 1. Intended use and application

The Industrial Tank Overfill Protection System (TOPS) protects a fixed atmospheric storage tank during batch filling. A basic process control system (BPCS) regulates routine filling. A separate safety instrumented system (SIS) detects a dangerous high level and interrupts inflow. The application is evaluated as an engineering concept using IEC 61508 and the process-industry context of IEC 61511 [SRC-011, SRC-012].

**Table 1 – Application parameters**

| Parameter | Scenario definition |
| --- | --- |
| Process medium | Aqueous sodium hydroxide (NaOH), 1 mol/L |
| Installation | Indoor, ventilated, ambient-temperature area; one local operator assumed |
| Capacity / inlet flow | 10 m³ nominal volume; maximum 10 m³/h |
| Operating levels | 80% normal stop; 90% high-high (HH); 95% maximum permitted; 100% nominal overflow |
| Process | Batch filling through a pump and isolation valve; controlled emptying |
| Safety objective | Prevent hazardous overflow and unintended restart |

All numerical process values are scenario assumptions, not measured plant data. Level is expressed as a percentage of nominal volume. No outflow is credited during filling.

## 2. Medium, environment and system boundaries

The reference mixture is corrosive to metals, skin and eyes (H290, H314, H318) [SRC-009, sections 1–2]. It is non-combustible. Release may cause severe burns, permanent eye injury, material damage and alkaline contamination. The reference SDS describes a laboratory reagent; suitability of an industrial storage installation is not established.

**Table 2 – System boundary**

| Boundary | Elements and function |
| --- | --- |
| Equipment under control (EUC) | Tank, inlet and outlet piping, inlet pump, isolation valve and process liquid. |
| BPCS | Normal level transmitter, routine filling logic and operator start/stop. |
| SIS | Independent HH sensing, safety logic, pump-stop override and inlet isolation action. Final elements are part of the safety function even when physically installed in the EUC. |
| External interfaces | Liquid supply, downstream process, operator, energy supply and environmental exposure. |
| Scope exclusions | Heating, mixing, pressure control, networked communication and general plant automation. Venting, containment and shutdown hydraulics remain relevant. |

### 2.1 Interfaces

**Table 3 – Interface specification**

| ID | Interface |
| --- | --- |
| IF-01 | Liquid supply → pump → valve → tank; controlled outlet → downstream. |
| IF-02 | Tank level → normal transmitter → BPCS; routine pump and valve commands subject to SIS permission. |
| IF-03 | Tank level → HH sensing → safety logic. |
| IF-04 | SIS → pump stop override and valve closure; pump/valve state feedback is proposed. |
| IF-05 | Operator ↔ BPCS start, stop and status; operator ↔ SIS reset and status. |
| IF-06 | External energy supply → control, safety and final elements; loss and restoration considered. |

Figure 1 (separate editable diagram): TOPS-SYS-001_System_Context.drawio. Functional separation is intended; hardware independence has not been demonstrated.

## 3. Operating modes and safe state

**Table 4 – Operating modes**

| Mode | Process behavior and protection |
| --- | --- |
| Idle | Pump stopped and inlet isolated. SIS available. No automatic start. |
| Filling | BPCS requests valve opening and pump operation only when filling is permitted. Normal level transmitter controls stop at 80%. SIS monitors the HH threshold separately. |
| Normal stop / emptying | BPCS stops the pump and isolates inlet at 80%. Controlled emptying may follow. Outlet control is outside the SIF. |
| HH trip / fault | At 90% HH, stop the pump and close the inlet valve. A detected fault that prevents reliable protection requires shutdown or fill inhibition. Trip remains latched; indicate fault/trip. |
| Reset / restart | Level below 80%, cause resolved, no active bypass/fault and isolation confirmed. Deliberate reset clears the latch only. Separate start required; no restart on restoration of power. |
| Maintenance / proof test | No filling while protection is disabled. Isolate energy and liquid; manage retained liquid. Restore and check protection before operation. |

### 3.1 Physical safe state

The pump is stopped, the inlet isolation valve is closed and no sustained inflow enters the tank. A stop or close command alone does not establish this state. Pump coast-down, leakage, siphoning, valve travel and residual inflow affect shutdown effectiveness. The shutdown must not create unacceptable pressure or downstream hazards.

### 3.2 Foreseeable deviations

Uncontrolled inflow, incorrect level indication, failed logic or outputs, stuck final elements, power or signal loss, common-cause failures, unsafe reset, bypass and spurious shutdown are considered in TOPS-HARA-001.

## 4. Level and response-time budget

**Table 5 – Volume and time calculations**

| Quantity | Value / calculation |
| --- | --- |
| Nominal volume | 10.0 m³ |
| Normal stop / HH | 8.0 m³ / 9.0 m³ |
| Maximum permitted / overflow | 9.5 m³ / 10.0 m³ |
| Conservative net inflow | 10 − 0 = 10 m³/h = 0.002778 m³/s |
| Normal stop to HH | 1.0 / 10 × 3600 = 360 s |
| HH to maximum permitted | 0.5 / 10 × 3600 = 180 s |
| HH to nominal overflow | 1.0 / 10 × 3600 = 360 s |

The idealized 180 s is the upper bound between HH and the assumed maximum permitted level. It is not a specified safety response time. The usable budget is smaller once level uncertainty, residual inflow and margin are included.

Qmax × t / 3600 + Verror + Vresidual + Vmargin ≤ 0.5 m³

**Table 6 – Response-time budget terms**

| Term | Definition |
| --- | --- |
| Qmax; t | Maximum net inflow (m³/h); time from detection to cessation of credited flow (s). |
| Verror | 0.10 m³: static and dynamic detection uncertainty. |
| Vresidual | 0.05 m³: residual inflow after the response interval. |
| Vmargin | 0.10 m³: engineering margin. |

The level-error allowance is 0.10 m³, residual inflow 0.05 m³ and engineering margin 0.10 m³. The available response budget is 90 s; the specified response is 72 s, including the 5 s command limit. The remaining reserve is 18 s.

### 4.1 Level model limitations

Actual geometry, overflow elevation, maximum flow, setpoint accuracy and response delays determine the physical process safety time. The 95% limit and volume-to-level relation require confirmation.

## 5. Engineering assumptions and constraints

**Table 7 – Engineering constraints**

| Assumption / issue | Technical constraint |
| --- | --- |
| ASM-01–05; OI-01/03 | Confirm medium, tank geometry, actual flow, operating limits, materials and exposure footprint. |
| ASM-06–09; OI-04 | Functional separation, shutdown effectiveness, feedback and energy-loss behavior require verification. |
| ASM-001/005; OI-06 | Ventilation, temperature, EMC, IP, corrosion, containment, PPE and emergency facilities are unspecified. No external protection credit. |
| ASM-006; OI-05 | Reset conditions and maintenance isolation require suitable feedback and restoration checks. |
| ASM-007; OI-04 | No downstream safety dependency on fill continuity is assumed. Confirm hydraulic effects of shutdown. |

The integrity requirement and demand mode are defined in TOPS-HARA-001. The numerical assumptions and unresolved engineering constraints are recorded in the associated hazard register.

## External references

[SRC-009] Merck KGaA, SDS: sodium hydroxide solution 1 mol/L, 109137, v7.6, 07 Oct 2026. Sections 1–2 (pp. 1–2), 7.2 (p. 6); 6, 10, 12; accessed 04 Dec 2026.[ Online source](https://www.merckmillipore.com/Web-DE-Site/de_DE/-/EUR/ShowDocument-File?Country=EU&DocumentId=109137_SDS_EU_EN.PDF&DocumentType=MSD&DocumentUID=392585&Language=EN&Origin=null&ProductSKU=MDA_CHEM-109137)

[SRC-011] IEC 61508-5:2010, official catalogue. Scope only; accessed 04 Dec 2026.[ Online source](https://webstore.iec.ch/en/publication/5519)

[SRC-012] IEC 61511-1:2016+A1:2017, official catalogue. Process-sector scope only; accessed 04 Dec 2026.[ Online source](https://webstore.iec.ch/en/publication/61289)
