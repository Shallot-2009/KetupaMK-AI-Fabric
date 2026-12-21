# KetupaMK-AI-Fabric

[English](README.md) · [简体中文](README.zh-CN.md) · [文档](docs/README.md) · [版本下载](docs/releases/README.md) · [标签与归档](docs/releases/TAGS.md)

KetupaMK 是面向模拟 IC、信道建模与算法分析、先进封装、Interposer 中介层，以及信号完整性与电源完整性（SI/PI）的工程自动化与 AI 协同平台，支持 Windows 和 Linux。平台以 CIR 工作流连接 PCB、封装与高速互连的工程输入、兼容 EDA 工具和可追溯结果，组织批量仿真、信道提取与 S 参数导出、按规范执行 Signoff、BBS 转换、HSPICE 网表生成及基于模板的 ADS 工程/算例准备。

支持两种使用方式：**人工编写 CIR、配置命令，平台自动执行工程流程；接入 AI/LLM 后，由模型理解自然语言，通过 Skill、Agent 或 MCP 接口准备工程、传递参数并编排获准的任务。** 两者使用同一执行内核；LLM 不替代求解器、真实输入和工程判据。[AI 协同与常规自动化的区别](docs/ai/README.md)。

本仓库用于公开发行与说明。专有核心源码单独维护；安装包放在 GitHub Releases，指南、指定公开的客户端 LIC 和第三方材料保存在仓库内。

<a id="downloads"></a>
<a id="downloads-zh"></a>
<a id="legacy-linux"></a>

## 下载安装包

**1.0.4 预览版** · [打开 GitHub 安装包](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/tag/openketupamk-v1.0.4) · [安装与 SHA-256](docs/releases/openketupamk-v1.0.4.md)

Windows、Ubuntu 22.04 / 24.04 和旧内核 Linux 安装包均已更新。Windows 安装包及内部载荷已核验，完整实装验收待完成。每台机器只选一种格式。

<!-- public-downloads:start -->
| 版本 · 状态 | Windows x64 | Linux x64 · 标准版 | Linux x64 · EL8 旧内核 |
| --- | --- | --- | --- |
| [1.0.4](docs/releases/openketupamk-v1.0.4.md) · 当前预览 | [EXE](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.4/Ketupa-Windows-Environment-1.0.4-Windows-x64-Setup.exe) | [DEB](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.4/ketupa-ai-fabric-linux_1.0.4_amd64.deb) · [TAR.GZ](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.4/ketupa-ai-fabric-linux-1.0.4-x64.tar.gz) | [RPM](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.4/ketupa-ai-fabric-kernel-legacy-1.0.4-1.x86_64.rpm) · [DEB](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.4/ketupa-ai-fabric-kernel-legacy_1.0.4_amd64.deb) · [TAR.GZ](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.4/ketupa-ai-fabric-kernel-legacy-1.0.4-x64.tar.gz) · [RUN](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.4/ketupa-ai-fabric-kernel-legacy-1.0.4-x64.run) |
| [1.0.3](docs/releases/openketupamk-v1.0.3.md) · 历史预览 | [EXE](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.3/Ketupa-AI-Fabric-1.0.3-Windows-x64-Setup.exe) | [DEB](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.3/ketupa-ai-fabric-linux_1.0.3_amd64.deb) · [TAR.GZ](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.3/ketupa-ai-fabric-linux-1.0.3-x64.tar.gz) | [RPM](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.3/ketupa-ai-fabric-kernel-legacy-1.0.3-1.x86_64.rpm) · [DEB](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.3/ketupa-ai-fabric-kernel-legacy_1.0.3_amd64.deb) · [TAR.GZ](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.3/ketupa-ai-fabric-kernel-legacy-1.0.3-x64.tar.gz) · [RUN](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.3/ketupa-ai-fabric-kernel-legacy-1.0.3-x64.run) |
| [1.0.2](docs/releases/openketupamk-v1.0.2.md) · 历史预览 | [EXE](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.2/openketupa-ai-fabric-1.0.2-Windows-x64-Setup.exe) | [DEB](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.2/openketupa-ai-fabric-linux_1.0.2_amd64.deb) · [TAR.GZ](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.2/openketupa-ai-fabric-linux-1.0.2-x64.tar.gz) | [RPM](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.2/openketupa-ai-fabric-kernel-legacy-1.0.2-1.x86_64.rpm) · [DEB](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.2/openketupa-ai-fabric-kernel-legacy_1.0.2_amd64.deb) · [TAR.GZ](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.2/openketupa-ai-fabric-kernel-legacy-1.0.2-x64.tar.gz) · [RUN](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.2/openketupa-ai-fabric-kernel-legacy-1.0.2-x64.run) |
| [1.0.1](docs/releases/openketupamk-v1.0.1.md) · 历史预览 | [EXE](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.1/Ketupa-AI-Fabric-1.0.1-Windows-x64-Setup.exe) | [DEB](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.1/ketupa-ai-fabric-linux_1.0.1_amd64.deb) · [TAR.GZ](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.1/ketupa-ai-fabric-linux-1.0.1-x64.tar.gz) | — |
| [1.0.0](docs/releases/openketupamk-v1.0.0.md) · 历史正式发行 | [EXE](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.0/openketupa-1.0.0-Windows-x64-Setup.exe) | [DEB](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.0/openketupa-1.0.0-linux-amd64.deb) · [TAR.GZ](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.0/openketupa-1.0.0-Linux-x64.tar.gz) | — |
| [Runtime 1.0.0](docs/releases/openketupamk-runtime-v1.0.0.md) · 历史独立 Runtime | [EXE](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-runtime-v1.0.0/ketupa-runtime-1.0.0-Windows-x64-Setup.exe) | [DEB](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-runtime-v1.0.0/ketupa-runtime-installer_1.0.0_amd64.deb) · [TAR.GZ](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-runtime-v1.0.0/ketupa-runtime-1.0.0-Linux-x64.tar.gz) | — |
| [Beta](docs/releases/openketupamk-beta.md) · 历史 Beta | [EXE](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-beta/openketupa-Beta-Windows-x64-Setup.exe) | [DEB](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-beta/openketupa-Beta-linux-amd64.deb) · [TAR.GZ](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-beta/openketupa-Beta-linux-x64.tar.gz) | — |
<!-- public-downloads:end -->

[安装说明](docs/installation/README.md) · [SHA256SUMS](SHA256SUMS) · [完整发行索引](docs/releases/README.md)

## 主要功能

| 要完成的工作 | 输入 → 操作 → 输出 |
| --- | --- |
| 批量仿真、提取信道和 S 参数 | 版图、对应 XML 层叠及审核后的网络数据 → PKG/PCB/Merge 建模与原生求解 → 工程文件、信道 Touchstone 和运行记录 |
| 一键 Signoff | Touchstone、获批端口映射与规范 → 批量执行已声明检查 → 指标、报告及 PASS/FAIL/UNVERIFIED 状态；不是无条件认证 |
| 转换 BBS 格式 | 经审核的信道数据及原生 Broadband SPICE 工具 → 转换 → BBS 模型与记录；拟合精度须另行核验 |
| 批量生成 HSPICE 网表 | BBS、端子顺序、器件模型与模板 → 生成网表，可选调用已授权仿真器 → 网表及实际仿真结果 |
| 批量准备 ADS 工程/算例 | 已审核的 ChannelSim 文本网表模板及信道组合 → 生成算例并调用原生 ADS → 算例文件与数据集；不等于凭空生成任意 GUI 工作区 |
| 批量眼图报告与 Mask 标注 | 原生波形/数据集及分析模板 → 眼图测量与报告；Mask 叠加须由工具/模板支持，并提供明确的 Mask 定义 |
| 接入 AI/LLM | 自然语言 → 输入核对、CIR 编写、参数传递与受控任务编排；不接 AI 也能执行命令行自动化 |

上述是按配置运行的工作流，不代表所有工程或标准均已验收通过。需要兼容的 EDA 软件、厂商许可、获准的输入与适用版本的 KetupaMK 授权。[功能与限制](docs/product/README.md) · [批量工作流](docs/workflows/README.md) · [结果验收](docs/workflows/RESULTS.md)。

## 工程实测案例

[查看实际过程、资源与结果](docs/engineering-case-studies/README.md) · [架构与 Agent 分工](docs/engineering-case-studies/ARCHITECTURE.md) · [参考提示词](docs/engineering-case-studies/PROMPTS.md)

- 8 核、30.8 GB 笔记本，2 并发完成两批共 **40 个 LPDDR 通道模型、2,960 个端口**，均无失败。封装与 SLT PCB 建模分别用时 2 小时 36 分、1 小时 57 分。
- 独立 HSPICE 示例约 **1 秒生成 8 份网表**，4 并发运行约 1 小时 22 分，导出 **36 张眼图、8 份眼宽统计**。
- 案例附原始日志节选、逐通道数据、演示文稿第 8 页架构和脱敏图片。两批建模为 Mode 0；时域示例用于流程验证与相对比较。

## 怎么使用

1. 选择 [Windows 或 Linux 安装包](#downloads)。当前 1.0.4 提供 Windows、Ubuntu 22/24 现代 Linux 和 EL8/glibc 2.28 兼容包；1.0.3、1.0.2 的兼容包保留。安装包及许可证必须与实际版本对应。
2. 配置[有效授权](licenses/README.md)和工作流所需的 EDA 工具。使用 `ketupa --version` 和 `ketupa license status` 查看已安装版本及授权。
3. 按[首个工程教程](docs/quickstart/README.md)准备真实输入、配置 `main.cir` 和 include，并运行 `ketupa run -sh main.cir check`；检查不启动仿真。
4. 选择[命令行自动化](docs/workflows/COMMANDS.md)或[AI/LLM 协同](docs/ai/README.md)，执行获准阶段，检查实际产物并归档依据。

<a id="licenses"></a>
<a id="licenses-zh"></a>

## 测试授权与软件条款

目前只提供一份[公开客户端 LIC](licenses/KetupaMK-AI-Fabric-Pro-Licensing-master-20261220-213907-592.lic)。打开文件页后点击 **Download raw file** 保存。此前两份测试许可已从当前下载入口下架。

[选用与激活步骤](licenses/README.md)。

`.lic` 是软件使用授权文件，与著作权许可文件含义不同。适用版本、模块、设备和有效期依原文件及软件验证执行；下载不会续期，也不直接授予商用权利。

| 资料范围 | 适用条款 |
| --- | --- |
| v0.0.3 原作者有权许可的历史源码 | [归档 Apache-2.0 LICENSE](history/Ketupa_v0.0.3/LICENSE) 与 [NOTICE](history/Ketupa_v0.0.3/NOTICE)；此前 BSD-2-Clause 授权继续保留 |
| 现行专有产品 | [LICENSE.txt](LICENSE.txt)、[EULA.md](EULA.md#中文)及适用的有效书面协议 |
| 第三方组件及工程资料 | 各自的条款、声明与源码提供义务，见[第三方材料](third-party/README.md) |

详见[许可范围](LICENSE.md)与[商业交付检查](docs/governance/REVIEW.md)。本仓库没有一份覆盖全部资料的统一开源许可。

## 仓库结构

```text
KetupaMK-AI-Fabric/
├── docs/          入门、安装、工作流、AI、结果验收与排障
├── history/       Ketupa_v0.0.3 基础项目、起源记录和保全清单
├── licenses/      唯一公开客户端 LIC、使用说明与校验值
├── releases/      安装包清单与固定标签映射
├── third-party/   第三方声明与对应源码归档
├── tools/         仓库完整性检查
└── .github/       自动检查与问题模板
```

`main` 维护当前文档与发行导航，标签保存历史快照而非工作分支。重复的 EL8 1.0.2 标签已撤下，固定源码提交仍随主发行记录保留。[目录地图](docs/PROJECT_MAP.md) · [全部文档](docs/CONTENTS.md) · [LLM 阅读约定](AGENTS.md) · [发行规范](docs/governance/README.md)。

## 文档与联系

[文档索引](docs/README.md) · [基础项目归档](history/README.md) · [安全报告](SECURITY.md)

当前公开作者署名为 **Asenjo HB**；[Ketupa_v0.0.3 基础项目](history/README.md)保留原始署名与文件。

授权、权利与私密安全报告联系：[asenjoaupa@gmail.com](mailto:asenjoaupa@gmail.com) · [3405802009@qq.com](mailto:3405802009@qq.com)。公开 Issue 用于可复现的产品和文档问题；提交前请移除客户资料和私有授权文件。
