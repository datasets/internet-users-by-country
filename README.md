About three in four people in the world used the internet in 2026 (76%, an ITU estimate), up from one in six in 2005, and the world held 114 mobile-cellular subscriptions per 100 people but only 21 fixed broadband subscriptions. This dataset has the internet, mobile and fixed broadband figures for 214 countries and territories from 2000, and world, regional and income-group totals from 2005, all from the International Telecommunication Union (ITU).

## What stands out

- **The internet went from one in six people to three in four in 21 years.** The world share was 15.7% in 2005, 53.9% in 2019, 60.3% in 2020 and 76.3% in 2026. Derived from ITU's own count of 6.3 billion users and the 76.3% share, the world had about 8.3 billion people and about 2 billion of them offline in 2026.
- **The gap between rich and poor countries is narrowing in ratio but not in points.** In high-income countries 52.9% used the internet in 2005 and 93.2% in 2026. In low-income countries it was 0.9% and 32.3%. The gap went from 52 to 61 points, and low-income countries in 2026 are still behind where high-income countries were in 2005.
- **Mobile broadband overtook fixed broadband by far.** Worldwide, active mobile-broadband subscriptions went from 4 per 100 people in 2007 to 105 in 2026; fixed broadband went from 3.4 per 100 in 2005 to 21. Mobile-cellular subscriptions of any kind were 33.9 per 100 in 2005 and 113.9 in 2026.
- **Most countries are above 50%, and a few are at the ceiling.** Of 182 countries with a 2024 value, 55 had 90% or more (Bahrain, Saudi Arabia and the United Arab Emirates at 100%), 38 had under 50% and 13 under 25% (lowest: Burundi 8.6%, Uganda 8.9%, Chad 12.6%, Central African Republic 13.8%).
- **Mobile subscriptions exceed the population in most countries; fixed broadband is scarce.** In 2022, 138 of 209 countries had more than 100 mobile subscriptions per 100 people, and 40 of 206 had fewer than 1 fixed broadband subscription per 100.

## Data

Three tables. Blank means ITU has no value for that country and year.

`data/adoption-by-country.csv`: one row per country and year, 2000 to 2025 (5,165 rows, 214 countries and territories). Columns: `iso3`, `country`, `region` and `income_group` (World Bank's list and current classification), `year`, `internet_users_pct` (percent of the population), `mobile_subscriptions_per_100` and `fixed_broadband_per_100` (subscriptions per 100 people; mobile can exceed 100). Coverage thins in the latest years: 182 countries have an internet value for 2024, 151 have mobile values and 151 have fixed broadband values (146 have both), and 2025 has internet values for only 10 countries.

`data/latest.csv`: one row per country with the latest value of each indicator and the year it is from (the years differ by indicator and country).

`data/world-and-regions.csv`: ITU's own world, region (Africa, Americas, Arab States, Asia-Pacific, CIS, Europe), income-group and special-group (least developed, landlocked developing, small island developing states) totals, 2005 to 2026, with the four indicators, including `mobile_broadband_per_100` (active mobile-broadband subscriptions per 100 inhabitants, from 2007). Areas overlap across types.

## Caveats

- **Definitions.** An internet user has used the internet from any location in the last three months, on any device (World Bank's note on the ITU indicator). A mobile-cellular subscription is a public mobile telephone service with voice, counting postpaid subscriptions and prepaid accounts used in the last three months, and excluding data-only cards and modems. Fixed broadband is a fixed subscription at 256 kbit/s or faster, residential or organisational, and excludes mobile networks. Countries report to ITU on national definitions, and ITU estimates missing years.
- **Subscriptions are not people.** One person can hold several mobile subscriptions, so values above 100 per 100 are normal; Hong Kong, Macao and Fiji have shown above 250. Fixed broadband counts subscriptions, including organisations, not households.
- **A few values look wrong at source.** Fiji's mobile subscriptions jump from 112 per 100 in 2022 to 361 in 2023 and 574 in 2024. We publish ITU's numbers as given; check national statistics before quoting these.
- **Recent years are revised.** ITU re-issues the whole series each year. The country values here are the World Bank's copy (updated 11 November 2026); ITU's own SDG workbook of the previous release differs from them by more than 2 points in 185 of 4,644 internet country-years; the later release is the likely reason, but the files do not say. The 2026 world and regional values are ITU estimates and the most likely to change.
- **Country tables come from the World Bank's republication.** ITU's own country-level subscription data sits only behind its DataHub (datahub.itu.int), which answered HTTP 403 to our scripted requests on 2026-12-04, so the country tables come from the World Bank's World Development Indicators, which carry ITU's World Telecommunication/ICT Indicators database. The world and regional table is ITU's own file.
- **Mobile broadband for countries is not available** from either route; the world and regional table has it.

## Source and licence

Original producer: International Telecommunication Union (ITU), World Telecommunication/ICT Indicators database (ITU DataHub). Retrieved 2026-12-04 from:

- ITU, "Key ICT indicator aggregates" workbook, version November 2026, for Facts and Figures 2026, https://www.itu.int/en/ITU-D/Statistics/Pages/facts/default.aspx: `world-and-regions.csv`.
- World Bank, World Development Indicators API (indicators IT.NET.USER.ZS, IT.CEL.SETS.P2 and IT.NET.BBND.P2, source organisation "World Telecommunication/ICT Indicators Database, International Telecommunication Union (ITU)"), https://api.worldbank.org/v2: `adoption-by-country.csv` and `latest.csv`.
- ITU, SDG indicator 17.8.1 workbook (2025 release), used only to cross-check the internet series.

Terms, ITU Website Terms of Use, https://www.itu.int/en/about/Pages/terms-of-use.aspx, quoted verbatim: "Unless expressly stated otherwise (for example, in the case of ITU publications which may be governed by specific licensing terms), ITU grants you permission to download, copy and use content for personal, educational, or non-commercial purposes provided that you acknowledge the source and maintain all copyright and other proprietary notices. You may not modify, reproduce, distribute, sell, transmit, create derivative works or use the content for any commercial purpose without obtaining prior written permission from ITU." ITU's data are therefore not openly licensed: reuse for personal, educational or non-commercial purposes with acknowledgement is granted, other uses need ITU's written permission. These terms apply to `world-and-regions.csv`, which is ITU's own file, and also to the underlying ITU data in the World Bank tables.

World Bank terms, https://datacatalog.worldbank.org/public-licenses: "The World Bank Group makes data publicly available according to open data standards and licenses datasets under the Creative Commons Attribution 4.0 International license (CC-BY 4.0)." That page also says many datasets carry other licences. It does not say under which licence the World Bank republishes ITU's series, and ITU states none for them, so the stricter ITU terms are the safe reading for all three tables.

Please cite: International Telecommunication Union, World Telecommunication/ICT Indicators Database (ITU DataHub), via ITU Key ICT indicator aggregates, November 2026, and the World Bank, World Development Indicators (IT.NET.USER.ZS, IT.CEL.SETS.P2, IT.NET.BBND.P2). Changes made: country files reduced to 2000 onwards and joined into one table, region and income group added, aggregates reshaped to long form. This is not an ITU or World Bank product and is not endorsed by them.

## Upkeep

Living, updated annually when ITU publishes its November workbook. A monthly job (`.github/workflows/update.yml`) refetches the ITU workbook and the World Bank series and rebuilds the CSVs, committing only when the data change. A new final year in the world table also opens an issue, because this README and the view texts quote specific figures. `scripts/fetch.mjs` and `python3 scripts/build.py` rebuild everything (the build needs `openpyxl`); the build stops if values fall outside their ranges or the World Bank internet series disagrees with ITU's workbook for more than 8% of country-years. `scripts/factcheck.py` recomputes every number quoted here.
