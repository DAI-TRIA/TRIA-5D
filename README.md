# TRIA-5D · What should we measure next?

## Formal verification · expanded mathematical paper v1.1

[English paper (PDF)](formal-verification/TRIA-5D-Formal-Verification-v1.1-EN.pdf) · [日本語論文 (PDF)](formal-verification/TRIA-5D-Formal-Verification-v1.1-JA.pdf) · [Theorem ledger](formal-verification/THEOREM-LEDGER.tsv) · [Selected mathematical reproduction ZIP](formal-verification/TRIA-5D-Formal-Verification-v1.1.zip) · [SHA-256](formal-verification/SHA256SUMS.txt)

This independent 17-page-per-language paper describes typed signal/axis definitions, integer RC conservation and a restricted zero-deadband theorem, reversible finite records, chunk/index correctness, hypotheses and limits, with theorem conditions, derivations, counterexamples and a declaration ledger. The provided Lean 4.14.0 execution log records **166 Compute5D declarations** (of **259** project-wide, including 93 earlier 4D declarations). The distributed subset contains **119 mathematical-model declarations** across three modules and their matching axiom lines. These are declaration-line counts, including supporting lemmas, not claims of verified implementation coverage. Source and supplied execution evidence were checked; independent Lean re-execution in our audit environment and Rust-binary conformance remain unverified. The operational **5D Compute unit and its implementation are not distributed**. Observe v1.2 and its existing demonstration remain a separate study.

**Observe v1.2** · [日本語で読む](README.ja.md) · [English paper](observe/TRIA-5D-Observe-v1.2-EN.pdf) · [日本語論文](observe/TRIA-5D-Observe-v1.2-JA.pdf) · [Lean 4 · 28 theorems](observe/Observe.lean)

![Three pendulums of length 0.5, 1 and 2 metres swing at exactly the same angle because gravity scales with length.](assets/pendulums.gif)

You can watch these three pendulums forever and still miss the difference if your sensor reports only the angle. Gravity and length change together, so **g/L stays at 9.8 s⁻²**. From the same initial angle and angular velocity, every model predicts the same swing.

TRIA keeps all three hypotheses alive. Its next question is practical. **Which measurement can rule out the most candidates for its cost, even if the reading is as ambiguous as possible?**

[**Download the interactive demo**](https://raw.githubusercontent.com/DAI-TRIA/TRIA-5D/main/observe/TRIA-5D-Observe-Demo.html) · [**Download the reproduction ZIP**](https://github.com/DAI-TRIA/TRIA-5D/raw/refs/heads/main/observe/TRIA-5D-Observe-v1.2.zip) · [Results and corrections](experiments/RESULTS.md)

## Try three readings

Save the HTML and open it locally. It runs offline in English and Japanese. Each sensor starts again with all three hypotheses. The animation illustrates the shared motion in slow time. The demo uses one fixed snapshot.

| Sensor | Reading | Candidates left | Decision |
|---|---:|---|---|
| Angle | 0.64 rad | A · B · C | Hold |
| Height above the lowest point | 15 cm | A · B | Hold |
| Horizontal position | 61 cm | B | Adopt B |

Move the position slider to **90 cm**. All three predictions fail. That is a conflict, a reason to check calibration or the candidate set. [See the intervals](observe/results/toy.csv).

## What the fifth axis does

XYZ describe space, T tracks time, and the fifth axis S indexes competing explanations of the **same instant**. A hypothesis can be rejected, held or adopted. [Design and research lineage](docs/DESIGN.md)

For each sensor, find the largest number of prediction intervals that overlap at any reading. Subtract this from the candidate count and divide by the sensor cost. This specializes [cost-sensitive active learning](https://arxiv.org/abs/1002.3345) to bounded interval responses. The contribution is the connection between that rule, ternary decisions and a machine-checked interval calculation.

## What passed, and where it breaks

| Evidence | Result |
|---|---|
| [Lean 4.14.0](observe/axioms.log) | **28 Observe theorems** covering interval search, guaranteed reduction per cost and conditional truth retention |
| [Unit changes](observe/log) | Among 512 transformations the raw choice changed 240 times. Both scaled policies stayed unchanged. |
| [25 hypotheses, 8 snapshots](observe/results/trees.csv) | The one-step guarantee policy matched the optimal worst-case tree cost at **6 of 8** snapshots. |
| [Bounded errors](observe/results/summary.csv) | All three policies identified the truth in all 8,000 synthetic trials each. Normalized spread had slightly lower mean cost than guaranteed reduction (3.246 vs 3.259). |
| [Twice the assumed error bound](observe/results/stress.csv) | The guarantee policy made **1,005 wrong adoptions** in 8,000 trials. Its correctness depends on coverage and valid bounds. |

The separate MUSE audit checked 105 theorems across TRIA, including five on the hypothesis axis. [Audit scope](observe/AUDIT.md) explains the distinction. The counts are separate. Neither suite verifies a complete learned world model or a physical sensor system.

## Reproduce

Use Lean 4.14.0 with Std, CPython 3.12.16 and Linux command-line tools. No Python dependencies are required for the experiments.

```sh
cd observe
sh verify.sh
```

[Verification guide](observe/README.md) · [Benchmark](observe/study.py) · [Paired comparisons](observe/paired.py) · [Figure source](assets/pendulums.py)

## Support TRIA-5D

If this research has been useful to you, we welcome voluntary donations to support further experiments and Lean proofs. We’ll post donation details here when they’re ready.

You can also help by sharing a reproduction result or a case where the sensor choice failed in [Issues](https://github.com/DAI-TRIA/TRIA-5D/issues).

Research preprint · DAI-TRIA · 2027-01-01 · No external peer review. [License](LICENSE)

Research direction by DAI-TRIA with AI assistance from ChatGPT, Gemini, MUSE and Dots.
