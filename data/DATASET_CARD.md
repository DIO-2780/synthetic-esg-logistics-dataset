# Dataset Card: Synthetic ESG Logistics Dataset

## Purpose and scope

This is a **literature-calibrated synthetic dataset** for an academic business analytics case study. Each row represents one simulated road-logistics delivery in 2024. The dataset was designed to make the following workflows inspectable in Excel:

1. Data cleaning and validation
2. Descriptive business analysis
3. Multiple linear regression
4. Exponential-smoothing forecasting
5. Cost-and-carbon transport-mode allocation

It does not represent an observed company, customer, vehicle fleet, or real operational route.

## Files and grain

| File | Rows | Description |
|---|---:|---|
| `raw_dataset.csv` | 97 | Released raw synthetic records, including intentional quality issues for the cleaning example |
| `clean_dataset.csv` | 96 | Standardized, analysis-ready synthetic records |

The grain is one delivery record. Monetary figures are in CNY; energy and emissions factors are scenario parameters, not actual commercial quotations.

## Field dictionary

| Field | Type | Meaning |
|---|---|---|
| `date` | Date | Simulated 2024 delivery date |
| `vehicle_type` | Category | `Diesel` or `Electric` |
| `payload_tonnes` | Numeric | Simulated payload in tonnes |
| `distance_km` | Numeric | Simulated one-way transport distance in kilometres |
| `diesel_l` | Numeric / blank | Diesel used; intentionally blank for electric deliveries |
| `electricity_kwh` | Numeric / blank | Electricity used; intentionally blank for diesel deliveries |
| `region` | Category | Broad regional label: East, North, South, Central, Southwest, or Northeast |
| `road_condition_level` | Integer | Road condition on a 1-4 scale; higher is better |
| `transport_cost_cny` | Numeric | Simulated transport cost in CNY |

## Reconstructed generation logic

The original project notes state that the data were created with Python, Pandas, and NumPy. The original program and random seed were not retained. [`../reconstructed_generator.py`](../reconstructed_generator.py) therefore reconstructs the **field relationships, support, and statistical ranges** rather than asserting a byte-for-byte recovery.

The reconstruction uses the following documented structure:

- Dates are sampled from 2024 and ordered chronologically.
- The target vehicle mix is approximately 60% diesel and 40% electric.
- Diesel deliveries use a heavier and longer-distance support; electric deliveries use a lighter and shorter-distance support. These supports contain every released raw value after rounding.
- Energy use is generated from distance, payload, road condition, and bounded stochastic variation.
- Transport cost is generated from distance, payload, road condition, vehicle type, and bounded variation. The original workbook notes describe the same broad relationship: energy expenditure plus distance-linked operating cost.
- Four deliberate raw-data events are inserted: a negative payload, a region-label typo, a road-condition type mismatch, and a conflicting duplicate. The cleaning workbook documents their treatment.

All released raw values lie within the reconstruction's rounded supports. In the standard stochastic interpretation, the released raw dataset is therefore a possible output of this process. This is not a claim that the historical file can be deterministically regenerated from a known seed.

## Data-quality treatment

| Raw issue | Treatment in `clean_dataset.csv` |
|---|---|
| `-7.1` payload | Corrected to `7.1` |
| `Eastt` region spelling | Standardized to `East` |
| `Good` in numeric road-level field | Mapped to road level `2` |
| Two otherwise identical records with conflicting cost | Retained the first record and removed the conflict |

## Calibration references named in the original workbook notes

These are calibration references, not row-level sources. They informed plausible ranges and formula structure for the simulated case study.

1. China Federation of Logistics & Purchasing (2023). *Road Freight Vehicle Operating Cost Survey Report*, pp. 15-28.
2. American Transportation Research Institute (2023). *An Analysis of the Operational Costs of Trucking*. https://truckingresearch.org/
3. Roland Berger (2024). *China Green Logistics Development Report*. https://www.rolandberger.com/zh/Insights
4. China Society of Logistics (2023). *Road Freight Cost Composition Model*. *Logistics Technology*, 42(5), 23-30.
5. Deloitte China (2024). *New-Energy Logistics Vehicle White Paper* (named in the source workbook as an energy-use calibration reference).

## Analytical limitations

- Synthetic and formula-calibrated data can illustrate workflow; it cannot identify causal effects or validate a real operational forecast.
- The regression's high fit is partly a consequence of designed field relationships.
- The time-series example has only 12 monthly observations.
- The optimization workbook is a transparent mode-allocation scenario. It excludes routing, charging-station geography, vehicle capacity by model, drivers, congestion, weather, and real-time energy prices.
- Its grid-emissions factor is a scenario input inherited from the original workbook notes. It should not be treated as a current official benchmark.

## Attribution

Dataset and portfolio project: **Zhehao LI** — [DIO-2780](https://github.com/DIO-2780)
