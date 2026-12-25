# Sunny Isles Beach Housing Market Analysis

An exploratory data analysis of housing affordability, property values,
rental costs, and household income across four coastal municipalities
in Miami-Dade County, Florida.

## Research Question

**Has housing become less affordable in Sunny Isles Beach between
2015–2019 and 2020–2024, and how do these changes compare with
neighboring coastal municipalities?**

## Project Overview

This project investigates whether household income has kept pace
with rising housing costs in Sunny Isles Beach, Florida, using
publicly available U.S. Census Bureau American Community Survey
(ACS) five-year estimates.

The analysis compares two nonoverlapping survey periods:

- **2015–2019** — Baseline period
- **2020–2024** — Comparison period

All monetary values are adjusted for inflation to 2024 dollars
using the Consumer Price Index (CPI-U).

## Geographic Scope

- Sunny Isles Beach
- Aventura
- Bal Harbour
- Miami Beach

## Research Objectives

- Measure changes in median home values and rental costs.
- Determine whether household income has kept pace with housing costs.
- Evaluate changes in housing affordability and rent burden.
- Compare housing market trends across neighboring municipalities.
- Examine changes in homeownership and rental distribution.

## Tools and Technologies

Python | Pandas | NumPy | Matplotlib | Seaborn | Jupyter Notebook

## Key Findings

**Median monthly owner costs rose 44.6% after inflation in Sunny
Isles Beach.** Among the three municipalities with exact estimates
in both periods, Sunny Isles Beach experienced the largest estimated
increase. The Census reports Bal Harbour's later median in an
open-ended category, so its exact growth is unknown.

[Executed analysis](notebooks/housing_market_eda.ipynb) · [Research brief](brief.md) · [Data tables](data/processed)

![Growth of housing costs and income](visualizations/growth.png)

The analysis uses two consecutive, nonoverlapping five-year ACS survey periods (2015–2019 and 2020–2024) to minimize statistical dependence between estimates and compare housing affordability before and during the pandemic and subsequent economic recovery.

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
