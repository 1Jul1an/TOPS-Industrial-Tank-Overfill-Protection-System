# Safety Calculations

## 1. Safety function and calculation boundary

SIF-001 protects a 10 m³ tank containing aqueous sodium hydroxide (1 mol/L). Maximum inflow is 10 m³/h. Normal filling stops at 80%; independent high-high (HH) detection trips at 90%. The maximum permitted level is 95%. Safe state: pump stopped, valve closed and no sustained inflow. Both paths are required. The lower 79% switch supports restart inhibition; it is not a redundant HH channel.

The required SIL 2 derives from HARA path X4/W2. The assumed demand frequency is 0.3/year. SRS-018 requires PFDavg < 0.01 for the entire SIF, including restart inhibition. The model assumes all hazardous demands remain in low-demand operation (≤1/year); ordinary filling and reset requests are not necessarily hazardous demands. A higher actual demand rate invalidates this mode assumption.

**Table 1 – Calculation basis**

| Parameter | Value / basis | Classification |
| --- | --- | --- |
| Architecture | SC/ARCH; SRS; TRACE | Fixed academic design |
| Failure data | Manufacturer safety manuals and FMEDA; 1 FIT = 10⁻⁹/h | Published; applicability conditional |
| Proof / renewal | Annual proof; complete two-year restoration; 8,760 h/year | ASM-014 assumption |
| Valve service | SSI2, tight shutoff; static clean reference, dynamic/severe sensitivity | Source conditions; service assumed |
| Additional I/O | Four analog row-equivalents total; four single-channel DI equivalents | Scenario count; not wiring specification |
| Residual failures | Explicit probability bounds plus shared-fault and demand-exposure terms | Scenario assumptions, not vendor data |
| No additional credit | No redundant final paths, PVST, BPCS or operator risk reduction | Conservative model boundary |

The calculation workbook separates published values, calculated terms and hypothetical bounds. The numerical result is a feasibility case, not a measured or confidence-qualified PFD for the selected installation.

## 2. Safe failure fraction and diagnostic coverage

SFF = (λS + λDD)/(λS + λDD + λDU); DC = λDD/(λDD + λDU). No-effect failures are excluded. Proof-test coverage (PTC) is not automatic diagnostic coverage.

**Table 2 – Calculated SFF and DC (rates in FIT)**

| Element / case | λS | λDD | λDU | SFF | DC |
| --- | --- | --- | --- | --- | --- |
| VEGASWING classified subset [4] | 7 | 0 | 35 | 16.67% | 0% |
| VEGASWING H/L → DD screen [4] | 7 | 176 | 35 | 83.94% | 83.41% |
| 0331-C pilot [7] | 50 | 0 | 77 | 39.37% | 0% |
| 2031 static clean [6] | 85 | 0 | 433 | 16.41% | 0% |
| 2031 static severe [6] | 85 | 0 | 784 | 9.78% | 0% |
| 2031 dynamic clean [6] | 91 | 0 | 424 | 17.67% | 0% |
| 2031 dynamic severe [6] | 91 | 0 | 791 | 10.32% | 0% |
| Pilot + static clean valve | 135 | 0 | 510 | 20.93% | 0% |
| VEGABAR 82 pressure candidate [8] | 0 | 1121 | 44 | 96.22% | 96.22% |

VEGASWING separates high/low fault currents and diagnostic failures. The H/L-to-DD screen is illustrative, not established receiver DC. Published SFF >60% and SC3 remain conditional on the safety manual. The pilot and valve have zero published DD for the no-PVST case; their combined SFF is 20.93%. These values do not include external dependencies. [4,6–8]

### 2.1 Architectural constraints: Route 2H

IEC 61508-2:2010 §7.4.4.3 permits HFT 0 for SIL 2 in low demand via Route 2H. This route uses applicable field-based reliability data rather than Route 1H SFF thresholds. Type B devices require at least 60% DC when using this route; data confidence and similarity of service must be justified. IEC 61511-1:2016/COR1 Table 6 independently permits HFT 0 at SIL 2 low demand in the process sector. Its device-suitability requirements still apply. [9–11]

**Table 3 – Direct certificate evidence (19 April 2024, rev. 2.0)**

| Element | Certificate | Capability and scope |
| --- | --- | --- |
| 0331-C pilot | BUE 2006049 P0042 C001 | Type A; SC3; SIL 2 at HFT 0 via Route 2H; 50 safe / 77 dangerous FIT. |
| 2031 CFA valve | BUE 2006049 P0042 C008 | Type A; SC3; SIL 2 at HFT 0 via Route 2H; tight-shutoff C1 433/784 FIT, C3 424/791 FIT (clean/severe). |

Both certificates require application-specific PFD and architectural checks. The integral actuator and pilot form a series-success assembly with HFT 0. Their Route 2H evidence removes the low-SFF objection at the device level, without certifying the assembly. Materials, pressure, air quality, fail-close configuration, venting and installation conditions must satisfy the manuals.

## 3. Low-demand probability of failure

For constant rates and uniform demand exposure, a first-order single-element model with imperfect periodic proof and full renewal is:

PFDavg ≈ λDD × MTTR + λDU × [PTC × T₁ + (1 − PTC) × Tᵣ] / 2

T₁ = proof interval; Tᵣ = complete restoration interval (integer multiple of T₁). The base model uses annual proof and two-year renewal. The static-clean valve with 433 FIT and 15% proof coverage contributes 433 × 10⁻⁹ × [0.15 × 8,760 + 0.85 × 17,520]/2 = 0.003508599. The 77 FIT pilot receives no proof credit: 77 × 10⁻⁹ × 17,520/2 = 0.000674520. Both source cases have zero DD. The full-stroke figures are excluded because tight shutoff is required. [6,7]

**Table 4 – Preserved core device screen**

| Required element | PFDavg | PFH (/h) | Scope / source |
| --- | --- | --- | --- |
| HH switch (HW-001) | 3.00E−4 | 3.50E−8 | VEGA; T₁ 1 y [4] |
| 4AI (HW-003) | 1.99E−5 | 2.32E−10 | One applicable row; TM20 y [5] |
| CPU (HW-004) | 4.00E−5 | 4.74E−10 | B0 CPU, TM20 y [5] |
| Expansion (HW-004) | 2.18E−6 | 2.79E−11 | Right interface once [5] |
| Pump DO (HW-005) | 2.06E−4 | 4.87E−9 | 2-ch reduced detection [5] |
| Pilot DO (HW-007) | 1.04E−4 | 2.45E−9 | 1-ch reduced detection [5] |
| STO (HW-006) | 2.80E−6 | 2.68E−9 | R0 dual STO, T₁ 20 y [5] |
| Pilot (HW-008) | 6.74520E−4 | 7.70E−8* | Rate calculation, 2 y renewal [7] |
| Valve (HW-010) | 3.508599E−3 | 4.33E−7* | Tight shutoff, static clean [6] |
| Core arithmetic screen | 0.004857999 | 5.557339E−7* | Mixed source conditions; incomplete |

The VEGASWING published PFD of 0.000300 uses annual proof, 90% proof coverage, ten-year useful life and 24 h MTTR. The source model is retained; no extra diagnostic credit is assigned. Published Pilz and ABB PFD values retain their own mission-time, load and diagnostic conditions. They are not rescaled by the valve renewal period.

PFH is a separate high/continuous-demand metric. The core PFH screen remains 5.557339 × 10⁻⁷/h, including λDU proxies for the pilot and valve; the expanded known-device screen is 6.531799 × 10⁻⁷/h. Neither is whole-SIF PFH. The residual probability assumptions cannot be converted to PFH without a justified time-dependent failure model.

## 4. Complete conditional SIF model

A required element failure or residual dangerous event is conservatively counted as a SIF failure, including misleading restart permission. For relevant demand D, P(F | D) ≤ min(1, Σ P(Fᵢ | D)). This union bound needs no independence multiplication. Use source PFDs as conditional marginal bounds only if their application, proof and exposure assumptions hold. No reduction is taken for concurrence of faults. The model covers both HH and unsafe-restart opportunities; the 0.3/year HH frequency is not used to dilute restart failures.

**Table 5 – Expanded device terms**

| Term | Basis | PFD |
| --- | --- | --- |
| Core shutdown | Table 4 (includes one 4AI row) | 0.004857999 |
| Lower restart switch | SRC-013 / CD-008 | 0.000300000 |
| 1MM standstill module | SRC-040 / CD-070; encoder excluded | 0.000204000 |
| VEGABAR 82 pressure | SRC-041 / CD-075; application conditional | 0.000370000 |
| Additional analog | 3 × 0.0000199 (four row-equivalents total) | 0.000059700 |
| Digital input allowance | 4 × 0.000338 (position, stop, reset, start) | 0.001352000 |
| Subtotal | Source PFDs + assumed I/O count | 0.007143699 |

The 4AI count represents HH, lower, flow and pressure; counting each row separately is conservative if the data apply per module. The 1MM uses expansion. Other request/status interfaces are covered below. Exact wiring and data scope remain conditional; an additional DI is tested in sensitivity.

**Table 6 – Residual application bounds (not manufacturer rates)**

| Residual failure class | Design scope | Assumed q |
| --- | --- | --- |
| Encoder / coupling | HW-011; false standstill or delay | 0.000250 |
| Position chain | HW-012; false closed, coupling, wear | 0.000250 |
| Flow chain | HW-013; false no-flow or late confirmation | 0.000250 |
| Pump / hydraulic endpoint | HW-006/010; coast, backdrive, residual sustained flow | 0.000250 |
| Pressure / air interface | HW-014; tapping, threshold, venting, latency | 0.000250 |
| Restart / request / proof interfaces | HW-015; false permission, status/wiring not counted above | 0.000250 |
| Aggregate bound | Includes all residual modes and repair exposure | 0.001500 |

The six equal round-number bounds are scenario allocations, not statistically established limits. The screened Promag flow device is not qualified for 72 s, and no data from it are credited. Position B10D is retained in Data; no conversion to an hourly rate is made. A full safety-chain qualification must support each bound; otherwise the numerical result remains hypothetical.

## 5. Dependencies and sensitivity

Internal common-cause effects are retained in published ABB/Pilz data; no second internal beta term is added. Neither the two switches nor STOP/CLOSE form redundant protection. The Bürkert manual’s ≥5% beta guidance applies to redundant configurations, not this assembly. External latent shared events are modeled separately at an assumed aggregate 50 FIT, not a manufacturer value. With no interim proof credit and two-year complete restoration, q = 50 × 10⁻⁹ × 17,520/2 = 0.000438. This covers shared dangerous wiring/power/air/environment failures outside device boundaries. A separate conditional demand-linked allowance of 0.0005 covers events that induce the demand and defeat protection together. A 0.0001 exposed-demand allowance covers remaining test/repair unavailability under isolation and inhibit assumptions. Systematic design errors are assessed separately, not assigned random rates.

**Table 7 – Complete numerical scenario**

| Contribution | PFD |
| --- | --- |
| Device subtotal | 0.007143699 |
| Six residual classes | 0.001500000 |
| External latent shared fault | 0.000438000 |
| Demand-linked dependency | 0.000500000 |
| Test / repair exposure | 0.000100000 |
| Modeled total | 0.009681699 |
| Headroom to strict 0.01 ceiling | 0.000318301 |

The model satisfies the low-demand SIL 2 numerical range (10⁻³ ≤ PFDavg < 10⁻²) under these assumptions. With other inputs fixed, six equal residual bounds must each be strictly below 0.000303050, or their sum below 0.001818301. These inverse limits show the required application reliability; they are not demonstrated bounds.

**Table 8 – Sensitivity of the complete model**

| Scenario | Modeled PFD | Numerical verdict |
| --- | --- | --- |
| Static clean, 2 y renewal (base) | 0.009682 | Conditional pass |
| Dynamic clean, 2 y renewal | 0.009720 | Conditional pass |
| Static / dynamic severe | 0.012732 / 0.012929 | Fail |
| Annual valve/pilot full renewal | 0.007732 | Conditional pass |
| Ten-year valve/pilot renewal | 0.025276 | Fail |
| No valve proof credit | 0.009966 | Conditional pass |
| Residual bounds doubled | 0.011182 | Fail |
| One extra single-channel DI | 0.010020 | Fail |
| External latent rate doubled | 0.010120 | Fail |
| Demand-linked allowance doubled | 0.010182 | Fail |
| 24 h exposed demand time per year | 0.012321 | Fail |

Annual proof and complete renewal are assumptions; they require actual restoration of residual modes. No operation during tests is intended. The 24 h sensitivity assumes uniform demand exposure during unavailability. Service classification is material because 100 filling opportunities/year do not establish static or dynamic duty. The workbook contains all sensitivity formulas.

## 6. Systematic capability and verification conclusion

**Table 9 – Integrity assessment**

| Criterion | Result / evidence | Limitation |
| --- | --- | --- |
| Numerical PFDavg | Conditional pass: 0.009681699 &lt; 0.01 | Assumed residual bounds, I/O scope and service; no robust margin. |
| HFT / Route 2H | HFT 0 permissible for low demand; both Bürkert components Type A, SC3, Route 2H SIL2 | Assembly and application data suitability unresolved. High demand would require HFT 1 under this route. |
| Other hardware | VEGASWING Type A HFT0 SC3; Pilz safety rows; ABB dual STO SIL3/HFT1; VEGABAR candidate Type B SC3, DC 96.22% | Exact device configuration and feedback suitability unqualified. STO does not establish standstill. |
| Systematic capability | Manufacturer SC3 evidence for valve/pilot and VEGA; controlled SRS/design, trace links, safety plan, 16 lifecycle records and 23 executed simulation tests support academic fault avoidance | No SC assigned to Python or integrated SIF; deployment configuration and safety manual compliance not demonstrated. |
| Response / maintenance | 5 s command and 72 s endpoint verified in the model; proof interlocks tested | Physical threshold, timing, flow, leakage and restoration unvalidated. |

SRS-018 and TC-023: the conditional complete numerical scenario passes; the overall integrity assessment remains conditional/incomplete. Route 2H supports the fixed concept without extra redundancy, but the modeled probability bounds do not establish actual application reliability. The severe-service and several small perturbations fail. Required SIL 2 remains unchanged; no achieved or certified SIL is claimed. TC-021/022/024 retain their software and V&V evidence scope.

## External references

[4] SRC-013, VEGA VEGASWING 61/63 SIL manual 52085-EN-230925, §§4, 7. [5] SRC-015/016 Pilz B0/4AI safety data; SRC-021 ABB ACS580-01 Rev C pp.196–198. [6] SRC-029 Bürkert diaphragm FMEDA R006 V1R1, Tables 3, 4, 8, 9; SRC-030 certificate C008 rev.2.0. [7] SRC-033 solenoid FMEDA R003 V4R1 pp.24,38; SRC-034 certificate C001 rev.2.0; SRC-035 safety manual. [8] SRC-038–041, feedback and pressure candidates.

[9] SRC-042, exida, Criteria for the Application of IEC 61508 Route 2H (2018–2020), pp.4–5. [10] SRC-043, IEC 61511-1:2016/COR1:2016, p.3 Table 6. [11] SRC-044, Bürkert Safety Manual 1000469533, §§3.2–3.7, 5.1. Both certificates reference manual 00815378 Rev –; verify applicable revision. Certificate and source URLs are in [the public calculation source register](../data/reliability/sources.csv). Full normative texts not consulted.
