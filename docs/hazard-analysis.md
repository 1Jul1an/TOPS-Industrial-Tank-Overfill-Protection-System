# Hazard and Risk Assessment

## 1. Scope and assessment basis

The assessment identifies hazardous events associated with TOPS-SYS-001 and determines the required integrity of overfill protection before crediting the SIS. IEC 61508 provides the functional safety framework; IEC 61511 is the process-sector implementation context [SRC-011, SRC-012]. The industrial C/F/P/W risk graph is used instead of automotive ASIL classification (original academic methodology).

**Table 1 – Risk assessment inputs**

| Input | Scenario assumption |
| --- | --- |
| Process | Atmospheric tank, 10 m³; 1 mol/L NaOH; maximum inflow 10 m³/h; zero credited outflow. |
| Levels | 80% normal stop, 90% HH, 95% maximum permitted, 100% overflow. |
| Exposure | One local operator; 20% conditional occupancy during a demand. |
| Demand | 100 fill/restart opportunities/year; 0.003 potential demands per opportunity. |
| Protection | No verified independent protection layer. No additional BPCS credit. |

The SDS establishes the reference mixture’s corrosivity [SRC-009]. Spill extent, exposure, demand frequency and risk tolerability are engineering assumptions or unresolved inputs, not measured data.

## 2. Hazard identification

Hazards are identified from operating modes, deviations, initiating events and consequences. Protection-chain failure modes are evaluated separately from initiating events. HAZ-001 and HAZ-002 represent distinct operating situations with a shared overfill demand envelope.

**Table 2 – Hazard scenarios**

| Hazard / situation | Initiator and hazardous event | Consequence / exposed | Disposition |
| --- | --- | --- | --- |
| HAZ-001; Filling / normal stop | BPCS measurement/control error; pump fails to stop; excessive inflow or unavailable outflow. Continued inflow → overflow. | Corrosive burns/eye injury; spill and contamination. Operator, nearby worker, environment. | RG-01; SG-001/002; SIF-001. |
| HAZ-002; Trip / idle / restart / test return | Unsafe reset, power restoration, bypass or inadvertent start. Unexpected inflow → overflow. | Corrosive release and unexpected exposure. Operator, nearby worker, environment. | RG-02; SG-001/002; SIF-001. |
| HAZ-003; Maintenance / test | Opening wetted equipment, retained liquid or unintended energization. Direct contact or movement. | Chemical burns, eye or mechanical injury. Maintenance personnel. | SG-003; separate assessment. |
| HAZ-004; Filling / trip | Spurious trip, pump running against closed valve or trapped liquid. Supply interruption or pressure transient. | Availability loss; possible rupture/release. Personnel, equipment, environment. | SG-004; separate assessment. |
| HAZ-005; Storage / any mode | Incompatibility, leaks, vent restriction or impact. Loss of containment unrelated to overflow. | Chemical injury, contamination. Personnel, environment. | SG-003; separate assessment. |

HAZ-003–005 are screened, not accepted as tolerable risks. No SIL is assigned because they are not mitigated by the overfill SIF alone.

## 3. Failure modes and protective measures

**Table 3 – Protection-chain failures**

| ID | Failure / condition | Effect and hazard |
| --- | --- | --- |
| FM-01 | HH sensor missing, stuck low, wrong scale, fouling | HAZ-001/002: No trip or late trip; assess detection and fault response. |
| FM-02 | Logic frozen, wrong threshold, output stuck | HAZ-001/002: No effective stop; logic and output path may fail. |
| FM-03 | Pump continues, isolation valve stuck open/leaks, siphoning | HAZ-001/002: Command not physical isolation; verify combined final action and residual flow. |
| FM-04 | Loss of power or signal/wiring; restoration | HAZ-001/002: May remove protection or cause restart; safe loss behavior proposed. No CAN/network assumed. |
| FM-05 | Shared supply, sensor location/fouling, common wiring, maintenance/configuration error | HAZ-001/002: BPCS and SIS may fail together; no independence or CCF credit. |
| FM-06 | False HH, erroneous trip, faulty feedback | HAZ-004; HAZ-002: Unexpected stop or unsafe restart permission; distinguish availability from hydraulic hazard. |

FM-01–05 can prevent the SIF from responding on demand. A shared cause may both initiate an overfill demand and disable protection. Such dependencies are not resolved by the risk graph. FM-06 can cause an unintended trip or unsafe restart.

### 3.1 Risk-reduction credit

**Table 4 – Protection layer credit**

| Measure | Credit in pre-SIF assessment |
| --- | --- |
| Routine BPCS stop | None. Routine control failure is an initiating event. |
| Overfill SIF | None. Its required risk reduction is the assessment result. |
| Bund, drainage, alarms, PPE, access control | None. Effectiveness and independence are unverified. |
| Isolation, procedures, hydraulic protection | None. Required measures for other hazards; not established. |

No protection layer is double counted. Supply interruption alone is an availability loss under ASM-007; hydraulic and downstream safety remain unresolved.

## 4. Risk graph methodology

The original assessment used a C/F/P/W risk graph to derive a conditional SIL target. The parameter bands are project adaptations informed by Torres-Echeverría (SRC-010, Table 2); the consequence scale is a qualitative project adaptation.

**Table 5 – Risk parameter calibration**

| Code | Classification | Basis |
| --- | --- | --- |
| C_A | Minor reversible injury | No lasting injury expected. |
| C_B | Severe injury or permanent impairment; single fatality possible | Local corrosive splash/release; one person assumed. |
| C_C | Credible several fatalities | Larger exposed group or severe release escalation. |
| C_D | Credible many fatalities | Widespread catastrophic exposure; not established. |
| F_A | Conditional occupancy &lt;10% | Only if low exposure and correlation with demand justified. |
| F_B | Conditional occupancy ≥10% or uncertain/correlated | Base 20% assumed; attended filling. |
| P_A | Avoidance demonstrably feasible | Independent warning, sufficient time, safe escape/intervention evidenced. |
| P_B | Avoidance not assured | No credited warning or escape evidence. |
| W1 | 0 ≤ d &lt; 0.1D per year | Very low demand. |
| W2 | 0.1D ≤ d &lt; D per year | Intermediate demand. |
| W3 | D ≤ d ≤ 10D per year | High demand; above 10D requires reassessment. |

D = 1/year is an illustrative calibration factor. It places 0.1–<1 demand/year in W2; the calibration is not derived from site tolerability criteria. A real application requires risk criteria and validated scenario inputs. The graph provides a conditional target, not a demonstration of tolerable risk.

## 5. Required SIL

### 5.1 Graph lookup

The full risk-graph lookup and path tables used in the original academic assessment are not redistributed. The selected path and case-specific result are retained below. This public edition does not independently reproduce the full lookup.

### 5.2 Base case: HAZ-001 and HAZ-002

**Table 8 – Base case risk classification**

| Parameter | Classification and rationale |
| --- | --- |
| C_B | Severe chemical burns or permanent eye injury are credible. One local exposed operator is assumed; multiple fatalities are not established. A more severe spill or higher vulnerability may require a higher C category. |
| F_B | 20% conditional occupancy assumed; filling and restart can coincide with operator presence. |
| P_B | No demonstrated independent warning, escape or intervention. Available tank buffer does not establish avoidance. |
| W2 | d = 100/year × 0.003 = 0.3/year. With D = 1/year: 0.1 ≤ d &lt; 1. No protection credit. |
| Result | C_B → F_B → P_B → X4; W2 column → SIL 2. |

RG-01 and RG-02 use the same aggregate demand frequency; they are not additive. SIF-001 has a conditional required SIL 2 for the defined scenario.

## 6. Sensitivity and demand mode

**Table 9 – Risk sensitivity**

| Case | C / F / P | d/year; W | Result |
| --- | --- | --- | --- |
| RG-01/02 | B / B / B | 0.3; W2 | X4 / SIL 2 |
| RG-03 | B / A / B | 0.3; W2 | X3 / SIL 1 |
| RG-04 | B / B / A | 0.3; W2 | X3 / SIL 1 |
| RG-05 | C / B / B | 0.3; W2 | X5 / SIL 3 |
| RG-06 | B / B / B | 0.05; W1 | X4 / SIL 1 |
| RG-07 | B / B / B | 2; W3 | X4 / SIL 3 |
| RG-08 | C / B / B | 2; W3 | X5 / SIL 4 |
| RG-09 | D / B / B | 2; W3 | X6 / b |
| RG-10 | B / B / B | 20; out of range | Reassess |

Lower exposure or assured avoidance requires evidence. Higher severity or demand can require SIL 3; combined adverse assumptions can require SIL 4 or additional independent risk reduction. The uncalibrated D value is also material: at d = 0.3/year, D = 0.3/year yields W3 and SIL 3, while D = 4/year yields W1 and SIL 1. Neither alternative is a validated calibration.

### 6.1 Demand mode

At an assumed 0.3 demands/year, the SIF is a candidate for low-demand operation. The 100 normal fill/restart opportunities are not safety demands. The model assumes 0.3 demands/year, annual proof testing and complete renewal every two years. Actual frequency and procedure effectiveness require application-specific evidence. For low demand, PFDavg is the relevant probability metric; PFH applies to high/continuous demand. A 2/year sensitivity case exceeds the low-demand frequency boundary.

The conditional SIL 2 low-demand band corresponds to 10⁻³ ≤ PFDavg < 10⁻² (risk reduction factor >100 and ≤1000). This is a target band, not achieved performance. The Safety Calculations report documents source failure data and proof-test assumptions.

## 7. Safety goals and safety function

**Table 10 – Safety goals and hazard allocation**

| Goal | Technical objective | Hazard / allocation |
| --- | --- | --- |
| SG-001 | Prevent hazardous overflow by terminating and isolating inflow on a dangerous level demand. | HAZ-001; HAZ-002; SIF-001; Conditional SIL 2 |
| SG-002 | Prevent unintended refill while tripped, faulted or in maintenance; controlled reset and separate start. | HAZ-001; HAZ-002; SIF-001; Within SIF-001 integrity target |
| SG-003 | Prevent exposure from retained liquid or other loss of containment. | HAZ-003; HAZ-005; No SIF allocated; Separate assessment needed |
| SG-004 | Avoid hazardous effects of stopping inflow; verify hydraulic and downstream safety. | HAZ-004; No SIF allocated; Separate assessment needed |

### 7.1 SIF-001: Overfill protection

**Table 11 – SIF-001 definition**

| Attribute | Functional definition |
| --- | --- |
| Demand | Dangerous high level during possible inflow; nominal HH = 90%. Detected protection fault requires shutdown or inhibition if protection is unavailable. |
| Action | Stop inlet pump and close inlet isolation valve; latch trip. |
| Safe state | Pump stopped, inlet valve closed, no sustained inflow. |
| Reset / restart | Below 80%, fault cleared, bypass inactive, isolation confirmed, deliberate reset and separate start. No automatic restart after power restoration. |
| Required integrity | Conditional SIL 2 (RG-01/02); restart protection within SIF-001. |
| Response | Idealized HH-to-95% buffer = 180 s. With detection, tail and margin allowances, the available response budget is 90 s. Specified response ≤72 s, including command ≤5 s; reserve 18 s. |
| Demand mode | Candidate low demand (0.3/year). |

The Safety Concept and Safety Calculations identify the component architecture and conditional integrity evidence. SG-003 and SG-004 address hazards outside the overfill function.

## 8. Residual risk and unresolved constraints

**Table 12 – Unresolved safety issues**

| Issue | Required evidence / limitation |
| --- | --- |
| OI-01 | Validate medium, actual consequence footprint and people exposed; site-specific chemical and environmental criteria. Required SIL remains conditional; ASM-02/001/003. |
| OI-02 | Confirm fill/restart demand rate, conditional occupancy, escape and tolerable risk calibration. Required SIL remains conditional and mode; ASM-002/003/004/10/12. |
| OI-03 | Confirm actual capacity, geometry, maximum inflow, setpoint accuracy, residual flow and allowable time. Response limit 72 s; physical timing requires validation; ASM-03/04/05/07. |
| OI-04 | Verify hydraulic effects, backflow/siphon, valve leakage, pump head, power-loss behavior and separation. Shutdown effectiveness unresolved; ASM-07/08/09/007. |
| OI-05 | Define safe maintenance/proof-test arrangements, restoration and reset; confirm test interval. Annual proof and two-year renewal assumed; restart safeguards specified; ASM-006/10. |
| OI-06 | Assess environmental, occupational and mechanical hazards separately; establish containment and safeguards. No residual risk accepted; HAZ-003–005. |

No residual risk has been accepted. Environmental consequences require separate criteria; the human-safety graph does not establish environmental risk tolerability. Independence, response time, final element effectiveness, demand mode and risk calibration remain unverified.

## External references

[SRC-009] Merck KGaA, SDS: sodium hydroxide solution 1 mol/L, 109137, v7.6, 07 Oct 2026. Sections 1–2 (pp. 1–2), 7.2 (p. 6); 6, 10, 12; accessed 04 Dec 2026.[ Online source](https://www.merckmillipore.com/Web-DE-Site/de_DE/-/EUR/ShowDocument-File?Country=EU&DocumentId=109137_SDS_EU_EN.PDF&DocumentType=MSD&DocumentUID=392585&Language=EN&Origin=null&ProductSKU=MDA_CHEM-109137)

[SRC-010] Torres-Echeverría, On the Use of LOPA and Risk Graphs for SIL Determination (2014 proceedings). Figure 4, pp. 1075–1076; Table 2, pp. 1076–1077 (accessed 2026-12-04).[ Online source](https://solutions.tuv.com/wp-content/uploads/2018/10/on-the-use-of-lopa-and-risk-graphs-for-sil-determination-as-published-mkopsc-2014.pdf)

[SRC-011] IEC 61508-5:2010, official catalogue. Scope only; accessed 04 Dec 2026.[ Online source](https://webstore.iec.ch/en/publication/5519)

[SRC-012] IEC 61511-1:2016+A1:2017, official catalogue. Process-sector scope only; accessed 04 Dec 2026.[ Online source](https://webstore.iec.ch/en/publication/61289)
