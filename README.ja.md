# TRIA-5D  ·  計算を途中で止めたら、答えは変わるか？

世界モデルの構築を支える数理演算アーキテクチャ。

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25861514.svg)](https://doi.org/10.5281/zenodo.25861514)  **形式検証 v1.2** · [English](README.md) · [再現手順](formal-verification/v1.2/) · [Observe](#observe)

[English PDF](formal-verification/v1.2/TRIA-5D-Formal-Verification-v1.2-EN-DOI.pdf) · [日本語 PDF](formal-verification/v1.2/TRIA-5D-Formal-Verification-v1.2-JA-DOI.pdf) · [Lean 4.14.0](formal-verification/v1.2/TRIA-5D-Formal-Verification-v1.2-Lean.zip) · [Zenodo ↗](https://zenodo.org/records/25861514)

任意の有限階層で、計算をどこで区切っても、有効なチェックポイントから復元すれば**最終状態と各ステップの観測列が一致**します。観測するのはルートの値と資源の累積使用量です。

![予算1でコスト2の処理が失敗し、次のコスト1の処理でルート値が7になる。中断しても観測列は同じ。](formal-verification/v1.2/trace.svg)

**予算が足りなくても、次の処理は動く？** このモデルでは動きます。予算1でコスト2の処理に失敗しても、次のコスト1の処理は実行できます。停止を強制するには、実行側で次の処理を止める仕組みが要ります。 [Boundary.lean](formal-verification/v1.2/Boundary.lean)

Lean 4で再検証した **475宣言** は、4Dの93件、5Dの166件、階層モデルの216件です。補題・反例を含み、Rust実装全体の正しさは保証しません。 [宣言台帳](formal-verification/v1.2/THEOREM-LEDGER.tsv) · [v1.1](formal-verification/)

## Observe

次に、何を測るか。

**Observe v1.2** · [English](README.md) · [日本語論文](observe/TRIA-5D-Observe-v1.2-JA.pdf) · [英語論文](observe/TRIA-5D-Observe-v1.2-EN.pdf) · [Lean 4で検証した28定理](observe/Observe.lean)

![長さが異なる3本の振り子。長さに比例して重力加速度も変わるため、角度は常に一致する。](assets/pendulums.gif)

この振り子の角度を何年記録しても、どの長さの振り子かは分かりません。重力加速度と長さが同じ倍率で変わり、3候補とも **g/L が 9.8 s⁻²** だからです。初期角度と角速度が同じなら、角度の時間変化は一致します。

TRIAは3候補を保留し、次の測定を選びます。基準は、**最も見分けにくい値が返っても、費用あたり何候補を除けるか**です。

[**体験デモを保存**](https://raw.githubusercontent.com/DAI-TRIA/TRIA-5D/main/observe/TRIA-5D-Observe-Demo.html) · [**再現用ZIP**](https://github.com/DAI-TRIA/TRIA-5D/raw/refs/heads/main/observe/TRIA-5D-Observe-v1.2.zip) · [実験結果と訂正](experiments/RESULTS.md)

## 3種類の測定を試す

HTMLを保存し、ブラウザで開いてください。日英切替対応で、通信は不要です。上の図は振り子の運動をゆっくり再生しています。デモではある一瞬を切り出し、測定の種類を変えるたびに3候補から始めます。

| 測るもの | 測定値 | 残る候補 | 判定 |
|---|---:|---|---|
| 角度 | 0.64 rad | A・B・C | 保留 |
| 最下点からの高さ | 15 cm | A・B | 保留 |
| 水平位置 | 61 cm | B | Bを採用 |

水平位置を **90 cm** にすると、全候補が消えます。これは「複数が残って決められない」保留とは違う、測定と仮説の矛盾です。誤差の見積もりや仮説の漏れを点検するきっかけになります。

## 第5軸の役割

空間をXYZ、時間をTで表し、第5軸Sに同じ時点の複数の仮説を並べます。各候補には棄却・保留・採用の三値を割り当てます。

各観測について予測区間が最も多く重なる場所を探します。その重なり数を全候補数から引き、測定費用で割ると、その観測が保証できる費用あたりの削減数になります。

[費用つき能動学習の先行研究](https://arxiv.org/abs/1002.3345)との対応、区間計算と三値判定の接続、Leanの証明範囲を論文20〜22頁にまとめました。

## JEPAとの関係

JEPA（Joint-Embedding Predictive Architecture）は、観測データから内部表現と予測器を学習する研究です。[I-JEPA（2023年）](https://arxiv.org/abs/2301.08243)は画像の見えない領域の潜在表現を予測し、[V-JEPA（2024年）](https://ai.meta.com/research/publications/revisiting-feature-prediction-for-learning-visual-representations-from-video/)は動画の特徴予測によって学習します。[V-JEPA 2（2025年）](https://arxiv.org/abs/2506.09985)では、物理世界での計画に向けた行動条件付き予測も研究しています。

TRIA-5Dが研究するのは異なる層です。数学的に明示された状態と演算、同一時点の複数仮説、観測の予測区間、三値判定（棄却・保留・採用）、中断・復元時の整合性を扱います。公開した[形式モデル](formal-verification/v1.2/)と[Observe研究](observe/)は、それぞれ明示された仮定の下で性質を検証しています。

両者は相補的な研究課題であり、同種のモデルの性能比較ではありません。JEPAとの直接比較試験や予測性能の優越は主張せず、TRIA-5Dの公開成果は学習済み世界モデルの完成を示すものではありません。

## 何を確認できたか

- [Observeの28定理](observe/axioms.log)で、有限探索の正確性、費用あたりの保証、真の仮説が残る条件を検査しました。MUSEの105定理は別体系で、うち5件が5D仮説軸です。件数は合算していません。
- [25仮説の合成実験](observe/results/trees.csv)で、保証を重視する方式は8時点中6時点で最適決定木の最悪費用と一致しました。[平均費用](observe/results/summary.csv)は正規化した予測幅を使う方式がわずかに低くなりました。
- [誤差上限を想定の2倍に広げた試験](observe/results/stress.csv)では、保証を重視する方式も8,000件中1,005件を誤採用しました。真の仮説が候補に含まれ、測定が誤差範囲に収まることが重要です。

## 手元で検証する

Lean 4.14.0、CPython 3.12.16、Linuxの標準コマンドを使います。実験に外部Pythonパッケージは不要です。

```sh
cd observe
sh verify.sh
```

[再現手順](observe/README.md) · [監査記録](observe/AUDIT.md) · [実験コード](observe/study.py) · [図の生成コード](assets/pendulums.py)

## TRIA-5Dの研究を応援する

TRIA-5Dの実験やLeanによる証明をさらに進めるため、任意の寄付を歓迎します。受付方法は準備が整い次第、こちらでご案内します。

追試の結果や、観測の選び方がうまくいかなかった例も、[Issues](https://github.com/DAI-TRIA/TRIA-5D/issues) にお寄せいただけると助かります。

DAI-TRIA · 2027年1月1日 · 外部査読前の研究プレプリント · [ライセンス](LICENSE)
