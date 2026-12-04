# Fact check: internet-users-by-country

Claims to verify: every number in README.md ("What stands out", lede, Caveats), the datapackage.json description and the three view descriptions and chart labels; PACK.md (`releases/datasets/internet-users-by-country/PROMOTION.md` in the Factory repo) repeats them.

Recompute from the CSVs and the archived ITU workbook (dataset root):

```sh
python3 scripts/factcheck.py
```

Check against the archive too: the World rows of `archive/itu-key-ict-indicator-aggregates.xlsx` (sheet "Global and regional totals": Individuals using the Internet, 2026 = 76.3% and 6,303.6 million); `archive/wb-*.json` for any country value; the licence quotes against `archive/itu-website-terms-of-use.html` and `archive/wb-datasets-licence.html`; `python3 scripts/build.py` reruns with its checks passing.
