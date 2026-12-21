# KetupaMK 1.0.3 · Legacy Linux

[Home](../../README.md) · [1.0.3 标准版](openketupamk-v1.0.3.md) · [GitHub Release](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/tag/openketupamk-v1.0.3)

<details name="readme-language">
<summary><strong>English</strong></summary>

<!-- version-reading:start -->
This is a historical version-specific download and scope record. Use that installer's help/templates; current 1.0.4 workflow instructions do not backport features.

[Installation](../installation/README.md) · [First project](../quickstart/README.md) · [Optional AI/LLM integration](../ai/README.md)
<!-- version-reading:end -->

The [complete 1.0.3 release](openketupamk-v1.0.3.md) groups Windows, standard Linux and EL8 in one place, with downloads and SHA-256. Choose one compatible package format and do not mix ABIs.

<!-- current-assets:start -->
| Environment | Format | Installer | Bytes |
| --- | --- | --- | ---: |
| Linux x64 · EL8-compatible | RPM | [ketupa-ai-fabric-kernel-legacy-1.0.3-1.x86_64.rpm](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.3/ketupa-ai-fabric-kernel-legacy-1.0.3-1.x86_64.rpm) | 346,142,560 |
| Linux x64 · EL8-compatible | DEB | [ketupa-ai-fabric-kernel-legacy_1.0.3_amd64.deb](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.3/ketupa-ai-fabric-kernel-legacy_1.0.3_amd64.deb) | 346,527,362 |
| Linux x64 · EL8-compatible | TAR.GZ | [ketupa-ai-fabric-kernel-legacy-1.0.3-x64.tar.gz](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.3/ketupa-ai-fabric-kernel-legacy-1.0.3-x64.tar.gz) | 343,743,211 |
| Linux x64 · EL8-compatible | RUN | [ketupa-ai-fabric-kernel-legacy-1.0.3-x64.run](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.3/ketupa-ai-fabric-kernel-legacy-1.0.3-x64.run) | 343,744,171 |
<!-- current-assets:end -->

### SHA-256

```text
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

[完整 1.0.3 发布页](openketupamk-v1.0.3.md) 已集中列出 Windows、标准 Linux 与 EL8 的下载和 SHA-256。按实际系统选一种格式，不混装 ABI。

**历史预览版 / Historical preview**。面向 Linux x86_64 / glibc 2.28+ 的 EL8 兼容环境，保留 1.0.3 CIR 工作流、Touchstone/DDR 处理与 Skill、Agent、MCP 接入。与标准 Linux 1.0.3 分开选择，不混装两种 ABI。

<!-- current-assets:start -->
| 环境 | 格式 | 安装包 | 字节数 |
| --- | --- | --- | ---: |
| Linux x64 · EL8 旧内核 | RPM | [ketupa-ai-fabric-kernel-legacy-1.0.3-1.x86_64.rpm](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.3/ketupa-ai-fabric-kernel-legacy-1.0.3-1.x86_64.rpm) | 346,142,560 |
| Linux x64 · EL8 旧内核 | DEB | [ketupa-ai-fabric-kernel-legacy_1.0.3_amd64.deb](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.3/ketupa-ai-fabric-kernel-legacy_1.0.3_amd64.deb) | 346,527,362 |
| Linux x64 · EL8 旧内核 | TAR.GZ | [ketupa-ai-fabric-kernel-legacy-1.0.3-x64.tar.gz](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.3/ketupa-ai-fabric-kernel-legacy-1.0.3-x64.tar.gz) | 343,743,211 |
| Linux x64 · EL8 旧内核 | RUN | [ketupa-ai-fabric-kernel-legacy-1.0.3-x64.run](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.3/ketupa-ai-fabric-kernel-legacy-1.0.3-x64.run) | 343,744,171 |
<!-- current-assets:end -->

四选一。TAR 解压后查看 `ketupa-setup --help`；RUN 先用 `--check` 校验，再按其帮助安装。RPM/DEB 使用目标系统包管理器。运行仍需要有效的对应版本许可和实际 EDA 工具授权；CentOS 7/glibc 2.17 不在此兼容范围。

Choose one format for one installation. The compatibility build targets EL8/glibc 2.28+, not CentOS 7. Validate the file, dependencies and applicable license before using actual engineering inputs. Checksum verification is not physical modeling or signoff acceptance.

```text
6d433003b615b2aef29fb38c4ada74d3e698e826bcfd8a6510fda43a55a59130  ketupa-ai-fabric-kernel-legacy-1.0.3-1.x86_64.rpm
3551d8cfae2b743a36a36ca6d474eb4147a8623fe9f8d1b76cc74758727c5988  ketupa-ai-fabric-kernel-legacy_1.0.3_amd64.deb
50faf93ed1564afa9379618f6c6bb52519f7e2531092c2440a514edb2700b68b  ketupa-ai-fabric-kernel-legacy-1.0.3-x64.tar.gz
0312182341610e80f809d1bef1b527384a94026cd3463768ab77b33b3b32c2cb  ketupa-ai-fabric-kernel-legacy-1.0.3-x64.run
```

</details>
