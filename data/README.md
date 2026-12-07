# Technical data and source guide

The CSV files are readable exports of the technical worksheets from the final project portfolio. They retain original row positions where practical and stored calculated values, not live spreadsheet formulas. Personal and institutional metadata, internal planning data and the full course risk-graph lookup are omitted. These are snapshots; they are not a replacement for the complete original assessment workbook.

## Hazard analysis

- [Hazard register](hazards/hazards.csv), [risk inputs](hazards/risk_inputs.csv), [volume budget](hazards/volume_budget.csv), [safety goals](hazards/goals.csv).
- [External risk-analysis sources](hazards/sources.csv). The full course risk lookup and path tables are not reproduced. The selected path is documented in the hazard-analysis report.

## Traceability

- [Requirements](traceability/requirements.csv), [verification plan and disposition](traceability/planned_verification.csv), [verification links](traceability/verification_links.csv), [design allocations](traceability/design_links.csv).
- [Component data](traceability/component_data.csv), [component sources](traceability/component_sources.csv), [failure analysis](traceability/failure_analysis.csv), [design evidence](traceability/design_evidence.csv).
- The original identifiers are retained. Historical design allocations are not automatically promoted to validated results.

## Reliability

- [Model input data](reliability/data.csv), [SFF/DC metrics](reliability/metrics.csv), [PFD/PFH component terms](reliability/pfd_pfh.csv), [conditional SIF model](reliability/sif_model.csv), [sensitivity](reliability/sif_sensitivity.csv), [Route 2H assessment](reliability/route2h.csv), [dependency assessment](reliability/architecture_ccf.csv).
- [External calculation sources](reliability/sources.csv) provides manufacturer, publication, revision, location and URL information. Source numbers in the reports refer to the original source identifiers. Report-local numerical references are retained for the external sources; course-only references are omitted.
- [Original calculation formulas](reliability/original_formulas.json) records the source workbook sheet names, cell coordinates, formula strings and saved values for the exported calculation sheets. CSV files are not dynamically recalculated. The [Python calculation](../calculations/reproduce_pfd.py) independently evaluates the base arithmetic and final sensitivity totals using the documented inputs. It does not independently validate component failure data or every underlying formula.

Original source-access dates and device applicability conditions are preserved. No new manufacturer or normative verification was performed for this public export.
