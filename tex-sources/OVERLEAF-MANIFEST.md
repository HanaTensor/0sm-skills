# Overleaf Sources Manifest

> **番号について**: 2026-12-29 の棚卸しで、この文書の本文を**今の番号**に書き直した。寄託済みは #1–#67（#16 は永久欠番）。未寄託の草稿は [../drafts/](../drafts/README.md) にあり、番号を持たない（番号は寄託するときに決める）。2026-11 に三回付けた仮番号との対応は [RENUMBER-2026-11-13.md](RENUMBER-2026-11-13.md)。

> Last updated: 2026-12-29 | 詳細な作業履歴は git log を参照（本ファイルは**現在状態と恒久規約のみ**を保持する）

## 配置規約（main.tex 二本立て・2026-07-19 確定）

各論文 #NN のトップ階層には **2 種類の tex を役割固定で置く**:

| ファイル | 役割 |
|---|---|
| `NN/main.tex` | **Zenodo 清書版のみ**（`0sm-zenodo-upload` skill で生成した納品物。英語コメント化・登録用メモ除去済み）。存在＝清書済みシグナル |
| `NN/main-overleaf.tex` | **Overleaf 原本**（日本語コメント込みの執筆版）。#1–#64 に常設。複数リビジョンある場合は最新 rK のコピー |
| `NN/overleaf/rK/` | Overleaf エクスポート zip の**不可変スナップショット**（図版・付随ファイル込み・無加工）。K = zip プレフィクス `NN-K` のリビジョン番号 |

- 複数リビジョン保有: #30（r1, r2）、#51（r1: 図版含む全量／r2: main.tex のみ → main-overleaf.tex は r2 由来）
- **#65 以降は二本立て規約の例外**（2026-07-25 User 決定）: `main.tex` のみを置き `main-overleaf.tex` は持たない。理由＝#65 以降は**リポジトリが上流、Overleaf が下流**（User が repo の main.tex を Overleaf へ手動でコピーする運用）。#1–#64 は Overleaf が上流だったので原本の保存に意味があったが、同じ物を二つ持つと食い違いのもとにしかならない。未寄託の草稿（`../drafts/`）も同じ扱い
- #65 以降は図版を main.tex に内蔵する（TikZ・pgfplots、外部ファイルなし）。検算スクリプト `NN/verifyNN.py` を同梱する（本文・表・図の数値を再計算する。草稿のあいだは `verify.py`）

## 現在の状態（2026-12-29）

**#1–#64**: Zenodo 寄託済み・DOI 確定。`main.tex`（清書版）と `main-overleaf.tex`（Overleaf 原本）が 63 論文すべてにある。`main-overleaf.tex` は最新の `overleaf/rK/main.tex` と同じ内容で、**例外は #51 だけ**（v3 の原稿で、どのスナップショットとも違う。消さない）。

**#65–#67**: Zenodo 寄託済み・DOI 確定。リポジトリが上流で、`main.tex` だけを置く。

| # | 題 | DOI | 寄託日 | フォルダにある物 |
|---|---|---|---|---|
| **65** | From Zero and One to the Electron（0 と 1・弧状連結・巻き数＝電荷・quartic の幾何学的起源・内部時間＝輸送の周期） | 10.5281/zenodo.23257458 | 2026-10-10 | main.tex、main-zenodo.tex、readme.txt、relations、description、verify65.py、zenodo_23257458.pdf、primer（日英 docx） |
| **66** | Subluminal Zitterbewegung and the Invariant Speed: An Internal Refractive Index for the 0-Sphere Model | 10.5281/zenodo.23750210 | 2026-11-14 | main.tex、readme.txt、relations、description、verify66.py、primer（日英 docx）。**英語版の PDF は置いていない**（Zenodo にある。日本語訳は `../translations-ja/066_v1_ja.pdf`） |
| **67** | From Thermal Rays to Matter Waves: The Hamilton Analogy, Phase and Group Indices, and the Schrödinger Envelope in the 0-Sphere Model | 10.5281/zenodo.25310866 | 2026-12-17 | main.tex、readme.txt、relations、description、verify67.py、HANDOFF.md。**英語版の PDF は置いていない**（Zenodo にある。日本語訳は `../translations-ja/067_v1_ja.pdf`） |

**未寄託の草稿**: `tex-sources/` には置かない。[../drafts/](../drafts/README.md) に短い名前で置く（一覧と状態は同 README）。2026-10 のこの節が「#66」「#67」と呼んでいた二本（等価原理の三試験、総説）は、今は `../drafts/ep-three-tests/` と `../drafts/structural-overview-2026-11/` にある（どちらも未寄託。総説は 2026-12-17 に脇に置いた）。寄託が決まったら、その時点で次の空き番号を付けて `tex-sources/NN/` へ移す。

**Overleaf から書き出した zip**（2026-07-19 の取り込みに使った 67 本）: 中身は `NN/overleaf/rK/` と同じであることを 2026-12-29 に照合した。zip の中の 488 ファイルのうち 484 が対応するフォルダと同一で、残る 4 つは、#36 の v2 より前の main.tex と #51 の旧い r2 の main.tex（どちらも git の履歴にある）、それに番号の無い 1 本（2025-04 の研究総括。[../history/2026-07-19-overleaf-tex-library.md](../history/2026-07-19-overleaf-tex-library.md) §7 で「固有の科学的内容はない」と判定済み）の 2 ファイル。zip はリポジトリの外（手元）に移した。

**コンパイル検証（tectonic）**: #65 は PDF 生成 OK・エラー 0・未定義の参照 0・組版の目視まで確認済み（2026-10）。#66・#67 の寄託のときの記録は各フォルダの readme.txt と `67/HANDOFF.md` にある（この棚卸しでは組み直していない）。


## 恒久的な決定事項

**総説の継承方針**（2026-07-25 User 決定）: 構造総説は改訂のたび**新しい通番と新しい DOI で寄託する**（同一 DOI の version 更新はしない）。理由＝Zenodo を時系列ライブラリとして構築するため。各総説は日付付きスナップショットであり、後続の総説が出た時点で supersede される。（2026-10〜11 に書いた総説の草稿は寄託せず、2026-12-17 に脇に置いた。**寄託済みの総説はまだ無いので、次の総説が最初の一本になる**。書く時期と題は `../wall-practice-index.md` §5。）

**tex 添付方針**（2026-07-19 User 談）: #1–#12 は viXra 期の PDF 寄託のみだった。現在は (1) 後続研究者が tex を DL して再現できる便宜、(2) PDF スキャンでは LLM が数式・図表を評価しにくく TikZ/LaTeX コードの保存に価値がある、という理由で Zenodo にも main.tex を添付する。未清書分の清書時は Zenodo レコードへの tex 追補もセットで行う。

**前提知識マップ（Sector/Tier 表）は不採用**（2026-07-19 User 決定）。難易度の事前宣言は読者バイアス・門前払いの要因になるため。用語集＝難易度を下げる、マップ＝難易度を宣言する、で前者のみ採用が正。**再提案しないこと。**

**組版**: tectonic のエラー0は「読める」を意味しない。**寄託前に必ず PDF ページを目視すること**（実例: 草稿「等価原理の三試験」の訂正表の C3 行が Content 列と Status 列の混線で「maximum kinetic traction of the degener-」と読めていた）。狭い列の語間伸びには `array` パッケージの `>{\raggedright\arraybackslash}p{}` が本来の対処だが、起草規約が無断のパッケージ追加を禁じているため **User 承認待ち**。現状は列幅再配分＋`\tabcolsep` 拡大＋長文短縮で対処済み。

## 残タスクと未収録

- **寄託と DOI の差し替えで残っているものは無い**（#65–#67 は寄託済み）。草稿の寄託の可否は `../drafts/README.md`
- **Zenodo tex 未収録は 32 レコード**（#1–15, #17–27, #29, #31–33, #49, #63）＝`ZENODO-TEX-BACKLOG.md` にチェックリスト。全件 upload-ready・品質統一済み。New version 作成＝version DOI 増の方針決定が先。#33 追補時は `fig_thermal.tex` / `fig_TotalHamiltonian.tex` も同梱要。**この 32 件は 2026-07-19 時点の数で、2026-12-29 の棚卸しでは Zenodo の側を確かめていない**
- **`off-series/solar-neutrino-dna-recoils/`**: Overleaf 名「28-1 Solar Neutrino–Induced Nuclear Recoils as a Hypothetical Source of High-LET DNA Damage in Humans」。目録 #28（G/c² 次元整合）とは別物の系列外論文（生物物理）。番号衝突のため未採番のまま退避。採番は User 判断待ち
- **`../tomonaga.md`** の扱い判断（2026-04 のトーマス歳差の解説メモ。#10 の直線往復での歳差は `../index.md` の Corrections Log で Corrected になっているので、残すなら冒頭にその旨を書く。置き場所は `../history/` が合う）
