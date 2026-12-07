# Safety Concept

## 1. Application and safety objective

TOPS protects a 10 m³ atmospheric tank containing aqueous sodium hydroxide (1 mol/L). Maximum inlet flow is 10 m³/h; no outflow is credited during filling. BPCS stops normal filling at 80%. SIF-001 independently detects the nominal 90% high-high (HH) threshold, stops the pump, closes the inlet valve and latches the trip. Maximum permitted level is 95%.

The HARA risk graph gives conditional SIL 2 (C_B/F_B/P_B, X4/W2). The assumed demand rate is 0.3/year. The low-demand SIF requires PFDavg < 0.01 plus architectural and systematic integrity evidence. No independent risk reduction is credited to BPCS, operator response or containment.

**Table 1 – Design basis**

| Topic | Requirement |
| --- | --- |
| Physical safe state | Pump stopped AND valve closed AND no sustained inflow. Finite tail bounded separately. |
| Command and response | Effective STOP/CLOSE ≤5 s from recognition; physical safe state ≤72 s from recognition or actual loss of protection energy. |
| Restart | Both level switches valid and dry; lower dry implies true level &lt;80%; confirmed isolation, healthy protection, fresh reset and separate start. |
| Scope | Conceptual hardware and deterministic software simulation. No construction. SG-003/004 remain separate process constraints. |
| Integrity status | Candidate architecture with conditional component data. Full SIF feasibility is not established. |

### 1.1 Design selection

Two independent point switches provide HH and restart evidence. A single safety solver controls two mandatory shutdown paths. The diaphragm valve integrates the spring-return actuator. Feedback and energy channels remain conditional; physical feasibility is not established.

## 2. Sensing alternatives and selected interface

**Table 2 – Comparison**

| Criterion | A: continuous safety chain | B: discrete threshold chain |
| --- | --- | --- |
| Candidate | VEGAPULS 6X SIL 4–20 mA + PNOZ m EF 4AI. [SRC-028/016] | Two VEGASWING 63 SIL 8/16 mA + 4AI. [SRC-013/014/016] |
| Detection and uncertainty | 4AI single-channel safety accuracy 0.25 mA / 16 mA = 1.5625 pp, before sensor error; exceeds 0.5 pp allowance. | Separate physical mounting. HH latest wet ≤90.5%; lower dry upper bound &lt;80%. Verify process/geometry/hysteresis. |
| Recognition and validity | Continuous range/rise plausibility possible; in-range stuck value can remain latent. Actual latency not established. | Decode valid current codes; stale acquisition and HH wet/lower dry are faults. ≤18 s HH recognition after latest transition; observable invalidity ≤2 s. |
| Stuck and diagnostic limits | Fresh timestamp does not prove movement. Radar manual diagnostic interval not a fast-response guarantee. | Fresh unchanged code does not prove movement. Stuck HH dry or lower dry can remain latent; proof test and reliability assessment. |
| Restart | Conservative upper bound &lt;80% requires validated continuous accuracy. | Nominal 79% lower switch; both dry required for reset/start. Lower wet does not trip active filling. |
| Manufacturer data | Radar DU 45 FIT, PFH 4.5E-8/h; Type B HFT0 SC3; source PFD 2.8E-4 at 1 y. | Per switch DU 35 FIT, PFD 3E-4 at 1 y; Type A HFT0 SC3; source signal categories and proof data. |
| Selection | Not selected: candidate chain exceeds uncertainty allocation. Other continuous chains not ruled out. | Selected conditional concept: simpler threshold decisions with explicit latent-fault limitation. |

### 2.1 Discrete sensing requirements

SRS-001/006/012/014 are revised in SRS. Continuous rise-rate checking is replaced by threshold validity, contradiction detection and proof testing. Qmax remains a physical envelope constraint. The HH threshold and risk reduction objective remain unchanged; restart is more conservative. The nominal model exposes only discrete states to the SIS; true volume is a test oracle. No online coverage is assigned to an undetected valid-code fault.

## 3. Hardware architecture and interfaces

**Table 3 – Candidate topology**

| Design IDs | Component and interface |
| --- | --- |
| HW-001/002/003 | VEGASWING 63, independent mounts; 4AI 772160. Dry 8 ±1.5 mA, wet 16 ±1.5 mA. Received bands 5.5–10.5 and 13.5–18.5 mA assume ≤1 mA receiver error; other codes invalid. Verify all loop limits and fault classification. |
| HW-004/005/006 | PNOZ m B0 772100; dual safety outputs to ABB ACS580-01 R0 dual STO (historical reference ACS580-01-02A6-4). STO removes torque, not proven standstill. Confirm exact drive, motor, output pulses and coast/backdrive. |
| HW-007/008/010 | One deenergize-to-trip output to Bürkert 0331-C 3/2 pilot (article 41183 candidate); vent to close integrated 2031 CFA diaphragm valve (example article 20146789, DN50). Confirm coil load, sizing, materials and direct vent. |
| HW-011/012/013 | Independent standstill, valve position and no-sustained-flow evidence. 1MM/safe encoder and ZR235-02Z-ST screened; Promag P300 not qualified for 72 s application by manual. No credit for unqualified feedback. |
| HW-014/015 | Protected segregated 24 VDC; filtered instrument air, actuator-supply pressure monitoring, no trapped pressure. VEGABAR 82 pressure candidate; loss of air trips pump as well. BPCS requests/status only. No network or operational bypass. |

### 3.1 Signal and energy behavior

HH wet trips regardless of lower state. HH wet/lower dry is also a fault. Lower wet inhibits reset/start but does not stop ongoing permitted filling. Unknown protection or required evidence inhibits filling. Loss of logic power deenergizes both outputs; loss of air vents/closes the valve and a qualified pressure monitor must inhibit STO permission. Loss of drive energy also demands valve closure. Dangerous crossfeed, blocked exhaust and common energy failures remain in the model.

The two level switches have different functions; they are not redundant HH channels. Both final-element paths are required. The failure model uses OR for failure of required shutdown paths, not parallel final-element credit. Detailed interfaces are in TOPS-ARCH-001.

## 4. Final-element selection and architecture constraints

**Table 4 – Selection**

| Assembly | Evidence and decision |
| --- | --- |
| ASCO 327 + N1 + Finetrol FC | N1 static SFF = 181/(181+403) = 31.0%; dynamic 192/(192+252) = 43.2%. N1 manual §4.8 specifies 60–90% SFF for complete HFT0 SIL2 final element under stated route. FC closing λD 212 FIT lacks split. Illustrative static known-category assembly SFF 54.1%, not actual SFF. PVST requires additional validated equipment/coverage. Rejected. [SRC-017–020] |
| Bürkert 2101 seated valve | Route 2H evidence candidate; tight-shutoff static clean DU 1116 FIT, dynamic clean 947 FIT. Higher than diaphragm candidate. Not selected. [SRC-037] |
| Bürkert 0331 + 2031 CFA | Integrated spring-return diaphragm valve reduces separate actuator/valve interfaces. 0331 pilot and 2031 valve certificates provide Type A HFT0 SIL2 architectural capability via Route 2H and SC3 under stated conditions. Tight-shutoff rates selected. Exact assembly not qualified. [SRC-029–036] |

### 4.1 Route and diagnostic limitations

The new valve/pilot has low known-category SFF: (85+50)/(85+50+433+77) = 20.9% in clean static service, without PVST. Route 1H is not substantiated. Route 2H is the candidate route because the manufacturer certificates explicitly identify it. Verify actual certificate scope, field-reliability basis, complete subsystem boundaries, operating conditions, HFT and systematic capability. Individual component certificates do not establish complete SIF SIL.

No position, flow or partial-stroke diagnostic coverage is credited. Valve closed indication does not prove tight shutoff. Clean/static, severe and dynamic duty data remain distinct. The required duty class depends on actual movement intervals; 100 fill opportunities/year alone does not establish a uniform interval. Chemical compatibility, differential pressure, closure force, diaphragm life and leakage must be checked for the exact configuration.

## 5. Reliability data and maintenance feasibility

**Table 5 – Published data (FIT unless stated)**

| Item / condition | SD / SU / DD / DU | Other evidence |
| --- | --- | --- |
| VEGASWING 63 | λS 7 / DD 0 / DU 35 | High/low 35/141; Type A HFT0 SC3; PFD 3E-4 (1 y). [013] |
| Pilz CPU / 4AI | Raw rates not established | CPU PFD 4E-5; 4AI PFD 1.99E-5; configuration-dependent. [015/016] |
| ACS580 R0 dual STO | Raw rates not established | PFD 2.8E-6; PFH 2.68E-9/h; HFT1; torque only. [021] |
| 0331 pilot | 0 / 50 / 0 / 77 | Type A HFT0 Route 2H; useful life 10 y under source conditions. [033/034] |
| 2031 static clean | 0 / 85 / 0 / 433 | Tight shutoff; proof coverage 15%, residual DU 368; useful life ~15 y. [029] |
| 2031 static severe | 0 / 85 / 0 / 784 | Tight shutoff; proof coverage 9%, residual DU 713. [029] |
| 2031 dynamic clean / severe | 0 / 91 / 0 / 424 or 791 | Proof coverage 9%/5%; residual DU 385/751. [029] |

### 5.1 Component-only screening

For a constant undetected failure rate λDU, partial proof coverage c, test interval T and complete renewal interval R, first-order screening gives PFD ≈ λDU[cT+(1−c)R]/2. This excludes test/repair downtime, dependencies and systematic failures. T=8760 h, R=17520 h are proposed screening assumptions; full restoration at R is not established.

**Table 6 – Valve-only sensitivity**

| Case | Approximate PFD contribution |
| --- | --- |
| Static clean; 1 y renewal | 0.001897 |
| Static clean; 2 y renewal | 0.003509 |
| Static clean; 10 y renewal | 0.016405 |
| Static severe; 2 y renewal | 0.006559 |
| Pilot; 2 y renewal, no proof credit | 0.000675 |

The 10-year clean case alone exceeds the entire SIF limit of 0.01. Shorter verified renewal or improved validated proof coverage is necessary. A numerical screen is not evidence of architectural compliance. The Safety Calculations report provides a conditional whole-SIF PFD model; PFH remains a partial screen.

## 6. Shutdown evidence and response feasibility

**Table 7 – Required physical evidence**

| Quantity | Candidate and limitation |
| --- | --- |
| Pump cessation | STO status is not standstill. Pilz 1MM safe-encoder mode: PFD 2.04E-4, PFH 2.35E-9/h (module only). Exact encoder, threshold, dwell, coast/backdrive and reliability evidence open. [SRC-025/040] |
| Valve position | ZR235-02Z-ST candidate (2 NC, B10D 20M operations). Confirm mechanical coupling, position, signal polarity and short diagnostics. B10D is not a failure rate; closure does not prove isolation. [SRC-038] |
| Flow interruption | Promag P300 A1 BA/BB: DU132 FIT, PFD 5.8E-4 at 1 y; source process safety time 50 h, diagnostics up to 30 min. Not qualified for 72 s by this evidence. Validate low-flow threshold/dwell and bounded leakage/siphon. [SRC-039] |
| Air loss | VEGABAR 82 SIL pressure candidate: DU44 FIT, PFD 3.7E-4 (1 y). Pressure range, threshold, diagnostic applicability and latency unverified. No trapped supply path; air loss trips pump. [SRC-041] |
| Shared resources | No independent credit for shared power, wiring or pneumatic faults; count dependent failures once with justified model. No assumed beta or zero rate. |

### 6.1 Time and volume budget

q = 10/3600 = 0.002778 m³/s. From nominal HH to 95%, buffer = 0.50 m³. Static late threshold ≤0.05 m³; recognition ≤18 s after latest wet transition consumes ≤0.05 m³. Command ≤5 s is included in 72 s physical response. Remaining actuation/cessation time is 67 s if command uses 5 s. At maximum flow, response adds 0.20 m³; tail ≤0.05 m³. Final volume ≤9.35 m³, plus 0.10 m³ margin leaves 0.05 m³ reserve.

The physical response limit is measured from recognized demand or actual energy loss. The threshold/recognition allowances and maximum flow are requirements, not measured performance. Shutdown feedback must be valid and confirm the physical endpoint by the deadline; absent confirmation causes failed-shutdown status and persistent inhibition. Feedback during permitted filling is not a shutdown failure.

## 7. Software architecture and proof test

**Table 8 – Minimal software modules**

| Design ID | Behavior |
| --- | --- |
| SW-001 Input validation | Decode current codes and acquisition age; detect contradictory threshold states, invalid feedback and diagnosed protection/energy faults. |
| SW-003 State and guards | Inhibited at startup; Ready after valid reset; Filling after separate fresh start; Tripped/Fault and Failed shutdown latch; maintenance inhibits. Fault/HH/stop dominate. Both valid dry plus isolation and restoration required for restart. |
| SW-005 Outputs/status | Safe default STOP/CLOSE; only healthy Filling permits BPCS RUN/OPEN. Status and concurrent fault flags; indication within 2 s when powered. |
| SW-006 Shutdown supervision | After stop request supervise stopped, closed and flow evidence; unconfirmed by 72 s raises failure. No restart from missing or contradictory evidence. |
| SW-007 Plant and time model | True volume oracle, nominal switch transitions, independently injectable latent sensor faults, modeled energy and feedback; no continuous-level input to SIS. |

### 7.1 Failure and proof-test concept

Failure of HH detection, logic, required pump path or required valve path can defeat shutdown. False dry or false isolation can permit an unsafe restart. Common resources and systematic errors are separate dependent causes. The workbook contains 14 concise failure scenarios; no diagnostic coverage is inferred from a fault-injection flag.

With plant isolated and energy controlled, prove both switches wet/dry in representative medium and verify invalid current handling. Exercise both shutdown paths, actual closure/tightness and independent feedback. Test loss of air and electrical energy, trip latch, restoration and fresh reset/start. The source valve tight-shutoff proof coverage is limited; renewal must restore residual undetected failure modes. A failed, overdue or unknown proof test blocks operation. Annual proof and two-year renewal are model assumptions; physical proof procedures are specified in the Safety Plan.

## 8. Integrity evidence and technical limitations

**Table 9 – Readiness by subsystem**

| Subsystem | Calculation evidence / remaining gap |
| --- | --- |
| HH and restart switches | Conditional sensor calculation; confirm fault-code classification, threshold placement and response. No stuck-dry DC credit. |
| Logic, input and outputs | Use manufacturer subsystem metrics only for applicable configuration; resolve per-channel/module scope, certificate and load/test-pulse compatibility. Do not reverse-engineer raw rates. |
| Pump torque removal | Historical drive data; confirm current exact model, mission/repair conditions. STO does not establish physical stop; coast/backdrive open. |
| Pilot | Rate-based screening possible; verify certificate scope/variant, air, PTC, repair and coil load. PFD/PFH assembly not published. |
| Integral valve/actuator | Conditional rate-based screening; low coverage requires renewal/full restoration evidence. Verify SSI2, duty, material, pressure, size, leakage, certificate and route 2H evidence. |
| Standstill evidence | Blocked: exact safe encoder, standstill threshold, response and backdrive evidence. No raw rates or complete feedback PFD established. |
| Closed-position evidence | Blocked: installation/coupling, channel diagnostics, duty, failure data and false confirmation. B10D is not FIT. |
| Flow evidence | Not qualified for this deadline by source. Need suitable fast feedback and low-flow/leak bound; no safety credit. False confirmation remains unresolved. |
| Air and electrical energy | Actual pressure range, threshold/accuracy, latency and diagnostics (interval &lt;30 min) applicability open. Shared power/wiring/air dependencies not quantified; no zero or invented beta. |
| Process constraints and systematic integrity | Confirm mode, procedures, architecture route, installation, timing, independence, repair, useful life and systematic evidence. No achieved SIL. |

The conditional PFDavg model gives 0.009681699, below 0.01. Complete SIL 2 qualification requires feedback and pressure-monitor qualification, actual component configurations and route 2H subsystem evidence, physical timing, compatible materials, renewal effectiveness and dependencies. IEC 61508 provides the course framework; IEC 61511 provides process-industry context. Full normative texts were not consulted.

## External references

VEGA: [SRC-013] VEGASWING 61/63, two-wire 8/16 mA, SIL safety manual, 52085-EN-230925; §§2–4, 7, 9; pp.4–7,10–11,13; [SRC-014] VEGASWING 63, two-wire operating instructions, 29232-EN-241106; §6, §9.1; pp.25–27; [SRC-022] VEGAPULS 6X two-wire SIL safety manual (screening), 66494; 2022 edition; p.5 safety accuracy; [SRC-028] VEGAPULS 6X SIL safety manual, 4–20 mA, 66494-EN-261123; pp.5–7; [SRC-041] VEGABAR series 80 SIL safety manual; VEGABAR 82 pressure measurement, 48369-EN-260325; pp.4–7,11; §4.1 and §4.3.

Pilz: [SRC-015] PNOZ m B0 operating manual, 772100, 1002660-EN-13; pp.19,48–49; safety characteristic data; [SRC-016] PNOZ m EF 4AI operating manual, 772160, 1004650-DE-04; pp.13–14,34–37; safety characteristic data; [SRC-025] PNOZ m EF 1MM, 772170, Product page; revision not stated; Motion monitoring; encoder/data selection open; [SRC-026] PNOZ m B0, 772100, Product page; revision not stated; Product identity; [SRC-040] PNOZ m EF 1MM operating manual, 1003108-EN-13; p.48 §8.1; §9.1 encoder configuration.

Valmet: [SRC-017] Neles Finetrol FC bare control valve safety manual, 10SM FC EN 6/2024; §3.5 Table 1; §5; pp.4–5; [SRC-018] Neles N1 spring-return actuator safety manual, 10SM N1 EN 2/2025 Rev1.0; §4.8; §5 Tables 1–2; [SRC-024] Neles Easyflow K-series limit switches, Product page; revision not stated; Product overview; no verified safety data.

Emerson ASCO: [SRC-019] Series 327 solenoid safety instructions, 327B0/8327G, 123620-311 Rev B; ECN272431; 2017-03-09; p.3; FMEDA table and historical certificate; [SRC-020] Series 327 safety manual V9629, R6 (mirror); §§3.2,4.1; pp.6–7.

ABB: [SRC-021] ACS580-01 hardware manual; frame R0 dual-channel STO, Rev C, 2014; pp.196–198; STO safety data.

Endress+Hauser: [SRC-023] Promag P300 safety manual (feedback candidate), SD01740D/EN/06.20; Safety function and safety data; candidate only; [SRC-027] Proline Promag P 300, 5P3B, Product page; revision not stated; Product identity; chemical and flow range require application qualification; [SRC-039] Promag P300 safety manual, SD01740D/06/EN/07.22-00; pp.5–6; A1 BA/BB and process safety time.

Bürkert / exida: [SRC-029] Diaphragm valve FMEDA, types 2030/2031/2032/2033, BUR 19/02-177 R006 V1 R1, 2019-07-23; pp.2,11–12,20,22; Tables 3,4,8,9; [SRC-033] Solenoid valve FMEDA incl. 0331, Buerkert 12/10-97-C R003 V4R1, 2020-02-12; p.24 Table 2; p.38 useful life; [SRC-037] Seated valve FMEDA incl. 2101, BUR 19/02-177 R005 V1 R1, 2019-07-23; pp.12–13 tight shutoff.

exida / Bürkert: [SRC-030] Diaphragm valve IEC 61508 certificate, BUE 2006049 P0042 C008 rev2.0, 2024-04-19; p.1; surveillance due 2027-04-30; [SRC-034] Solenoid valve certificate incl. 0331, BUE 2006049 P0042 C001; Certificate scope and Route 2H.

Bürkert: [SRC-031] Type 2031 article 20146789, DN50, CFA, Product listing; Article attributes; exact diaphragm/material to confirm; [SRC-032] Type 2030/2031 classic data sheet, DTS0000000000000001000450587ENJ; p.30 example Kv table; not article verification; [SRC-035] Safety manual for solenoid valves, 2104/00_EUen_00815378, 2021; §§1.6–1.7,3.4–3.7,5,6; [SRC-036] Type 0331, article 41183, 3/2 circuit C, Product listing; 24 V DC candidate, air only; port configuration.

Schmersal: [SRC-038] ZR235-02Z-ST, 151192092, Product data; 2 NC, B10D; coupling/application unconfirmed.

Source URLs and access dates are recorded alongside the component data in the Requirements Traceability workbook.
