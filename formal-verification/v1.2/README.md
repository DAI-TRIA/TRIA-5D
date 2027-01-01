# TRIA 5D · Formal verification v1.2

DAI-TRIA · 2027-01-01 · [Zenodo](https://zenodo.org/records/25861514) · [DOI 10.5281/zenodo.25861514](https://doi.org/10.5281/zenodo.25861514)

**Checkpoint equivalence and determinism in resource-bounded finite hierarchies**  
有限階層の中断・再開と資源制約下の決定性

| Paper / 論文 | PDF | Markdown |
|---|---|---|
| English | [Read](TRIA-5D-Formal-Verification-v1.2-EN-DOI.pdf) | [Source](TRIA-5D-Formal-Verification-v1.2-EN-DOI.md) |
| 日本語 | [読む](TRIA-5D-Formal-Verification-v1.2-JA-DOI.pdf) | [原稿](TRIA-5D-Formal-Verification-v1.2-JA-DOI.md) |

[Full Zenodo bundle / 一式](TRIA-5D-Formal-Verification-v1.2-DOI.zip) · [Lean only / 再現用](TRIA-5D-Formal-Verification-v1.2-Lean.zip) · [SHA-256](SHA256SUMS)

## Reproduce / 再現手順

From this directory in a clone, use Lean 4.14.0, Lake, GNU coreutils and unzip. The first check covers the six release files. The script checks the proof sources, rebuilds the modules and compares all 475 axiom queries with the archived log.

リポジトリを取得し、このディレクトリで次を実行します。配布6ファイルの照合後、新しい作業場所で証明を再ビルドし、全宣言の公理依存を記録と比較します。Lean ZIPだけを取得した場合は展開先で `sh verify.sh` を実行してください。

```sh
set -eu
sha256sum -c SHA256SUMS
work=$(mktemp -d)
unzip -q TRIA-5D-Formal-Verification-v1.2-Lean.zip -d "$work"
(cd "$work" && sh verify.sh)
```

Expected / 成功時　`PASS 475 declarations and 5 boundary checks`

## What to inspect / 検証の見どころ

- [Ledger / 宣言台帳](THEOREM-LEDGER.tsv) — 93 Tetra4D + 166 Compute5D + 216 Hierarchy = **475**. Includes lemmas and counterexamples. 補題・反例を含みます。
- `runSeg_eq_run_flatten` and `traceSeg_eq_trace_flatten` preserve the final configuration and the sequence of root values and cumulative costs across valid checkpoint round trips. 有効な保存・復元を挟んでも最終状態と観測列は一致します。
- `reserve_perm` assumes a fixed request snapshot and distinct IDs. 同じ要求集合と一意なIDのもとで、資源が不足しても提示順に依存しません。
- [Boundary.lean](Boundary.lean) adds five executable checks outside the count. HOLD alone does not prevent a subsequent action. 追加の5例は宣言数の集計外です。HOLDだけでは次の実行を阻止できません。

This preprint covers abstract models. Section 10 discusses the limits of suspension. The Rust v2.7.0 implementation remains outside the proof. 未査読のプレプリントです。Rust実装との対応には未解決の差異があります。

[Earlier edition / 旧版](../) · [Observe](../../observe/)
