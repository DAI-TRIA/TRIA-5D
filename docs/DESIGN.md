# TRIA-5D design and evidence

[Overview](../README.md) · [日本語](../README.ja.md) · [Observe v1.2, pages 20–22](../observe/TRIA-5D-Observe-v1.2-EN.pdf)

## From comparison to sensing

| Layer | Role in the design | Scope here |
|---|---|---|
| N6 / 6N | Compare hypotheses and represent three outcomes | Observe uses integer comparisons. It does not require a particular gate implementation. |
| Tetra-4D | Keep state over time with separate global and valid-update clocks | The earlier 552-byte state and 10-million-tick test refer to a 4D prototype, not a size or performance claim for this repository. |
| 5D | Bind a fifth coordinate S to a hypothesis, schema, meaning or viewpoint | For Observe, S indexes candidate explanations of a shared snapshot. |

In the wider architecture XYZ represent space and T represents time. A schema identifier accompanies S so that rebinding a coordinate preserves the interpretation of earlier records. That is a design goal. The interval experiment uses a finite list of hypotheses.

## A reason to defer

For a pendulum at angle θ the acceleration is −(g/L) sin θ. The animation uses (g, L) pairs (4.9, 0.5), (9.8, 1) and (19.6, 2). Equal initial angles and velocities keep their angular predictions identical. A position sensor can still distinguish lengths when sin θ is nonzero and the error bands separate.

A surviving hypothesis receives **hold** while others also survive, **adopt** when it alone survives, and **reject** when it fails the measurement. An empty set is a conflict. Equal scores between sensors are resolved by list order.

## Two ways to choose a sensor

1. **Normalized spread** divides the range of predictions by the sensor noise scale and cost. The scale and predictions must use matching units.
2. **Guaranteed reduction** subtracts the maximum overlap of prediction intervals from the number of candidates, then divides by positive cost. For closed integer intervals a maximum occurs at a left endpoint. A zero best score means that no listed sensor guarantees a reduction. A particular reading may still help.

Guillory and Bilmes describe finite identification with sets of valid responses and costs in [Interactive Submodular Set Cover](https://arxiv.org/abs/1002.3345). The interval model specializes that setting. The [Lean source](../observe/Observe.lean) proves one-step guarantees, not globally optimal sensing costs. See [audit boundaries](../observe/AUDIT.md).

## Longer-term integration

The intended path runs from TA problem analysis and Core hypothesis generation through 5D branches and N6 comparisons to an evidence request from the knowledge warehouse or toolbox. Time memory discounts earlier errors. An integrated autonomous retrieval or real sensor loop remains future work.
