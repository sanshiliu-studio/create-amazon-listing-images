# 更新日志

## 2026-12-15 · 更换公开示例

[VL Court 3.0 女鞋演示](examples/vl-court/) 已替换原腰带示例。现在可以直接浏览 7 张商品图库图，对照查看 6 组 A+ 桌面端与移动端图片，或下载 19 张 JPEG 和离线演示页。

## 2026-12-11 · 自动维护更新日志

今后每次更新都会记录在此。维护时随改动写明具体变化和迁移方法。如果合入 `main` 的改动漏写了日志，GitHub Actions 会按改动范围补上一条中文摘要和提交链接。

## 2026-12-11 · 技能改名

中文显示名改为 **三十六亚马逊图片生成器**。调用名从 `$create-amazon-listing-images` 改为 `$sanshiliu-amazon-image-skill`。技能配置、默认提示词、中英文 README、使用说明和封面均已更新。[查看改名提交](https://github.com/sanshiliu-studio/create-amazon-listing-images/commit/84f78b997fd76f128f4c453e49263185bc401c88)

### 已安装旧版的用户

1. 按 [README 的安装说明](README.md#安装) 从原仓库更新技能，使用安装目录名 `sanshiliu-amazon-image-skill`。
2. 如果项目的 `AGENTS.md` 或目录链接指向旧安装目录，将它更新为实际的新路径。把常用提示词中的旧调用名替换为 `$sanshiliu-amazon-image-skill`。
3. 在项目中新开一个 Codex 对话，输入下面的指令，并附上本款产品实拍图和卖点。

```text
$sanshiliu-amazon-image-skill 根据我上传的实拍图和卖点，制作 7 张商品图库图和 6 组 A+ 桌面端、移动端图片。
```
