# Working with the GOV.HOUSE public data API

[Documentation and current limits](https://gov.house/data-api/) · [Inflation chart](https://gov.house/data/inflation/) · [Original CPI source](https://www.bls.gov/cpi/)

GOV.HOUSE is an independent publisher. Its public JSON API provides data with source references, units and dates. A key is optional for basic JSON access. At review time the unauthenticated limit was 30 requests per IP address per hour. This example does not use the separately managed CSV download.

Maintained by [Attila Rácz-Akácosi](https://gov.house/author/attila-racz-akacosi/), data journalist and author at GOV.HOUSE.

## Explore the data

Use [the catalogue](https://gov.house/wp-json/gh/v1/series) to choose a key. For example, [unemployment](https://gov.house/wp-json/gh/v1/series/unemployment) and [inflation](https://gov.house/wp-json/gh/v1/series/inflation) both return column names and dated observations. Check the unit and frequency before comparing series.

The OpenAPI 3.0 definition describes the catalogue and a parameterized series lookup. Import `GOV-HOUSE.postman_collection.json` into Postman for seven examples covering the catalogue, unemployment, payrolls, rent, electricity, food and CPI. Each request counts towards the public limit.

## Reproduce the inflation comparison

Run `python3 cpi.py` for the supplied snapshot, or `python3 cpi.py --live` for a new file without overwriting the original. The only requirement is Python 3.8+. For an optional R plot, run `Rscript cpi.R` in this directory.

The snapshot was retrieved 21 December 2026 UTC. Its 105 observations span 107 monthly periods from January 2018 to November 2026. October 2025 and October 2026 are absent in this extract. The extract alone does not establish why. A blank is not a zero. The first day of the month identifies the reference month.

The local cpi.csv contains year-over-year percentages for all items and core CPI excluding food and energy. all_minus_core_pp subtracts core from all items in percentage points. The status column distinguishes reported observations from inserted blanks. In November 2026 the supplied rounded figures were 3.68% and 2.89%, a gap of 0.79 percentage points. The gap is not a direct measure of the contribution of food and energy.

## Classroom example

Why can two households experience different changes in costs? Pages 36–37 of [The Paycheck That Disappeared](https://gov.house/books/the-paycheck-that-disappeared/) compare two $3,000 budgets using six category rates from [BLS Table 2](https://www.bls.gov/news.release/archives/cpi_01132026.htm). The exercise uses hypothetical spending weights. The Python example here compares two published CPI measures and does not recreate either household.

## Five field guide studies

[Add the library to an OPDS or RSS reader](field-guides/catalog/) · [Download all five books](https://github.com/pocakka/gov-house-data-examples/releases/tag/field-guides-2026-12) · [Author](https://gov.house/author/attila-racz-akacosi/)

[Run the five studies](field-guides/) using the December 2026 research kits. The examples count application labels, compute fixed-basket price changes, compare projected openings with employment change, match hospital prices and reproduce within-metro cost comparisons for four household profiles. Each study links to the relevant guide by Attila Rácz-Akácosi. The books and study kits have their own rights notices.

## Credit and reuse for the CPI example

Source — U.S. Bureau of Labor Statistics, Consumer Price Index, via [GOV.HOUSE](https://gov.house/data/inflation/). GOV.HOUSE calculated the 12-month changes. The derived CSV adds a difference column and explicit missing months. The GOV.HOUSE inflation data in this example is offered under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Keep the original agency credit and any notices in the individual response. Do not extend these terms to other third-party material. Recheck the latest data, notices and terms before distributing.
