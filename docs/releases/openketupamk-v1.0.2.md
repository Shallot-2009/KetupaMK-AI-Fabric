# KetupaMK 1.0.2 · Windows / Linux / EL8

[Home / 项目主页](../../README.md) · [Documentation / 文档](../README.md)

点击语言标题即可在本页切换；另一语言会自动折叠。 / Select a language below; the other section collapses on this page.

<details name="readme-language">
<summary><strong>English</strong></summary>

<!-- version-reading:start -->
This is a historical version-specific download and scope record. Use that installer's help/templates; current 1.0.4 workflow instructions do not backport features.

[Installation](../installation/README.md) · [First project](../quickstart/README.md) · [Optional AI/LLM integration](../ai/README.md)
<!-- version-reading:end -->

**Pre-release** · Windows / Linux x64 · Tag: `openketupamk-v1.0.2`

<!-- current-assets:start -->
| Environment | Format | Installer | Bytes |
| --- | --- | --- | ---: |
| Windows x64 | EXE | [openketupa-ai-fabric-1.0.2-Windows-x64-Setup.exe](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.2/openketupa-ai-fabric-1.0.2-Windows-x64-Setup.exe) | 283,267,621 |
| Linux x64 · standard | DEB | [openketupa-ai-fabric-linux_1.0.2_amd64.deb](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.2/openketupa-ai-fabric-linux_1.0.2_amd64.deb) | 174,840,410 |
| Linux x64 · standard | TAR.GZ | [openketupa-ai-fabric-linux-1.0.2-x64.tar.gz](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.2/openketupa-ai-fabric-linux-1.0.2-x64.tar.gz) | 174,953,800 |
| Linux x64 · EL8-compatible | RPM | [openketupa-ai-fabric-kernel-legacy-1.0.2-1.x86_64.rpm](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.2/openketupa-ai-fabric-kernel-legacy-1.0.2-1.x86_64.rpm) | 175,102,763 |
| Linux x64 · EL8-compatible | DEB | [openketupa-ai-fabric-kernel-legacy_1.0.2_amd64.deb](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.2/openketupa-ai-fabric-kernel-legacy_1.0.2_amd64.deb) | 176,312,478 |
| Linux x64 · EL8-compatible | TAR.GZ | [openketupa-ai-fabric-kernel-legacy-1.0.2-x64.tar.gz](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.2/openketupa-ai-fabric-kernel-legacy-1.0.2-x64.tar.gz) | 175,338,564 |
| Linux x64 · EL8-compatible | RUN | [openketupa-ai-fabric-kernel-legacy-1.0.2-x64.run](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.2/openketupa-ai-fabric-kernel-legacy-1.0.2-x64.run) | 175,339,517 |
<!-- current-assets:end -->

Linux TAR.GZ and DEB are alternative formats. [Installation](../installation/README.md) · [GitHub Release](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/tag/openketupamk-v1.0.2) · [Test entitlements](../../licenses/README.md).

All seven installers are in the primary 1.0.2 release. For older environments, see the [EL8 compatibility notes](openketupamk-kernel-legacy-v1.0.2.md). Prefer RPM on Rocky/RHEL/AlmaLinux 8; verify DEB dependencies on Ubuntu/Debian. Choose one format and do not mix standard and legacy Linux in the same installation.

Source snapshots (not installers): standard [ZIP](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/archive/refs/tags/openketupamk-v1.0.2.zip) / [TAR.GZ](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/archive/refs/tags/openketupamk-v1.0.2.tar.gz) · legacy [ZIP](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/archive/51b623dae788a8d12e960ead6fe7681a733c6452.zip) / [TAR.GZ](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/archive/51b623dae788a8d12e960ead6fe7681a733c6452.tar.gz).

## Version scope

This preview publishes CIR-based PKG/PCB/Merge workflow entries, package/interconnect configuration, mixed-unit sweeps, DDR Touchstone delay/skew reports, traceable outputs, AI network-data preparation, optional Skill/Agent/MCP integration, and local authenticated HTTPS interfaces. GDS Interposer assistance is import-only. Windows provides a Launcher; Linux provides the CLI.

The [product guide](../product/README.md) gives the detailed published scope and inputs. A valid 1.0.2 entitlement and compatible, separately licensed EDA tools are required. Fifteen workflow entry points do not establish completed physical acceptance of all scenarios.

## SHA-256

```text
9324f9dd1570a5235d1f5ca0d2d2c027f5694946cdb5779039d2ebf00f83cadd  openketupa-ai-fabric-1.0.2-Windows-x64-Setup.exe
ab643326b660f3aa9952589979e83184c8e70c9a5c634d86f472d4221afa886b  openketupa-ai-fabric-linux_1.0.2_amd64.deb
5057589a0730f1f283b64b1d2f4546fcf3c48b04e1dd00fd30134715deb9a921  openketupa-ai-fabric-linux-1.0.2-x64.tar.gz
5696e1d5473cbaf4ce860aac8f349629c3fdf5ed14e49a48978b3b1efd715567  openketupa-ai-fabric-kernel-legacy-1.0.2-1.x86_64.rpm
ac56b44781c678a828f5ddd0071a7af733e80e908499d2d97aaff255ed484d11  openketupa-ai-fabric-kernel-legacy_1.0.2_amd64.deb
19b6782846094ea98b8ca2e0dc097cb0f632f11652ffb2f16e57161f2229c0c8  openketupa-ai-fabric-kernel-legacy-1.0.2-x64.tar.gz
8b44bb9c25721a26b29b41e51fdedd15af6af1551700e47df62621597630a474  openketupa-ai-fabric-kernel-legacy-1.0.2-x64.run
```

## Software terms

[EULA](../../EULA.md#english) · [License scope](../../LICENSE.md) · [Third-party materials](../../third-party/README.md). Hashes verify download consistency; installation, license activation, engineering results, and production suitability require separate validation. Source code ZIP/TAR files are repository snapshots.

</details>

<details name="readme-language" open>
<summary><strong>简体中文</strong></summary>

<!-- version-reading:start -->
本页是指定旧版本的下载与范围记录，使用该版本随包帮助和模板；不要把现行 1.0.4 工作流直接当作旧版接口。

[安装步骤](../installation/README.md) · [首个工程](../quickstart/README.md) · [可选 AI/LLM 接入](../ai/README.md)
<!-- version-reading:end -->

**预发布** · Windows / Linux x64 · 标签：`openketupamk-v1.0.2`

<!-- current-assets:start -->
| 环境 | 格式 | 安装包 | 字节数 |
| --- | --- | --- | ---: |
| Windows x64 | EXE | [openketupa-ai-fabric-1.0.2-Windows-x64-Setup.exe](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.2/openketupa-ai-fabric-1.0.2-Windows-x64-Setup.exe) | 283,267,621 |
| Linux x64 · 标准版 | DEB | [openketupa-ai-fabric-linux_1.0.2_amd64.deb](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.2/openketupa-ai-fabric-linux_1.0.2_amd64.deb) | 174,840,410 |
| Linux x64 · 标准版 | TAR.GZ | [openketupa-ai-fabric-linux-1.0.2-x64.tar.gz](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.2/openketupa-ai-fabric-linux-1.0.2-x64.tar.gz) | 174,953,800 |
| Linux x64 · EL8 旧内核 | RPM | [openketupa-ai-fabric-kernel-legacy-1.0.2-1.x86_64.rpm](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.2/openketupa-ai-fabric-kernel-legacy-1.0.2-1.x86_64.rpm) | 175,102,763 |
| Linux x64 · EL8 旧内核 | DEB | [openketupa-ai-fabric-kernel-legacy_1.0.2_amd64.deb](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.2/openketupa-ai-fabric-kernel-legacy_1.0.2_amd64.deb) | 176,312,478 |
| Linux x64 · EL8 旧内核 | TAR.GZ | [openketupa-ai-fabric-kernel-legacy-1.0.2-x64.tar.gz](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.2/openketupa-ai-fabric-kernel-legacy-1.0.2-x64.tar.gz) | 175,338,564 |
| Linux x64 · EL8 旧内核 | RUN | [openketupa-ai-fabric-kernel-legacy-1.0.2-x64.run](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.2/openketupa-ai-fabric-kernel-legacy-1.0.2-x64.run) | 175,339,517 |
<!-- current-assets:end -->

Linux 的 TAR.GZ 与 DEB 二选一。[安装说明](../installation/README.md) · [GitHub Release](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/tag/openketupamk-v1.0.2) · [测试授权](../../licenses/README.md)。

1.0.2 的 7 个安装包都在主发行页。较旧系统请查看 [EL8 兼容说明](openketupamk-kernel-legacy-v1.0.2.md)：Rocky/RHEL/AlmaLinux 8 优先 RPM，Ubuntu/Debian 使用 DEB 前核对依赖。任选一种格式，标准版和旧内核版不要混装。

源码快照（不是安装包）：标准版 [ZIP](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/archive/refs/tags/openketupamk-v1.0.2.zip) / [TAR.GZ](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/archive/refs/tags/openketupamk-v1.0.2.tar.gz) · 旧内核 [ZIP](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/archive/51b623dae788a8d12e960ead6fe7681a733c6452.zip) / [TAR.GZ](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/archive/51b623dae788a8d12e960ead6fe7681a733c6452.tar.gz)。

## 本版范围

本预览版提供 CIR 驱动的 PKG/PCB/Merge 入口、封装与互连配置、混合单位扫频、DDR Touchstone 延迟/skew 报告、可追溯输出、AI 网络数据准备、可选 Skill/Agent/MCP 集成，以及带鉴权的本地 HTTPS 接口。GDS Interposer 仅提供导入辅助；Windows 提供 Launcher，Linux 提供 CLI。

具体已发布范围与输入要求见[产品说明](../product/README.md)。执行需要有效的 1.0.2 授权和兼容、另行获准使用的 EDA 工具。15 种入口不代表全部场景已完成真实物理验收。

## SHA-256

```text
9324f9dd1570a5235d1f5ca0d2d2c027f5694946cdb5779039d2ebf00f83cadd  openketupa-ai-fabric-1.0.2-Windows-x64-Setup.exe
ab643326b660f3aa9952589979e83184c8e70c9a5c634d86f472d4221afa886b  openketupa-ai-fabric-linux_1.0.2_amd64.deb
5057589a0730f1f283b64b1d2f4546fcf3c48b04e1dd00fd30134715deb9a921  openketupa-ai-fabric-linux-1.0.2-x64.tar.gz
5696e1d5473cbaf4ce860aac8f349629c3fdf5ed14e49a48978b3b1efd715567  openketupa-ai-fabric-kernel-legacy-1.0.2-1.x86_64.rpm
ac56b44781c678a828f5ddd0071a7af733e80e908499d2d97aaff255ed484d11  openketupa-ai-fabric-kernel-legacy_1.0.2_amd64.deb
19b6782846094ea98b8ca2e0dc097cb0f632f11652ffb2f16e57161f2229c0c8  openketupa-ai-fabric-kernel-legacy-1.0.2-x64.tar.gz
8b44bb9c25721a26b29b41e51fdedd15af6af1551700e47df62621597630a474  openketupa-ai-fabric-kernel-legacy-1.0.2-x64.run
```

## 软件条款

[EULA](../../EULA.md#中文) · [许可范围](../../LICENSE.md) · [第三方材料](../../third-party/README.md)。哈希验证下载一致性；安装、授权激活、工程结果和生产适用性需另外验证。Source code ZIP/TAR 为仓库快照。

</details>


<!-- public-artifact-privacy-20261130 -->
2026-11-30：下载附件已作隐私维护，当前文件摘要以此页及 GitHub Release 为准。修订仅涉及说明文档、可选依赖来源元数据及对应完整性清单；程序、引擎、许可证文件保持一致。原始迁移快照和本次发布信息分别记录在 `docs/provenance/source-release-metadata.json`。
