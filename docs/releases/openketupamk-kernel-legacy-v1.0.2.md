# KetupaMK 1.0.2 · 旧版 Linux 兼容环境 / Legacy Linux environment

[Home / 项目主页](../../README.md) · [Documentation / 文档](../README.md)

点击语言标题即可在本页切换；另一语言会自动折叠。 / Select a language below; the other section collapses on this page.

<details name="readme-language">
<summary><strong>English</strong></summary>

<!-- version-reading:start -->
This is a historical version-specific download and scope record. Use that installer's help/templates; current 1.0.4 workflow instructions do not backport features.

[Installation](../installation/README.md) · [First project](../quickstart/README.md) · [Optional AI/LLM integration](../ai/README.md)
<!-- version-reading:end -->

**Pre-release · Linux x86_64 / amd64 · application and runtime environment**

Release: [`openketupamk-v1.0.2`](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/tag/openketupamk-v1.0.2) · Original EL8 source: [`51b623dae788`](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/tree/51b623dae788a8d12e960ead6fe7681a733c6452) · [All tags](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/tags)

This is the 1.0.2 compatibility distribution for older Linux userspaces, including Rocky/RHEL 8 and Ubuntu 20.04. It retains the 1.0.2 application scope while lowering the binary ABI baseline. It installs KetupaMK and its private runtime; it does not install or replace the Linux operating system, kernel, or host glibc. The `kernel-legacy` filename identifies this compatibility flavour, not a different historical application version.

## Download one format

<!-- current-assets:start -->
| Environment | Format | Installer | Bytes |
| --- | --- | --- | ---: |
| Linux x64 · EL8-compatible | RPM | [openketupa-ai-fabric-kernel-legacy-1.0.2-1.x86_64.rpm](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.2/openketupa-ai-fabric-kernel-legacy-1.0.2-1.x86_64.rpm) | 175,102,763 |
| Linux x64 · EL8-compatible | DEB | [openketupa-ai-fabric-kernel-legacy_1.0.2_amd64.deb](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.2/openketupa-ai-fabric-kernel-legacy_1.0.2_amd64.deb) | 176,312,478 |
| Linux x64 · EL8-compatible | TAR.GZ | [openketupa-ai-fabric-kernel-legacy-1.0.2-x64.tar.gz](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.2/openketupa-ai-fabric-kernel-legacy-1.0.2-x64.tar.gz) | 175,338,564 |
| Linux x64 · EL8-compatible | RUN | [openketupa-ai-fabric-kernel-legacy-1.0.2-x64.run](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.2/openketupa-ai-fabric-kernel-legacy-1.0.2-x64.run) | 175,339,517 |
<!-- current-assets:end -->

All four files deliver the same signed application/runtime environment in alternative formats. Choose one.

| System or need | Recommended format |
| --- | --- |
| Rocky/RHEL/AlmaLinux 8+ | RPM |
| Ubuntu 20.04 / Debian family, glibc 2.28+ | DEB; verify on the target host |
| Separate installation prefix | RUN; run --check first |
| Manual/offline extraction | TAR.GZ |

These four EL8 installers are listed alongside the Windows and standard Linux choices on the [unified 1.0.2 page](openketupamk-v1.0.2.md). The duplicate tag is retired; the unchanged source is retained by its pinned commit: [ZIP](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/archive/51b623dae788a8d12e960ead6fe7681a733c6452.zip) / [TAR.GZ](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/archive/51b623dae788a8d12e960ead6fe7681a733c6452.tar.gz).

## System baseline

| Item | Requirement |
| --- | --- |
| CPU / userspace | Linux x86_64 (amd64), glibc 2.28 or later; not ARM64, 32-bit, or musl/Alpine |
| Build userspace | Rocky Linux 8.10, GCC 8.5, glibc 2.28 |
| Minimum glibc | glibc 2.28 |
| Rocky / RHEL family | Rocky Linux 8+ / RHEL-compatible systems are the intended targets; RPM is the native package format |
| Debian / Ubuntu family | DEB for glibc 2.28+ with the required host libraries |
| Host dependencies | glibc, libstdc++, libgcc, libgomp, libxcrypt and zlib as appropriate; the package manager resolves its declared dependencies |
| Python/runtime | Private Python runtime is bundled; target-host system dependencies still apply |
| Kernel support | No independently established minimum kernel version; userspace tests share the host kernel |

The inspected DEB declares `libc6 (>= 2.28), libstdc++6, libcrypt1, zlib1g, libgomp1`. Runtime bundling does not make system prerequisites optional. RPM/DEB dependency resolution may require configured repositories or locally supplied packages even though the application runtime is bundled.

## Installation and replacement

See the [four-format installation guide](../installation/README.md#legacy-linux-en) for exact commands. Stop active jobs and the affected license service before replacing an installation. Keep project workspaces and entitlement state outside the application prefix and preserve their records.

The compatibility DEB uses package name `ketupa-ai-fabric`, version `1.0.2`, and the usual `/opt/ketupa-ai-fabric` prefix. A package manager can therefore replace a standard build at the same version; it is not a second independent package. Do not mix formats or standard/compatibility payloads in one prefix. For a separate TAR/RUN installation, choose a separate prefix and command name and explicitly configure its service/entitlement ownership. `--replace` is an intentional replacement option, not a default recommendation.

## Engineering environment

For EDA workflows, confirm the required tool version, host dependencies, and license on the target system before running a project.

## SHA-256

Download [SHA256SUMS](https://raw.githubusercontent.com/Shallot-2009/KetupaMK-AI-Fabric/main/SHA256SUMS) beside your selected installer, then run `sha256sum --ignore-missing -c SHA256SUMS`.

```text
5696e1d5473cbaf4ce860aac8f349629c3fdf5ed14e49a48978b3b1efd715567  openketupa-ai-fabric-kernel-legacy-1.0.2-1.x86_64.rpm
ac56b44781c678a828f5ddd0071a7af733e80e908499d2d97aaff255ed484d11  openketupa-ai-fabric-kernel-legacy_1.0.2_amd64.deb
19b6782846094ea98b8ca2e0dc097cb0f632f11652ffb2f16e57161f2229c0c8  openketupa-ai-fabric-kernel-legacy-1.0.2-x64.tar.gz
8b44bb9c25721a26b29b41e51fdedd15af6af1551700e47df62621597630a474  openketupa-ai-fabric-kernel-legacy-1.0.2-x64.run
```

## Software terms and included documentation

The TAR package includes the Linux compatibility guide, runtime inventory, signatures, and third-party notices.

[EULA](../../EULA.md#english) · [License scope](../../LICENSE.md) · [Third-party coverage](../../third-party/README.md) · [Test entitlement scope](../../licenses/README.md). A valid version/module-scoped KetupaMK entitlement and separately licensed, compatible EDA tools are required. Existing public LIC downloads do not themselves prove compatibility or grant additional rights.

</details>

<details name="readme-language" open>
<summary><strong>简体中文</strong></summary>

<!-- version-reading:start -->
本页是指定旧版本的下载与范围记录，使用该版本随包帮助和模板；不要把现行 1.0.4 工作流直接当作旧版接口。

[安装步骤](../installation/README.md) · [首个工程](../quickstart/README.md) · [可选 AI/LLM 接入](../ai/README.md)
<!-- version-reading:end -->

**预发布 · Linux x86_64 / amd64 · 应用与运行环境安装包**

统一发行：[`openketupamk-v1.0.2`](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/tag/openketupamk-v1.0.2) · EL8 原源码：[`51b623dae788`](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/tree/51b623dae788a8d12e960ead6fe7681a733c6452) · [全部标签](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/tags)

这是面向较旧 Linux 用户空间的 1.0.2 兼容发行组，包括 Rocky/RHEL 8 和 Ubuntu 20.04。它保留 1.0.2 应用范围，降低二进制 ABI 依赖基线，安装 KetupaMK 及其私有运行环境；不会安装或替换 Linux 操作系统、内核或宿主 glibc。文件名中的 `kernel-legacy` 表示兼容构建类型，不是回退到历史业务版本。

## 选择一种格式下载

<!-- current-assets:start -->
| 环境 | 格式 | 安装包 | 字节数 |
| --- | --- | --- | ---: |
| Linux x64 · EL8 旧内核 | RPM | [openketupa-ai-fabric-kernel-legacy-1.0.2-1.x86_64.rpm](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.2/openketupa-ai-fabric-kernel-legacy-1.0.2-1.x86_64.rpm) | 175,102,763 |
| Linux x64 · EL8 旧内核 | DEB | [openketupa-ai-fabric-kernel-legacy_1.0.2_amd64.deb](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.2/openketupa-ai-fabric-kernel-legacy_1.0.2_amd64.deb) | 176,312,478 |
| Linux x64 · EL8 旧内核 | TAR.GZ | [openketupa-ai-fabric-kernel-legacy-1.0.2-x64.tar.gz](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.2/openketupa-ai-fabric-kernel-legacy-1.0.2-x64.tar.gz) | 175,338,564 |
| Linux x64 · EL8 旧内核 | RUN | [openketupa-ai-fabric-kernel-legacy-1.0.2-x64.run](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.2/openketupa-ai-fabric-kernel-legacy-1.0.2-x64.run) | 175,339,517 |
<!-- current-assets:end -->

四个文件以不同格式交付同一套签名应用与运行环境，任选一种。

| 系统或需求 | 推荐格式 |
| --- | --- |
| Rocky/RHEL/AlmaLinux 8+ | RPM |
| Ubuntu 20.04 / Debian 系，glibc 2.28+ | DEB；需在目标机验证 |
| 独立安装目录 | RUN，先执行 --check |
| 手动或离线解压 | TAR.GZ |

这四个 EL8 安装包与 Windows、标准 Linux 一并列在 [1.0.2 主发行页](openketupamk-v1.0.2.md)。重复标签已撤下，原源码通过固定提交完整保留：[ZIP](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/archive/51b623dae788a8d12e960ead6fe7681a733c6452.zip) / [TAR.GZ](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/archive/51b623dae788a8d12e960ead6fe7681a733c6452.tar.gz)。

## 系统基线

| 项目 | 要求 |
| --- | --- |
| CPU 与用户空间 | Linux x86_64（amd64），glibc 2.28 或以上；不适用于 ARM64、32 位或 musl/Alpine |
| 构建用户空间 | Rocky Linux 8.10、GCC 8.5、glibc 2.28 |
| 最低 glibc 版本 | glibc 2.28 |
| Rocky / RHEL 系列 | 目标为 Rocky Linux 8+ / RHEL 兼容系统，优先使用原生 RPM 格式 |
| Debian / Ubuntu 系列 | 使用 DEB，系统需满足 glibc 2.28+ 和相应宿主依赖 |
| 宿主依赖 | 按平台准备 glibc、libstdc++、libgcc、libgomp、libxcrypt、zlib 等，具体以包管理器声明为准 |
| Python/运行环境 | 随包提供私有 Python 运行环境；目标机仍需满足系统依赖 |
| 内核范围 | 未独立确定最低 Linux 内核版本；隔离用户空间测试共用宿主内核 |

实际检查的 DEB 依赖为 `libc6 (>= 2.28), libstdc++6, libcrypt1, zlib1g, libgomp1`。随包提供运行环境不等于免除系统基础库要求。RPM/DEB 解析依赖时仍可能需要配置软件源或准备离线系统依赖包。

## 安装与替换

准确命令见[四种格式安装说明](../installation/README.md#legacy-linux-zh)。替换前先停止使用该目录的任务及受影响的许可服务，工作区与授权状态独立于应用安装目录保存，并保留其记录。

兼容 DEB 的包名仍为 `ketupa-ai-fabric`，版本为 `1.0.2`，默认使用 `/opt/ketupa-ai-fabric`。包管理器可能在相同版本号下替换标准构建，不能把它当成第二套独立包。不要在同一前缀混装不同格式或标准/兼容载荷。TAR/RUN 如需独立安装，应分别指定目录和命令名，并明确服务与授权归属。`--replace` 用于有意替换，不应默认使用。

## 工程环境

运行工程前，请在目标系统上确认 EDA 工具版本、系统依赖和有效授权。

## SHA-256

将 [SHA256SUMS](https://raw.githubusercontent.com/Shallot-2009/KetupaMK-AI-Fabric/main/SHA256SUMS) 与所选安装包下载到同一目录，运行 `sha256sum --ignore-missing -c SHA256SUMS`。

```text
5696e1d5473cbaf4ce860aac8f349629c3fdf5ed14e49a48978b3b1efd715567  openketupa-ai-fabric-kernel-legacy-1.0.2-1.x86_64.rpm
ac56b44781c678a828f5ddd0071a7af733e80e908499d2d97aaff255ed484d11  openketupa-ai-fabric-kernel-legacy_1.0.2_amd64.deb
19b6782846094ea98b8ca2e0dc097cb0f632f11652ffb2f16e57161f2229c0c8  openketupa-ai-fabric-kernel-legacy-1.0.2-x64.tar.gz
8b44bb9c25721a26b29b41e51fdedd15af6af1551700e47df62621597630a474  openketupa-ai-fabric-kernel-legacy-1.0.2-x64.run
```

## 软件条款与包内文档

TAR 安装包内附 Linux 兼容环境指南、运行环境清单、签名和第三方声明。

[EULA](../../EULA.md#中文) · [许可范围](../../LICENSE.md) · [第三方覆盖范围](../../third-party/README.md) · [测试授权范围](../../licenses/README.md)。实际运行需要适用版本/模块的有效 KetupaMK 授权，以及另行获准使用且兼容的 EDA 工具；现有公开 LIC 下载本身不证明适用，也不会扩大权利。

</details>


<!-- public-artifact-privacy-20261130 -->
2026-11-30：下载附件已作隐私维护，当前文件摘要以此页及 GitHub Release 为准。修订仅涉及说明文档、可选依赖来源元数据及对应完整性清单；程序、引擎、许可证文件保持一致。原始迁移快照和本次发布信息分别记录在 `docs/provenance/source-release-metadata.json`。
