# Case 1 — Lid-driven cavity (icoFoam)

**Tier 0 · canonical verification.** Square cavity, top wall slides, primary
vortex forms. The point of this case is *not* the physics — it is to get the
tool workflow right on a problem with a published answer, so every harder case
inherits a trustworthy method.

Built for direct comparison with **Ghia, Ghia & Shin (1982)**: unit cavity
(L = 1 m), unit lid velocity (U = 1 m/s), so **Re = 1/nu**.

```
cavity/
├── 0/                 U, p              (initial + boundary conditions)
├── constant/          transportProperties   (nu -> sets Re)
├── system/            blockMeshDict, controlDict, fvSchemes, fvSolution
└── benchmark/         ghia_u_vertical.csv, ghia_v_horizontal.csv
```

## Run it (ESI / OpenCFD OpenFOAM)

```bash
cd cavity
blockMesh                 # build the 64x64 mesh
checkMesh                 # expect: all checks OK, max non-orthogonality ~0
icoFoam | tee log.icoFoam # solve; watch the residuals fall
```

On a laptop this is seconds-to-minutes. No RunPod needed at this tier.

## The two verification points

| Run | nu | edit |
|---|---|---|
| Re = 100  | 0.01  | as shipped |
| Re = 1000 | 0.001 | `constant/transportProperties` |

For **Re = 1000** the vortex is sharper near the walls — also do the
mesh-independence check: in `blockMeshDict` change `(64 64 1)` to `(128 128 1)`,
halve `deltaT` to `0.0025` in `controlDict`, and confirm the centerlines stop
moving between the two meshes. That is Case 6's discipline applied early.

## Post-processing (the three deliverables for this case)

1. **Centerline velocity profiles → the credibility number.**
   In ParaView, *Plot Over Line*:
   - vertical line (0.5, 0, 0.05) → (0.5, 1, 0.05): plot `U_x` vs y
   - horizontal line (0, 0.5, 0.05) → (1, 0.5, 0.05): plot `U_y` vs x
   Export to CSV, overlay `benchmark/ghia_*.csv`, report max % error.
   A converged 64x64 should sit close at Re=100; expect more error at Re=1000
   on the coarse mesh — which is exactly why you refine.

2. **Vortex structure → the picture.**
   *Stream Tracer* seeded across the domain: one primary vortex, plus small
   secondary vortices in the bottom corners (stronger at Re=1000).

3. **Convergence → proof it's done.**
   Plot `postProcessing/residuals/0/residuals.dat` (initial residuals vs time);
   confirm they flatten. Cross-check: peak |U| settled (from the `minMaxU`
   function object in the log) and the streamlines stopped changing.

**Always pair a picture with a number.** The streamlines tell the story; the
% error vs Ghia is what makes it credible.

## Portfolio log stub (fill in after the run)
```
Case #: 1            Tier: 0            Date completed:
Problem: lid-driven cavity, primary vortex
Physics class: single-phase laminar   Solver: icoFoam
Key closures: none (Newtonian, laminar); Gauss linear; PISO
Validation target: Ghia et al. (1982) centerlines, Re=100 & 1000
Result: ____ % max error vs Ghia (64^2 vs 128^2)
The judgment call I got wrong first time:
```
