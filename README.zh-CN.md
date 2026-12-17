<img src="logo/logo-white-on-red.svg" width="96" alt="折纸音阶 logo">

# 折纸音阶 · Origami Scale

[English](README.md) · [日本語](README.ja.md)

[![DOI](https://zenodo.org/badge/github/1499981202.svg)](https://doi.org/10.5281/zenodo.25344604)

用一张 A4 纸折出来的音阶。每对折一次，纸的长边缩为 1/√2，音就向底音靠近一步。

**音高 = 256 Hz + 纸的长边**（整张纸长 512，所以是 768 Hz）

![一张 A4 纸折八次，每块标出折数和频率](diagrams/folded-sheet.svg)

## 从这里开始

| 我想…… | 打开 |
|---|---|
| 弹奏和谱曲 | [`web/index.html`](web/index.html)：下载整个文件夹，用浏览器打开，不用安装 |
| 看完整规则 | [规范](docs/spec.zh-CN.md) |
| 在合成器里用这个调律 | [`tuning/`](tuning/) |
| 用 Python 计算音高 | [`code/origami_scale.py`](code/origami_scale.py) |
| 听曲子 | [`audio/`](audio/) |

## 八个音级

把纸再换成大两号和小两号（×2、÷2），每个八度里就都是同样的八个音级：

| 音级 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Hz | 256.00 | 288.00 | 301.25 | 309.02 | 320.00 | 346.51 | 384.00 | 437.02 |
| 比值 | 1 | 9/8 | 1+√2/8 | (1+√2)/2 | 5/4 | 1+√2/4 | 3/2 | 1+√2/2 |
| 音分 | 0.0 | 203.9 | 281.8 | 325.9 | 386.3 | 524.1 | 702.0 | 925.9 |
| 面 | 白 | 白 | 红 | 红 | 白 | 红 | 白 | 红 |

白面音是整数比，负责和声；红面音含 √2，负责色彩。

## 调律文件

| 文件 | 音数 | 循环 |
|---|---|---|
| `origami-scale-octave.scl` + `.kbm` | 每八度 8 个（标准版） | 2∶1 |
| `origami-scale.scl` + `.kbm` | 每个循环 9 个（一张纸，折 0–8） | 3∶1 |

同名的 `.scl` 和 `.kbm` 要一起载入。`.scl` 记音程；`.kbm` 把 256 Hz 放在 MIDI 60 号键上，往后每个键是下一个音级，所以黑白键不再对应平时的音名。

## 曲子

| 曲名 | English | 时长 | 文件 |
|---|---|---|---|
| 失重 | Weightless | 2:13 | [weightless.mp3](audio/weightless.mp3) |
| 纸团子 | Paper Mochi | 2:03 | [paper-mochi.mp3](audio/paper-mochi.mp3) |
| 阿兹特克日落 | Aztec Sunset | 2:22 | [aztec-sunset.mp3](audio/aztec-sunset.mp3) |
| 折跳 | Fold and Jump | 1:08 | [fold-and-jump.mp3](audio/fold-and-jump.mp3) |
| 折跳 - 2 | Fold and Jump 2 | 1:26 | [fold-and-jump-2.mp3](audio/fold-and-jump-2.mp3) |
| 午后咖啡前 | Before Afternoon Coffee | 1:33 | [before-afternoon-coffee.mp3](audio/before-afternoon-coffee.mp3) |
| 2×3 | 2×3 | 1:22 | [2x3.mp3](audio/2x3.mp3) |
| 落定 | Settling | 3:06 | [settling.mp3](audio/settling.mp3) |
| 落定（玻璃杯版） | Settling (wine glasses) | 3:21 | [settling-wine-glasses.mp3](audio/settling-wine-glasses.mp3) |
| 折纸赋格 | Origami Fugue | 1:34 | [origami-fugue.mp3](audio/origami-fugue.mp3) |
| 格子中的swing | Swing in the Grid | 0:53 | [swing-in-the-grid.mp3](audio/swing-in-the-grid.mp3) |
| 乐谱与鹅毛笔（戏谑曲） | Score and Quill, a musical joke | 1:00 | [score-and-quill.mp3](audio/score-and-quill.mp3) |
| 落纸 | Falling Paper | 0:56 | [falling-paper.mp3](audio/falling-paper.mp3) |

除《落纸》外，都能在网页里打开和修改。《落纸》由 [`code/origami_scale_16bars.py`](code/origami_scale_16bars.py) 生成。

## 协议

© 2026 Nashan0820 · [nashan0820@gmail.com](mailto:nashan0820@gmail.com)

制作中有 AI 辅助。

| 部分 | 协议 |
|---|---|
| 文档、图、调律文件和音乐（`docs/`、`diagrams/`、`tuning/`、`audio/`，以及 `web/`、`code/` 里的文字和曲子） | [CC BY-SA 4.0](LICENSE)（[官方中文版](https://creativecommons.org/licenses/by-sa/4.0/legalcode.zh-hans)） |
| 程序代码（`code/` 和 `web/index.html`） | [MIT](LICENSE-MIT) |
| **logo**，无论出现在哪里 | **保留所有权利**，见 [logo/LOGO.md](logo/LOGO.md) |
| `web/lame.min.js`（第三方） | LGPL-3.0，见 [THIRD-PARTY.md](THIRD-PARTY.md) |

署名写法：

> 折纸音阶（Origami Scale），作者 Nashan0820，CC BY-SA 4.0，DOI [10.5281/zenodo.25344604](https://doi.org/10.5281/zenodo.25344604)。有改动请注明。

用这个音阶作曲不需要许可。协议管的是这里的文件，不是调律这个想法；你用它写的新曲子归你自己。

## 文件命名

用小写英文字母、数字、连字符和点，这样在各种系统和 Internet Archive 上都能用。Python 文件用下划线。文件名里把 3@4 写成 `3-at-4`。
