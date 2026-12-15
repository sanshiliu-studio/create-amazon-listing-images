<div align="center">

<img src="assets/github-cover.svg" alt="三十六亚马逊图片生成器" width="100%">

# 三十六亚马逊图片生成器

面向亚马逊美国站卖家的 Codex 技能。上传实拍图和卖点，制作 **7 张商品图 + 6 组 A+ 双端图**，共 **19 张**，逐张对照实物。

`$sanshiliu-amazon-image-skill`

[![Codex Skill](https://img.shields.io/badge/Codex-Skill-111827?style=flat-square)](SKILL.md)
[![License: AGPL-3.0](https://img.shields.io/badge/License-AGPL--3.0-blue?style=flat-square)](LICENSE)
[![19 Assets](https://img.shields.io/badge/Default-19%20Images-0d9488?style=flat-square)](#默认交付)
[![Validation](https://github.com/sanshiliu-studio/create-amazon-listing-images/actions/workflows/validate.yml/badge.svg)](https://github.com/sanshiliu-studio/create-amazon-listing-images/actions/workflows/validate.yml)

[快速安装](#快速安装) · [一句话调用](#一句话调用) · [示例预览](#示例预览) · [常见问题](#常见问题) · [更新日志](CHANGELOG.md) · [English](README.en.md)

</div>

## 快速安装

在支持本地技能的 Codex 对话中粘贴以下指令。实际生成和编辑图片需要当前会话提供图像工具。

```text
使用 $skill-installer 从以下 GitHub 仓库的根目录安装完整技能。
https://github.com/sanshiliu-studio/create-amazon-listing-images
请指定 --path . --name sanshiliu-amazon-image-skill
```

安装后新开对话，输入 `$sanshiliu-amazon-image-skill`。如果列表里没有出现「三十六亚马逊图片生成器」，重新打开 Codex。

<details>
<summary>手动安装到单个项目</summary>

[下载仓库 ZIP](https://github.com/sanshiliu-studio/create-amazon-listing-images/archive/refs/heads/main.zip) 并解压。将包含 `SKILL.md` 的完整目录命名为 `sanshiliu-amazon-image-skill`，放在项目的 `.agents/skills/` 下。保留 `agents/`、`references/`、`scripts/` 等配套文件。

确认项目中可以读取 `.agents/skills/sanshiliu-amazon-image-skill/SKILL.md`。已有同名安装时，先看[更新方法](#更新技能)。如果项目通过目录链接使用技能，请更新链接指向的那份文件。

</details>

## 一句话调用

上传同款实拍图，附上尺寸、材质、售卖数量、配件和卖点，然后发送以下指令。

```text
$sanshiliu-amazon-image-skill 根据我上传的实拍图和商品资料，制作一整套亚马逊美国站商品图片。
```

默认用中文沟通，图片里的文案使用英文。需要先规划、补图或局部修改时，可单独复制下面任意一行。

```text
$sanshiliu-amazon-image-skill 只规划 6 组 A+ 的卖点、构图和英文文案，暂不生图。
$sanshiliu-amazon-image-skill 只做 7 张图库图片，不做 A+。
$sanshiliu-amazon-image-skill 沿用已上传的 7 张图库图风格，只补 6 组 A+ 双端图。
$sanshiliu-amazon-image-skill 只改 A03 移动版的背景，保留产品和文案，另存新版本。
```

[完整资料模板与修改示例](使用说明.md)

## 示例预览

### adidas VL Court 3.0 女鞋

从鞋头细节到上脚效果，点击任意图片查看原图。

| 白底主图 | 核心卖点 | 牛仔穿搭 |
|---|---|---|
| [![白底上的白色低帮鞋](examples/vl-court/VLCourt-amazon-7/G01.jpg)](examples/vl-court/VLCourt-amazon-7/G01.jpg) | [![鞋头正面与缓震卖点](examples/vl-court/VLCourt-amazon-7/G02.jpg)](examples/vl-court/VLCourt-amazon-7/G02.jpg) | [![牛仔裤搭配白色运动鞋](examples/vl-court/VLCourt-amazon-7/G03.jpg)](examples/vl-court/VLCourt-amazon-7/G03.jpg) |
| **鞋头细节** | **女鞋尺码** | **裙装穿搭** |
| [![T 形鞋头与车线特写](examples/vl-court/VLCourt-amazon-7/G04.jpg)](examples/vl-court/VLCourt-amazon-7/G04.jpg) | [![美码与脚长对照表](examples/vl-court/VLCourt-amazon-7/G05.jpg)](examples/vl-court/VLCourt-amazon-7/G05.jpg) | [![酒红色连衣裙搭配运动鞋](examples/vl-court/VLCourt-amazon-7/G07.jpg)](examples/vl-court/VLCourt-amazon-7/G07.jpg) |

### 同一组 A+，两种构图

| 桌面端 · 1464×600 | 移动端 · 600×450 |
|---|---|
| [![蓝色场地上的鞋身侧面 · 桌面](examples/vl-court/VLCourt-aplus/desktop/A01D.jpg)](examples/vl-court/VLCourt-aplus/desktop/A01D.jpg) | [![蓝色场地上的鞋身侧面 · 移动](examples/vl-court/VLCourt-aplus/mobile/A01M.jpg)](examples/vl-court/VLCourt-aplus/mobile/A01M.jpg) |
| [![脚长与尺码示例 · 桌面](examples/vl-court/VLCourt-aplus/desktop/A05D.jpg)](examples/vl-court/VLCourt-aplus/desktop/A05D.jpg) | [![脚长与尺码示例 · 移动](examples/vl-court/VLCourt-aplus/mobile/A05M.jpg)](examples/vl-court/VLCourt-aplus/mobile/A05M.jpg) |

[查看全部 19 张图](examples/vl-court/) · [下载 19 张 JPEG](https://github.com/sanshiliu-studio/create-amazon-listing-images/raw/refs/heads/main/examples/vl-court/VLCourt-19.zip) · [离线演示说明](examples/vl-court/#offline)

## 默认交付

| 图片 | 数量 | 画幅与规格 |
|---|---:|---|
| 商品图库 | 7 张 | 白底主图 1 张，副图 6 张。时尚类用竖图，优先 2304×3072。非时尚类用方图，优先 2560×2560 |
| A+ 桌面端 | 6 张 | 每张 1464×600 |
| A+ 移动端 | 6 张 | 每张 600×450，按移动端重新排版 |
| **合计** | **19 张** | 每张独立导出，图库和 A+ 共用一套视觉规范 |

图库接受符合品类画幅的原生分辨率，例如女鞋可用 1086×1448。默认不为凑像素自动放大。需要严格执行短边大于 2000 px 时，请在任务中写明。A+ 按表中尺寸交付。

## 从实拍到交付

1. **核对商品。** 根据本款实拍和资料确认颜色、纹理、结构、数量与配件。缺关键视角时先完成有依据的部分，列出需要补充的资料。
2. **分配卖点。** 将每个卖点对应到买家关心的问题、画面证据和具体图号。保留用户提供的文案与参数，缺少独立佐证时标明来源，实质删改先征得同意。[卖点规划](references/selling-point-planning.md) · [用户内容保留规则](references/user-content-preservation.md)
3. **设计两套图片。** 根据商品选择场景、配色、字体和光线。完整图库至少包含 2 张不同的写实人物使用场景，默认放在第 3、7 张，避开人脸。尺寸、数量和步骤统一使用阿拉伯数字。
4. **逐张复核。** 将最终文件逐一与本款实拍对照，分别记录商品一致性、文案与视觉、文件规格的检查结果。发现偏差先修正再复核。未核实或未通过的图片单独列出。[实物一致性终检](references/product-consistency.md)

<details>
<summary>展开查看 7 张图库与 6 组 A+ 的内容分工</summary>

| 图号 | 内容 |
|---|---|
| 01 | 白底主图：准确展示本次售卖的商品与数量 |
| 02 | 核心卖点：用有依据的信息解释购买价值 |
| 03 | 真人使用场景 1：可信的日常使用、穿戴或操作 |
| 04 | 材质与结构：参考支持的真实细节 |
| 05 | 尺寸：真实数据、正确测量对象、in/cm 双单位 |
| 06 | 使用方式：操作、搭配、安装或收纳 |
| 07 | 真人使用场景 2：不同使用情境，不重复第 3 张 |

A+ 默认 6 组内容：**产品定位 → 核心价值 → 材质结构 → 使用搭配 → 尺寸适配 → 顾虑解答**。每组分别制作桌面与移动图，不直接复制已发布的图库成图。

A+ 的内容按商品信息调整。每组分别核对桌面和移动版的可读性及内容限制。[双端图片规划](references/aplus-images.md) · [A+ 内容规则](references/aplus-content-rules.md)

</details>

## 常见问题

**说“做七图”会同时制作 A+ 吗？**  
会。新任务默认制作两套。只需要其中一套时，请写“只做七图”或“只做 A+”。只问内容规划时会先给方案。

**没有实拍图可以开始吗？**  
可以先规划内容。要还原实物，请提供同款照片及关键细节。明确要求概念图时可探索设计方向，概念图单独标注。

**每个产品都会沿用示例的风格吗？**  
每款商品单独确定视觉方向。已有品牌规范、参考图或系列风格时，可以随商品资料一起提供。

**AI 人物如何标记？**  
含 AI 生成或重绘的写实人物、手部等人体局部时，在文件元数据中写入并回读 `contains-synthetic-performer`。可在 Windows 文件属性的“详细信息 → 标记”查看。随附的 Windows 写入脚本支持 JPEG。[标记与验证方法](references/synthetic-performer.md)

**验收通过就能保证平台过审吗？**  
平台会按站点、类目和内容审核。这里列出的是技能交付规格，发布前还需核对对应类目的当前要求。[规则核对指南](references/amazon-rules.md)

## 更新技能

先查看[更新日志](CHANGELOG.md)，确认当前使用的技能目录。旧版调用名 `$create-amazon-listing-images` 已改为 `$sanshiliu-amazon-image-skill`，请一并更新保存的提示词和项目 `AGENTS.md` 中的旧路径。

- **通过 Codex 安装**时，可将下方指令交给 Codex。
- **通过 Git 克隆**时，确认当前目录是本技能仓库的 `main` 分支且已保存本地修改，再执行 `git pull --ff-only`。
- **手动解压安装**时，先将本地改动备份到技能目录外，再用最新版完整目录替换原安装，保持单一入口。更新后重新打开 Codex。

```text
请从 https://github.com/sanshiliu-studio/create-amazon-listing-images 更新已安装的 sanshiliu-amazon-image-skill。
先核对实际安装位置和本地改动，保留我的自定义内容，更新后核对技能入口和引用文件。
```

## 开发与验收

<details>
<summary>用仓库示例运行文件检查、人物标签验证和回归测试</summary>

在仓库根目录使用 Python 3.11+ 和带 ImageCms 的 Pillow。先安装依赖，再按需运行检查。Windows 用户也可通过 [PowerShell 启动器](scripts/verify_images.ps1) 查找可用环境。

```sh
python -m pip install -r requirements.txt
```

```sh
# 女鞋图库 · 白底主图
python -B -X utf8 scripts/verify_images.py --category fashion --gallery-resolution native --expected-count 1 examples/vl-court/VLCourt-amazon-7/G01.jpg

# A+ 桌面端
python -B -X utf8 scripts/verify_images.py --category fashion --aplus-layout desktop --expected-count 1 examples/vl-court/VLCourt-aplus/desktop/A01D.jpg

# A+ 移动端
python -B -X utf8 scripts/verify_images.py --category fashion --aplus-layout mobile --expected-count 1 examples/vl-court/VLCourt-aplus/mobile/A01M.jpg

# 人物场景 · 同时验证披露标签
python -B -X utf8 scripts/verify_images.py --category fashion --gallery-resolution native --expected-count 1 --synthetic-performer examples/vl-court/VLCourt-amazon-7/G03.jpg examples/vl-court/VLCourt-amazon-7/G03.jpg
```

检查完整示例时，分别传入 7 张图库、6 张桌面图、6 张移动图，逐批指定 `--expected-count`。每张含 AI 人物的图片都要单独加 `--synthetic-performer`，并保留在同一批输入文件中。

图库用 `--category fashion` 检查竖图，用 `--category other` 检查方图。技能默认显式传入 `--gallery-resolution native`。直接调用脚本并省略此参数时，仍沿用 `high` 的短边大于 2000 px 检查。A+ 独立检查像素、文件大小小于 2,000,000 字节、双向 DPI 至少 72。

文件脚本检查格式、色彩、透明度、重复图片等。外观、功能卖点和文字需要逐张目视复核，记录与最终文件对应的 SHA-256。[完整验收说明](references/file-validation.md)

```sh
python -B -X utf8 -m unittest discover -s tests -v
```

[技能入口](SKILL.md) · [显示与调用配置](agents/openai.yaml) · [参考规则](references/) · [脚本](scripts/) · [测试](tests/)

</details>

仅在 [examples/](examples/) 收录明确选定的公开案例。请将商品工作资料、个人实拍和客户记录保存在技能仓库外。

## 开源许可证

Copyright (c) 2026 三十六 · [sanshiliu.com](https://sanshiliu.com/)

本项目原创的技能指令、脚本、测试、文档及视觉素材采用 **GNU Affero General Public License v3.0 only**（SPDX：`AGPL-3.0-only`），完整条款见 [LICENSE](LICENSE)。

允许商用、修改和再分发，须保留版权及许可声明。分发受许可作品或修改版本时，应按许可证履行相应源码等义务；如果修改版本支持用户通过网络远程交互，须向这些用户显著提供免费获取该版本相应源码的机会。以上为简要说明，具体以许可证全文为准。

引用的 Amazon 规范原文、第三方商标及其他第三方材料仍归原权利人所有，不因收录于本仓库而改用本许可证。使用本技能生成的图片不会仅因使用本技能而自动适用 AGPL；输入素材和生成工具的适用条款仍需遵守。

本项目独立维护，与 Amazon 或 OpenAI 无官方隶属关系。

**作者 · 三十六** · [作者网站](https://sanshiliu.com/) · [问题反馈](https://github.com/sanshiliu-studio/create-amazon-listing-images/issues)
