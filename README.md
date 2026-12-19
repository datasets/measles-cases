Measles surged in the Americas in 2025. Mexico reported 6,600 cases and Canada 5,100, against 7 and 147 in 2024, and the region's total rose from 165 to 12,400, the most since 2019, without counting the United States, for which WHO has no figure for 2024 or 2025. Worldwide, countries reported 412,000 measles cases in 2025, about 90% fewer than the 3.9 million of 1980. This dataset has the measles and rubella cases each country reported to the World Health Organization every year since 1974, with world and WHO-region totals since 1980.

## What stands out

- **Two recent surges.** World reported cases fell to 132,000 in 2016, then jumped to 874,000 in 2019 and, after a pandemic low of 123,000 in 2021, to 669,000 in 2023; it has stayed above 400,000 since.
- **The Democratic Republic of the Congo reports the most,** 109,000 cases in 2024 and 89,000 in 2025. In 2025 it was followed by Indonesia (37,000) and Yemen (32,000).
- **Europe's 2024 wave eased.** The WHO European region reported 151,000 cases in 2024, led by Kazakhstan (28,000) and Romania (26,000), and 39,000 in 2025, led by Kyrgyzstan (9,000).

## Data

- `data/measles-rubella-cases-by-country.csv`: one row per country or territory per year (214 of them), with reported measles and rubella cases.
- `data/measles-rubella-cases-by-region.csv`: the world and the six WHO regions, one row per year from 1980 (rubella from 1997).

## Caveats

- **These are reported cases,** not estimates of all infections. Many cases are never reported, most where surveillance is weak, so countries and years are not strictly comparable.
- **A blank or missing year means no report,** not zero cases; 22 countries and territories, including the United States, have no 2025 figure.
- **The latest year is provisional;** WHO revises figures each year.
- **A few territories (such as Hong Kong and Kosovo) have no WHO region** in this data.
- **The United States series is unreliable here:** besides the missing years (2019, 2022, 2024 and 2025), WHO's US figures from 2019 on look shifted by one year against CDC counts (1,275 under 2020, when CDC counted about 1,270 cases in 2019). For the US use [US Measles Cases](https://datahub.io/core/us-measles-cases).

## Source and licence

World Health Organization, Global Health Observatory, [measles](https://ghoapi.azureedge.net/api/WHS3_62) and [rubella](https://ghoapi.azureedge.net/api/WHS3_57) reported cases, retrieved 19 December 2026 and archived in `archive/`.

WHO's [datasets terms and conditions](https://www.who.int/about/policies/publishing/data-policy/terms-and-conditions) allow the data to be used, copied and redistributed royalty-free for public-health purposes, with credit to WHO and the countries that provided the data, only minimal alteration, and no commercial promotion or implied WHO endorsement. Selling or transferring the data, and changes beyond minimal ones, need WHO's written permission. This is not an open licence; the data are hosted here for public-health use under those terms. Credit: World Health Organization and the reporting countries, Global Health Observatory, measles and rubella reported cases, retrieved 19 December 2026.

Changes made here: reshaped to one row per country per year with measles and rubella side by side, added country names from WHO's country list, and dropped the World Bank income-group totals.

## Upkeep

Living: updated monthly. WHO revises these figures about once a year (mid-year); a GitHub Actions workflow re-downloads them each month, rebuilds `data/`, checks it with the DataPressr data gate and commits any change.
