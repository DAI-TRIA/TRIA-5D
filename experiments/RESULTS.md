# Results and corrections · Observe v1.2

[Overview](../README.md) · [Audit](../observe/AUDIT.md) · [Reproduction instructions](../observe/README.md)

## Synthetic sensor selection

Each run begins with 25 candidates at one of eight independent times. Costs are specified units, not elapsed time. The last column measures exact agreement with the optimal worst-case decision tree cost on those eight problems.

| Policy | Correct within bounds | Mean cost | Optimal worst cost |
|---|---:|---:|---:|
| Raw spread | 8,000 / 8,000 | 6.995875 | 1 / 8 |
| Noise and cost normalized | 8,000 / 8,000 | **3.246000** | 4 / 8 |
| Guaranteed reduction per cost | 8,000 / 8,000 | 3.259125 | **6 / 8** |

At 2 s, the guarantee policy cost at most 4 units versus 10 for normalized spread. At 1 s and 1.5 s the guarantee policy cost 5 when the optimum was 4. With the error range doubled it made 2,374 correct decisions, 1,005 wrong ones and flagged 4,621 conflicts.

[Summary](../observe/results/summary.csv) · [Decision trees](../observe/results/trees.csv) · [Stress test](../observe/results/stress.csv) · [Unit changes](../observe/log)

## MUSE pendulum prototype

The prototype predicts successors of fixed ternary representations using transition counts. A diverse set of codes does not establish collapse prevention during representation learning.

| Experiment | Audited result |
|---|---|
| Six features, one and five steps | 68.14% vs 61.88% persistence, then 47.18% vs 10.51% |
| Fixed 12 features, three steps | 52.38% in the original test stream, 54.43% with test seed 123 |
| Adaptive 6/9/12, same test seed | 54.43% at threshold 1. Every query used 12 features. No observed improvement. |
| Known gravity | 199/200 selections, mean angular error 0.00006 rad |
| Missing gravity, truth 9.7 | Original generator added 9.55 only. The two-best variant added 9.6984375 at update six and selected 9.700390625 after update ten. |
| Gravity change from 9.8 to 10.5 | Mean errors 0.00135 and 0.00246 rad for decay 0.9 and 0.99. Both ended at 10.3. |
| Noise σ = 0.05 | Final choice 9.8 in the recorded run |
| Unknown gravity, length and friction | Correct triple among 18 candidates (3 × 3 × 2) |
| Identical g/L | Angular evidence tied. A specified linear velocity reading resolved the ambiguity. |
| Separate selection experiment | Raw spread selected velocity. Normalizing for noise and cost selected position. The ranking persisted with paired inputs. |

[Original run log](../observe/prototype.log) · [Matched comparisons](../observe/paired.log) · [Earlier audit revision](https://github.com/DAI-TRIA/TRIA-5D/blob/2c39bbc25b3a152b0226c48a6912c733da007f1b/experiments/RESULTS.md)

## Proof scope

The separate MUSE build checked 105 theorems, five on the hypothesis axis. Identical predictions imply equal individual verdicts. Mandatory deferral requires a set-level rule. Midpoint inclusion and nonincreasing width do not establish convergence to truth.

The 28 public Observe theorems include exactGuarantee and bestGuarantee. They concern the integer decision layer. Do not add the two counts or extend them to the Python simulation. The private MUSE sources are excluded.
