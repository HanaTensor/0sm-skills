# 0sm-skills — 0-Sphere Model reference repository

Satoshi Hanamura の 0-Sphere Model 論文系列の参照リポジトリ。**寄託済み 66 本**（#1–#67、#16 永久欠番。最新は #67、2026-12-17、DOI 10.5281/zenodo.25310866）＋**未寄託の草稿**（`drafts/`。番号は寄託するときに決める。2026-11 に付けた仮番号の対応は `tex-sources/RENUMBER-2026-11-13.md`）。

## 現行構成（これだけ見ればよい）

| 場所 | 内容 | 正典性 |
|---|---|---|
| [index.md](index.md) | 全論文 DOI 表（公開向け）と Corrections Log（訂正・撤回の記録） | **DOI と訂正の記録は、ここが最新**（2026-12-29。baseline は 2026-07-10 時点で止まっている） |
| [SPINE.md](SPINE.md) | 壁練の背骨: 量子重力への森の地図（基礎・合格条件 C1–C7・橋 B0–B12・棚）、次の一手、開き方の型（問・Q・判・測） | **壁練で最初に読む一枚**。背骨の状態の正典 |
| [wall-practice-index.md](wall-practice-index.md) | 壁練の台帳: §0 所在（前線・幹）・§2 地雷・発火チェーン・課題台帳 | skill `0sm-wall-practice` の fetch 先。所在と地雷の正典。更新履歴は [CHANGELOG-wall-practice.md](CHANGELOG-wall-practice.md) |
| [trunks/](trunks/README.md) | 派生議論の起点となる自己完結セル（一幹＝一ファイル）。幹 T1–T8 と別系列 D1–D3。旧版は `trunks/archive/` | 幹本体が正典。index に内容を複製しない |
| [drafts/](drafts/README.md) | 未寄託の草稿（短い名前で置き、番号を持たない） | 寄託したら `tex-sources/NN/` へ移す |
| `tex-sources/NN/` | 論文 #NN の一次資料（main.tex=Zenodo清書版 / main-overleaf.tex=Overleaf原本 / overleaf/rK/=完全スナップショット / PDF / 図版 / readme。規約は [tex-sources/OVERLEAF-MANIFEST.md](tex-sources/OVERLEAF-MANIFEST.md)） | 一次資料の正典 |
| [translations-ja/](translations-ja/README.md) | 論文の日本語訳 PDF（希望した論文だけ。`NNN_vK_ja.pdf`） | 訳は便宜用。原文が正 |
| `workspace-baselines/` | curate workspace の **2026-07-10 時点**のスナップショット（v9.00 の tar 1 本。論文ごとの個票は #1–#64） | その時点の記録。#65–#67 と、その後に版が上がった #36・#51 は含まない |
| `history/` | 大きな作業セッションの履歴文書（日付別）。2026-12-29 の年末の棚卸しは [history/2026-12-29-year-end-inventory.md](history/2026-12-29-year-end-inventory.md) | 経緯の記録 |
| `handouts/`・`redteam/`・`skill-updates/` | 配布用の資料（docx）／レッドチームの記録／壁練スキルの原本 | それぞれの README か冒頭 |

## Claude での使い方

- **壁練**: `SPINE.md` と `wall-practice-index.md` を fetch（raw URL 推奨。jsDelivr はキャッシュ遅延あり）→ **SPINE → index §2 地雷**の順に読む → テーマが幹に該当すれば `trunks/README.md` §0 → 幹の「概要」「現在地」→ 必要な節（幹を丸ごと読むのは改版するとき）
- **skill 本体の正典**: `skill-updates/0sm-wall-practice-SKILL.md`。org カタログ側へ反映するのは User の手作業（反映漏れがあると転換前の版が発火する）
- **curate / Zenodo 寄託**: skill `0sm-corpus-curate` / `0sm-zenodo-upload` を invoke（規約の正典はスキル側。本 repo にコピーを置かない）
- **原文精読**: `https://raw.githubusercontent.com/HanaTensor/0sm-skills/main/tex-sources/NN/main.tex`（Zenodo 清書版。**66 本すべてにある**。#1–#64 には Overleaf 原本 `.../NN/main-overleaf.tex` もある。#65–#67 はリポジトリが上流なので main.tex だけ）

## 片付けた物（2026-12-29 の年末の棚卸し）

今の版からは外したが、**git の履歴には残っている**（2026-12-27 のコミット `63e0b56` までの版で見られる）。

- `attic/`（2026-04 以前の CDN-fetch 方式の遺産。`01/`〜`07/`、`pipeline-manifest.md`、`global-concept.md`、`zenodo/`）── 参照する文書が無くなっていた。
- `workspace-baselines/` の旧い tar 3 本（v8.04、v8.05 が 2 本）と `read.me` ── v9.00 の 1 本だけを残した。
- `tex-sources/NN/.gitkeep` 55 個（中身のあるフォルダには不要。欠番の `16/` の 1 個だけ残した）と、試し書きの 2 ファイル（`48/dummy.txt`、`51/readme_test.txt`）。

何をどこへ動かしたか、何が食い違っていたかは [history/2026-12-29-year-end-inventory.md](history/2026-12-29-year-end-inventory.md)。
