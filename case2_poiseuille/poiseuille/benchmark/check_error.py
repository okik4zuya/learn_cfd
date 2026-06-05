#!/usr/bin/env python3
"""Compare the simulated outlet profile to the analytical parabola and report error.
Usage (after postProcess -func sampleDict -latestTime):
    python3 benchmark/check_error.py postProcessing/sampleDict/<time>/outletProfile_U.csv
The simulated CSV columns from OpenFOAM are: y, Ux, Uy, Uz  (axis y -> first col)."""
import sys, csv

def load(path, ycol, ucol):
    ys, us = [], []
    with open(path) as f:
        r = csv.reader(f); header = next(r)
        for row in r:
            if not row: continue
            ys.append(float(row[ycol])); us.append(float(row[ucol]))
    return ys, us

ana_y, ana_u = load("benchmark/analytical_outlet_profile.csv", 0, 1)
sim_path = sys.argv[1] if len(sys.argv) > 1 else "postProcessing/sampleDict/5/outletProfile_U.csv"
sim_y, sim_u = load(sim_path, 0, 1)   # adjust columns if your OF version orders differently

# interpolate analytical onto sim y, take max % error relative to u_max
def interp(x, xs, ys):
    for i in range(1, len(xs)):
        if xs[i] >= x:
            t = (x - xs[i-1]) / (xs[i] - xs[i-1] + 1e-30)
            return ys[i-1] + t*(ys[i]-ys[i-1])
    return ys[-1]

umax = max(ana_u)
maxerr = 0.0
for y, u in zip(sim_y, sim_u):
    ua = interp(y, ana_y, ana_u)
    e = abs(u - ua)/umax*100
    maxerr = max(maxerr, e)
print(f"simulated u_max = {max(sim_u):.4f} m/s  (analytical 1.0000)")
print(f"max error vs analytical = {maxerr:.2f} % of u_max")
