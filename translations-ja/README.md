# translations-ja — 日本語訳 PDF

0-Sphere Model 論文の**日本語訳 PDF** の置き場。ここに行けば和文の資料がある、という目印の棚。

- **新しく寄託する論文は、寄託のたびに訳す**（2026-12-17 から。#67 が最初）。訳は同じ Zenodo のレコードにも同梱する。手順は下の「寄託のときの手順」。
- **既に寄託した論文は遡って全部は訳さない。** 著者が必要と思ったときに、思った論文だけ追加する。
- 英語原文が正。訳は読む便宜のためのもので、引用・DOI は原文（Zenodo）を指す。
- 原文の一次資料（main.tex・図版）は `../tex-sources/NN/`。ここには訳の PDF だけを置く。

## 命名

`NNN_vK_ja.pdf` — NNN は論文番号を 3 桁にそろえる（並び順のため）、K は訳した原文の版。
同じ論文の版が上がって訳し直したときは、新しい版を足し、古い版は消す（履歴は git に残る）。

## 寄託のときの手順

#67 で行ったやり方を、毎回の手順とする。

1. **訳す時期:** 英文の寄託一式（main.tex・readme・relations・説明文）ができた段階で訳す。DOI の予約より前でよい。
2. **訳し方:** 忠実に訳す。主張を足さない・弱めない。英文の誤りに気づいても、訳では直さずそのまま訳す。式・数値・式番号・参考文献・コードは原文のまま。用語と文体は既存の訳（#66・#67）にそろえる。
3. **英文の点検:** 訳しながら気づいた点は「英文の点検メモ」にまとめて著者に渡す（直すべきもの／著者の判断が要るもの／軽微なもの）。著者が母国語で読んで決め、**直すのは英文の側**。英文を直したら、訳も同じように直す。
4. **組版:** 英語の main.tex を土台に xeCJK（ヒラギノ明朝 ProN W3/W6）を足して tectonic で組む。全頁を目で確かめる（字の欠け・はみ出し・表と図の崩れ）。訳の .tex は repo に入れない。
5. **表紙の注記:** 「参照の便宜のため日本語に訳し、原文と同じ Zenodo のレコードに収めた。式・数値・参考文献・コードは原文のまま。英語原文が正」。
6. **DOI が決まったら:** 英語と日本語の両方に DOI を入れて組み直す。
7. **Zenodo のレコード:**
   - ファイル名は `zenodo_<record>_ja.pdf`（英語版 `zenodo_<record>.pdf` と並べる）。
   - readme.txt の CONTENTS に一項目足す（日本語訳・頁数・参照の便宜のため・英語原文が正。AI の関わりは役割だけを一行）。
   - main.tex には書かない。
   - 説明文の要旨の直後に一行: *A Japanese translation of the paper (zenodo_<record>_ja.pdf) is included in this record for reference; the English text governs.* ── ファイル名を `<code>` で囲まない（Zenodo ではピンクの帯で表示される）。
   - 既定のプレビュー（Default preview）は英語の PDF にする。
8. **この棚:** 同じ PDF を `NNN_v1_ja.pdf` としてここに置き、下の表に一行足す（「Zenodo のレコードにも同梱」と添える）。

## 一覧

| ファイル | 論文 | 訳した原文の版 | 原文 DOI | 追加日 |
|---|---|---|---|---|
| [029_v1_ja.pdf](029_v1_ja.pdf) | #29 Geometric Structure of Spinorial Phase Accumulation along Thermal Geodesics | v1（2025-12-27） | 10.5281/zenodo.18067760 | 2026-11-27 |
| [030_v2_ja.pdf](030_v2_ja.pdf) | #30 From Curvature to Connection: Revisiting the Geometric Origin of Conservation Laws | v2（2026-03-01） | 10.5281/zenodo.18819682 | 2026-11-27 |
| [031_v1_ja.pdf](031_v1_ja.pdf) | #31 Line Integrals as Fundamental Observables in Physics: A Unified Principle Behind the Aharonov–Bohm Effect, Berry Phase, and Wilson Loops | v1（2026-01-10） | 10.5281/zenodo.18203433 | 2026-11-27 |
| [051_v3_ja.pdf](051_v3_ja.pdf) | #51 Helical Trajectory, Fixed-Endpoint Line Integrals, and the Emergence of the Spacetime Metric in the 0-Sphere Model | v3（2026-11-25） | 10.5281/zenodo.24521440 | 2026-11-26 |
| [066_v1_ja.pdf](066_v1_ja.pdf) | #66 Subluminal Zitterbewegung and the Invariant Speed: An Internal Refractive Index for the 0-Sphere Model | v1（2026-11-14・寄託版） | 10.5281/zenodo.23750210 | 2026-11-26 |
| [067_v1_ja.pdf](067_v1_ja.pdf) | #67 From Thermal Rays to Matter Waves: The Hamilton Analogy, Phase and Group Indices, and the Schrödinger Envelope in the 0-Sphere Model | v1（2026-12-17・寄託版。Zenodo のレコードにも `zenodo_25310866_ja.pdf` として同梱） | 10.5281/zenodo.25310866 | 2026-12-17 |
