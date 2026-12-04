# Provenance

All files were fetched on 2026-12-04 by `scripts/fetch.mjs` with the User-Agent `datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)`. `archive/sources.json` lists the files of the latest fetch with sizes and SHA-256 hashes; each refresh replaces them. The table is the first release.

| File | URL | sha256 |
|---|---|---|
| `itu-facts-and-figures-page.html` | https://www.itu.int/en/ITU-D/Statistics/Pages/facts/default.aspx | `a93e96a27ed936514ca6490f5229161deb4745ea091824c0251d1a8709bced2f` |
| `itu-sdg-page.html` | https://www.itu.int/en/ITU-D/Statistics/Pages/SDGs-ITU-ICT-indicators.aspx | `823f14903b652b7f35ba99846b23bc1d2a58c5e2e61e84df0687613706d2c7b6` |
| `itu-key-ict-indicator-aggregates.xlsx` | https://www.itu.int/en/ITU-D/Statistics/Documents/facts/ITU_regional_global_Key_ICT_indicator_aggregates_Nov_2026.xlsx | `f9a4f91991981105f05f536873ca6b6519a19b3bf57a92ffc4061bdc1dc5e0c7` |
| `itu-sdg-17.8.1-internet-users.xlsx` | https://www.itu.int/en/ITU-D/Statistics/Documents/intlcoop/sdgs/2025%20SDG%2017.8.1_REV.xlsx | `1b3026d93a388b896f49a48b2cff272ff6c5fb77d3f75ebdd2edbbf29b9e0d7f` |
| `itu-sdg-9.c.1-mobile-coverage.xlsx` | https://www.itu.int/en/ITU-D/Statistics/Documents/intlcoop/sdgs/2025%20SDG%209.c.1.xlsx | `8598ccf5c9898befaff3203d8f153d99b55a2fd5613f758aa63cbd172373fa10` |
| `itu-website-terms-of-use.html` | https://www.itu.int/en/about/Pages/terms-of-use.aspx | `3e3d88e8a85342eb05db801e3825fa9bfc1b32d64ee4eac6e08440f514413611` |
| `wb-mobile-cellular-subscriptions-per-100.json` | https://api.worldbank.org/v2/country/all/indicator/IT.CEL.SETS.P2?format=json&per_page=1000&date=2000:2030 (all pages, reduced to iso3,id,country,year,value) | `417e29d5359cf8a647d2980e6276968a8717e745ddfeb5f9a0d74ddfeee45c59` |
| `wb-fixed-broadband-subscriptions-per-100.json` | https://api.worldbank.org/v2/country/all/indicator/IT.NET.BBND.P2?format=json&per_page=1000&date=2000:2030 (all pages, reduced to iso3,id,country,year,value) | `5d14d68a4463f3c95e45fea0a89e1c5ca98763e81ec88e783ccd2b92ff069421` |
| `wb-internet-users-pct.json` | https://api.worldbank.org/v2/country/all/indicator/IT.NET.USER.ZS?format=json&per_page=1000&date=2000:2030 (all pages, reduced to iso3,id,country,year,value) | `070859984f2859a246dd771f98a14dca33c7bb4a34e00560dd811038390ea641` |
| `wb-countries.json` | https://api.worldbank.org/v2/country?format=json&per_page=400 | `c9acf3932785191a649cbc04c3056af4cf64a236e5c3b49d49be25ddb0440bce` |
| `wb-datasets-licence.html` | https://datacatalog.worldbank.org/public-licenses | `f7106582fe705d8ea31c2bd7ef726636942b870104a88d882563b16bcece3910` |
| `wb-terms-of-use-for-datasets.html` | https://www.worldbank.org/en/about/legal/terms-of-use-for-datasets | `c534067add5e892b5f8a51a4f8a84a7d1f5d6ec51310e1ad3b26f8ec3410de19` |

## Why part of this comes from the World Bank, not ITU

The brief was to take ITU's own data first. What was tried on 2026-12-04, without any workaround:

- **ITU DataHub, https://datahub.itu.int/** (the home of the World Telecommunication/ICT Indicators database): on 2026-12-04 every request from this machine, with the house User-Agent and with none, to `/`, `/data/`, `/robots.txt`, `/api/`, `api.datahub.itu.int` answers HTTP 403 from CloudFront ("Request blocked"). It cannot be scripted from this server, and there is no keyless bulk export linked from ITU's statistics pages.
- **ITU's scriptable files**: (1) "Key ICT indicator aggregates", November 2026 (world, regions, income groups: internet use, mobile-cellular, fixed broadband, active mobile broadband, per 100 inhabitants, 2005 to 2026): used as `world-and-regions.csv`. (2) SDG workbooks, 2025 release: 17.8.1 gives internet users by country, 2000 to 2024, but values for 2024 exist for only 9 countries (the World Bank copy has 182 countries for 2024) and revisions since differ by more than 2 points for 185 of 4,644 country-years; 9.c.1 gives mobile network coverage, not subscriptions. ITU publishes no country-level mobile-cellular or fixed broadband subscription file that can be fetched.
- **World Bank WDI API**, which republishes ITU's database for IT.NET.USER.ZS, IT.CEL.SETS.P2 and IT.NET.BBND.P2 (all with `lastupdated` 2026-11-11 and source organisation "World Telecommunication/ICT Indicators Database, International Telecommunication Union (ITU)"): used for the three country series. Mobile broadband by country is not in the WDI.

The SDG 17.8.1 and 9.c.1 workbooks are kept in the archive only for the cross-check and the UN M49 to ISO 3 code list.

## Licence

**ITU**, ITU Website Terms of Use, https://www.itu.int/en/about/Pages/terms-of-use.aspx (archived copy above), section Intellectual Property Rights, quoted verbatim:

> Unless expressly stated otherwise, all intellectual property rights relating to the Website, including but not limited to text, photographs, videos, graphics, logos, and audio materials, remain vested in ITU. Unless expressly stated otherwise (for example, in the case of ITU publications which may be governed by specific licensing terms), ITU grants you permission to download, copy and use content for personal, educational, or non-commercial purposes provided that you acknowledge the source and maintain all copyright and other proprietary notices. You may not modify, reproduce, distribute, sell, transmit, create derivative works or use the content for any commercial purpose without obtaining prior written permission from ITU.

Not an open licence. Semi-closed terms are accepted for this publication (Rufus, 2026-12-04, raw/2026-12-04-closed-sources-ok.md in the Factory repo); the data are published with acknowledgement and the terms above.

**World Bank**, Data Catalog, Data Access and Licensing, https://datacatalog.worldbank.org/public-licenses (archived copy above):

> The World Bank Group makes data publicly available according to open data standards and licenses datasets under the Creative Commons Attribution 4.0 International license (CC-BY 4.0).

The page also says many datasets are under other licences. The World Bank's general Terms of Use for Datasets, https://www.worldbank.org/en/about/legal/terms-of-use-for-datasets, are archived too. Neither page says that third-party ITU data republished in WDI is released by ITU under CC BY, so the ITU terms are treated as the governing ones for all three tables.
