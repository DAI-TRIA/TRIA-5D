# Experiment results (2027-01-01)

Pendulum world-model prototype, ternary representation-space prediction.

| Test | Result |
|---|---|
| 3-step prediction, persistence baseline | 6.6% |
| 3-step prediction, fixed 6 features | 54.6% |
| 3-step prediction, fixed 12 features | 52.4% |
| 3-step prediction, multi-beat variable frame | 54.43% (same evaluation seed as fixed-12; no accuracy gain claimed) |
| Hypothesis selection (answer in candidates) | 199/200, mean angle error 0.00006 rad |
| Unknown parameter estimation (true g=9.7) | converged to 9.6984 (~0.0165% error) |
| Environment change adaptation | faster error-memory discharge cut error ~45% |
| Observation noise sigma=0.05 | correct hypothesis maintained |
| Multiple unknown variables (18 hypotheses) | true combination identified |
| Identifiability (g/L ambiguity, angle only) | hold returned; linear-velocity observation requested automatically and resolved it |
| Unit invariance | raw divergence flips selection under unit change; noise/cost-normalized score does not |

Caveats: fixed-encoding state count is not proof against representation
collapse during learning; feature-count changes alter exact-match
difficulty, so physical quantities are the common metric.
Independent audit (2027-01-01): all 105 Lean theorems re-verified under
Lean 4.14.0 in a separate environment; experiments reproduced except
hypothesis generation, which required generating the midpoint of the two
lowest-error hypotheses (then converging past 9.6984 to 9.70039).
Lean scope: the indistinguishability theorem guarantees verdict equality,
not by itself that hold is returned; the bisection theorem guarantees
non-increasing interval width, not convergence to the true value.
Additional proof is needed for those stronger claims.
