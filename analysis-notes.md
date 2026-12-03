# Methodology, reconciliation, and source preparation

## Reconciliation controls

| Control | Result |
|---|---:|
| Records / unique campaign IDs | 240 / 240 |
| Duplicate rows | 0 |
| Missing fields | 0 |
| Observed start months | 13 |
| Total spend | 8,293,668.99 CU |
| Total revenue | 10,124,717.55 CU |
| Revenue less spend | 1,831,048.56 CU |
| Leads | 576,946 |
| Conversions | 79,347 |
| Campaigns with revenue above spend | 116 |
| High-lead/low-sale flagged campaigns | 20 |

Channel, campaign-theme, and start-month totals reconcile to the overall dataset. Start dates cover 2025-06-10 through 2026-06-07, and end dates extend through 2026-06-09. No end precedes its start; no campaign has more conversions than leads or clicks than impressions. The supplied presentation's 12-month description differs from the 13 distinct CSV start months, so the repository uses 13.

## KPI conventions

Aggregate ROI, lead conversion, CTR, and CPA use ratios of totals. A zero denominator produces an undefined/blank rate. Event clicks and impressions are zero and treated as not applicable to that channel. Mixed-group CPC excludes Event spend. Month attribution uses campaign start date, not a daily spend/revenue allocation.

The supplied model calls revenue minus spend “Net Profit.” This repository uses “revenue less campaign spend” to distinguish it from profit after product and operating costs. Some source model measure names remain unchanged to preserve report bindings; `measures.dax` shows those original definitions.

## Lead quality and budget model

The supplied flag is `LeadsGenerated >= 3752` and `Conversions / LeadsGenerated <= 0.08424449`. It reproduces 20 campaigns: 16 Social Media, two Influencer, and two Email. Threshold provenance is not documented, and the rule is not validated as a prediction model.

The budget model multiplies each channel's spend by 0.9, then gives 0.1 of total spend to the best historical ROI channel. On the complete dataset this is Email. The new total equals the original budget. Historical revenue/spend ratios imply 56.2698% ROI; multiplying projected revenue by 0.9 and 1.1 yields 40.6428% and 71.8968%. These scenarios do not model marginal returns, demand, audience saturation, cost changes, or incrementality.

## Prepared Power BI source

- The supplied semantic model folder was nested inside the report folder even though the report reference expected a sibling. The package places the report and model alongside each other and aligns the relative PBIR reference.
- Project names, report metadata, table references, theme references, page IDs, and company-specific campaign labels use neutral names. All IDs, dates, channel assignments, and source numbers in the CSV are preserved.
- The machine-specific CSV path is replaced with a placeholder. Run `configure_data_source.py` after extracting the ZIP to write the path of the included CSV. It changes only the single CSV source reference.
- `.pbi` settings, model cache, and optional diagram layout are omitted from the publication package. A refresh is needed to load data after opening.
- JSON files parse, local project references resolve, and all four pages and 40 visual definitions are included. These structural checks are not proof of a successful live Desktop refresh or DAX evaluation.

The PDF and preview were rebuilt from the independently recalculated CSV, using sector-focused wording and the corrected month count. They are not fresh captures of the live report.

## Interpretation limits

Attributed revenue does not establish incremental revenue. The dataset has no audience fields, product margin, campaign experiment assignment, or attribution-window definitions. Use staged investment with suitable controls and complete follow-up rather than treating scenarios as forecasts. Original source files remain unchanged in the supplied Desktop folder.
