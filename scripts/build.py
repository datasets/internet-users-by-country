#!/usr/bin/env python3
"""Builds data/*.csv from the files in archive/ (fetched by scripts/fetch.mjs). Fails if a check breaks.

Needs openpyxl (pip install openpyxl). Run from the dataset root: python3 scripts/build.py

Country series (WB WDI republication of ITU's World Telecommunication/ICT Indicators database):
  IT.NET.USER.ZS  individuals using the internet (% of population)
  IT.CEL.SETS.P2  mobile-cellular subscriptions per 100 people
  IT.NET.BBND.P2  fixed broadband subscriptions per 100 people
ITU's own SDG 17.8.1 workbook (internet users, to the 2025 SDG release) supplies the data basis (national data or ITU
estimate) and a cross-check of the internet series. ITU's own Key ICT indicator aggregates workbook supplies the world,
region and income-group table.
"""
import csv, json, sys
import openpyxl

fail = []
def jload(name): return json.load(open(f"archive/{name}", encoding="utf8"))
def rows(name, sheet):
    return list(openpyxl.load_workbook(f"archive/{name}", read_only=True, data_only=True)[sheet].iter_rows(values_only=True))

# ---- countries: World Bank metadata (ISO3, name, region, income group); aggregates excluded
wbc = jload("wb-countries.json")[1]
country = {c["id"]: c for c in wbc if c["region"]["value"] != "Aggregates"}

# ---- UN M49 -> ISO3 from the ITU SDG 9.c.1 workbook
m49 = {}
for r in rows("itu-sdg-9.c.1-mobile-coverage.xlsx", "Data")[1:]:
    if r[13] and r[13] != "NULL": m49[r[3]] = r[13]

# ---- ITU SDG 17.8.1: internet users, both sexes, with nature of the value
sdg = {}   # (iso3, year) -> (value, basis)
unmapped = set()
for r in rows("itu-sdg-17.8.1-internet-users.xlsx", "Data")[1:]:
    if r[11] != "BOTHSEX" or r[6] is None: continue
    iso = m49.get(r[3])
    if not iso:
        if "(M49" not in str(r[4]) and r[4] not in ("World", "Africa", "Americas", "Asia", "Latin America and the Caribbean (MDG=M49)") and not str(r[4]).startswith(("Least", "Landlocked", "Small Island", "Sub-Saharan")):
            unmapped.add(r[4])
        continue
    if r[10] not in ("C", "E"): fail.append(f"ITU nature {r[10]}")
    if (iso, r[5]) in sdg: continue  # TWN is listed twice by ITU; first row kept (not in WB country list anyway)
    sdg[(iso, r[5])] = (float(r[6]), "country data" if r[10] == "C" else "ITU estimate")
if unmapped - {"South-eastern Asia (MDG=M49)", "Southern Asia (MDG=M49)"}: fail.append(f"ITU SDG areas with no ISO3: {sorted(unmapped)}")

# ---- World Bank series
def wb(name):
    d = jload(name); out = {}
    for x in d["data"]:
        if x["value"] is None or x["iso3"] not in country: continue
        k = (x["iso3"], x["year"])
        if k in out: fail.append(f"duplicate WB {name} {k}")
        out[k] = float(x["value"])
    return d, out
d_int, internet = wb("wb-internet-users-pct.json")
d_mob, mobile = wb("wb-mobile-cellular-subscriptions-per-100.json")
d_bb, fixed = wb("wb-fixed-broadband-subscriptions-per-100.json")

# ---- checks
for name, s, lo, hi in [("internet", internet, 0, 100), ("mobile", mobile, 0, 600), ("fixed", fixed, 0, 100)]:
    for k, v in s.items():
        if not (lo <= v <= hi): fail.append(f"{name} out of range {k} {v}")
# cross-check: WB's internet values against ITU's own workbook where both exist
diffs = [(k, internet[k], sdg[k][0]) for k in sdg if k in internet and abs(internet[k] - sdg[k][0]) > 2]
both = sum(1 for k in sdg if k in internet)
print(f"internet cross-check: {both} country-years in both ITU's SDG workbook (2025 release) and WB (ITU DataHub, {d_int['lastupdated']}); {len(diffs)} differ by more than 2 points (WB carries ITU's later revisions)")
if len(diffs) > 0.08 * both: fail.append(f"{len(diffs)} of {both} internet values differ by more than 2 points: {diffs[:5]}")

years = sorted({k[1] for s in (internet, mobile, fixed) for k in s})
y0, y1 = min(years), max(years)
if y0 != 2000: fail.append(f"first year {y0}")
out = []
for (iso, y) in sorted({k for s in (internet, mobile, fixed) for k in s}, key=lambda k: (country[k[0]]["name"], k[1])):
    c = country[iso]
    f = lambda s: ("%g" % s[(iso, y)]) if (iso, y) in s else ""
    out.append([iso, c["name"], c["region"]["value"].strip(), c["incomeLevel"]["value"], y, f(internet), f(mobile), f(fixed)])
with open("data/adoption-by-country.csv", "w", newline="", encoding="utf8") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["iso3", "country", "region", "income_group", "year", "internet_users_pct", "mobile_subscriptions_per_100", "fixed_broadband_per_100"])
    w.writerows(out)

# latest: one row per country, latest value of each indicator and its year
def latest(s, iso):
    ys = [y for (i, y) in s if i == iso]
    return (max(ys), s[(iso, max(ys))]) if ys else ("", "")
lat = []
for iso in sorted(country, key=lambda i: country[i]["name"]):
    li, lm, lf = latest(internet, iso), latest(mobile, iso), latest(fixed, iso)
    if li[0] == "" and lm[0] == "" and lf[0] == "": continue
    c = country[iso]
    g = lambda t: "%g" % t[1] if t[0] != "" else ""
    lat.append([iso, c["name"], c["region"]["value"].strip(), c["incomeLevel"]["value"], li[0], g(li), lm[0], g(lm), lf[0], g(lf)])
with open("data/latest.csv", "w", newline="", encoding="utf8") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["iso3", "country", "region", "income_group", "internet_users_year", "internet_users_pct", "mobile_subscriptions_year", "mobile_subscriptions_per_100", "fixed_broadband_year", "fixed_broadband_per_100"])
    w.writerows(lat)

# ---- ITU aggregates workbook: world, regions, income groups, special groups
ws = rows("itu-key-ict-indicator-aggregates.xlsx", "Global and regional totals")
hdr = ws[3]
yr_cols = {}   # per-100 block: year -> column index (second occurrence of the year header)
seen = {}
for i, v in enumerate(hdr):
    if isinstance(v, int):
        seen[v] = seen.get(v, 0) + 1
        if seen[v] == 2: yr_cols[v] = i
AGG_YEARS = sorted(yr_cols)
BLOCKS = {  # title in workbook -> column name
    "Individuals using the Internet": "internet_users_pct",
    "Mobile-cellular telephone subscriptions": "mobile_subscriptions_per_100",
    "Fixed-broadband subscriptions": "fixed_broadband_per_100",
    "Active mobile-broadband subscriptions": "mobile_broadband_per_100",
}
TYPE = {"World": "world", "Africa": "itu_region", "Americas": "itu_region", "Arab States": "itu_region", "Asia-Pacific": "itu_region",
        "CIS": "itu_region", "Europe": "itu_region", "Low-income": "income_group", "Lower-middle-income": "income_group",
        "Upper-middle-income": "income_group", "High-income": "income_group", "Least Developed Countries (LDCs)": "special_group",
        "Land Locked Developing Countries (LLDCs)": "special_group", "Small Island Developing States (SIDS)": "special_group"}
agg = {}   # (area, year) -> {col: value}
cur = None
for r in ws:
    t = r[0]
    if isinstance(t, str) and r[1] in ("Millions", "Exabytes*"):
        cur = BLOCKS.get(t.strip()); continue
    if cur and isinstance(t, str) and t.strip() in TYPE:
        for y, ci in yr_cols.items():
            v = r[ci]
            if isinstance(v, (int, float)): agg.setdefault((t.strip(), y), {})[cur] = v
areas = list(TYPE)
cols = list(BLOCKS.values())
with open("data/world-and-regions.csv", "w", newline="", encoding="utf8") as fh:
    w = csv.writer(fh, lineterminator="\n")
    w.writerow(["area", "area_type", "year"] + cols)
    for a in areas:
        for y in AGG_YEARS:
            d = agg.get((a, y))
            if d: w.writerow([a, TYPE[a], y] + [("%g" % d[c]) if c in d else "" for c in cols])
for a in areas:
    for c in cols:
        if not any((a, y) in agg and c in agg[(a, y)] for y in AGG_YEARS) and c != "mobile_broadband_per_100": fail.append(f"no {c} for {a}")
if ("World", AGG_YEARS[-1]) not in agg: fail.append("no world row for the last year")

if fail:
    print("\n".join(sorted(set(fail))[:30])); print(f"{len(fail)} build check failures"); sys.exit(1)
print(f"adoption-by-country.csv {len(out)} rows, {len({r[0] for r in out})} countries, years {y0}-{y1}; latest.csv {len(lat)} rows; world-and-regions.csv years {AGG_YEARS[0]}-{AGG_YEARS[-1]}")
