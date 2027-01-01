# TRIA-5D · 次に、何を測るか。

## 形式検証 · 数学増補独立論文 v1.1

[日本語論文（PDF）](formal-verification/TRIA-5D-Formal-Verification-v1.1-JA.pdf) · [English paper (PDF)](formal-verification/TRIA-5D-Formal-Verification-v1.1-EN.pdf) · [定理台帳](formal-verification/THEOREM-LEDGER.tsv) · [選定数学モデルの再現ZIP](formal-verification/TRIA-5D-Formal-Verification-v1.1.zip) · [SHA-256](formal-verification/SHA256SUMS.txt)

日英各17頁の独立論文です。型付き信号と第5軸、整数RCの保存則と限定条件の零デッドバンド、有限記録の可逆性・チャンク索引、仮説・観測の条件付き保証を、定義・定理・証明概略・反例・台帳で説明します。提供されたLean 4.14.0実行ログは **Compute5Dの166宣言**（全体 **259宣言**、別研究4Dの93宣言を含む）を記録しています。配布再現資料は3モジュールの **119宣言の数学モデル** と該当公理ログに限定します。宣言数には補助補題があり、実装全体の検証量を意味しません。原ソースと提供実行記録を照合済みですが、監査環境でLean再実行およびRustバイナリとの同値性検証は未実施です。実用の**5D演算ユニット本体・実装コードは非公開**です。Observe v1.2と既存体験デモは別研究として維持します。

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
