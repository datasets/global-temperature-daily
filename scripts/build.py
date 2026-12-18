"""Build data/daily.csv and data/annual.csv from Copernicus Climate Pulse's ERA5 series in archive/."""
import csv, os
from collections import defaultdict

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
A, D = os.path.join(ROOT, "archive"), os.path.join(ROOT, "data")

lines = [l for l in open(os.path.join(A, "era5_daily_series_2t_global.csv")) if not l.startswith("#")]
src = list(csv.DictReader(lines))
assert list(src[0].keys()) == ["date", "2t", "clim_91-20", "ano_91-20", "status"], src[0].keys()
daily = [[r["date"], r["2t"], r["clim_91-20"], r["ano_91-20"], "true" if r["status"].strip().upper() == "PRELIMINARY" else "false"] for r in src]
with open(os.path.join(D, "daily.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["date", "temperature", "climatology_1991_2020", "anomaly_1991_2020", "preliminary"])
    w.writerows(daily)

by_year = defaultdict(list)
for r in src:
    by_year[int(r["date"][:4])].append((float(r["2t"]), float(r["ano_91-20"])))
last = src[-1]["date"]
with open(os.path.join(D, "annual.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["year", "temperature", "anomaly_1991_2020", "days", "complete_year"])
    for y, v in sorted(by_year.items()):
        days_in_year = 366 if y % 4 == 0 and (y % 100 or y % 400 == 0) else 365
        complete = len(v) == days_in_year
        w.writerow([y, f"{sum(t for t, _ in v) / len(v):.3f}", f"{sum(a for _, a in v) / len(v):.3f}", len(v), "true" if complete else "false"])
print(len(daily), daily[0][0], last)
