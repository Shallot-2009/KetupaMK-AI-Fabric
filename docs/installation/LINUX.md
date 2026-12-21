# Linux 安装步骤 / Linux installation

[安装总览 / Overview](README.md) · [版本与校验 / Downloads](../releases/README.md) · [首个工程 / First project](../quickstart/README.md)

<details name="readme-language">
<summary><strong>English</strong></summary>

## 1. Choose the build and verify it

Current 1.0.4 provides standard Ubuntu 22.04/24.04 packages and EL8-compatible x86_64/glibc 2.28 packages. Select the actual ABI, not only the filename extension. EL8 packages target older userspace compatibility; they do not replace your kernel/glibc or guarantee vendor EDA support. Native Linux operation does not use Wine.

Download one appropriate format from the [release guide](../releases/openketupamk-v1.0.4.md). Compare `sha256sum ./EXACT_DOWNLOADED_FILENAME` with the exact published digest. Inspect archive contents before extraction if using TAR.GZ. Do not mix standard and legacy packages in one installation directory.

## 2. Install one format

Ubuntu standard DEB:

```bash
sudo apt install ./ketupa-ai-fabric-linux_1.0.4_amd64.deb
```

Rocky/RHEL 8 EL8 RPM:

```bash
sudo dnf install ./ketupa-ai-fabric-kernel-legacy-1.0.4-1.x86_64.rpm
```

Use only the command matching your system/package. For TAR.GZ/RUN, use the selected version's [installation notes](README.md); its directory layout and installation switches may differ. Prepare declared system libraries for offline use. Do not replace the host glibc to force compatibility. Preserve jobs, workspaces and activation records during upgrade.

## 3. Verify, activate, then prepare a project

Use the actual installed launcher (package-managed installations normally expose `/opt/ketupa-ai-fabric/ketupa`):

```bash
ketupa --version
ketupa doctor
ketupa license status
ketupa license-service status
```

Follow [activation instructions](../../licenses/README.md), using the actual device information and installed command help. Configure compatible native EDA tools and their separate licenses. Follow the [quickstart](../quickstart/README.md); `check` precedes any approved execution.

The packaged engineering runtime and a separately installed Python-based advisor client are different products. `python3.12-venv` may be required by that client's installer on systems providing the package, but it is not a universal prerequisite for the bundled Ketupa runtime. Do not run model-client installation commands as a repair for a runtime/solver error.

## 4. Troubleshoot without bypasses

Report exact distro, architecture, glibc, package filename/hash and sanitized errors. A WSL/container test does not establish a native minimum-kernel or hardware guarantee. Use the package manager's maintenance flow for DEB/RPM and the version's own instructions for standalone formats. Do not remove licensing state to make a test pass. [Troubleshooting](../troubleshooting/README.md).

</details>

<details name="readme-language" open>
<summary><strong>简体中文</strong></summary>

## 1. 选择构建并校验

现行 1.0.4 提供标准 Ubuntu 22.04/24.04 包，以及 EL8 兼容 x86_64/glibc 2.28 包。按真实 ABI 选择，不只看扩展名。EL8 包用于旧用户空间兼容，不替换内核/glibc，也不保证外部 EDA 支持。Linux 原生运行不使用 Wine。

从[版本说明](../releases/openketupamk-v1.0.4.md)下载一种适用格式，用 `sha256sum ./实际下载文件名` 对照准确摘要。TAR.GZ 解压前先检查内容；标准版和旧系统版不要混装到同一目录。

## 2. 只安装一种格式

Ubuntu 标准 DEB：

```bash
sudo apt install ./ketupa-ai-fabric-linux_1.0.4_amd64.deb
```

Rocky/RHEL 8 的 EL8 RPM：

```bash
sudo dnf install ./ketupa-ai-fabric-kernel-legacy-1.0.4-1.x86_64.rpm
```

只选符合系统/安装包的一条。TAR.GZ/RUN 按对应版本的[安装说明](README.md)操作，目录布局与开关可能不同。离线安装提前备齐声明的系统库，不通过替换宿主 glibc 强行兼容。升级时保留任务、工作区和激活记录。

## 3. 检查、激活、准备工程

使用实际入口，包管理安装一般为 `/opt/ketupa-ai-fabric/ketupa`：

```bash
ketupa --version
ketupa doctor
ketupa license status
ketupa license-service status
```

按[激活说明](../../licenses/README.md)使用真实设备信息和本机帮助，配置兼容原生 EDA 及独立厂商许可。再按[入门教程](../quickstart/README.md)先 `check`，后执行获准阶段。

工程随包运行环境和单独安装的 Python 参谋客户端是不同产品。参谋安装器可能在提供该软件包的系统上需要 `python3.12-venv`，但这不是随包 Ketupa 运行环境的统一前置条件。不要用模型客户端安装命令修复运行内核/求解器错误。

## 4. 不绕过校验地排障

反馈准确发行版、架构、glibc、安装包名/摘要与脱敏错误。WSL/容器测试不证明原生最低内核或硬件兼容保证。DEB/RPM 使用包管理维护，独立格式按本版本说明；不删除授权状态来让测试通过。[排障](../troubleshooting/README.md)。

</details>
