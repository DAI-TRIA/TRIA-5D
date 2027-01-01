# TRIA 5D · Observe / DAI-TRIA · v1.2
What should we measure next?　次に、何を測るか。

## まず試す / Quick start
TRIA-5D-Observe-Demo.html をブラウザで開き、角度 → 高さ → 水平位置と切り替える。
横の x を cm から mm に替えると Δ の首位が線速度から水平位置へ変わる。Q と R は変わらない。
各選択は独立。スライダーで誤差帯の外も試せる。詳細は日英 PDF の6–10頁。
Open the HTML offline. Try angle, height and position. Switch x from cm to mm.
Each sensor starts over. The slider also permits readings outside every band.

## Verification / 検算
From this directory run `sh verify.sh` with Lean 4.14.0 (Std), CPython 3.12.16 and Linux coreutils, diff, grep.
No downloaded packages or training data are needed once these are available.
For individual steps use `lean Observe.lean` and `python3 study.py /tmp/tria-results`.
The simulation uses floating-point forecasts before integer rounding. Other math libraries or Python versions may differ. Compare forecasts.csv first.
Lean は整数区間の判断規則を対象とする。浮動小数の振り子、Python実装、元の試作全体は証明対象外。
原本の再検証と追試は3、16〜19頁。別環境の累計105定理と本同梱の28定理には重複し得る内容があり合算しない。
The 28 local theorems are independent of the rechecked MUSE suite. This archive does not contain that suite.
Results are synthetic, conditional on the specified candidate set and error model. No peer review or real sensor deployment is claimed.

## Files
- Observe.lean, axioms.log — definitions, proofs and axiom audit.
- study.py, log, results/ — deterministic reference experiment. toy.csv holds the three-way example. grid.csv and forecasts.csv describe the model. first.csv, runs.csv, summary.csv, trees.csv and stress.csv support the comparisons.
- manuscript.txt — Japanese and English source text paired by vertical bars. Both PDFs are the typeset versions.
- SHA256SUMS — integrity manifest excluding itself.
- paired.py, paired.log — independent reconstruction of the fixed seed comparison, midpoint policies and matched sensor batches.
- AUDIT.md, prototype.log, hypothesis-axioms.log — corrections and evidence from the separate source audit.
- make.py — optional PDF layout script requiring PyMuPDF, fontTools, Linux Noto Sans CJK and Liberation Sans fonts. Run from this folder in a disposable copy, since rebuilding PDFs changes checksums.

v1.1 は v1.0 の試作結果と証明範囲を訂正した版です。原本を再実行したログと独立の追試を分けました。主要な新規比較は python3 paired.py で実行できます。

## v1.2 · 先行研究との対応 / Relationship to prior work
20–22頁で [Guillory & Bilmes (2010)](https://arxiv.org/abs/1002.3345) の有限仮説識別問題と本稿の整数区間モデルを対応付けました。最悪削減数を測定費用で割る原理は先行研究を踏まえています。今回の検証対象はTRIAの判断層です。

Two additional Lean results bring Observe to 28 theorems. For each sensor at least one reading must be admissible. exactGuarantee characterizes the largest elimination count guaranteed over those readings. bestGuarantee verifies the greatest guaranteed reduction per positive cost on a nonempty list. These are one-step results. They do not imply global optimality, automatic acquisition of physical measurements, or historical priority. The experiments and the earlier 105-theorem audit are unchanged.
