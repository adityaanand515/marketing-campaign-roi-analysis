# Beauty & Skincare | Marketing Campaign ROI Analysis

**Portfolio case study by Aditya Anand** · 240 campaigns · 4 channels · 13 observed start months

A campaign performance analysis for the beauty and skincare sector, combining revenue-based ROI, customer acquisition efficiency, lead quality diagnostics, and a fixed-budget reallocation scenario. The project includes a business report, reproducible Python analysis, and downloadable Power BI project source.

**[Read the report](marketing-roi-report.pdf)** · **[Download the Power BI project](powerbi-project.zip)** · **[Explore the data](campaigns.csv)** · **[Review the DAX measures](measures.dax)**

![Revenue-based ROI and acquisition cost by channel](channel-performance.png)

## Business questions

- Which channels generate the strongest revenue returns and lowest cost per conversion?
- Which campaign themes merit further testing?
- Where do high lead volumes coincide with weak lead-to-sale conversion?
- What happens in a fixed-budget scenario that directs more spending toward the best historical channel?

## Verified performance

| Metric | Recalculated result |
|---|---:|
| Campaigns / unique campaign IDs | 240 / 240 |
| Total spend | 8,293,668.99 CU |
| Revenue generated | 10,124,717.55 CU |
| Revenue less campaign spend | 1,831,048.56 CU |
| Blended revenue-based ROI | 22.08% |
| Leads | 576,946 |
| Conversions | 79,347 |
| Lead-to-sale conversion | 13.75% |
| Cost per conversion | 104.52 CU |

CU means **dataset currency units**; the source CSV does not identify a currency. Revenue less campaign spend excludes product costs and other operating expenses. It is not net business profit or proof of incremental campaign impact.

## Channel findings

| Channel | Campaigns | Revenue-based ROI | Cost per conversion |
|---|---:|---:|---:|
| Email | 57 | 364.00% | 20.60 CU |
| Influencer | 55 | 35.74% | 138.73 CU |
| Social Media | 86 | 25.78% | 94.04 CU |
| Event | 42 | -83.69% | 1,470.68 CU |

- **Email leads historical efficiency.** Test a staged increase while watching saturation and changes in audience quality; the historical return does not establish the marginal return on new spend.
- **Events require review.** Only one of 42 Event campaigns has revenue above campaign spend. Clicks and impressions are zero for Events and are treated as not applicable to digital CTR/CPC.
- **Social lead quality needs diagnosis.** The supplied model flags 20 campaigns with high lead volume and low conversion; 16 are Social Media campaigns. This is a diagnostic screen, not a validated causal explanation.
- **Theme and timing comparisons need context.** Compare campaign themes within channels and account for different campaign dates, audience mix, attribution, and spending before scaling a theme.

## Lead quality rule

The supplied model defines a flag using:

```text
LeadsGenerated >= 3752
AND Conversions / LeadsGenerated <= 0.08424449
```

The rule reproduces 20 flagged campaigns, including 16 Social Media, two Influencer, and two Email campaigns. Its thresholds are inherited from the model, not independently optimized or validated. Investigate qualification, follow-up, offer fit, and attribution before assigning a cause.

## Budget scenario

The source model retains **90% of every channel's current spend**, pools **10% of total spend**, and gives that pool to the channel with the best historical ROI, which is Email on the full dataset. Total spend stays constant. Email also contributes to the pool, so its net gain is smaller than a transfer of 10% of total spend from other channels alone.

| Scenario | Illustrative revenue-based ROI |
|---|---:|
| Current allocation | 22.08% |
| Reallocated budget, projected revenue reduced by 10% | 40.64% |
| Reallocated budget at historical channel returns | 56.27% |
| Reallocated budget, projected revenue increased by 10% | 71.90% |

These are conditional arithmetic scenarios. They assume channel revenue per unit of spend remains unchanged and exclude diminishing returns, audience saturation, incremental attribution, product costs, and implementation costs. They are not forecasts or measured improvements. Use a controlled pilot before making a broad allocation change.

## Explore and reproduce

### Read the report

Open [marketing-roi-report.pdf](marketing-roi-report.pdf) for the six-page sector-focused narrative. Its charts were rebuilt from the verified CSV, not captured from a newly refreshed Power BI session.

### Run the CSV analysis

Python 3.10 or later is sufficient; no third-party packages are required.

```bash
python analyze.py
```

The script writes aggregate channel, theme, month, and budget summaries plus `summary.json` under `analysis/output/`. It validates required fields, unique IDs, date ordering, nonnegative values, lead/conversion relationships, and reconciliation to the total. Optional `--input` and `--output` flags override the defaults.

### Open the Power BI project

1. Download and extract the entire [Power BI project ZIP](powerbi-project.zip).
2. From the extracted folder, run `python configure_data_source.py`. It points the model at the adjacent `campaigns.csv`.
3. Open `MarketingROI.pbip` in Microsoft Power BI Desktop, then refresh.
4. Explore **Overview**, **Campaigns**, **Leads vs Sales**, and **Budget**.

The archive contains the report and semantic model as sibling folders, four report pages, 40 saved visual definitions, the sector-neutral CSV, and the source configuration helper. Local settings and cached model data are excluded. The report-to-model reference is relative, following the [Microsoft PBIP report structure](https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-report). Power BI can open projects without cached data; a refresh is needed to load it. See [Microsoft's semantic model guidance](https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-dataset).

Project paths, JSON parsing, source configuration, and dataset controls have been checked. **A live Power BI Desktop open/refresh and visual validation have not been performed** during repository preparation.

## Definitions and data preparation

```text
Revenue-based ROI = (SUM(RevenueGenerated) - SUM(Spend)) / SUM(Spend)
CPA               = SUM(Spend) / SUM(Conversions)
Lead-to-sale      = SUM(Conversions) / SUM(LeadsGenerated)
Digital CTR       = SUM(Clicks) / SUM(Impressions)
Digital CPC       = SUM(non-Event Spend) / SUM(Clicks)
```

Use ratios of totals rather than an unweighted average of campaign ratios. Undefined rates remain blank. Month-level summaries assign the entire campaign to its start month; they are not a revenue recognition schedule.

Start dates run from **10 June 2025 to 7 June 2026**, with campaign end dates through **9 June 2026**. Every calendar month from June 2025 through June 2026 occurs in the CSV: **13 observed months**, including partial boundary months. The supplied presentation described 12 months; this repository uses the CSV-based count.

Company-specific campaign labels were replaced with sector-neutral labels. All IDs, dates, channel assignments, and numeric source fields are unchanged. See the [data dictionary](data-dictionary.md) and [analysis notes](analysis-notes.md).

## Files

| File | Purpose |
|---|---|
| `campaigns.csv` | Sector-neutral campaign labels with original numerical inputs |
| `analyze.py` | Reproducible CSV calculations and reconciliation |
| `marketing-roi-report.pdf` | Six-page business analysis and interpretation |
| `channel-performance.png` | ROI and acquisition efficiency preview |
| `powerbi-project.zip` | Complete portable report/model source package |
| `measures.dax` | Reviewable listing of the supplied semantic-model measures |
| `data-dictionary.md` | Field types, units, and analytical treatment |
| `analysis-notes.md` | Controls, source changes, and limitations |

## Scope and provenance

The source CSV, Power BI project, and presentation were supplied for this portfolio case study. Their external data source, generation method, attribution window, and redistribution licence were not provided. The dataset lacks audience segments, product costs, customer-level history, and experiment assignment. No claim is made that these are audited commercial results or synthetic records. No new licence is asserted for the supplied assets.

**Skills demonstrated:** marketing analytics, KPI definition, channel segmentation, DAX interpretation, data reconciliation, scenario analysis, Power BI project organization, and business communication.
