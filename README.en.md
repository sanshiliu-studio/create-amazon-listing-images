<div align="center">

[![Sanshiliu Amazon Image Generator](assets/github-cover.svg)](https://sanshiliu.com/)

# Sanshiliu Amazon Image Generator（三十六亚马逊图片生成器）

**A shared visual system for product galleries and desktop/mobile A+ images.**

[![Codex Skill](https://img.shields.io/badge/Codex-Skill-111827?style=flat-square)](SKILL.md)
[![License: AGPL-3.0](https://img.shields.io/badge/License-AGPL--3.0-blue?style=flat-square)](LICENSE)
[![19 Assets](https://img.shields.io/badge/Default-19%20Images-0d9488?style=flat-square)](#default-deliverables)
[![Validation](https://github.com/sanshiliu-studio/create-amazon-listing-images/actions/workflows/validate.yml/badge.svg)](https://github.com/sanshiliu-studio/create-amazon-listing-images/actions/workflows/validate.yml)

[中文](README.md) · [Skill instructions](SKILL.md) · [Changelog (Chinese)](CHANGELOG.md) · [Full user guide, Chinese](使用说明.md) · [Author website](https://sanshiliu.com/)

</div>

## Overview

A Codex skill for planning, generating, revising, and reviewing Amazon US product images. It coordinates the workflow with the image tools available in the current session. The included Python scripts perform read-only file validation; they do not generate images.

**Author: 三十六 · [sanshiliu.com](https://sanshiliu.com/)**

## Default deliverables

| Asset | Count | Specification |
|---|---:|---|
| Product gallery | 7 | 1 main image + 6 secondary images; preferred targets: non-fashion 2560×2560, fashion 2304×3072; native outputs including 1086×1448 are also accepted by default |
| A+ desktop | 6 | 1464×600 each |
| A+ mobile | 6 | 600×450 each, with a dedicated layout |
| Total | **19** | Shared product facts, colors, lighting, materials, typography, and scene direction |

New production requests include both sets unless the user explicitly limits the scope. Partial revisions preserve unrelated images. Native gallery resolution is already accepted: continue without repeatedly asking for preview approval or automatically upscaling. Missing evidence, failed A+ requirements, or separately requested hard requirements remain visible as incomplete items.

## Example gallery

### Burgundy belt with a gold-tone buckle

**7 gallery images + 6 desktop/mobile A+ pairs: 19 images in total.**

<p>
  <a href="examples/burgundy-belt/"><img src="examples/burgundy-belt/images/01.jpg" width="30%" alt="Burgundy belt main-image draft; surface texture still needs calibration"></a>
  <a href="examples/burgundy-belt/"><img src="examples/burgundy-belt/images/03.jpg" width="30%" alt="Burgundy belt styled with jeans"></a>
  <a href="examples/burgundy-belt/"><img src="examples/burgundy-belt/images/07.jpg" width="30%" alt="Burgundy belt styled with a dress"></a>
</p>

[View all 19 images and download instructions](examples/burgundy-belt/) · [Interactive HTML file](examples/burgundy-belt/index.html)

This is a **revision preview**. Gallery image 01 and A05 desktop still need surface-texture calibration; final product fidelity and platform approval are not established. The original review notes are retained. Download the repository to open the interactive HTML; GitHub's file view displays source code.

## Key rules

- **Style scope:** coordinate gallery and A+ within the current SKU/set, without forcing identical layouts or an editorial aesthetic. Choose typography, backgrounds and visual direction for the current product and information needs; respect explicitly requested brand continuity. Task records, scripts and examples are not global defaults and may become persistent rules only when the user explicitly requests that scope.

- **Preserve user content:** retain user-supplied copy, specifications and selling points and map them to the intended images. Missing independent evidence permits a reminder, not unilateral deletion, weakening or rewriting. Distinguish user inputs from AI inventions and independent verification. Preserve originals, flag specific conflicts, and obtain consent for substantive changes. See [user-content preservation](references/user-content-preservation.md).

- **Selling-point coverage:** map confirmed facts to buyer value, visible evidence and image assignments before choosing layouts. Secondary gallery and A+ images may use necessary headlines, explanations, detail views and labels; lifestyle images must demonstrate actual use value. Review the final images for missing claims, unreadable evidence and repetition. Minimalism is optional, and improved conversion is not guaranteed. See [selling-point planning](references/selling-point-planning.md).

- **Product fidelity across all categories:** inspect every generated or edited product image against actual SKU photos and confirmed facts, regardless of image type, batch size, or revision scope. Check close-up texture, structure, accessories, dimensions, and implied features; verify each SKU separately in multi-product scenes. Review desktop and mobile separately and recheck revised exports. Correct discrepancies before acceptance; unchecked, unverified, or failed images do not count as completed deliverables. Do not substitute generic concept products when actual-product fidelity is required.
- **Consistent art direction:** gallery and A+ records reference the same visual specification. A+ uses independently designed compositions.
- **Human lifestyle scenes:** a complete gallery includes at least 2 distinct photorealistic human-use scenes, normally images 03 and 07. Faces remain outside the frame. AI-generated people are not described as actual product photography.
- **Numeric clarity:** use Arabic digits throughout image copy, captions, alt text, and new prompts, including values below 10. Examples: `1.50 in / 3.8 cm`, `2 pieces`, `Step 1`.
- **AI-person disclosure:** applicable files carry the exact `contains-synthetic-performer` keyword in Windows Tags and XMP metadata, with readback verification.
- **Separate reviews:** product fidelity, visual/content review, and file validation are recorded independently.

The gallery covers the main product, core benefit, human scene 1, details, dimensions, usage, and human scene 2. A+ covers positioning, value, materials/construction, usage/styling, fit/dimensions, and remaining purchase questions.

## Installation

Send this in a Codex session supporting local skills:

```text
Use $skill-installer to install the skill from the repository root:
https://github.com/sanshiliu-studio/create-amazon-listing-images
Install it with the name sanshiliu-amazon-image-skill.
```

Invoke it in a subsequent turn. If it does not appear, reopen Codex. You can also download the repository and attach its `SKILL.md` to a conversation. See the [official skill installation guidance](https://learn.chatgpt.com/docs/build-skills#install-curated-skills-for-local-use).

For project discovery, expose the skill at `<project>/.agents/skills/sanshiliu-amazon-image-skill/SKILL.md`. Existing `.codex/skills` installations can use a directory link to the original folder, keeping one source rather than independent copies. Add a project `AGENTS.md` instruction to read that file for product-image tasks. If discovery has not refreshed, explicitly provide the full skill path; report the path actually read at task startup. Filesystem accessibility alone does not prove the current session has refreshed its skill list.

Actual-product reproduction is the default; concept exploration requires an explicit user request or acceptance. Supply actual SKU references and product invariants with every product-image call. Bind each visual review to the final file's SHA-256 and recheck it before delivery. File-validator success does not establish product fidelity, and scripts must not populate visual-review passes automatically.

The file validators use Python 3.11+ and Pillow/ImageCms. Install the pinned dependency when needed:

```sh
python -m pip install -r requirements.txt
```

The scripts do not install dependencies automatically or call a paid image-generation API.

## Quick start

Provide product photographs and confirmed specifications, then send:

```text
$sanshiliu-amazon-image-skill

Create a coordinated Amazon US gallery and 6 paired A+ groups: 19 images total.
Use a shared visual specification. Gallery images 03 and 07 must show distinct
photorealistic human-use scenes with faces excluded.
A+ desktop: 1464×600. A+ mobile: 600×450, with a dedicated composition.
Use Arabic digits for every numeric value. Review the final product appearance,
structure, dimensions, and claims against the supplied references.
Do not invent missing specifications.

Product and SKU:
Color, material, and finish:
Confirmed dimensions and measurement definitions:
Sold quantity and included items:
Confirmed features and supporting evidence:
Reference images and their roles:
Brand/style references, if available:
```

For a limited task, explicitly request gallery-only, A+-only, content planning without generation, or a named image revision.

## Validation

Read the first gallery image's actual dimensions and review its category aspect, product, and clarity, then continue at the accepted native resolution without another approval. A shortest side above 2000px remains a preferred goal rather than a default stop condition. The first desktop/mobile A+ pair must still meet its fixed sizes. Failed A+ or separately requested hard requirements allow at most 1 materially different, supported correction.

Run these examples from the repository directory with actual image paths:

```sh
python -B -X utf8 scripts/verify_images.py --category other --gallery-resolution native --expected-count 1 gallery-01.jpg
python -B -X utf8 scripts/verify_images.py --category other --aplus-layout desktop --expected-count 1 A01-desktop.jpg
python -B -X utf8 scripts/verify_images.py --category other --aplus-layout mobile --expected-count 1 A01-mobile.jpg
```

Use separate batches for a complete set: gallery count 7, desktop count 6, mobile count 6. The skill uses `--gallery-resolution native` by default; choose `high` only for an explicitly requested shortest side above 2000px. Omitting the flag retains the legacy high-resolution check for compatibility. A+ dimensions are unaffected. Add `--synthetic-performer <path>` for every applicable AI-person file in the current batch.

Checks include dimensions, actual format and matching suffix, sampled ICC behavior or valid PNG sRGB declarations, transparency, animation, byte/exact-pixel duplicates, and required disclosure metadata. A+ also requires a file below 2,000,000 bytes and declared DPI of at least 72 in both directions.

These checks do not recognize product redesigns, true performance, human-scene quality, or text errors. The operator reviews final images against source evidence and records those results separately. The Windows metadata writer supports actual JPEG files; other platforms/formats require separate verification.

## Repository

- [`SKILL.md`](SKILL.md): workflow entry point.
- [`使用说明.md`](使用说明.md): complete Chinese user guide.
- [`references/`](references/): content, fidelity, metadata, and validation procedures.
- [`scripts/`](scripts/): file validators and the Windows metadata writer.
- [`tests/`](tests/): regression tests.

```sh
python -B -X utf8 -m unittest discover -s tests -v
```

Only explicitly selected public generated examples are included under `examples/`. Personal product photographs, customer records, and other generation outputs and working records remain local. The local `outputs/` directory is ignored.

These export sizes and creative rules are project defaults, not a claim that every Amazon module has the same requirements. Current category rules and platform review remain separate. This independent project is not endorsed by Amazon or OpenAI.

---

## License

Copyright (c) 2026 三十六 · [sanshiliu.com](https://sanshiliu.com/)

The project's original skill instructions, scripts, tests, documentation, and visual assets are licensed under the **GNU Affero General Public License v3.0 only** (SPDX: `AGPL-3.0-only`). See [LICENSE](LICENSE) for the full terms.

Commercial use, modification, and redistribution are permitted subject to the license, including preservation of copyright and license notices and applicable Corresponding Source obligations when conveying covered works or modified versions. If a modified version supports remote interaction over a computer network, it must prominently offer those users an opportunity to receive that version's Corresponding Source at no charge. This summary does not replace the full license.

Quoted Amazon policies, third-party trademarks, and other third-party materials remain the property of their respective rights holders and are not relicensed by their inclusion here. Images are not automatically subject to the AGPL merely because this skill was used to generate them; applicable input-material and generation-tool terms still apply.

---

**Created by 三十六** · [sanshiliu.com](https://sanshiliu.com/) · [Issues](https://github.com/sanshiliu-studio/create-amazon-listing-images/issues)
