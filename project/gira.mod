/*********************************************
 * GIRA overnight rebalancing with one van
 * Run with example4.dat (hand-checked) or gira_2019-01-09.dat (base night)
 *********************************************/

// ---------- Data ----------
int   n     = ...;          // number of stations
range N     = 1..n;         // stations
range V     = 0..n;         // stations and depot (0)
int   Q     = ...;          // van capacity (bikes)
float T     = ...;          // shift length (min)
float sigma = ...;          // time per stop (min)
float w     = ...;          // weight of one km, in missed bikes
int   b[N]  = ...;          // bikes at 02:00
int   c[N]  = ...;          // docks
int   g[N]  = ...;          // morning target
float d[V][V] = ...;        // distance (km)
float t[V][V] = ...;        // driving time (min)

tuple arc { int i; int j; }
setof(arc) A = { <i,j> | i,j in V : i != j };

// ---------- Decisions ----------
dvar boolean x[A];          // 1 if the van drives from i to j
dvar int+    p[N];          // bikes picked up
dvar int+    r[N];          // bikes dropped off
dvar float+  y[A];          // bikes on board between i and j
dvar float+  m[N];          // bikes missing in the morning
dvar float+  e[N];          // bikes too many in the morning
dvar float   u[N] in 1..n;  // position in the route (MTZ)

dexpr float missed   = sum(i in N) (m[i] + e[i]);
dexpr float distance = sum(a in A) d[a.i][a.j] * x[a];

// ---------- Model ----------
minimize missed + w * distance;

subject to {
  oneVan:
    sum(j in N) x[<0,j>] <= 1;
  depotBalance:
    sum(j in N) x[<0,j>] == sum(i in N) x[<i,0>];

  forall(i in N) {
    arriveLeave: sum(j in V : j != i) x[<i,j>] == sum(j in V : j != i) x[<j,i>];
    oneVisit:    sum(j in V : j != i) x[<i,j>] <= 1;
    load:        sum(j in V : j != i) y[<i,j>] - sum(j in V : j != i) y[<j,i>] == p[i] - r[i];
    // Stations only move towards their target. Since 0 <= g <= c, this also
    // respects the bikes and docks that are there.
    onlySurplus: p[i] <= maxl(b[i] - g[i], 0);
    onlyDeficit: r[i] <= maxl(g[i] - b[i], 0);
    onlyIfStop:  p[i] + r[i] <= Q * sum(j in V : j != i) x[<i,j>];
    morning:     b[i] - p[i] + r[i] + m[i] - e[i] == g[i];
  }

  forall(i,j in N : i != j)
    noSubtour:   u[i] - u[j] + n * x[<i,j>] <= n - 1;

  forall(a in A)
    capacity:    y[a] <= Q * x[a];
  forall(j in N) {
    startEmpty:  y[<0,j>] == 0;
    endEmpty:    y[<j,0>] == 0;
  }

  shift:
    sum(a in A) t[a.i][a.j] * x[a] + sigma * sum(i in N, j in V : j != i) x[<i,j>] <= T;
}

// ---------- Output ----------
execute {
  writeln("Missed bikes: ", missed, "   distance (km): ", distance);
  for (var i in N)
    writeln("Station ", i, ": position ", u[i], ", bikes ", b[i], ", move ", r[i] - p[i],
            ", morning ", b[i] - p[i] + r[i], ", target ", g[i]);
  for (var a in A)
    if (x[a] > 0.5) writeln("Drive ", a.i, " -> ", a.j, " with ", y[a], " bikes");
}
