# KetupaMK 1.0.4 · Windows / Linux / EL8

[Home](../../README.md) · [版本索引 / Releases](README.md) · [GitHub Release](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/tag/openketupamk-v1.0.4)

**预览发布 / Preview · 2026-12-19**

增加显式 `scenario=auto`、常见 PCIe 网络写法兼容和统一的手动、社区、在线许可入口。保留原有 CIR 工作流及工程输入检查；缺少真实输入仍报错。许可中心说明与状态显示进一步整理，安装不自动激活或延长有效期。

Explicit automatic scenario selection, expanded PCIe net-name support, and unified manual/community/online licensing entry points. Existing workflow and input validation boundaries remain in place.

## 安装包 / Installers

| 平台 / Platform | 安装包 / Download | 字节 / Bytes |
| --- | --- | ---: |
| Windows x64 | [EXE](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.4/Ketupa-Windows-Environment-1.0.4-Windows-x64-Setup.exe) | 414,818,477 |
| 现代 Linux x64 · Ubuntu 22/24 | [TAR.GZ](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.4/ketupa-ai-fabric-linux-1.0.4-x64.tar.gz) | 393,481,727 |
| 旧系统 Linux x64 · EL8 / glibc 2.28+ | [TAR.GZ](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.4/ketupa-ai-fabric-kernel-legacy-1.0.4-x64.tar.gz) | 392,709,839 |

本版只有上述三种选择，没有 DEB/RPM/RUN。现代 Linux 与旧系统兼容包是两种 ABI，不能混装。许可签发器及记录接收服务属于运营管理程序，不在本次公开用户包列表内。

## 简要安装 / Quick installation

1. 选择实际系统对应的文件并核对下面的 SHA-256。Windows 关闭在运行的任务后启动 EXE，沿用原安装目录；不要把新文件零散覆盖进旧环境。
2. Linux 解压所选 TAR.GZ 后，先查看其中 `ketupa-setup --help`，再按安装器说明安装或升级。升级前停止该安装的任务与许可服务，保留工程、原许可与激活记录。不要同时安装两种 ABI 到同一路径。
3. 通过安装后的许可中心或 `ketupa license --help` 选择自己的有效许可。明确同意前不扩大联网信息记录；旧版本测试许可不自动授予 1.0.4 模块。
4. 检查 `ketupa --version`、`ketupa integrity`、`ketupa license status`，再对实际工程执行 `ketupa run -sh main.cir check`。建模和求解需要实际输入、兼容 EDA 软件及其独立许可证。

Choose the package for your operating system, verify its checksum and follow the bundled installer help. Preserve projects and activation records. Select a valid 1.0.4 license explicitly; installation is not activation. Check the version, integrity and license before using actual projects.

## SHA-256

```text
7cd2e717f1953eb273f4d0f0e0a4429f5b93e3baaedc93fad5fbcaccf75963a3  Ketupa-Windows-Environment-1.0.4-Windows-x64-Setup.exe
9f2f50b595927b27c2ff0c0d0bb2d1665a3d7b61f9a2f3940e08cc39b0571dac  ketupa-ai-fabric-linux-1.0.4-x64.tar.gz
f73a71a58f8ce3358b48553c6e771c2033e9d55e77eb7ecfaebfd9e55e425787  ketupa-ai-fabric-kernel-legacy-1.0.4-x64.tar.gz
```

本轮分发保持发布者成品字节和签名，不重新编译或改变业务核心。文件/软件回归与目标系统完整安装、真实 AEDT 建模、求解签核是不同验收项；不能互相替代。Windows 安装器没有 Authenticode 签名。随附第三方许可证和 NOTICE 继续适用。
