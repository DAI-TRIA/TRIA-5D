# TRIA 5D · Formal verification

**[v1.2 · 475 Lean declarations / 475宣言と再現手順](v1.2/)** · [Zenodo](https://zenodo.org/records/25861514)

---

## Archive / 旧版 · v1.1

Independent mathematical preprint / 独立形式検証論文。

- [English PDF](TRIA-5D-Formal-Verification-v1.1-EN.pdf) · [日本語PDF](TRIA-5D-Formal-Verification-v1.1-JA.pdf)
- [Selected reproduction ZIP](TRIA-5D-Formal-Verification-v1.1.zip) · [119-declaration ledger / 119宣言台帳](THEOREM-LEDGER.tsv)
- [File manifest / ファイル台帳](MANIFEST.tsv) · [SHA-256](SHA256SUMS.txt)

The supplied Lean execution log covers 259 declarations project-wide, 166 in Compute5D and 93 in the separate 4D line. The mathematical reproduction archive contains only 119 selected declarations in Basic, Varint and ChunkIndex with the corresponding provided axiom results, not all 166. The execution log and source records were matched, but independent Lean rerun and Rust binary equivalence have not been established. The theoretical results have stated hypotheses; declaration counts include supporting lemmas. This release does not contain the operational 5D Compute unit or its implementation. The earlier Observe study is unchanged.

提供Lean実行ログの全259宣言はCompute5D 166、別研究4D 93。原3モジュールBasic、Varint、ChunkIndexの119数学宣言と対応する提供公理ログのみ配布。独立Lean再実行とRustバイナリ同値性は未確認です。各定理は仮定つきであり宣言数には補助補題を含みます。5D演算ユニット本体・実装は非公開。既存Observe研究は不変。

DAI-TRIA · 2027-01-01 · Research preprint; not externally peer reviewed. [Apache-2.0](../LICENSE) applies to original materials only to the extent rights are held; third-party terms remain.
