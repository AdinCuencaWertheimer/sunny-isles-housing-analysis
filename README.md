# Sunny Isles Beach Housing Market Analysis

An exploratory data analysis of housing affordability, property values, rental costs, and household income across four coastal municipalities in Miami-Dade County, Florida.

## Research Question

**Has housing become less affordable in Sunny Isles Beach between 2015–2019 and 2020–2024, and how do these changes compare with neighboring coastal municipalities?**

## Project Overview

This project investigates whether household income has kept pace with rising housing costs in Sunny Isles Beach, Florida, using publicly available U.S. Census Bureau American Community Survey (ACS) five-year estimates.

The analysis compares two nonoverlapping survey periods:

- **2015–2019** — Baseline period
- **2020–2024** — Comparison period

These consecutive, nonoverlapping survey periods were selected to minimize statistical dependence between estimates and compare housing affordability before the COVID-19 pandemic with conditions during the pandemic and subsequent economic recovery.

Monetary comparisons are adjusted for inflation to 2024 dollars using the Consumer Price Index for All Urban Consumers (CPI-U).

## Geographic Scope

The analysis covers four coastal municipalities in Miami-Dade County, Florida.

| Municipality | County | State |
|---|---|---|
| Sunny Isles Beach | Miami-Dade | Florida |
| Aventura | Miami-Dade | Florida |
| Bal Harbour | Miami-Dade | Florida |
| Miami Beach | Miami-Dade | Florida |

## Research Objectives

- Measure changes in median home values and rental costs.
- Determine whether household income has kept pace with housing costs.
- Evaluate changes in housing affordability and rent burden.
- Compare housing market trends across neighboring municipalities.
- Examine changes in homeownership and rental distribution.
- Assess statistical uncertainty using Census margins of error.

## Tools and Technologies

| Technology | Purpose |
|---|---|
| Python | Programming and data processing |
| Pandas | Data cleaning and analysis |
| NumPy | Numerical and statistical calculations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization and styling |
| Requests | Automated data collection |
| JupyterLab | Interactive analysis and documentation |
| Git and GitHub | Version control and project publication |

## Project Resources

- [Jupyter Notebook](notebooks/housing_market_eda.ipynb)
- [Research Brief](brief.md)
- [Raw Datasets](data/raw)
- [Processed Datasets](data/processed)
- [Visualizations](visualizations)

---

## Key Findings

- **44.6% increase** in inflation-adjusted median monthly homeowner costs in Sunny Isles Beach.
- **24.3% increase** in estimated inflation-adjusted median home values.
- **6.1% increase** in estimated inflation-adjusted median gross rent.
- **8.8% decrease** in estimated real median household income.
- **67.0% of renters** with a computed rent-to-income ratio spent at least 30% of their household income on rent during 2020–2024.

Among the three municipalities with exact homeowner cost estimates in both periods, Sunny Isles Beach experienced the largest estimated increase.

Only the increase in monthly homeowner costs was statistically significant at the 90% confidence level among the four monetary indicators examined in Sunny Isles Beach.

## 1. Housing Cost Growth vs. Income Growth

![Housing Cost Growth vs. Income Growth](visualizations/growth.png)

Sunny Isles Beach experienced a growing gap between estimated housing expenses and household income.

While inflation-adjusted median monthly homeowner costs increased by 44.6%, estimated real median household income declined by 8.8%, representing a difference of approximately 53.4 percentage points between their growth rates.

This divergence suggests increasing affordability pressures, although changes in household composition and statistical uncertainty must be considered.

## 2. Sunny Isles Beach Housing Market Changes

All monetary values in the following table are expressed in 2024 dollars.

The final column represents the estimated dollar difference between the two survey periods and its approximate 90% margin of error.

| Measure | 2015–2019 | 2020–2024 | Real Change | Difference ± Margin of Error |
|---|---:|---:|---:|---:|
| Median monthly owner costs | $1,547 | $2,237 | +44.6% | +$690 ± $320 |
| Median monthly gross rent | $1,975 | $2,096 | +6.1% | +$121 ± $160 |
| Median home value | $441,593 | $549,100 | +24.3% | +$107,507 ± $124,092 |
| Median household income | $67,914 | $61,921 | −8.8% | −$5,993 ± $10,008 |

The increase in monthly homeowner costs exceeds its estimated margin of error. The confidence intervals for the other three monetary changes include zero, meaning their direction cannot be established with the same level of statistical confidence.

The distinction between nominal and inflation-adjusted growth is particularly important. Median gross rent increased by 30.2% in nominal terms, but only 6.1% after accounting for national inflation.

## 3. Regional Comparison

The following table compares inflation-adjusted percentage changes across all four municipalities.

Changes in homeownership and rent burden are expressed in percentage points (pp).

| Municipality | Home Value | Gross Rent | Owner Costs | Household Income | Homeownership Change | Rent Burden Change |
|---|---:|---:|---:|---:|---:|---:|
| Sunny Isles Beach | +24.3% | +6.1% | +44.6% | −8.8% | +5.2 pp | +5.8 pp |
| Aventura | +3.5% | +8.9% | −4.7% | +13.9% | −1.5 pp | +4.2 pp |
| Bal Harbour | +17.2% | +23.9% | N/A | −14.4% | −21.2 pp | +23.5 pp |
| Miami Beach | −1.2% | +6.6% | +1.8% | +10.0% | +4.3 pp | +1.1 pp |

### Regional Observations

- Sunny Isles Beach recorded the largest estimated increase in inflation-adjusted median home values.
- Bal Harbour recorded the largest estimated increase in inflation-adjusted median gross rent.
- Aventura experienced the largest estimated increase in real median household income.
- Miami Beach experienced a slight estimated decline in inflation-adjusted median home values.
- All four municipalities experienced estimated increases in the percentage of rent-burdened households.

These rankings are descriptive and should be interpreted alongside their respective margins of error.

Bal Harbour's 2020–2024 median monthly homeowner cost falls within an open-ended Census reporting category of $4,000 or more. Its exact percentage change could therefore not be calculated.

## 4. Median Home Values

![Median Home Values](visualizations/home.png)

Sunny Isles Beach experienced an estimated increase in inflation-adjusted median home values from $441,593 to $549,100, representing a 24.3% increase.

Bal Harbour maintained the highest estimated median home values across both survey periods, although its estimates carry substantial statistical uncertainty.

Census home values reflect surveyed property value estimates rather than recorded real estate transaction prices.

## 5. Median Gross Rent

![Median Gross Rent](visualizations/rent.png)

Inflation-adjusted median gross rent increased across all four municipalities in the point estimates.

Sunny Isles Beach experienced an estimated increase from $1,975 to $2,096 per month in 2024 dollars.

Real rent increases were statistically significant at the individual 90% confidence level in Aventura and Miami Beach.

## 6. Monthly Homeowner Costs

![Monthly Homeowner Costs](visualizations/owner_cost.png)

Monthly homeowner costs experienced the most statistically robust increase among the monetary indicators examined in Sunny Isles Beach.

Inflation-adjusted median monthly homeowner costs increased from $1,547 to $2,237.

This represents:

- A **44.6% real increase**
- Approximately **$690 in additional monthly costs**
- Approximately **$8,280 in additional annualized costs**

The ACS selected monthly owner costs measure includes applicable expenses such as mortgage payments, property taxes, insurance, utilities, and condominium fees.

Additional research would be necessary to determine which individual expenses contributed most to this increase.

## 7. Housing Affordability and Rent Burden

![Rent Burden](visualizations/burden_pct.png)

For this analysis, a household is classified as rent-burdened if it spends at least 30% of household income on gross rent.

A household is classified as severely rent-burdened if it spends at least 50% of household income on gross rent.

### Sunny Isles Beach Rent Burden

| Indicator | 2015–2019 | 2020–2024 | Change |
|---|---:|---:|---:|
| Rent-burdened households | 61.2% | 67.0% | +5.8 pp |
| Severely rent-burdened households | 34.4% | 44.3% | +9.9 pp |
| Estimated rent-burdened household count | 3,090 | 2,839 | −251 |
| Households with computed rent-to-income ratios | 5,049 | 4,239 | −810 |

Approximately two-thirds of renter households with a computed rent-to-income ratio in Sunny Isles Beach spent at least 30% of their income on rent during 2020–2024.

An important observation is that the estimated percentage of rent-burdened households increased even as the estimated number of rent-burdened households decreased.

This occurred because the total number of renter households with a computed rent-to-income ratio declined at a faster rate.

These changes are descriptive and have not been formally tested for statistical significance.

## 8. Homeownership and Rental Distribution

![Homeownership Distribution](visualizations/owner_pct.png)

Sunny Isles Beach experienced an estimated shift toward a greater proportion of owner-occupied housing units.

| Housing Tenure | 2015–2019 | 2020–2024 | Change |
|---|---:|---:|---:|
| Owner-occupied | 49.0% | 54.2% | +5.2 pp |
| Renter-occupied | 51.0% | 45.8% | −5.2 pp |

Changes in housing tenure may reflect broader demographic and economic shifts. Further research would be required to determine the underlying causes.

---

## Data Sources

### U.S. Census Bureau

The primary data source is the American Community Survey (ACS) five-year detailed tables.

- [American Community Survey](https://www.census.gov/programs-surveys/acs)
- [2015–2019 ACS Five-Year Summary Files](https://www2.census.gov/programs-surveys/acs/summary_file/2019/prototype/5YRData/)
- [2020–2024 ACS Five-Year Summary Files](https://www2.census.gov/programs-surveys/acs/summary_file/2024/table-based-SF/data/5YRData/)
- [Census Data Portal](https://data.census.gov/)

### Census Variables

| Table ID | Variable | Purpose |
|---|---|---|
| B25077 | Median Home Value | Property valuation |
| B25064 | Median Gross Rent | Rental market analysis |
| B25088 | Median Selected Monthly Owner Costs | Homeowner expenses |
| B19013 | Median Household Income | Household purchasing power |
| B25003 | Housing Tenure | Ownership and rental distribution |
| B25070 | Gross Rent as a Percentage of Household Income | Housing affordability and rent burden |

### Bureau of Labor Statistics

Inflation adjustments use the national Consumer Price Index for All Urban Consumers (CPI-U), covering all items and using non-seasonally adjusted observations.

- [Bureau of Labor Statistics](https://www.bls.gov/cpi/)
- [CPI-U Historical Data — CUUR0000SA0](https://data.bls.gov/timeseries/CUUR0000SA0)

All datasets used in this project are publicly available and free to access.

---

## Methodology

### 1. Data Collection

ACS five-year detailed tables were retrieved from the U.S. Census Bureau's publicly available summary files using Python and Requests.

The data was filtered to include the following Census geographic identifiers.

| Municipality | Census GEOID |
|---|---|
| Sunny Isles Beach | 1269555 |
| Aventura | 1202681 |
| Bal Harbour | 1203275 |
| Miami Beach | 1245025 |

The original estimates, margins of error, and Census reporting codes were preserved in the raw CSV extracts.

Monthly CPI-U observations were retrieved through the Bureau of Labor Statistics public API.

### 2. Data Cleaning and Validation

Data cleaning and validation were performed using Pandas and NumPy.

The process included:

- Filtering datasets by geographic identifier.
- Converting Census variables into numeric data types.
- Checking for missing values and duplicate geographic records.
- Identifying special Census reporting codes.
- Combining datasets across survey periods.
- Validating housing tenure totals.
- Confirming that rent burden categories reconcile with renter household counts.
- Exporting cleaned datasets for reproducibility.

### 3. Inflation Adjustment

Monetary estimates from the earlier survey period were converted into 2024 dollars using annual average CPI-U values.

| Year | Annual Average CPI-U |
|---|---:|
| 2019 | 255.657 |
| 2024 | 313.689 |

The national price level increased by approximately 22.7% between the two reference years.

The following formula was used to convert earlier monetary values into 2024 dollars.

$$
\text{Adjusted Value} = \text{2019 Value} \times \frac{\text{CPI}_{2024}}{\text{CPI}_{2019}}
$$

This adjustment allows housing costs and household income to be compared in terms of purchasing power.

### 4. Percentage Change

Inflation-adjusted percentage changes were calculated using the following formula.

$$
\text{Percentage Change} = \frac{\text{New Value} - \text{Adjusted Original Value}}{\text{Adjusted Original Value}} \times 100
$$

Both nominal and inflation-adjusted percentage changes are included in the processed growth dataset.

### 5. Housing Affordability

Housing affordability was evaluated through two complementary approaches.

- Comparing the growth rates of housing expenses and household income.
- Measuring the proportion of renters spending at least 30% and 50% of household income on gross rent.

Rent burden was calculated using ACS table B25070.

$$
\text{Rent Burden Rate} = \frac{\text{Renters Spending at Least 30 Percent of Income}}{\text{Renters With Computed Ratios}} \times 100
$$

Households for which the Census Bureau could not compute a rent-to-income ratio were excluded from the denominator.

### 6. Statistical Uncertainty

ACS estimates are subject to sampling uncertainty. Published Census margins of error were incorporated into the analysis to evaluate the reliability of observed monetary changes.

The earlier period's monetary margins of error were adjusted for inflation using the same CPI conversion factor applied to monetary estimates.

For the two nonoverlapping survey periods, the approximate combined margin of error was calculated using the following formula.

$$
MOE_{\text{difference}} = \sqrt{MOE_{2024}^{2} + MOE_{\text{adjusted 2019}}^{2}}
$$

An estimated change was considered statistically significant at the individual 90% confidence level when the absolute dollar difference exceeded its combined margin of error.

No multiple-comparison correction was applied.

Changes in housing tenure, rent burden percentages, and differences between growth rates were treated as descriptive estimates.

---

## Limitations

Several limitations should be considered when interpreting the results.

- **Survey estimates:** ACS data is based on survey responses and is subject to sampling uncertainty.
- **Property valuations:** Median home values represent surveyed estimates and may differ from actual real estate transaction prices.
- **Five-year estimates:** Each observation represents a pooled five-year period, limiting the ability to identify annual market fluctuations.
- **Inflation measurement:** National CPI-U may not fully capture changes in the local cost of living in South Florida.
- **Population composition:** Changes in household demographics, income distribution, and mortgage status may influence median values.
- **Small sample sizes:** Smaller municipalities, particularly Bal Harbour, may have substantial margins of error.
- **Reporting categories:** Open-ended Census categories prevent exact comparisons for certain variables.
- **Affordability measurement:** Median household income and median housing expenses may describe different household populations.
- **Causality:** This exploratory analysis identifies patterns and associations but cannot establish the causes of observed changes.

---

## Conclusion

The findings suggest that housing affordability pressures increased in Sunny Isles Beach between 2015–2019 and 2020–2024.

After adjusting for inflation, median monthly homeowner costs increased by 44.6%, while real median household income declined by an estimated 8.8%.

The estimated percentage of renters spending at least 30% of their income on housing increased from 61.2% to 67.0% among households with a computed rent-to-income ratio. The estimated percentage experiencing severe rent burden also increased from 34.4% to 44.3%.

Compared with neighboring municipalities, Sunny Isles Beach experienced the largest estimated increase in median home values and the largest measurable increase in monthly homeowner costs.

The strongest statistical evidence concerns the increase in homeowner expenses. Changes in other affordability indicators should be interpreted cautiously because of sampling uncertainty and potential changes in household composition.

Overall, the analysis highlights the importance of evaluating housing affordability through multiple economic indicators, accounting for inflation, and incorporating statistical uncertainty into regional housing research.

## Future Research

Future extensions of this project could investigate:

- Homeowners insurance premiums in South Florida.
- Condominium association fees and special assessments.
- Mortgage interest rates and financing costs.
- Housing affordability by household income bracket.
- Housing expenses for homeowners with and without mortgages.
- Population growth and demographic changes.
- Housing supply and residential development.
- Annual real estate transaction prices.
- Comparisons with additional municipalities throughout Miami-Dade County.
- Updated ACS survey periods as new datasets become available.

---

## Repository Structure

```text
sunny-isles-housing-analysis/
├── data/
│   ├── raw/
│   │   ├── 2019-b19013.csv
│   │   ├── 2019-b25003.csv
│   │   ├── 2019-b25064.csv
│   │   ├── 2019-b25070.csv
│   │   ├── 2019-b25077.csv
│   │   ├── 2019-b25088.csv
│   │   ├── 2024-b19013.csv
│   │   ├── 2024-b25003.csv
│   │   ├── 2024-b25064.csv
│   │   ├── 2024-b25070.csv
│   │   ├── 2024-b25077.csv
│   │   ├── 2024-b25088.csv
│   │   └── cpi.csv
│   └── processed/
│       ├── estimates.csv
│       ├── growth.csv
│       └── percentage_points.csv
├── notebooks/
│   └── housing_market_eda.ipynb
├── visualizations/
│   ├── burden_pct.png
│   ├── growth.png
│   ├── home.png
│   ├── owner_cost.png
│   ├── owner_pct.png
│   └── rent.png
├── fetch.py
├── inflation.py
├── verify_api.py
├── brief.md
├── requirements.txt
├── .gitignore
└── README.md
```

## Reproducing the Analysis

### Prerequisites

- Python 3.12
- Git
- JupyterLab

### 1. Clone the Repository

```bash
git clone https://github.com/AdinCuencaWertheimer/sunny-isles-housing-analysis.git
cd sunny-isles-housing-analysis
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

**Windows PowerShell**

```powershell
.\.venv\Scripts\Activate.ps1
```

**macOS/Linux**

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

The dependency list was generated on Windows. On macOS or Linux, omit Windows-specific dependencies such as `pywinpty` if necessary.

### 5. Launch JupyterLab

```bash
python -m jupyterlab notebooks/housing_market_eda.ipynb
```

Open the notebook and select **Run All Cells** to reproduce the analysis, processed datasets, and visualizations.

The included raw datasets allow the analysis to be executed offline after dependencies have been installed.

### Optional Data Collection

To retrieve missing Census datasets and refresh inflation data, run:

```bash
python fetch.py
python inflation.py
```

The included `verify_api.py` script provides an optional method for validating the Census extracts against the Census API. It requires a Census API key stored locally in the `CENSUS_API_KEY` environment variable.

## Processed Dataset Documentation

| File | Description |
|---|---|
| [estimates.csv](data/processed/estimates.csv) | Housing, income, tenure, rent burden, and margin-of-error estimates |
| [growth.csv](data/processed/growth.csv) | Nominal and inflation-adjusted growth rates, dollar differences, and statistical significance indicators |
| [percentage_points.csv](data/processed/percentage_points.csv) | Changes in housing tenure, rent burden, and differences between housing cost and income growth rates |

---

## Author

**Adin Cuenca-Wertheimer**

- [Portfolio](https://adincuencaw.com)
- [GitHub](https://github.com/AdinCuencaWertheimer)
- [LinkedIn](https://www.linkedin.com/in/adin-cuenca-wertheimer-889ab03b3/)

## Acknowledgments

This project uses publicly available data provided by the U.S. Census Bureau and the U.S. Bureau of Labor Statistics.

This research is an independent exploratory data analysis and is not affiliated with or endorsed by either agency or any municipality included in the study.
