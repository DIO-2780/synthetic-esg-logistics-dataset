# Synthetic ESG Logistics Dataset

A dataset-first business analytics portfolio project by **Zhehao LI** ([DIO-2780](https://github.com/DIO-2780)).

This repository presents a literature-calibrated synthetic dataset for studying cost, carbon, and vehicle-type decisions in road logistics. It is designed as an Excel-led case study: the dataset is the core asset, while the accompanying workbooks demonstrate how it can support a concise analytical workflow.

> **Disclosure:** All records are synthetic and contain no real company, customer, driver, or location data. The original generator and seed were not retained. The included Python file is an honest reconstruction from the workbook notes, released fields, and observed ranges; it is not claimed to be the historical source code.

## At a glance

| Item | Description |
|---|---|
| Period | 5 January 2024 to 30 December 2024 |
| Unit of analysis | One simulated road-logistics delivery record |
| Raw dataset | 97 records, including four intentional data-quality issues |
| Clean dataset | 96 analysis-ready records |
| Core fields | Vehicle type, payload, distance, energy use, region, road condition, and transport cost |
| Purpose | Academic demonstration of data cleaning, exploratory analysis, regression, forecasting, and ESG scenario optimization |

## Repository map

```text
synthetic-esg-logistics-dataset/
├─ README.md
├─ reconstructed_generator.py     # One-file reconstruction of the data-generation logic
├─ data/
│  ├─ raw_dataset.csv             # Synthetic raw data, including intentional quality issues
│  ├─ clean_dataset.csv           # Analysis-ready synthetic data
│  └─ DATASET_CARD.md             # Fields, generation logic, sources, and limitations
├─ excel/
│  ├─ 01_data_cleaning.xlsx
│  ├─ 02_descriptive_analysis.xlsx
│  ├─ 03_regression_analysis.xlsx
│  ├─ 04_time_series_forecast.xlsx
│  └─ 05_optimization_scenario.xlsx
└─ images/                        # Screenshots used below
```

## Excel case studies

| Workbook | What it demonstrates |
|---|---|
| [01_data_cleaning.xlsx](excel/01_data_cleaning.xlsx) | A transparent raw-to-clean transformation and validation log |
| [02_descriptive_analysis.xlsx](excel/02_descriptive_analysis.xlsx) | Vehicle mix, regional distribution, road conditions, and cost comparison |
| [03_regression_analysis.xlsx](excel/03_regression_analysis.xlsx) | OLS model of transport cost against payload, distance, and road condition |
| [04_time_series_forecast.xlsx](excel/04_time_series_forecast.xlsx) | Monthly average-cost exponential smoothing with alpha = 0.1 |
| [05_optimization_scenario.xlsx](excel/05_optimization_scenario.xlsx) | Solver-ready, cost-minimizing vehicle-mode allocation under a carbon guardrail |

The last workbook is deliberately framed as **transport mode allocation**, not full vehicle routing or scheduling. It assigns either diesel or EV mode to every delivery, subject to transparent eligibility and emissions assumptions.

## Selected views

![Data cleaning log](images/01_data_cleaning.png)

![Descriptive analysis](images/02_descriptive_analysis.png)

![Regression analysis](images/03_regression_analysis.png)

![Time-series forecast](images/04_time_series_forecast.png)

![Optimization scenario](images/05_optimization_scenario.png)

## Reconstructed generator

Run the standard-library-only script with Python 3.10+:

```bash
python reconstructed_generator.py
```

It writes a fresh raw and cleaned draw to `generated/`. Its values are rounded on supports that include every released raw value, so the released raw dataset is a possible stochastic realization of the documented process. Because the original code and seed are unavailable, the script intentionally does **not** claim deterministic recovery of the historical file. See the [dataset card](data/DATASET_CARD.md) for the precise scope and assumptions.

## Responsible use

Use this repository as an academic portfolio and a synthetic-data example. Do not interpret its coefficients, forecasts, or scenario outputs as evidence about a real firm, market, or carbon policy.

## License and citation

- The reconstructed generator is available under the [MIT License](LICENSE).
- The synthetic datasets, Excel workbooks, screenshots, and documentation are available under [CC BY 4.0](DATA_LICENSE.md).
- Citation metadata are provided in [CITATION.cff](CITATION.cff).

No `requirements.txt` is included because `reconstructed_generator.py` uses only the Python standard library.
