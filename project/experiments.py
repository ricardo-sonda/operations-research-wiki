"""Run every experiment in the report (HiGHS). Writes results/*.csv. Needs highspy."""
import csv
import datetime as dt
import os

import prepare_data as P
from solve import read_dat, solve

BASE = dt.date(2019, 1, 9)
MIN_OBSERVED = 70       # a night counts if at least 70 of the 74 stations have a 02:00 reading


def as_model(inst):
    st = inst["stations"]
    return dict({k: inst[k] for k in ("n", "Q", "T", "sigma", "w", "d", "t")},
                b=[s["bikes"] for s in st], c=[s["docks"] for s in st], g=[s["target"] for s in st])


def save(name, rows):
    with open(os.path.join(P.OUT, name), "w", newline="", encoding="utf-8") as f:
        wr = csv.DictWriter(f, rows[0].keys())
        wr.writeheader()
        wr.writerows(rows)
    print("\n" + name)
    for r in rows:
        print("  ", *r.values())


def row(label, D, R):
    surplus = sum(max(b - g, 0) for b, g in zip(D["b"], D["g"]))
    deficit = sum(max(g - b, 0) for b, g in zip(D["b"], D["g"]))
    return dict(case=label, status=R["status"], before=R["before"], floor=abs(surplus - deficit), after=R["missed"],
                moved=sum(v for v in R["move"].values() if v > 0), km=round(R["km"], 1),
                minutes=round(R["minutes"]), stops=len(R["route"]), seconds=round(R["sec"], 1))


readings, info = P.load()
target = P.targets(readings, info)
inst = P.build(readings, target, BASE, 10)
D = as_model(inst)

rows = [row("base", D, solve(D))]
for key, values in (("Q", (5, 11, 15)), ("T", (120, 150, 180, 210, 300)), ("w", (0.5, 1, 2))):
    for v in values:
        E = dict(D, **{key: v})
        rows.append(row(f"{key}={v}", E, solve(E)))
save("sensitivity.csv", rows)

front, limit = [], None
while True:
    R = solve(D, km_max=limit)
    front.append(dict(km=round(R["km"], 2), missed=R["missed"], stops=len(R["route"]), status=R["status"]))
    if R["km"] == 0:
        break
    limit = round(R["km"], 2) - 0.01
save("tradeoff.csv", front)

rows = []
for night in P.weekdays():
    I = P.build(readings, target, night, 10)
    if I["observed"] >= MIN_OBSERVED:
        E = as_model(I)
        rows.append(dict(row(str(night), E, solve(E)), observed=I["observed"], network_missed=I["network_missed"]))
save("nights.csv", rows)

rows = []
for n in (12, 14, 16):
    E = as_model(P.build(readings, target, BASE, n))
    rows.append(row(f"n={n}", E, solve(E, time_limit=120)))
save("size.csv", rows)
