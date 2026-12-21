# Windows 安装步骤 / Windows installation

[安装总览 / Overview](README.md) · [版本与校验 / Downloads](../releases/README.md) · [首个工程 / First project](../quickstart/README.md)

<details name="readme-language">
<summary><strong>English</strong></summary>

1. Choose the exact Windows x64 EXE in the [release index](../releases/README.md). Current 1.0.4 is a preview; installer/payload verification is not full installed engineering acceptance.
2. Verify the downloaded file against that version's SHA-256:

   ```powershell
   Get-FileHash -Algorithm SHA256 -LiteralPath '.\Ketupa-Windows-Environment-1.0.4-Windows-x64-Setup.exe'
   ```

   A mismatch blocks installation. The current 1.0.4 installer has no Authenticode signature; a matching hash is an integrity comparison, not publisher-signature verification.
3. Plan a maintenance window if upgrading a working machine. Stop only the jobs you control; preserve projects, tool settings, licenses and activation/time records. Run the verified EXE and follow the installer prompts. Do not overwrite source projects with sample files.
4. Open a new shell, locate the installed `ketupa` launcher and run `ketupa --version`, `ketupa doctor`, `ketupa license status` and `ketupa license-service status`. If PATH is absent, use the actual `ketupa.com` path as shown in the [command guide](../workflows/COMMANDS.md).
5. Complete the installed client's [license activation](../../licenses/README.md). Configure compatible native EDA tools and their vendor licenses for the stages you need; the packaged application runtime does not supply commercial solver licenses.
6. Prepare a user-owned project and run its CIR `check` using the [quickstart](../quickstart/README.md). Choose [CLI automation](../workflows/README.md) or [AI/LLM integration](../ai/README.md). Do not treat successful installation as a completed simulation.

For repair/uninstall, use that installer's supported maintenance flow. Retain user projects and licensing records; do not delete broad program/data directories or reset activation to work around errors. [Troubleshooting](../troubleshooting/README.md).

</details>

<details name="readme-language" open>
<summary><strong>简体中文</strong></summary>

1. 从[版本索引](../releases/README.md)选择准确的 Windows x64 EXE。现行 1.0.4 是预览版；安装包/载荷核验不等于实装工程验收。
2. 下载后，对照该版 SHA-256：

   ```powershell
   Get-FileHash -Algorithm SHA256 -LiteralPath '.\Ketupa-Windows-Environment-1.0.4-Windows-x64-Setup.exe'
   ```

   不一致时不要安装。现行 1.0.4 安装器无 Authenticode 签名，哈希一致是完整性比对，不是发布者签名验证。
3. 升级正在使用的机器前安排维护时段，只停止自己负责的任务，保存工程、工具设置、许可和激活/时间记录。运行核验后的 EXE，按安装器操作，不用示例覆盖源工程。
4. 打开新终端，找到安装的 `ketupa`，执行 `ketupa --version`、`ketupa doctor`、`ketupa license status` 和 `ketupa license-service status`。PATH 无入口时按[命令指南](../workflows/COMMANDS.md)使用实际 `ketupa.com` 路径。
5. 在已安装客户端内完成[许可激活](../../licenses/README.md)，配置所需原生 EDA 和厂商许可。随包运行环境不提供商业求解器授权。
6. 按[入门教程](../quickstart/README.md)在用户工作区准备工程并执行 CIR `check`，再选择[命令行自动化](../workflows/README.md)或 [AI/LLM 接入](../ai/README.md)。安装成功不等于仿真完成。

修复/卸载使用对应安装器支持的维护流程，保留用户工程和许可记录，不通过大范围删目录或重置激活绕过错误。[排障](../troubleshooting/README.md)。

</details>
