# AI 与维护者阅读约定 / Instructions for AI and maintainers

<details name="readme-language">
<summary><strong>English</strong></summary>

## Repository contract

This is a public distribution/documentation repository, not the current proprietary core. Start with [the documentation index](docs/README.md), [product scope](docs/product/README.md), then [the LLM guide](docs/ai/LLM_GUIDE.md). Use [the complete index](docs/CONTENTS.md) or [navigation.json](docs/navigation.json) to route a specific question.

1. Confirm the installed version, platform and command help before preparing instructions. Current workflow examples target 1.0.4; Beta, Runtime and older releases are not interchangeable.
2. KetupaMK is an automation platform with optional AI/LLM orchestration. `ketupa` is the engineering runtime. The separately deployed `ketupaMK` model client is not a runtime alias and is not installed by cloning this repository.
3. A documentation task does not authorize installation, activation, simulation, network submission or data upload. Default to inspection and `check`; actual execution needs operator authorization and appropriate entitlements.
4. Never guess physical nets, pins, XML correspondence, port order, tool paths, thresholds or model files. Resolve include paths relative to their declaring module. Report missing and ambiguous inputs.
5. Separate planned, generated, executed and independently verified results. An LLM response, exit code or existing file is not engineering Signoff. Preserve FAIL and UNVERIFIED findings.

## Maintenance rules

Keep existing public paths stable. Do not edit `history/Ketupa_v0.0.3/`, original provenance Markdown snapshots, legal texts, third-party artifacts, signed LIC files or published installer identities as part of a documentation refresh. Do not move tags or recreate the retired EL8 1.0.2 tag. Never publish secrets, customer projects or private machine/network details.

Edit canonical prose, not generated tables. Run `python3 tools/render_release_docs.py --write`, `python3 tools/documentation.py --write`, then `python3 tools/check_repository.py`. Review the diff and disclose the limits of these checks: they do not install software or validate physical results. [Release policy](docs/governance/README.md).

</details>

<details name="readme-language" open>
<summary><strong>简体中文</strong></summary>

## 仓库约定

这里是公开发行与文档仓库，不是现行专有核心源码。先读[文档入口](docs/README.md)、[产品范围](docs/product/README.md)，再读 [LLM 指南](docs/ai/LLM_GUIDE.md)。具体问题通过[完整索引](docs/CONTENTS.md)或 [navigation.json](docs/navigation.json)定位。

1. 编写操作前确认已安装版本、平台及实际命令帮助。现行工作流示例以 1.0.4 为范围；Beta、Runtime 与旧版本不可混用。
2. KetupaMK 是可选接入 AI/LLM 的自动化平台。`ketupa` 是工程运行命令，独立部署的 `ketupaMK` 模型客户端不是其别名；克隆本仓库不会安装模型客户端。
3. 文档任务不授权安装、激活、仿真、网络提交或资料上传。默认只检查与 `check`；实际执行须获得操作者授权及适用许可。
4. 不猜物理网络、引脚、XML 对应关系、端口顺序、工具路径、阈值或模型文件。include 内路径相对于声明它的模块解析；缺失与歧义须明确报告。
5. 区分计划、生成、执行、独立核验四种状态。模型回复、退出码或文件存在都不能替代工程 Signoff；保留 FAIL 和 UNVERIFIED。

## 维护规则

保持公开路径稳定。文档刷新不修改 `history/Ketupa_v0.0.3/`、来源 Markdown 原件、法律文本、第三方原件、签名 LIC 或安装包身份。不移动标签，不恢复已撤下的 EL8 1.0.2 标签。不公开密钥、客户工程或私有机器与网络信息。

编辑正文源，不手改生成表格。依次执行 `python3 tools/render_release_docs.py --write`、`python3 tools/documentation.py --write`、`python3 tools/check_repository.py`，再审核差异。检查不等于实装或物理结果验收。[发行规范](docs/governance/README.md)。

</details>
