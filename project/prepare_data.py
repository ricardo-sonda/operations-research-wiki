"""Build the model's input from the open GIRA data (Zenodo, CC BY 4.0).

Usage:  python prepare_data.py                 base night (2019-01-09), 10 stations
        python prepare_data.py 2019-02-26 10   another night / number of stations

Reads  cml_gira/*december_2018|january_2019|february_2019.json.gz
Writes results/targets.csv          morning change and target of every station
       results/instance_<night>.json  stations, distances, times (read by solve.py)
       gira_<night>.dat               the same instance for CPLEX/OPL (gira.mod)
"""
import bisect
import collections
import csv
import datetime as dt
import glob
import gzip
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "results")
MONTHS = ("december_2018", "january_2019", "february_2019")  # the other files are empty
HOLIDAYS = {dt.date(2018, 12, 25), dt.date(2019, 1, 1)}
MAX_AGE_MIN = 45        # a reading is used for time t if it is at most this old (data: every 20 min)
MIN_DAYS = 10           # a station needs this many usable weekdays to get a target

# Model parameters (sources in SKELETON.md, section 5)
Q, T, SIGMA, W = 12, 240, 15, 0.01
SPEED_KMH, DETOUR = 30, 1.4
DEPOT = ("Depot (Cabo Ruivo)", 38.7640, -9.1050)   # ASSUMPTION: approximate point, check on a map


def load():
    """Readings per station number: sorted list of (time in s, bikes). Station info: name, docks, lat, lon."""
    readings, info = collections.defaultdict(dict), {}
    for month in MONTHS:
        path = glob.glob(os.path.join(HERE, "cml_gira", f"*{month}.json.gz"))[0]
        with gzip.open(path, "rt", encoding="utf-8") as f:
            for r in json.load(f):
                match = re.match(r"\s*(\d+)\s*-?\s*(.*)", r["desigcomercial"])
                if not match or r["estado"] != "active":
                    continue
                number = int(match[1])
                readings[number][r["entity_ts"] // 1000] = r["numbicicletas"]
                lon, lat = r["position"]["coordinates"]
                info[number] = dict(id=number, name=match[2].strip(), docks=r["numdocas"], lat=lat, lon=lon)
    return {k: sorted(v.items()) for k, v in readings.items()}, info


def bikes_at(series, day, hour):
    """Last reading at or before day, hour:00. Lisbon winter time = UTC, so no conversion is needed."""
    t = int(dt.datetime(day.year, day.month, day.day, hour, tzinfo=dt.timezone.utc).timestamp())
    i = bisect.bisect_right(series, (t, math.inf)) - 1
    if i < 0 or t - series[i][0] > MAX_AGE_MIN * 60:
        return None
    return series[i][1]


def weekdays():
    day = dt.date(2018, 12, 14)
    while day <= dt.date(2019, 2, 28):
        if day.weekday() < 5 and day not in HOLIDAYS:
            yield day
        day += dt.timedelta(days=1)


def targets(readings, info):
    """a = average change 06:00-10:00; target g = (docks - a) / 2, rounded (half up), kept in [0, docks]."""
    out = {}
    for k, series in readings.items():
        changes = []
        for day in weekdays():
            b6, b10 = bikes_at(series, day, 6), bikes_at(series, day, 10)
            if b6 is not None and b10 is not None:
                changes.append(b10 - b6)
        if len(changes) < MIN_DAYS:
            continue
        a = sum(changes) / len(changes)
        c = info[k]["docks"]
        out[k] = dict(info[k], days=len(changes), change=round(a, 2),
                      target=min(c, max(0, math.floor((c - a) / 2 + 0.5))))
    return out


def km(p, q):
    """Straight-line (haversine) distance times the detour factor."""
    la1, lo1, la2, lo2 = map(math.radians, (*p, *q))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return DETOUR * 2 * 6371 * math.asin(math.sqrt(h))


def build(readings, target, night, n):
    """The n/2 stations furthest below target and the n/2 furthest above it at 02:00."""
    rows = []
    for k, s in target.items():
        b = bikes_at(readings[k], night, 2)
        if b is not None:
            rows.append(dict(s, bikes=b, gap=b - s["target"]))
    rows.sort(key=lambda s: (s["gap"], s["id"]))
    chosen = rows[: n // 2] + rows[-(n - n // 2):]
    points = [DEPOT[1:]] + [(s["lat"], s["lon"]) for s in chosen]
    d = [[round(km(p, q), 2) for q in points] for p in points]
    t = [[round(x / SPEED_KMH * 60, 1) for x in row] for row in d]
    return dict(night=str(night), n=n, Q=Q, T=T, sigma=SIGMA, w=W, stations=chosen, d=d, t=t,
                observed=len(rows), network_missed=sum(abs(s["gap"]) for s in rows))


def write_dat(inst, path):
    st = inst["stations"]
    vec = lambda key: "[" + ", ".join(str(s[key]) for s in st) + "]"
    mat = lambda m: "[\n" + ",\n".join("  [" + ", ".join(map(str, r)) + "]" for r in m) + "\n]"
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"// GIRA, night of {inst['night']}, written by prepare_data.py. Index 0 = depot.\n")
        for i, s in enumerate(st, 1):
            f.write(f"// {i}: {s['id']} {s['name']}\n")
        f.write(f"n = {inst['n']};\nQ = {inst['Q']};\nT = {inst['T']};\nsigma = {inst['sigma']};\nw = {inst['w']};\n")
        f.write(f"b = {vec('bikes')};\nc = {vec('docks')};\ng = {vec('target')};\n")
        f.write(f"d = {mat(inst['d'])};\nt = {mat(inst['t'])};\n")


if __name__ == "__main__":
    night = dt.date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else dt.date(2019, 1, 9)
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    os.makedirs(OUT, exist_ok=True)
    readings, info = load()
    target = targets(readings, info)
    with open(os.path.join(OUT, "targets.csv"), "w", newline="", encoding="utf-8") as f:
        cols = ["id", "name", "lat", "lon", "docks", "days", "change", "target"]
        wr = csv.DictWriter(f, cols)
        wr.writeheader()
        wr.writerows(target[k] for k in sorted(target))
    inst = build(readings, target, night, n)
    with open(os.path.join(OUT, f"instance_{night}.json"), "w", encoding="utf-8") as f:
        json.dump(inst, f, ensure_ascii=False, indent=1)
    write_dat(inst, os.path.join(HERE, f"gira_{night}.dat"))
    print(f"{len(target)} stations with a target, {inst['observed']} observed at 02:00 on {night}")
    for i, s in enumerate(inst["stations"], 1):
        print(f"{i:2} {s['id']} {s['name'][:45]:45} docks {s['docks']:2} change {s['change']:6.1f} "
              f"target {s['target']:2} bikes {s['bikes']:2} gap {s['gap']:+d}")
