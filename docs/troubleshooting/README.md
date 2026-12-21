# 按阶段排查问题 / Stage-by-stage troubleshooting

[文档 / Docs](../README.md) · [命令 / Commands](../workflows/COMMANDS.md) · [安全报告 / Security](../../SECURITY.md)

<details name="readme-language">
<summary><strong>English</strong></summary>

Start with the earliest failed stage. Record the exact version, platform, package filename/hash, command and sanitized error. Do not restart unrelated services or reinstall blindly.

| Symptom | Safe next check |
| --- | --- |
| Command missing or wrong version | Locate actual launcher; inspect PATH and `--version`; distinguish runtime `ketupa` from advisor client `ketupaMK` |
| Linux loader/library failure | Check x86_64, distro/glibc and standard versus EL8 package choice; do not replace system glibc |
| Entitlement/service failure | Inspect `license status` and `license-service status`; contact issuer privately; do not reset time/activation |
| CIR check fails | Read `.lis`, resolve include-relative paths and actual inputs; do not submit a build |
| Layout/XML ambiguous | Select the approved matching revisions; do not use the first file or another project's XML |
| Native tool cannot start | Inspect actual executable, compatible version, vendor license and session requirements |
| No Touchstone after build | Mode 0 is not solve/export; inspect declared stages and actual native job status |
| Signoff is UNVERIFIED | Check signal coverage, port mapping, reference-plane approval, criteria and usable frequency range |
| BBS/netlist exists but no eye report | Check native conversion/simulator execution, models, terminal order, templates and WaveView session |
| Mask absent | Verify tool/template support and approved Mask definition; do not fabricate an overlay |
| AI invents commands/results | Pin version and installed help; use the [LLM contract](../ai/LLM_GUIDE.md), read-only checks and actual records |
| Job state uncertain | Inspect the existing ID/status/log before retrying; avoid duplicate submissions |

Before reporting publicly, remove keys, private LIC/device details, customer paths, layouts and sensitive logs. Use [private security contact](../../SECURITY.md) for sensitive reports. A repository integrity check diagnoses publication structure, not a customer's solver or engineering correctness.

</details>

<details name="readme-language" open>
<summary><strong>简体中文</strong></summary>

从最早失败的阶段查起，记录准确版本、平台、安装包名/摘要、命令和脱敏错误。不重启无关服务，不盲目重装。

| 现象 | 安全的下一步 |
| --- | --- |
| 无命令或版本不对 | 找到实际入口，查 PATH 和 `--version`；区分运行命令 `ketupa` 与模型客户端 `ketupaMK` |
| Linux 加载器/库报错 | 查 x86_64、发行版/glibc 和标准/EL8 包选择，不替换系统 glibc |
| 授权/服务失败 | 查 `license status`、`license-service status`，私下联系签发方，不重置时间/激活 |
| CIR 检查失败 | 读 `.lis`，核对 include 相对路径和真实输入，暂不提交建模 |
| 版图/XML 有歧义 | 明确获批且对应的版本，不默认选第一个文件或其他工程 XML |
| 原生工具无法启动 | 查真实可执行路径、兼容版本、厂商许可和会话要求 |
| 建模后没有 Touchstone | Mode 0 不求解/导出，查已声明阶段和原生任务状态 |
| Signoff 为 UNVERIFIED | 查信号覆盖、端口映射、参考面批准、判据和可用频段 |
| 有 BBS/网表却无眼图 | 查原生转换/仿真是否执行、模型、端子、模板与 WaveView 会话 |
| 没有 Mask 标注 | 查工具/模板支持和获批 Mask 定义，不伪造叠加 |
| AI 编造命令或结果 | 固定版本和本机帮助，使用 [LLM 契约](../ai/LLM_GUIDE.md)、只读检查与真实记录 |
| 任务状态不明 | 先查已有 ID、状态与日志，避免重复提交 |

公开反馈前移除密钥、私有 LIC/设备信息、客户路径、版图和敏感日志；敏感问题使用[私密安全渠道](../../SECURITY.md)。仓库完整性检查针对发布结构，不代替用户求解器或工程正确性诊断。

</details>
