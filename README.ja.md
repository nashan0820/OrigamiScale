# 折り紙音階 · Origami Scale

[English](README.md) · [中文](README.zh-CN.md)

[![DOI](https://zenodo.org/badge/github/1499981202.svg)](https://doi.org/10.5281/zenodo.25344604)

A4 用紙を折って作る音階です。一回折るごとに紙の長辺は 1/√2 になり、音は基音に一歩近づきます。

**音の高さ = 256 Hz + 紙の長辺**（折る前の長辺は 512 なので、768 Hz になります）

![A4 用紙を 8 回折り、各部分に折った回数と周波数を示した図](diagrams/folded-sheet.svg)

この日本語版は参考訳です。正式版は英語版と中国語版です。

## はじめに

| やりたいこと | 開くもの |
|---|---|
| 演奏する、作曲する | [`web/index.html`](web/index.html)：フォルダーごとダウンロードし、ブラウザーで開きます。インストールは不要です（画面は英語・中国語） |
| 規則をすべて読む | 仕様書（[英語](docs/spec.md)・[中国語](docs/spec.zh-CN.md)） |
| シンセサイザーでこの調律を使う | [`tuning/`](tuning/) |
| Python で音の高さを計算する | [`code/origami_scale.py`](code/origami_scale.py) |
| 曲を聴く | [`audio/`](audio/) |

## 8 つの音

紙を 2 サイズ大きいもの（×2）と 2 サイズ小さいもの（÷2）にも替えると、どのオクターブにも同じ 8 つの音が並びます。

| 音の番号 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Hz | 256.00 | 288.00 | 301.25 | 309.02 | 320.00 | 346.51 | 384.00 | 437.02 |
| 比 | 1 | 9/8 | 1+√2/8 | (1+√2)/2 | 5/4 | 1+√2/4 | 3/2 | 1+√2/2 |
| セント | 0.0 | 203.9 | 281.8 | 325.9 | 386.3 | 524.1 | 702.0 | 925.9 |
| 面 | 白 | 白 | 赤 | 赤 | 白 | 赤 | 白 | 赤 |

白い面の音は整数比で、和声を担います。赤い面の音は √2 を含み、彩りを加えます。

## 調律ファイル

| ファイル | 音の数 | 周期 |
|---|---|---|
| `origami-scale-octave.scl` + `.kbm` | 1 オクターブに 8 音（標準形） | 2∶1 |
| `origami-scale.scl` + `.kbm` | 1 周期に 9 音（紙 1 枚、0～8 回折り） | 3∶1 |

同じ名前の `.scl` と `.kbm` を一緒に読み込んでください。`.scl` は音程を記録します。`.kbm` は 256 Hz を MIDI の 60 番の鍵に置き、次の鍵から順に次の音を割り当てます。そのため、白鍵と黒鍵は普段の音名と一致しません。

## 楽曲

| 曲名 | English | 長さ | ファイル |
|---|---|---|---|
| 無重力 | Weightless | 2:13 | [weightless.mp3](audio/weightless.mp3) |
| 紙だんご | Paper Mochi | 2:03 | [paper-mochi.mp3](audio/paper-mochi.mp3) |
| アステカの夕日 | Aztec Sunset | 2:22 | [aztec-sunset.mp3](audio/aztec-sunset.mp3) |
| 折って跳ぶ | Fold and Jump | 1:08 | [fold-and-jump.mp3](audio/fold-and-jump.mp3) |
| 折って跳ぶ 2 | Fold and Jump 2 | 1:26 | [fold-and-jump-2.mp3](audio/fold-and-jump-2.mp3) |
| 午後のコーヒーの前に | Before Afternoon Coffee | 1:33 | [before-afternoon-coffee.mp3](audio/before-afternoon-coffee.mp3) |
| 2×3 | 2×3 | 1:22 | [2x3.mp3](audio/2x3.mp3) |
| 落着 | Settling | 3:06 | [settling.mp3](audio/settling.mp3) |
| 落着（ワイングラス版） | Settling (wine glasses) | 3:21 | [settling-wine-glasses.mp3](audio/settling-wine-glasses.mp3) |
| 折り紙フーガ | Origami Fugue | 1:34 | [origami-fugue.mp3](audio/origami-fugue.mp3) |
| マス目の中のスウィング | Swing in the Grid | 0:53 | [swing-in-the-grid.mp3](audio/swing-in-the-grid.mp3) |
| 楽譜と羽根ペン（音楽の冗談） | Score and Quill, a musical joke | 1:00 | [score-and-quill.mp3](audio/score-and-quill.mp3) |
| 舞い落ちる紙 | Falling Paper | 0:56 | [falling-paper.mp3](audio/falling-paper.mp3) |

「舞い落ちる紙」以外の曲は、ウェブページで開いて編集できます。「舞い落ちる紙」は [`code/origami_scale_16bars.py`](code/origami_scale_16bars.py) で生成しています。

## ライセンス

© 2026 Nashan0820 · [nashan0820@gmail.com](mailto:nashan0820@gmail.com)

制作に AI の支援を使用しています。

| 対象 | ライセンス |
|---|---|
| 文書、図、調律ファイル、音楽（`docs/`、`diagrams/`、`tuning/`、`audio/`、および `web/` と `code/` の中の文章と曲） | [CC BY-SA 4.0](LICENSE) |
| プログラムのコード（`code/` と `web/index.html`） | [MIT](LICENSE-MIT) |
| **ロゴ**（掲載場所を問わず） | **All rights reserved（無断使用を禁じます）**。[logo/LOGO.md](logo/LOGO.md) を参照 |
| `web/lame.min.js`（第三者のソフトウェア） | LGPL-3.0。[THIRD-PARTY.md](THIRD-PARTY.md) を参照 |

クレジットの書き方：

> 折り紙音階（Origami Scale）、作者 Nashan0820、CC BY-SA 4.0、DOI [10.5281/zenodo.25344604](https://doi.org/10.5281/zenodo.25344604)。変更した場合はその旨を記してください。

この音階で作曲するのに許可は要りません。ライセンスの対象はここにあるファイルで、調律のアイデアではありません。この音階で新しく作った曲は、作った方のものです。

## ファイル名

どの環境でも Internet Archive でも使えるように、英小文字、数字、ハイフン、ピリオドを使います。Python のファイルではアンダースコアを使います。ファイル名では 3@4 を `3-at-4` と書きます。
