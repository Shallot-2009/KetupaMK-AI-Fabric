# 项目结构导航 / Project map

[Home / 主页](../README.md) · [Documentation / 文档](README.md)

<details name="readme-language">
<summary><strong>English</strong></summary>

This checkout holds documentation, manifests, the designated public client license and preserved project records. Product installer binaries are attached to GitHub Releases, not stored in the working tree.

| Location | Responsibility | Start here |
| --- | --- | --- |
| Root README files | English/Chinese product entry points | [English](../README.md), [Chinese](../README.zh-CN.md) |
| `docs/product/` | Engineering domains and version-specific capability boundaries | [Domains](product/DOMAINS.md), [capabilities](product/README.md) |
| `docs/installation/` | Platform selection, installation and verification | [Installation](installation/README.md) |
| `docs/quickstart/` | First project and include-relative input preparation | [Quickstart](quickstart/README.md) |
| `docs/workflows/` | Batch processing, commands and result acceptance | [Workflows](workflows/README.md), [results](workflows/RESULTS.md) |
| `docs/ai/` | Optional LLM connection, input/evidence contract and prompts | [AI integration](ai/README.md) |
| `docs/engineering-case-studies/` | Measured modeling and simulation cases, prompts and sanitized evidence | [Case studies](engineering-case-studies/README.md) |
| `docs/troubleshooting/` | Diagnose the earliest failed stage | [Troubleshooting](troubleshooting/README.md) |
| `AGENTS.md`, `llms.txt`, `docs/navigation.json` | Human/LLM reading and routing contract | [LLM instructions](../AGENTS.md), [complete index](CONTENTS.md) |
| `docs/releases/` | Version notes, exact downloads, tag order and source snapshots | [Downloads](releases/README.md), [tags and archives](releases/TAGS.md) |
| `releases/` | Editorial catalog, installer manifest, tag map and prior evidence | [Metadata guide](../releases/README.md) |
| `licenses/` | Single designated public client LIC, verification and activation | [Client LIC guide](../licenses/README.md) |
| `history/` | Preserved v0.0.3 foundation and original project records | [Foundation](../history/README.md) |
| `third-party/` | Component notices, licenses and corresponding source archives | [Third-party guide](../third-party/README.md) |
| `docs/governance/`, `docs/provenance/` | Publishing rules and source records | [Policy](governance/README.md), [records](provenance/README.md) |
| `tools/` and `.github/` | Repository validation and contribution checks | [Tools](../tools/README.md), [governance](governance/README.md) |

Use the product in this order:

1. Choose Windows, standard Linux or Legacy Linux in the [release index](releases/README.md).
2. Download one suitable installer and verify its current SHA-256.
3. Follow the [installation guide](installation/README.md) and validate your version-scoped entitlement.
4. Prepare the actual layout/stackup/network or Touchstone/specification inputs for the selected workflow.
5. Keep global selection in CIR and project details in includes. Run `ketupa run -sh main.cir check`, then execute the approved workflow through the installed client.
6. Review results and retain source versions, mappings, specifications and reports together.

Do not move customer projects, private entitlements, activation records, signing material or build caches into this public repository. Published tags and original foundation files remain unchanged when the current documentation index is updated.

</details>

<details name="readme-language" open>
<summary><strong>简体中文</strong></summary>

本地仓库保存使用说明、发行清单、指定公开的客户端 LIC 和项目历史。安装包作为 GitHub Releases 附件，不放进 Git 工作树。

| 位置 | 职责 | 阅读入口 |
| --- | --- | --- |
| 根目录 README | 中英文产品主页 | [英文](../README.md)、[中文](../README.zh-CN.md) |
| `docs/product/` | 技术方向、各版本能力与范围 | [技术方向](product/DOMAINS.md)、[产品功能](product/README.md) |
| `docs/installation/` | 平台选择、安装和检查 | [安装说明](installation/README.md) |
| `docs/quickstart/` | 首个工程与 include 相对路径 | [分步入门](quickstart/README.md) |
| `docs/workflows/` | 批量处理、命令和结果验收 | [工作流](workflows/README.md)、[验收](workflows/RESULTS.md) |
| `docs/ai/` | 可选 LLM 接入、输入/结果契约及提示词 | [AI 接入](ai/README.md) |
| `docs/engineering-case-studies/` | 实际建模与仿真案例、提示词和脱敏记录 | [工程案例](engineering-case-studies/README.md) |
| `docs/troubleshooting/` | 从最早失败阶段排障 | [排障](troubleshooting/README.md) |
| `AGENTS.md`、`llms.txt`、`docs/navigation.json` | 人和 LLM 的阅读/路由约定 | [LLM 约定](../AGENTS.md)、[完整索引](CONTENTS.md) |
| `docs/releases/` | 版本说明、准确下载链接、标签顺序及源码快照 | [发行索引](releases/README.md)、[标签与归档](releases/TAGS.md) |
| `releases/` | 展示目录、安装包清单、标签映射与历史证据 | [元数据说明](../releases/README.md) |
| `licenses/` | 唯一公开客户端 LIC、校验与激活 | [客户端 LIC 说明](../licenses/README.md) |
| `history/` | 保全的 v0.0.3 基础项目与历史依据 | [基础项目](../history/README.md) |
| `third-party/` | 第三方声明、许可与对应源码 | [第三方说明](../third-party/README.md) |
| `docs/governance/`、`docs/provenance/` | 发布规范与来源记录 | [维护规范](governance/README.md)、[来源记录](provenance/README.md) |
| `tools/`、`.github/` | 仓库检查与协作规范 | [检查工具](../tools/README.md)、[维护规范](governance/README.md) |

按以下顺序使用产品：

1. 在[发行索引](releases/README.md)选择 Windows、标准 Linux 或 Legacy Linux。
2. 下载适合本机的一种安装包，核对当前 SHA-256。
3. 按[安装说明](installation/README.md)完成安装并确认适用版本授权。
4. 为选定工作流准备真实版图、层叠、网络，或 Touchstone、规范文件。
5. CIR 写全局选择，include 写具体项目。先运行 `ketupa run -sh main.cir check`，再通过已安装客户端执行获准的工作流。
6. 审核结果，将输入版本、映射、规范与报告一同归档。

客户工程、私有授权、激活记录、签名材料和构建缓存不得放入公开仓库。当前文档索引更新不移动既有标签，也不改写基础项目原件。

</details>
