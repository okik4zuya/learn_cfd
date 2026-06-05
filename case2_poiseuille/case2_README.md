# Case 2 — 2D Poiseuille channel (icoFoam)

**Tier 0 · canonical verification.** Pressure-driven laminar flow between two
parallel plates develops into a parabolic velocity profile. Like Case 1, the
point is *not* the physics — it is to lock in a trustworthy tool workflow on a
problem with a closed-form answer, so every harder case inherits a verified
method. This case adds the skills the cavity didn't exercise: **wall grading**,
a **pressure-driven** boundary setup, and checking against an **analytical
formula** rather than a benchmark table.

Driven by a fixed kinematic pressure drop, sized so the analytical centerline
velocity is exactly **u_max = 1 m/s**, giving **Re = u_max·2H/nu = 1000**
(laminar; channel transition is well above this).

```
poiseuille/
├── 0/                 U, p                         (initial + boundary conditions)
├── constant/          transportProperties          (nu -> sets Re)
├── system/            blockMeshDict, controlDict,
│                      fvSchemes, fvSolution, sampleDict
└── benchmark/         make_analytical.py            (writes the reference CSV)
                       analytical_outlet_profile.csv (the parabola to overlay)
                       check_error.py                (max % error helper)
```

## Geometry & parameters

| Quantity | Symbol | Value |
|---|---|---|
| Channel length | L | 0.3 m |
| Full gap height | 2H | 0.01 m (H = 0.005 m) |
| L / 2H | — | 30 (long enough to fully develop) |
| Kinematic viscosity | nu | 1e-5 m²/s |
| Pressure drop (kinematic) | Δp | 0.24 m²/s² over L |
| −dp/dx | — | 0.8 m²/s² per m |
| Analytical u_max | — | (−dp/dx)·H²/(2·nu) = **1.0 m/s** |
| Reynolds number | Re | u_max·2H/nu = **1000** |

> **icoFoam pressure is kinematic** (p/ρ, units m²/s²). The 0.24 value is a
> *pressure-per-density*, not Pa. That's expected for icoFoam — don't "fix" it.

## Run it (ESI / OpenCFD OpenFOAM)

```bash
cd poiseuille
blockMesh                  # build the 200 x 80 graded mesh
checkMesh                  # expect: all checks OK (orthogonal mesh)
icoFoam | tee log.icoFoam  # solve; watch residuals fall and minMaxU settle
```

Seconds-to-minutes on a laptop. No RunPod at this tier.

## The three deliverables

Generate all sample CSVs at once after the run:

```bash
postProcess -func sampleDict -latestTime
# output: postProcessing/sampleDict/<time>/{outletProfile_U.csv, centerlineP_p.csv, centerlineU_U.csv}
```

### 1. Outlet velocity profile → the credibility number
*Plot Over Line* across the channel near the outlet (x = 0.29 m): plot `U_x`
vs `y`, overlay `benchmark/analytical_outlet_profile.csv`, report max % error.

```bash
python3 benchmark/check_error.py postProcessing/sampleDict/5/outletProfile_U.csv
```
A converged graded mesh should sit within ~1–2 % of the analytical parabola.

### 2. Pressure gradient → dp/dx vs analytical
Centerline *Plot Over Line* of `p` vs `x` (use `centerlineP_p.csv`). The slope
should be a straight line at −0.8 m²/s² per m once flow is developed. Fit the
line over x = 0.05–0.29 m to skip the entrance region.

### 3. Development length → where the profile flattens
Centerline `U_x` vs `x` (`centerlineU_U.csv`): u rises from the inlet and
asymptotes to u_max once fully developed. The x where it stops changing is the
development length; for laminar channel flow expect L_dev ≈ 0.04·Re·(2H)
≈ 0.4 m worth of *entrance* scaling — here it develops within the domain
because the pressure drive is uniform; confirm visually.

**Always pair a picture with a number.** The parabola overlay tells the story;
the % error vs the analytical formula is what makes it credible.

## Mesh-independence check (Case 6 discipline, applied early)
In `blockMeshDict` change `(200 80 1)` to `(300 120 1)`, rerun, and confirm the
outlet profile and max % error stop moving between meshes. The wall-graded
cells matter most here — that's where the parabola curves hardest.

## Portfolio log stub (fill in after the run)
```
Case #: 2            Tier: 0            Date completed:
Problem: 2D Poiseuille channel, parabolic profile
Physics class: single-phase laminar   Solver: icoFoam
Key closures: none (Newtonian, laminar); Gauss linear; PISO
Validation target: analytical parabola, u_max = 1 m/s, Re = 1000
Result: ____ % max error vs analytical (200x80 vs 300x120)
The judgment call I got wrong first time:
```
