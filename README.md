# TRIA-5D

**A five-dimensional ternary computer: space, time, and a rebindable fifth axis for meaning and hypotheses.**

> **JEPA-style world-model core, formally verified in Lean 4.**
> Representation-space prediction with ternary verdicts (adopt / hold / reject),
> hypothesis generation, identifiability hold, and unit-invariant observation
> selection — the core properties are machine-checked theorems, not just
> experiment results. 105 Lean 4 theorems in total, no `sorry`, no custom
> axioms, no `native_decide`.

TRIA-5D extends the TRIA N6/6N architecture (a ternary comparator element,
six of which form an octahedral 6N unit) into five dimensions:

- **XYZ** — space
- **T** — time (global tick separated from per-unit valid computation/memory ticks)
- **S** — a rebindable fifth axis: meaning, schema, viewpoint, or hypothesis branch

## Why

Comparison is not collapsed into one scalar. Equality, direction, magnitude
and sign are kept separate, and **missing**, **valid zero** and **conflict**
remain distinct. *Hold* is a first-class state: the machine can decide that
it does not know, and what information would let it decide.

## Current state (draft)

- 4D machine (Tetra-4D): 552-byte state, zero external crates,
  10,000,000-tick differential tests, fault-injection rollback verified.
- Formal proofs: 105 Lean 4 theorems (no `sorry`, no custom axioms,
  no `native_decide`), including observational equivalence of compressed
  and reference memory, and hypothesis-axis theorems.
- World-model experiments: ternary representation-space prediction,
  hypothesis generation converging to unknown physical parameters,
  identifiability hold, and automatic observation selection.

This repository is a working draft. See `docs/DESIGN.md` and
`experiments/RESULTS.md`.

## License

Apache License 2.0. Research and architecture direction: DAI-TRIA.
AI assistance (ChatGPT, Gemini, Muse, Dots) used extensively under
human direction.
