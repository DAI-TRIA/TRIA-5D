# X · 日本語
振り子の角度を何度測っても、3つの仮説が同じ答えを返す。
そこでTRIAは判定を保留し、次に何を測れば候補を減らせるかを計算します。

高さ15cmなら2候補。水平位置61cmなら1候補。
誤差も費用も含めた選び方を、Lean 4の証明と動かせるデモ付きでまとめました。

# X · English
Three pendulums. Identical angles. Which sensor would you try next?

TRIA 5D ranks measurements by how many hypotheses they can rule out per unit cost, even in the worst case under bounded error. Try the demo, inspect the Lean 4 proofs and rerun the simulations.

# GitHub / Zenodo
## TRIA 5D — What should we measure next?
A finite hypothesis set can explain the past perfectly and still leave a decision unresolved. This preprint specializes cost-sensitive active learning to bounded interval responses and integrates the result with ternary decisions on a hypothesis axis. It compares raw disagreement, noise- and cost-normalized disagreement, and guaranteed eliminations per cost. For closed integer intervals the worst survivor count is computable at finitely many endpoints. A Lean 4 development checks 28 theorems on the decision layer. A synthetic pendulum experiment compares greedy policies with exact minimax trees and documents failures under underestimated error. Includes Japanese and English papers, an offline interactive example, source and result tables.
