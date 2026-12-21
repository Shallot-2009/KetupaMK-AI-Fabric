# KetupaMK 1.0.3

2026-12-19：本版已转为历史预览版；新增 [旧系统 Linux 兼容包与校验](openketupamk-kernel-legacy-v1.0.3.md)，DEB、TAR.GZ、RPM、RUN 四选一。既有标准 Windows/Linux 文件保持原字节。当前版见 [1.0.4](openketupamk-v1.0.4.md)。

[Home / 项目主页](../../README.md) · [Downloads / 下载](README.md) · [GitHub Release](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/tag/openketupamk-v1.0.3)

<details name="readme-language">
<summary><strong>English</strong></summary>

<!-- version-reading:start -->
This is a historical version-specific download and scope record. Use that installer's help/templates; current 1.0.4 workflow instructions do not backport features.

[Installation](../installation/README.md) · [First project](../quickstart/README.md) · [Optional AI/LLM integration](../ai/README.md)
<!-- version-reading:end -->

**Preview · Windows and Linux x64**

KetupaMK provides CIR workflows for PCB, package, and cascade projects, Touchstone conversion, and DDR reports. Skill, Agent, and MCP tools support network review and input preparation.

## Downloads

<!-- current-assets:start -->
| Environment | Format | Installer | Bytes |
| --- | --- | --- | ---: |
| Windows x64 | EXE | [Ketupa-AI-Fabric-1.0.3-Windows-x64-Setup.exe](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.3/Ketupa-AI-Fabric-1.0.3-Windows-x64-Setup.exe) | 415,121,713 |
| Linux x64 · standard | DEB | [ketupa-ai-fabric-linux_1.0.3_amd64.deb](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.3/ketupa-ai-fabric-linux_1.0.3_amd64.deb) | 343,121,768 |
| Linux x64 · standard | TAR.GZ | [ketupa-ai-fabric-linux-1.0.3-x64.tar.gz](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.3/ketupa-ai-fabric-linux-1.0.3-x64.tar.gz) | 343,306,611 |
| Linux x64 · EL8-compatible | RPM | [ketupa-ai-fabric-kernel-legacy-1.0.3-1.x86_64.rpm](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.3/ketupa-ai-fabric-kernel-legacy-1.0.3-1.x86_64.rpm) | 346,142,560 |
| Linux x64 · EL8-compatible | DEB | [ketupa-ai-fabric-kernel-legacy_1.0.3_amd64.deb](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.3/ketupa-ai-fabric-kernel-legacy_1.0.3_amd64.deb) | 346,527,362 |
| Linux x64 · EL8-compatible | TAR.GZ | [ketupa-ai-fabric-kernel-legacy-1.0.3-x64.tar.gz](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.3/ketupa-ai-fabric-kernel-legacy-1.0.3-x64.tar.gz) | 343,743,211 |
| Linux x64 · EL8-compatible | RUN | [ketupa-ai-fabric-kernel-legacy-1.0.3-x64.run](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.3/ketupa-ai-fabric-kernel-legacy-1.0.3-x64.run) | 343,744,171 |
<!-- current-assets:end -->

Choose one Linux format. Standard Linux packages require x86_64 and glibc 2.34 or later. For older Linux systems, see the [Legacy Linux environment](openketupamk-kernel-legacy-v1.0.3.md).

## Installation and licenses

Run the EXE on Windows. On Linux, install the DEB with your package manager or extract the TAR.GZ and run `ketupa-setup`. For an existing installation, use the same package format and installation directory. Follow the [installation guide](../installation/README.md).

Use a signed license with the modules required by your workflow. Previously issued licenses remain subject to their original terms. Newly issued 1.0.3 licenses require the applicable 1.0.3 modules. [Current public license and activation](../../licenses/README.md)

## Download verification

```text
b7e64ed111e7fde9a582dce89340a957aee0552d52ce9f7d256a074c35d320f3  Ketupa-AI-Fabric-1.0.3-Windows-x64-Setup.exe
7dca77ddeb7b93ab21b08324d5e64f2c3be4b2e20f4b246479fe737f1ce2ec80  ketupa-ai-fabric-linux_1.0.3_amd64.deb
4e5957dc8ef78963db1459c8db484e785c2f23f7b07962721b84e2523be38f30  ketupa-ai-fabric-linux-1.0.3-x64.tar.gz
6d433003b615b2aef29fb38c4ada74d3e698e826bcfd8a6510fda43a55a59130  ketupa-ai-fabric-kernel-legacy-1.0.3-1.x86_64.rpm
3551d8cfae2b743a36a36ca6d474eb4147a8623fe9f8d1b76cc74758727c5988  ketupa-ai-fabric-kernel-legacy_1.0.3_amd64.deb
50faf93ed1564afa9379618f6c6bb52519f7e2531092c2440a514edb2700b68b  ketupa-ai-fabric-kernel-legacy-1.0.3-x64.tar.gz
0312182341610e80f809d1bef1b527384a94026cd3463768ab77b33b3b32c2cb  ketupa-ai-fabric-kernel-legacy-1.0.3-x64.run
```

</details>

<details name="readme-language" open>
<summary><strong>简体中文</strong></summary>

<!-- version-reading:start -->
本页是指定旧版本的下载与范围记录，使用该版本随包帮助和模板；不要把现行 1.0.4 工作流直接当作旧版接口。

[安装步骤](../installation/README.md) · [首个工程](../quickstart/README.md) · [可选 AI/LLM 接入](../ai/README.md)
<!-- version-reading:end -->

**预览版 · Windows 和 Linux x64**

KetupaMK 提供 CIR 驱动的 PCB、封装与级联工程流程，以及 Touchstone 转换和 DDR 报告。Skill、Agent 和 MCP 可用于网络审核与输入准备。

## 安装包下载

<!-- current-assets:start -->
| 环境 | 格式 | 安装包 | 字节数 |
| --- | --- | --- | ---: |
| Windows x64 | EXE | [Ketupa-AI-Fabric-1.0.3-Windows-x64-Setup.exe](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.3/Ketupa-AI-Fabric-1.0.3-Windows-x64-Setup.exe) | 415,121,713 |
| Linux x64 · 标准版 | DEB | [ketupa-ai-fabric-linux_1.0.3_amd64.deb](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.3/ketupa-ai-fabric-linux_1.0.3_amd64.deb) | 343,121,768 |
| Linux x64 · 标准版 | TAR.GZ | [ketupa-ai-fabric-linux-1.0.3-x64.tar.gz](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.3/ketupa-ai-fabric-linux-1.0.3-x64.tar.gz) | 343,306,611 |
| Linux x64 · EL8 旧内核 | RPM | [ketupa-ai-fabric-kernel-legacy-1.0.3-1.x86_64.rpm](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.3/ketupa-ai-fabric-kernel-legacy-1.0.3-1.x86_64.rpm) | 346,142,560 |
| Linux x64 · EL8 旧内核 | DEB | [ketupa-ai-fabric-kernel-legacy_1.0.3_amd64.deb](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.3/ketupa-ai-fabric-kernel-legacy_1.0.3_amd64.deb) | 346,527,362 |
| Linux x64 · EL8 旧内核 | TAR.GZ | [ketupa-ai-fabric-kernel-legacy-1.0.3-x64.tar.gz](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.3/ketupa-ai-fabric-kernel-legacy-1.0.3-x64.tar.gz) | 343,743,211 |
| Linux x64 · EL8 旧内核 | RUN | [ketupa-ai-fabric-kernel-legacy-1.0.3-x64.run](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.3/ketupa-ai-fabric-kernel-legacy-1.0.3-x64.run) | 343,744,171 |
<!-- current-assets:end -->

Linux 任选一种格式。标准 Linux 安装包要求 x86_64 和 glibc 2.34 或以上。较旧系统可参阅[旧版 Linux 兼容环境](openketupamk-kernel-legacy-v1.0.3.md)。

## 安装与授权

Windows 运行 EXE。Linux 使用包管理器安装 DEB，或解压 TAR.GZ 后运行 `ketupa-setup`。已有安装时沿用原格式和安装目录。详见[安装说明](../installation/README.md)。

运行工程需要适用模块的签名许可证。历史许可仍以其原签名条款为准。新签发的 1.0.3 授权需包含对应的 1.0.3 模块。[当前公开许可与激活](../../licenses/README.md)

## 下载校验

```text
b7e64ed111e7fde9a582dce89340a957aee0552d52ce9f7d256a074c35d320f3  Ketupa-AI-Fabric-1.0.3-Windows-x64-Setup.exe
7dca77ddeb7b93ab21b08324d5e64f2c3be4b2e20f4b246479fe737f1ce2ec80  ketupa-ai-fabric-linux_1.0.3_amd64.deb
4e5957dc8ef78963db1459c8db484e785c2f23f7b07962721b84e2523be38f30  ketupa-ai-fabric-linux-1.0.3-x64.tar.gz
6d433003b615b2aef29fb38c4ada74d3e698e826bcfd8a6510fda43a55a59130  ketupa-ai-fabric-kernel-legacy-1.0.3-1.x86_64.rpm
3551d8cfae2b743a36a36ca6d474eb4147a8623fe9f8d1b76cc74758727c5988  ketupa-ai-fabric-kernel-legacy_1.0.3_amd64.deb
50faf93ed1564afa9379618f6c6bb52519f7e2531092c2440a514edb2700b68b  ketupa-ai-fabric-kernel-legacy-1.0.3-x64.tar.gz
0312182341610e80f809d1bef1b527384a94026cd3463768ab77b33b3b32c2cb  ketupa-ai-fabric-kernel-legacy-1.0.3-x64.run
```

</details>


<!-- public-artifact-privacy-20261130 -->
2026-11-30：下载附件已作隐私维护，当前文件摘要以此页及 GitHub Release 为准。修订仅涉及说明文档、可选依赖来源元数据及对应完整性清单；程序、引擎、许可证文件保持一致。原始迁移快照和本次发布信息分别记录在 `docs/provenance/source-release-metadata.json`。
