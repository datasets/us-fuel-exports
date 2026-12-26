#!/usr/bin/env python3
"""US exports of crude oil, propane, diesel, gasoline and other fuels, by month since 1981, from the US Energy Information
Administration (EIA).

pip install xlrd==2.0.1
python3 scripts/build.py            fetch, save in archive/, build data/
python3 scripts/build.py --offline  rebuild from archive/
Then python3 scripts/guard.py ... (see .github/workflows/update.yml) compares with the published version.
"""
import csv, datetime, gzip, re, sys, time, urllib.request
from pathlib import Path
import xlrd
ROOT = Path(__file__).resolve().parent.parent
URL = "https://www.eia.gov/dnav/pet/xls/PET_MOVE_EXP_DC_NUS-Z00_MBBLPD_M.xls"
RAW = ROOT / "archive" / "pet_move_exp_dc_nus-z00_mbblpd_m.xls.gz"
live = "--offline" not in sys.argv
if live:
    for i in range(5):
        try: raw = urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": "DataHub (+https://datahub.io)"}), timeout=180).read(); break
        except OSError:
            if i == 4: raise
            time.sleep(15 * (i + 1))
    xlrd.open_workbook(file_contents=raw).sheet_by_name("Data 1"); RAW.write_bytes(gzip.compress(raw, 9, mtime=0))
book = xlrd.open_workbook(file_contents=gzip.decompress(RAW.read_bytes())); s = book.sheet_by_name("Data 1")
stamp = [xlrd.xldate_as_datetime(s.cell_value(r, 0), book.datemode).strftime("%Y-%m-01") for r in range(3, s.nrows)]; V = {}
for c in range(1, s.ncols):
    name = re.sub(r"\s+", " ", str(s.cell_value(2, c))).strip(); assert name.endswith("(Thousand Barrels per Day)"), ("unit changed", name)
    name = name[:-len("(Thousand Barrels per Day)")].strip(); assert name not in V, ("series twice", name)
    V[name] = {m: s.cell_value(r + 3, c) for r, m in enumerate(stamp) if s.cell_type(r + 3, c) == xlrd.XL_CELL_NUMBER}
num = lambda m: int(m[:4]) * 12 + int(m[5:7])
START = "1981-01-01"
# column: (the source's name after "U.S. Exports of", first month)
COLS = {"total": ("Crude Oil and Petroleum Products", START), "crude_oil": ("Crude Oil", START), "gas_liquids": ("Hydrocarbon Gas Liquids", START), "diesel": ("Distillate Fuel Oil", START), "gasoline": ("Finished Motor Gasoline", START), "jet_fuel": ("Kerosene-Type Jet Fuel", START), "petroleum_coke": ("Petroleum Coke", START), "residual_fuel_oil": ("Residual Fuel Oil", START),
        "propane": ("Propane", "2004-01-01"), "ethane": ("Ethane", "2014-01-01")}
P = {c: V["U.S. Exports of " + n] for c, (n, _) in COLS.items()}
months = [m for m in stamp if m >= START]; assert months[0] == START and len(months) >= 549 and all(num(b) - num(a) == 1 for a, b in zip(months, months[1:])), ("a month missing", len(months))
if live: assert (datetime.date.today() - datetime.date.fromisoformat(months[-1])).days <= 150, ("source has stopped", months[-1])
rows = []
for i, m in enumerate(months):
    v = {c: P[c].get(m) for c in COLS}
    for c, (_, start) in COLS.items(): assert v[c] is not None and 0 <= v[c] < 25000 or m < start or (v[c] is None and c in ("jet_fuel", "gasoline", "ethane")), ("missing or implausible", c, m, v[c])
    if m < COLS["ethane"][1]: v["ethane"] = None
    other = v["total"] - sum(v[c] or 0 for c in ("crude_oil", "gas_liquids", "diesel", "gasoline", "jet_fuel", "petroleum_coke", "residual_fuel_oil"))
    assert other >= -5 and v["total"] > v["crude_oil"] and (v["propane"] or 0) + (v["ethane"] or 0) <= v["gas_liquids"] + 5, ("parts do not fit the total", m, v)
    v["other"] = max(0, other); v["all_except_crude"] = v["total"] - v["crude_oil"]
    year = lambda f: f"{sum(f(x) for x in months[i - 11:i + 1]) / 12:.0f}" if i >= 11 else ""
    rows.append({"month": m, **{c: "" if x is None else f"{x:.0f}" for c, x in v.items()}, "all_except_crude_12_month_average": year(lambda x: P["total"][x] - P["crude_oil"][x]), "crude_oil_12_month_average": year(lambda x: P["crude_oil"][x])})
with open(ROOT / "data" / "monthly.csv", "w", newline="") as h: w = csv.DictWriter(h, list(rows[0]), lineterminator="\n"); w.writeheader(); w.writerows(rows)
print(len(rows), "months to", rows[-1])
