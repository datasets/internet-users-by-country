#!/usr/bin/env python3
"""Recomputes every number quoted in README.md, the datapackage description and view texts. Run from the dataset root."""
import csv, json, openpyxl
f = lambda x: float(x) if x != "" else None
C = list(csv.DictReader(open("data/adoption-by-country.csv")))
L = list(csv.DictReader(open("data/latest.csv")))
W = {(r["area"], int(r["year"])): r for r in csv.DictReader(open("data/world-and-regions.csv"))}
w = lambda a, y, c: f(W[(a, y)][c])
out = {}
out["world_internet"] = {y: w("World", y, "internet_users_pct") for y in (2005, 2019, 2020, 2024, 2025, 2026)}
out["income_internet"] = {a: {y: w(a, y, "internet_users_pct") for y in (2005, 2024, 2026)} for a in ("Low-income", "Lower-middle-income", "Upper-middle-income", "High-income")}
out["gap_points"] = {y: round(w("High-income", y, "internet_users_pct") - w("Low-income", y, "internet_users_pct"), 1) for y in (2005, 2026)}
out["world_mobile_cellular"] = {y: w("World", y, "mobile_subscriptions_per_100") for y in (2005, 2026)}
out["world_mobile_broadband"] = {y: w("World", y, "mobile_broadband_per_100") for y in (2007, 2012, 2020, 2026)}
out["world_fixed_broadband"] = {y: w("World", y, "fixed_broadband_per_100") for y in (2005, 2026)}
# offline people, from ITU's own millions and per-cent (archived workbook)
ws = list(openpyxl.load_workbook("archive/itu-key-ict-indicator-aggregates.xlsx", read_only=True, data_only=True)["Global and regional totals"])
hdr = [c.value for c in ws[3]]
i = [r for r, row in enumerate(ws) if row[0].value == "Individuals using the Internet"][0]
world = [c.value for c in ws[i + 2]]
assert world[0] == "World"
col_m, col_p = hdr.index(2026), len(hdr) - 1 - hdr[::-1].index(2026)
users_m, pct = world[col_m], world[col_p]
pop = users_m / (pct / 100)
out["offline_2026"] = {"users_millions": users_m, "pct": pct, "implied_population_millions": round(pop), "offline_millions": round(pop - users_m)}
# countries
d24 = [r for r in C if r["year"] == "2024" and r["internet_users_pct"]]
out["countries_2024_internet"] = {"n": len(d24), "ge90": sum(f(r["internet_users_pct"]) >= 90 for r in d24), "lt25": sum(f(r["internet_users_pct"]) < 25 for r in d24), "lt50": sum(f(r["internet_users_pct"]) < 50 for r in d24),
    "lowest": sorted((round(f(r["internet_users_pct"]), 1), r["country"]) for r in d24)[:4], "at_100": [r["country"] for r in d24 if f(r["internet_users_pct"]) >= 99.95]}
for yr in ("2022",):
    m = [r for r in C if r["year"] == yr and r["mobile_subscriptions_per_100"]]
    b = [r for r in C if r["year"] == yr and r["fixed_broadband_per_100"]]
    out[f"countries_{yr}"] = {"mobile_n": len(m), "mobile_gt100": sum(f(r["mobile_subscriptions_per_100"]) > 100 for r in m), "fixed_n": len(b), "fixed_lt1": sum(f(r["fixed_broadband_per_100"]) < 1 for r in b)}
out["india_nigeria"] = {r["iso3"] + r["year"]: [r["internet_users_pct"], r["mobile_subscriptions_per_100"], r["fixed_broadband_per_100"]] for r in C if r["iso3"] in ("IND", "NGA") and r["year"] in ("2005", "2024")}
out["fiji_mobile"] = [(r["year"], r["mobile_subscriptions_per_100"]) for r in C if r["iso3"] == "FJI" and r["year"] >= "2021"]
out["mobile_gt250"] = sorted({r["country"] for r in C if r["mobile_subscriptions_per_100"] and f(r["mobile_subscriptions_per_100"]) > 250})
out["rows"] = {"adoption-by-country": len(C), "latest": len(L), "world-and-regions": len(W), "countries": len({r["iso3"] for r in C})}
cov = lambda k, y: sum(1 for r in C if r["year"] == str(y) and r[k])
out["coverage"] = {y: [cov("internet_users_pct", y), cov("mobile_subscriptions_per_100", y), cov("fixed_broadband_per_100", y)] for y in (2000, 2010, 2022, 2023, 2024, 2025)}
out["latest_year_counts"] = {k: sorted({r[k] for r in L if r[k]})[-3:] for k in ("internet_users_year", "mobile_subscriptions_year", "fixed_broadband_year")}
print(json.dumps(out, indent=1, default=str))
