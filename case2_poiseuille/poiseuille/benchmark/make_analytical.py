#!/usr/bin/env python3
"""Generate the analytical Poiseuille reference for overlay/error checking.
u(y) = (1/(2 nu)) (-dp/dx) (H^2 - (y-H)^2), y from bottom wall (0..2H). u_max=1 m/s."""
import csv
nu, dpdx, H, N = 1e-5, 0.8, 0.005, 200
with open("benchmark/analytical_outlet_profile.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["y", "Ux_analytical"])
    for i in range(N+1):
        y = 2*H*i/N; yc = y - H
        u = (dpdx/(2*nu))*(H*H - yc*yc)
        w.writerow([f"{y:.6f}", f"{u:.6f}"])
print("u_max =", (dpdx/(2*nu))*H*H, "m/s ; dp/dx =", -dpdx)
