# 发行元数据 / Release metadata

[Home / 项目主页](../README.md) · [Documentation / 文档](../docs/README.md)

点击语言标题即可在本页切换；另一语言会自动折叠。 / Select a language below; the other section collapses on this page.

<details name="readme-language">
<summary><strong>English</strong></summary>

This directory holds machine-readable records, not installer binaries. The 1.0.2 legacy mirror is retained as a draft archive in GitHub and marked `draft-archive` in the manifest. Use `canonical_tag` for its four public downloads. Root SHA256SUMS lists the public filenames only.

Read in order: catalog for public routing/status → manifest for exact artifact identity → tag map for fixed source references → version guide for use and limits. The redundant standalone EL8 1.0.2 tag is retired; its original commit remains pinned. Metadata does not certify a simulation or imply that a model service is bundled. For CLI or AI operation, use [the workflow](../docs/workflows/README.md) and [AI guides](../docs/ai/README.md).

- [manifest.json](manifest.json): exact filenames, byte sizes, SHA-256 values, original publication times, and download URLs.
- [catalog.json](catalog.json): maintained display order, release status, bilingual summaries and archive routing. Used to generate the public [download index](../docs/releases/README.md) and [tag index](../docs/releases/TAGS.md).
- [github-notes.json](github-notes.json): generated bilingual release titles and notes used by the notes-only synchronization tool.
- [1.0.4 refresh verification](clock-refresh-104.json): the seven current GitHub asset IDs and their verified digests.
- [tag-map.json](tag-map.json): historical tags and their exact commit targets; new release targets are appended without moving existing tags.
- [Root SHA256SUMS](../SHA256SUMS): installer checksums for command-line verification.

For downloads and notes, use the [release index](../docs/releases/README.md). Product binaries are attached to GitHub Releases. Compatibility environment notes are [here](../docs/releases/openketupamk-kernel-legacy-v1.0.2.md); the [GitHub tags page](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/tags) links to the release. A `commit` value of `self` is permitted only in a tagged publication snapshot and resolves to that checkout's HEAD; subsequent `main` records the concrete commit hash without moving the tag. The `main` branch can evolve while published tags retain their historical snapshots.

</details>

<details name="readme-language" open>
<summary><strong>简体中文</strong></summary>

本目录保存机器可读的发行记录，不存放安装包二进制。1.0.2 旧内核镜像在 GitHub 保留为草稿归档，清单中标记为 `draft-archive`；四个公开下载入口见 `canonical_tag`。根目录 SHA256SUMS 只列公开文件名。

阅读顺序：catalog 查公开入口/状态 → manifest 查准确附件身份 → tag-map 查固定来源 → 对应版本说明查用法和限制。重复的独立 EL8 1.0.2 标签已撤下，原提交继续固定保存。元数据不证明仿真合格，也不代表内置模型服务。命令行和 AI 用法见[工作流](../docs/workflows/README.md)与 [AI 指南](../docs/ai/README.md)。

- [manifest.json](manifest.json)：准确文件名、字节数、SHA-256、原始发布时间与下载 URL。
- [catalog.json](catalog.json)：版本展示顺序、发行状态、双语摘要与归档映射，用于生成[下载索引](../docs/releases/README.md)与[标签索引](../docs/releases/TAGS.md)。
- [github-notes.json](github-notes.json)：生成的 GitHub 中英文发行标题与正文，供只同步说明的工具使用。
- [1.0.4 更新校验](clock-refresh-104.json)：当前七个 GitHub 附件的 ID 和已核验摘要。
- [tag-map.json](tag-map.json)：历史标签及准确提交指向；新发行只追加记录，不移动已有标签。
- [根目录 SHA256SUMS](../SHA256SUMS)：供命令行验证的安装包校验值。

下载与说明见[发行索引](../docs/releases/README.md)，产品二进制附件位于 GitHub Releases。兼容环境见[专页](../docs/releases/openketupamk-kernel-legacy-v1.0.2.md)，[GitHub 标签页](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/tags)可跳转到对应发行。已打标签的发布快照可用 `commit: self` 表示该副本的 HEAD，后续 `main` 记录具体哈希，标签不移动。`main` 可以继续演进，已发布标签保留其历史快照。

</details>
