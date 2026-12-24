# KetupaMK 1.0.4 · Windows / Ubuntu / Linux EL8

[项目主页 / Home](../../README.md) · [版本索引 / Release index](README.md) · [GitHub Release](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/tag/openketupamk-v1.0.4)

<details name="readme-language">
<summary><strong>English</strong></summary>

<!-- version-reading:start -->
This page identifies the exact version, packages, checksums and verification scope. Choose one format, verify it, then install and activate.

[Installation](../installation/README.md) · [First project](../quickstart/README.md) · [Optional AI/LLM integration](../ai/README.md)
<!-- version-reading:end -->

1.0.4 preview maintenance: broader DDR/PCIe chip suffix recognition. Ports use actual Bump, Solderball or PCB reference-designator prefixes; physical names and channels are preserved. Package and source checks are not solver signoff.

**Preview.** Seven refreshed packages update initial online activation clock handling. Signed license end dates do not change. The Windows installer and payload were verified; full installed acceptance is pending.

Complete online activation in the Ketupa client.

<!-- current-assets:start -->
| Environment | Format | Installer | Bytes |
| --- | --- | --- | ---: |
| Windows x64 | EXE | [Ketupa-Windows-Environment-1.0.4-Windows-x64-Setup.exe](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.4/Ketupa-Windows-Environment-1.0.4-Windows-x64-Setup.exe) | 414,911,927 |
| Linux x64 · standard | DEB | [ketupa-ai-fabric-linux_1.0.4_amd64.deb](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.4/ketupa-ai-fabric-linux_1.0.4_amd64.deb) | 393,486,036 |
| Linux x64 · standard | TAR.GZ | [ketupa-ai-fabric-linux-1.0.4-x64.tar.gz](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.4/ketupa-ai-fabric-linux-1.0.4-x64.tar.gz) | 393,594,060 |
| Linux x64 · EL8-compatible | RPM | [ketupa-ai-fabric-kernel-legacy-1.0.4-1.x86_64.rpm](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.4/ketupa-ai-fabric-kernel-legacy-1.0.4-1.x86_64.rpm) | 346,747,159 |
| Linux x64 · EL8-compatible | DEB | [ketupa-ai-fabric-kernel-legacy_1.0.4_amd64.deb](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.4/ketupa-ai-fabric-kernel-legacy_1.0.4_amd64.deb) | 392,477,896 |
| Linux x64 · EL8-compatible | TAR.GZ | [ketupa-ai-fabric-kernel-legacy-1.0.4-x64.tar.gz](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.4/ketupa-ai-fabric-kernel-legacy-1.0.4-x64.tar.gz) | 392,831,635 |
| Linux x64 · EL8-compatible | RUN | [ketupa-ai-fabric-kernel-legacy-1.0.4-x64.run](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.4/ketupa-ai-fabric-kernel-legacy-1.0.4-x64.run) | 392,832,518 |
<!-- current-assets:end -->

The modern packages were built on Ubuntu 24.04 and rechecked on Ubuntu 22.04 WSL. Legacy packages were validated on Rocky Linux 8.10 / glibc 2.28. Prefer RPM on Rocky/RHEL 8; the legacy DEB requires the listed distro dependencies. Use one ABI and one package format per installation.

Before installing, verify the hash and stop running jobs. After installation, run `ketupa --version`, `ketupa integrity` and `ketupa license status`. Windows Setup has no Authenticode signature; installing does not activate the license.

### SHA-256

```text
72e3fcd0af1101a635aa0f8ecf9d090390bd0267ee9cbc2b4cd1ab01f7924715  Ketupa-Windows-Environment-1.0.4-Windows-x64-Setup.exe
4dfc6962adcef0b5842dc084fbd0455c5c03d948b13ea9a449b34cb4fa1db9e9  ketupa-ai-fabric-linux_1.0.4_amd64.deb
6203f053af6d0d10a9541a8dc46bc314410238065fda3cce281ff8e390cc8f1f  ketupa-ai-fabric-linux-1.0.4-x64.tar.gz
19b1f25ada50c3a9db2b513a1627026c33f361aeb68f02e4518155d1ee43aef4  ketupa-ai-fabric-kernel-legacy-1.0.4-1.x86_64.rpm
5968991f8163e30149de0e493abbde69fdf1e2bd59e61886d0abc284af112d63  ketupa-ai-fabric-kernel-legacy_1.0.4_amd64.deb
0ad11822dd2b457ae84c942e6694beb8b24b5ee567418dbd5853331de6b3dc1a  ketupa-ai-fabric-kernel-legacy-1.0.4-x64.tar.gz
8146871121c0beb35724516853ca81c5f5944bc138d483cc3c83bb8e891276ec  ketupa-ai-fabric-kernel-legacy-1.0.4-x64.run
```

</details>

<details name="readme-language" open>
<summary><strong>简体中文</strong></summary>

<!-- version-reading:start -->
本页记录这一版本的准确安装包、校验值和验证范围。先选一种格式，再校验、安装和激活。

[安装步骤](../installation/README.md) · [首个工程](../quickstart/README.md) · [可选 AI/LLM 接入](../ai/README.md)
<!-- version-reading:end -->

**预览版。** 七个安装包均包含首次在线激活的时钟处理修复，不改变已有签名许可的截止时间。Windows 安装包和内部载荷已核验，完整实装验收待完成。

在线激活请在 Ketupa 客户端内完成。

<!-- current-assets:start -->
| 环境 | 格式 | 安装包 | 字节数 |
| --- | --- | --- | ---: |
| Windows x64 | EXE | [Ketupa-Windows-Environment-1.0.4-Windows-x64-Setup.exe](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.4/Ketupa-Windows-Environment-1.0.4-Windows-x64-Setup.exe) | 414,911,927 |
| Linux x64 · 标准版 | DEB | [ketupa-ai-fabric-linux_1.0.4_amd64.deb](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.4/ketupa-ai-fabric-linux_1.0.4_amd64.deb) | 393,486,036 |
| Linux x64 · 标准版 | TAR.GZ | [ketupa-ai-fabric-linux-1.0.4-x64.tar.gz](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.4/ketupa-ai-fabric-linux-1.0.4-x64.tar.gz) | 393,594,060 |
| Linux x64 · EL8 旧内核 | RPM | [ketupa-ai-fabric-kernel-legacy-1.0.4-1.x86_64.rpm](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.4/ketupa-ai-fabric-kernel-legacy-1.0.4-1.x86_64.rpm) | 346,747,159 |
| Linux x64 · EL8 旧内核 | DEB | [ketupa-ai-fabric-kernel-legacy_1.0.4_amd64.deb](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.4/ketupa-ai-fabric-kernel-legacy_1.0.4_amd64.deb) | 392,477,896 |
| Linux x64 · EL8 旧内核 | TAR.GZ | [ketupa-ai-fabric-kernel-legacy-1.0.4-x64.tar.gz](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.4/ketupa-ai-fabric-kernel-legacy-1.0.4-x64.tar.gz) | 392,831,635 |
| Linux x64 · EL8 旧内核 | RUN | [ketupa-ai-fabric-kernel-legacy-1.0.4-x64.run](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.4/ketupa-ai-fabric-kernel-legacy-1.0.4-x64.run) | 392,832,518 |
<!-- current-assets:end -->

Ubuntu 现代版在 Ubuntu 24.04 构建并在 Ubuntu 22.04 WSL 复验。旧内核版在 Rocky Linux 8.10 / glibc 2.28 验收；Rocky/RHEL 8 优先 RPM，旧版 DEB 需满足发行包依赖。每个安装目录只选一类 ABI 和一种安装格式。

安装前核对哈希并停止运行中的任务。安装后执行 `ketupa --version`、`ketupa integrity`、`ketupa license status`。Windows 安装器无 Authenticode 签名；安装不会激活许可。

### SHA-256

```text
72e3fcd0af1101a635aa0f8ecf9d090390bd0267ee9cbc2b4cd1ab01f7924715  Ketupa-Windows-Environment-1.0.4-Windows-x64-Setup.exe
4dfc6962adcef0b5842dc084fbd0455c5c03d948b13ea9a449b34cb4fa1db9e9  ketupa-ai-fabric-linux_1.0.4_amd64.deb
6203f053af6d0d10a9541a8dc46bc314410238065fda3cce281ff8e390cc8f1f  ketupa-ai-fabric-linux-1.0.4-x64.tar.gz
19b1f25ada50c3a9db2b513a1627026c33f361aeb68f02e4518155d1ee43aef4  ketupa-ai-fabric-kernel-legacy-1.0.4-1.x86_64.rpm
5968991f8163e30149de0e493abbde69fdf1e2bd59e61886d0abc284af112d63  ketupa-ai-fabric-kernel-legacy_1.0.4_amd64.deb
0ad11822dd2b457ae84c942e6694beb8b24b5ee567418dbd5853331de6b3dc1a  ketupa-ai-fabric-kernel-legacy-1.0.4-x64.tar.gz
8146871121c0beb35724516853ca81c5f5944bc138d483cc3c83bb8e891276ec  ketupa-ai-fabric-kernel-legacy-1.0.4-x64.run
```

</details>
