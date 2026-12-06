"""Solve gira.mod's model with the free HiGHS solver, to cross-check CPLEX.

Usage:  pip install highspy
        python solve.py example4.dat
        python solve.py gira_2019-01-09.dat Q=5 T=180 w=1     (optional overrides)
"""
import itertools
import re
import sys

import highspy


def read_dat(path):
    text = re.sub(r"//.*", "", open(path, encoding="utf-8").read())
    return {k: eval(v, {"__builtins__": {}}) for k, v in re.findall(r"(\w+)\s*=\s*([^;]+);", text)}


def solve(D, time_limit=600, km_max=None):
    n, Q, T, s, w, b, c, g, d, t = (D[k] for k in ("n", "Q", "T", "sigma", "w", "b", "c", "g", "d", "t"))
    N, V = range(1, n + 1), range(n + 1)
    A = [(i, j) for i in V for j in V if i != j]
    h = highspy.Highs()
    h.setOptionValue("output_flag", False)
    h.setOptionValue("mip_rel_gap", 0.0)
    h.setOptionValue("mip_abs_gap", 1e-6)
    h.setOptionValue("time_limit", float(time_limit))
    inf = highspy.kHighsInf
    x = {a: h.addBinary() for a in A}
    y = {a: h.addVariable(0, inf) for a in A}
    p = {i: h.addIntegral(0, inf) for i in N}
    r = {i: h.addIntegral(0, inf) for i in N}
    m = {i: h.addVariable(0, inf) for i in N}
    e = {i: h.addVariable(0, inf) for i in N}
    u = {i: h.addVariable(1, n) for i in N}
    S = lambda terms: h.qsum(list(terms))
    out = {i: S(x[i, j] for j in V if j != i) for i in V}
    into = {i: S(x[j, i] for j in V if j != i) for i in V}
    h.addConstr(out[0] <= 1)
    h.addConstr(out[0] - into[0] == 0)
    for i in N:
        h.addConstr(out[i] - into[i] == 0)
        h.addConstr(out[i] <= 1)
        h.addConstr(S(y[i, j] for j in V if j != i) - S(y[j, i] for j in V if j != i) - p[i] + r[i] == 0)
        h.addConstr(p[i] <= max(b[i - 1] - g[i - 1], 0))
        h.addConstr(r[i] <= max(g[i - 1] - b[i - 1], 0))
        h.addConstr(p[i] + r[i] - Q * out[i] <= 0)
        h.addConstr(r[i] - p[i] + m[i] - e[i] == g[i - 1] - b[i - 1])
        h.addConstr(y[0, i] == 0)
        h.addConstr(y[i, 0] == 0)
    for i, j in itertools.permutations(N, 2):
        h.addConstr(u[i] - u[j] + n * x[i, j] <= n - 1)
    for a in A:
        h.addConstr(y[a] - Q * x[a] <= 0)
    h.addConstr(S(t[i][j] * x[i, j] for i, j in A) + s * S(out[i] for i in N) <= T)
    if km_max is not None:                                  # epsilon-constraint for the trade-off curve
        h.addConstr(S(d[i][j] * x[i, j] for i, j in A) <= km_max)
    h.minimize(S(m[i] + e[i] for i in N) + w * S(d[i][j] * x[i, j] for i, j in A))

    status = h.modelStatusToString(h.getModelStatus())
    val = h.val
    nxt = {i: j for i, j in A if val(x[i, j]) > 0.5}
    route, k = [], nxt.get(0, 0)
    while k:
        route.append(k)
        k = nxt[k]
    move = {i: round(val(r[i]) - val(p[i])) for i in N}      # + dropped off, - picked up
    res = dict(status=status, obj=h.getObjectiveValue(), gap=h.getInfo().mip_gap, sec=h.getRunTime(),
               vars=h.getNumCol(), rows=h.getNumRow(), route=route, move=move,
               before=sum(abs(b[i - 1] - g[i - 1]) for i in N),
               missed=sum(abs(b[i - 1] + move[i] - g[i - 1]) for i in N),
               km=sum(d[i][j] for i, j in nxt.items()),
               minutes=sum(t[i][j] for i, j in nxt.items()) + s * len(route))
    check(D, res)
    return res


def check(D, res):
    """Replay the plan independently of the solver's variables."""
    load, seen = 0, set()
    for i in res["route"]:
        assert i not in seen
        seen.add(i)
        load -= res["move"][i]
        assert 0 <= load <= D["Q"], "van load"
        assert 0 <= D["b"][i - 1] + res["move"][i] <= D["c"][i - 1], "docks"
    assert load == 0, "van must end empty"
    assert all(v == 0 for i, v in res["move"].items() if i not in seen)
    assert res["minutes"] <= D["T"] + 1e-6
    assert abs(res["missed"] + D["w"] * res["km"] - res["obj"]) < 1e-4


if __name__ == "__main__":
    D = read_dat(sys.argv[1])
    for arg in sys.argv[2:]:
        k, v = arg.split("=")
        D[k] = float(v) if "." in v else int(v)
    R = solve(D)
    print(f"{R['status']}, {R['vars']} variables, {R['rows']} constraints, {R['sec']:.1f} s")
    print(f"Missed bikes {R['before']} -> {R['missed']}, {R['km']:.1f} km, {R['minutes']:.0f} min, {len(R['route'])} stops")
    load = 0
    for i in R["route"]:
        load -= R["move"][i]
        print(f"  station {i:2}: {D['b'][i-1]:2} {R['move'][i]:+3d} -> {D['b'][i-1] + R['move'][i]:2} (target {D['g'][i-1]:2}), on board {load}")
