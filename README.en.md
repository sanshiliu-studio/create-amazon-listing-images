<div align="center">

<img src="assets/github-cover.svg" alt="Sanshiliu Amazon Image Generator" width="100%">

# Sanshiliu Amazon Image Generator

A Codex skill for Amazon US sellers. Turn product photos and selling points into **19 images** across a 7-image gallery and 6 desktop/mobile A+ pairs, then review each image against the product.

`$sanshiliu-amazon-image-skill`

[![Codex Skill](https://img.shields.io/badge/Codex-Skill-111827?style=flat-square)](SKILL.md)
[![License: AGPL-3.0](https://img.shields.io/badge/License-AGPL--3.0-blue?style=flat-square)](LICENSE)
[![19 Assets](https://img.shields.io/badge/Default-19%20Images-0d9488?style=flat-square)](#default-deliverables)
[![Validation](https://github.com/sanshiliu-studio/create-amazon-listing-images/actions/workflows/validate.yml/badge.svg)](https://github.com/sanshiliu-studio/create-amazon-listing-images/actions/workflows/validate.yml)

[Install](#installation) · [Quick start](#quick-start) · [Gallery](#example-gallery) · [FAQ](#faq) · [Changelog](CHANGELOG.md) · [中文](README.md)

</div>

## Installation

Paste this request into Codex with local skill support. To generate or edit images, use a session with an image tool available.

```text
Use $skill-installer to install the complete skill from the root of this GitHub repository.
https://github.com/sanshiliu-studio/create-amazon-listing-images
Use --path . --name sanshiliu-amazon-image-skill
```

Open a new chat and type `$sanshiliu-amazon-image-skill`. If the skill is missing from the list, restart Codex.

<details>
<summary>Manual installation for a single project</summary>

[Download the repository ZIP](https://github.com/sanshiliu-studio/create-amazon-listing-images/archive/refs/heads/main.zip) and extract it. Rename the complete folder containing `SKILL.md` to `sanshiliu-amazon-image-skill` and place it under `.agents/skills/` in your project. Keep the supporting files, including `agents/`, `references/`, and `scripts/`.

Check that `.agents/skills/sanshiliu-amazon-image-skill/SKILL.md` is accessible from the project. For an existing installation, see [Updating the skill](#updating-the-skill). If the project uses a directory link, update its target.

</details>

## Quick start

Upload photos of the exact product and provide dimensions, materials, quantity, included accessories, and selling points. Then send this request.

```text
$sanshiliu-amazon-image-skill Use my product photos and specifications to create a complete Amazon US gallery and A+ set. Respond in English.
```

The default conversation language is Chinese, with English copy in the images. The example above requests an English response. For a smaller task, copy any one of these lines.

```text
$sanshiliu-amazon-image-skill Plan the selling points, layouts, and English copy for 6 A+ pairs. Stop at the plan.
$sanshiliu-amazon-image-skill Create only the 7 gallery images.
$sanshiliu-amazon-image-skill Create only 6 A+ pairs, matching the 7 gallery images I uploaded.
$sanshiliu-amazon-image-skill Change only the background of A03 mobile. Preserve the product and copy. Save a new version.
```

[Full input template and revision examples in Chinese](使用说明.md)

## Example gallery

### adidas VL Court 3.0 · Women’s Sneakers

Select any image to inspect the details at full size.

| Main image | Key benefits | Denim styling |
|---|---|---|
| [![White low-top sneaker on white](examples/vl-court/VLCourt-amazon-7/G01.jpg)](examples/vl-court/VLCourt-amazon-7/G01.jpg) | [![Front view and cushioning callout](examples/vl-court/VLCourt-amazon-7/G02.jpg)](examples/vl-court/VLCourt-amazon-7/G02.jpg) | [![Sneakers worn with cropped jeans](examples/vl-court/VLCourt-amazon-7/G03.jpg)](examples/vl-court/VLCourt-amazon-7/G03.jpg) |
| **Toe detail** | **Size guide** | **Dress styling** |
| [![T-toe overlay and stitching](examples/vl-court/VLCourt-amazon-7/G04.jpg)](examples/vl-court/VLCourt-amazon-7/G04.jpg) | [![US sizes and foot lengths](examples/vl-court/VLCourt-amazon-7/G05.jpg)](examples/vl-court/VLCourt-amazon-7/G05.jpg) | [![Sneakers worn with a burgundy dress](examples/vl-court/VLCourt-amazon-7/G07.jpg)](examples/vl-court/VLCourt-amazon-7/G07.jpg) |

### A+ layouts for desktop and mobile

| Desktop · 1464×600 | Mobile · 600×450 |
|---|---|
| [![Sneaker profile on a blue court on desktop](examples/vl-court/VLCourt-aplus/desktop/A01D.jpg)](examples/vl-court/VLCourt-aplus/desktop/A01D.jpg) | [![Sneaker profile on a blue court on mobile](examples/vl-court/VLCourt-aplus/mobile/A01M.jpg)](examples/vl-court/VLCourt-aplus/mobile/A01M.jpg) |
| [![Foot length and size example on desktop](examples/vl-court/VLCourt-aplus/desktop/A05D.jpg)](examples/vl-court/VLCourt-aplus/desktop/A05D.jpg) | [![Foot length and size example on mobile](examples/vl-court/VLCourt-aplus/mobile/A05M.jpg)](examples/vl-court/VLCourt-aplus/mobile/A05M.jpg) |

[View all 19 images](examples/vl-court/) · [Download 19 JPEGs](https://github.com/sanshiliu-studio/create-amazon-listing-images/raw/refs/heads/main/examples/vl-court/VLCourt-19.zip) · [Offline demo instructions](examples/vl-court/#offline)

## Default deliverables

| Assets | Count | Layout and dimensions |
|---|---:|---|
| Product gallery | 7 | 1 main image on white and 6 secondary images. Fashion uses portrait images, preferably 2304×3072. Other categories use square images, preferably 2560×2560. |
| Desktop A+ | 6 | 1464×600 each |
| Mobile A+ | 6 | 600×450 each, composed for mobile |
| **Total** | **19** | Separate files sharing the same visual direction |

Native gallery sizes are accepted when the aspect matches the category. For example, the sneaker gallery can use 1086×1448. The skill skips automatic upscaling. If the shortest side must exceed 2000 px, specify that in your request. A+ uses the fixed dimensions above.

## From product photos to delivery

1. **Check the product.** Match color, texture, construction, quantity, and accessories to the exact item. If an angle is missing, the skill identifies what it needs and continues with the supported views.
2. **Plan the selling points.** Map each claim to a buyer question, visible evidence, and a specific image. Preserve supplied copy and specifications, flag unverified details, and seek consent before substantive changes. [Planning](references/selling-point-planning.md) · [Preserving supplied content](references/user-content-preservation.md)
3. **Design the set.** Choose scenes, colors, typography, and lighting for the product. A full gallery includes at least 2 distinct photorealistic scenes showing the product in use, normally images 03 and 07. Keep faces outside the frame. Use Arabic digits for measurements, quantities, and steps.
4. **Review each export.** Compare every final image against the product photos. Record product fidelity, visual and copy review, and technical validation separately. Correct discrepancies and recheck the result. Report unchecked or failed images separately. [Product review](references/product-consistency.md)

<details>
<summary>What goes into the 7 gallery images and 6 A+ pairs?</summary>

| Image | Purpose |
|---|---|
| 01 | Show the actual product and quantity on white. |
| 02 | Highlight the main reasons to buy, with specific supporting details. |
| 03 | Show a person wearing or using the product. |
| 04 | Show material or construction details visible in the references. |
| 05 | Identify the measured part and show dimensions in inches and centimeters. |
| 06 | Demonstrate use, styling, installation, or storage. |
| 07 | Show the product in a different real-world use scenario with a person. |

The 6 A+ pairs typically cover positioning, value, construction, use, fit, and remaining buyer questions. Adapt the sequence to the product and create fresh compositions for A+. Review content and readability on both layouts. [A+ layouts](references/aplus-images.md) · [A+ content rules](references/aplus-content-rules.md)

</details>

## FAQ

**Does “make 7 gallery images” include A+?**  
Yes. New requests default to both sets. Say “gallery only” or “A+ only” to limit the scope. Asking for a plan alone produces a plan.

**Can I start without photos?**  
You can plan the content first. Accurate reproduction requires photos of the actual item and its key details. Explicitly requested concept images are labeled separately.

**Will every product look like the example?**  
The skill chooses a visual direction for each product. Supply brand guidelines or images from an existing series when you want continuity.

**How are AI-generated people labeled?**  
Images containing generated or redrawn photorealistic people or body parts, including hands, carry the verified metadata keyword `contains-synthetic-performer`. On Windows, check Properties → Details → Tags. The included Windows writer supports JPEG. [Metadata guide](references/synthetic-performer.md)

**Does validation guarantee Amazon approval?**  
Amazon reviews submissions against marketplace, category, and content rules. Check the current requirements before publishing. [Review guide](references/amazon-rules.md)

## Updating the skill

Read the [changelog](CHANGELOG.md) and locate your active installation. If you used `$create-amazon-listing-images`, change saved prompts to `$sanshiliu-amazon-image-skill` and update old paths in your project's `AGENTS.md`.

- **Codex installation** — use the request below.
- **Git clone** — save local changes, confirm you are on the skill repository's `main` branch, and run `git pull --ff-only`.
- **Manual installation** — back up local edits outside the skills directory and replace the installation with the complete new folder. Keep a single active copy. Restart Codex after updating.

```text
Update the installed sanshiliu-amazon-image-skill from https://github.com/sanshiliu-studio/create-amazon-listing-images.
Check the installation path and local edits. Preserve my customizations.
Verify the skill entry point and supporting files.
```

## Development and validation

<details>
<summary>Run file checks, verify AI-person tags, and run regression tests</summary>

Run these commands at the repository root with Python 3.11+ and Pillow with ImageCms. On Windows, the [PowerShell launcher](scripts/verify_images.ps1) can locate an available runtime.

```sh
python -m pip install -r requirements.txt
```

```sh
# Fashion gallery main image
python -B -X utf8 scripts/verify_images.py --category fashion --gallery-resolution native --expected-count 1 examples/vl-court/VLCourt-amazon-7/G01.jpg

# Desktop A+
python -B -X utf8 scripts/verify_images.py --category fashion --aplus-layout desktop --expected-count 1 examples/vl-court/VLCourt-aplus/desktop/A01D.jpg

# Mobile A+
python -B -X utf8 scripts/verify_images.py --category fashion --aplus-layout mobile --expected-count 1 examples/vl-court/VLCourt-aplus/mobile/A01M.jpg

# Lifestyle image with AI-person metadata check
python -B -X utf8 scripts/verify_images.py --category fashion --gallery-resolution native --expected-count 1 --synthetic-performer examples/vl-court/VLCourt-amazon-7/G03.jpg examples/vl-court/VLCourt-amazon-7/G03.jpg
```

For the complete example, run separate batches of 7 gallery images, 6 desktop images, and 6 mobile images. Set `--expected-count` for each batch. Repeat `--synthetic-performer` for each applicable image and include it in the positional input list.

Use `--category fashion` for portrait fashion images and `--category other` for square images. The skill passes `--gallery-resolution native` explicitly. Omitting the flag in a direct script call retains the legacy `high` check requiring the shortest side to exceed 2000 px. A+ has separate checks for exact dimensions, files under 2,000,000 bytes, and at least 72 DPI on both axes.

The validator checks format, color profile, transparency, and duplicates. Visually review appearance, claims, and text against the references and record the SHA-256 of each reviewed export. [Validation guide](references/file-validation.md)

```sh
python -B -X utf8 -m unittest discover -s tests -v
```

[Skill entry point](SKILL.md) · [Display name and prompt](agents/openai.yaml) · [References](references/) · [Scripts](scripts/) · [Tests](tests/)

</details>

The [examples directory](examples/) contains selected public cases. Keep personal photos, customer records, and product working files outside the skill repository.

This project is independently maintained and unaffiliated with Amazon or OpenAI.

## License

Copyright (c) 2026 三十六 · [sanshiliu.com](https://sanshiliu.com/)

The project's original skill instructions, scripts, tests, documentation, and visual assets are licensed under the **GNU Affero General Public License v3.0 only** (SPDX: `AGPL-3.0-only`). See [LICENSE](LICENSE) for the full terms.

Commercial use, modification, and redistribution are permitted subject to the license, including preservation of copyright and license notices and applicable Corresponding Source obligations when conveying covered works or modified versions. If a modified version supports remote interaction over a computer network, it must prominently offer those users an opportunity to receive that version's Corresponding Source at no charge. This summary does not replace the full license.

Quoted Amazon policies, third-party trademarks, and other third-party materials remain the property of their respective rights holders and are not relicensed by their inclusion here. Images are not automatically subject to the AGPL merely because this skill was used to generate them; applicable input-material and generation-tool terms still apply.

---

**Created by 三十六** · [sanshiliu.com](https://sanshiliu.com/) · [Issues](https://github.com/sanshiliu-studio/create-amazon-listing-images/issues)
