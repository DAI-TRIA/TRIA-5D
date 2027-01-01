# Observe 1.2 · 2027-01-01 · 原本監査と訂正 / Audit and errata

[TRIA-5D experiments/RESULTS.md at 2c39bbc](https://github.com/DAI-TRIA/TRIA-5D/blob/2c39bbc25b3a152b0226c48a6912c733da007f1b/experiments/RESULTS.md)

## 数値を読む際の注意
- 3・18頁　判別不能の実験は線速度を手動指定。別に6候補の自動選択を実行。正規化実験は丸めた3種類の数値を直接入力した。三つをつなぐ自動運転は未確認。
- 16頁　評価直前に固定版も乱数種123へそろえると同率。閾値1で粗い枠を使った回数はゼロ。元の52.38%は異なるテスト軌道の結果。
- 17頁　初回ZIPでは保留候補の両端を使う。誤差上位2件の追試で第6追加値9.6984375を再現。MUSEによる再作成版の報告とも整合。10回追加後の最終採用は9.700390625、最後の生成値は9.69990234375。初報の平均誤差0.00021 radは採用しない。
- 18頁　複数未知量は18候補。環境変化後の真値10.5は候補外。
- 19頁　105件と28件は別の定義に対する検証。定理の説明コメントより形式的な命題を優先した。等判定は保留を強制せず、幅の非増加から真値収束は導けない。

## Provenance and scope
Initial archives (SHA-256) were checked separately. They are not redistributed in this package.

- tria-formal-105theorems-20270101.zip — 293cd5b11a8e9cba70854cb78382b7cba7f192023cfa2a23e439d6a6104159ef
- tria-jepa-proto-20270101.zip — 8b37c8a7c38c1bd9b1c1dc2b1f94743feed413f3a93a3856ed53cdcdf3f62ec3

The audit used the live TRIA and private/TRIAPrivate sources in the first archive, excluding stage snapshots and incoming copies. Lean 4.14.0 rebuilt both projects in a fresh copy without the unused Batteries requirement. Axioms printed for 105 distinct theorem names gave 20 empty sets, 33 propext only, 46 propext and Quot.sound, and 6 also using Classical.choice. The five public hypothesis results appear in hypothesis-axioms.log. Their statements do not certify mandatory deferral, global convergence, or the entire experiment pipeline.

prototype.log records all nine initial Python programs run separately. The velocity intervention was specified in the identifiability script. A separate sensor search used mean ranges over different batches. Normalization took rounded inputs as constants. No end-to-end autonomous intervention is inferred. For matched evaluation paths, the fixed model ties adaptive at 54.43%. In the top-two variant, 9.6984375 is the sixth addition and 9.700390625 the selection after ten additions. The first ZIP lacks the later reconstructed generator. The earlier reported mean of 0.00021 rad remains unconfirmed.

sh verify.sh checks integrity, the 28 Observe theorems, the synthetic benchmark and paired.py. The latter reconstructs key numerical comparisons without loading the private projects. The historical logs are integrity-checked only. Rebuilding the full 105 or replaying the nine original scripts requires the original archives.

## v1.2
The 105-theorem audit above is carried forward from v1.1. The Observe suite now checks 28 theorems with Lean 4.14.0. The last two entries of axioms.log cover the admissible-response guarantee and its cost comparison. The conceptual mapping to Guillory and Bilmes is presented in prose and equations on pp. 20–21. Their general submodular-cover guarantees are not imported into this model.
