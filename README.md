# Sunny Isles Beach housing market analysis

**Median monthly owner costs rose 44.6% after inflation in Sunny Isles Beach.** Among the three places with exact estimates in both periods, Sunny Isles Beach had the largest estimated increase. The Census reports Bal Harbour's later median in an open-ended category, so its exact growth is unknown.

[Executed analysis](notebooks/housing_market_eda.ipynb) · [Local brief](brief.md) · [Data tables](data/processed)

![Growth of housing costs and income](visualizations/growth.png)

## What changed in Sunny Isles Beach?

Both columns use 2024 dollars. Changes compare two five-year periods. The last column gives the approximate 90% margin for the dollar difference.

Measure | 2015–19 | 2020–24 | Real change | Difference ± margin
---|---:|---:|---:|---:
Monthly owner costs | $1,547 | $2,237 | +44.6% | +$690 ± $320
Monthly gross rent | $1,975 | $2,096 | +6.1% | +$121 ± $160
Owner-reported home value | $441,593 | $549,100 | +24.3% | +$107,507 ± $124,092
Annual household income | $67,914 | $61,921 | −8.8% | −$5,993 ± $10,008

Only the owner-cost change clears its margin here. The other three intervals include zero. A nominal rent increase of 30.2% becomes 6.1% after adjusting for national inflation. That estimate exceeds real income growth by 14.9 percentage points, but the two medians describe different populations.

## Regional comparison

Real changes are percentages. Tenure and burden changes are percentage points.

Municipality | Home value | Rent | Owner costs | Income | Owner share change | Rent burden change
---|---:|---:|---:|---:|---:|---:
Sunny Isles Beach | +24.3 | +6.1 | +44.6 | −8.8 | +5.2 | +5.8
Aventura | +3.5 | +8.9 | −4.7 | +13.9 | −1.5 | +4.2
Bal Harbour | +17.2 | +23.9 | unavailable | −14.4 | −21.2 | +23.5
Miami Beach | −1.2 | +6.6 | +1.8 | +10.0 | +4.3 | +1.1

Sunny Isles Beach led estimated home-value growth. Bal Harbour led estimated rent growth, but its later rent estimate is $2,804 ± $747. Rankings are descriptive. Real rent increases cleared their individual 90% margins in Aventura and Miami Beach.

![Rent burden](visualizations/burden_pct.png)

In Sunny Isles Beach the burdened share rose even as the estimated count fell from 3,090 to 2,839. The number with a computed ratio fell faster, from 5,049 to 4,239. Owner occupancy rose from 49.0% to 54.2%, while the renter share fell from 51.0% to 45.8%.

[Home values](visualizations/home.png) · [Gross rents](visualizations/rent.png) · [Owner costs](visualizations/owner_cost.png) · [Tenure](visualizations/owner_pct.png)

## Sources and calculations

- U.S. Census Bureau ACS five-year detailed tables, Florida incorporated places. [2019 prototype files](https://www2.census.gov/programs-surveys/acs/summary_file/2019/prototype/5YRData/) and [2024 summary files](https://www2.census.gov/programs-surveys/acs/summary_file/2024/table-based-SF/data/5YRData/). The API requested a key. The included CSV extracts preserve all original table columns and codes for the four selected places, changing delimiters to commas.
- B25077 covers owner-occupied home values, B25064 monthly gross rent for cash renters, B25088 monthly selected costs across all owner-occupied units, B19013 household income and B25003 tenure. B25088 cell 001 includes homes with and without mortgages. The Bal Harbour 4001 estimate with margin code −333333333 indicates $4,000 or more.
- B25070 cells 007–010 count renters spending at least 30% of income on gross rent. Cell 010 captures at least 50%. Divide by cell 001 minus 011 to exclude uncomputed ratios. Shares and growth gaps have no formal significance tests.
- [BLS CPI-U](https://data.bls.gov/timeseries/CUUR0000SA0), national all items, unadjusted. Average the 12 monthly observations in each end year. Multiply earlier ACS dollars and margins by 313.689 / 255.657 (rounded here). Real percentage change equals 100 × (later / adjusted earlier − 1).
- For independent periods, the approximate 90% margin for a difference is the square root of the sum of squared comparable margins. No multiple-comparison correction. National CPI tracks general purchasing power. Local prices may differ.
- Survey medians can shift with household composition and mortgage mix. Home values are estimates rather than sales records. Two pooled periods cannot identify annual turning points, causes or changes for individual residents.

## Reproduce on Windows

Use Python 3.12. From the repository root, skip the first two lines if the local environment already exists.

~~~powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m jupyterlab notebooks/housing_market_eda.ipynb
~~~

Select Run All. The included extracts support offline execution. To recreate missing ACS extracts run fetch.py with the environment's Python. Run inflation.py to refresh the BLS series. Optional verify_api.py checks published extracts against the Census API if CENSUS_API_KEY is set locally. Never commit a key.

The estimates file holds period observations and margins. Growth contains dollar differences and uncertainty checks. The percentage_points file contains changes in shares and differences between growth rates.
