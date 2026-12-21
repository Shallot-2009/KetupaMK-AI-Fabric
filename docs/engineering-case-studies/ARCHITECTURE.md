# 从自然语言任务到工程交付

<details name="readme-language">
<summary><strong>English</strong></summary>

## Agent and engineering execution

Slide 8 shows the coordinating Agent, Skill/MCP interfaces, the optional 1.5B EDA advisor, the CIR/Runtime layer, domain roles, and local or LSF/SSH execution. Native EDA tools perform the engineering operations.

The Agent checks inputs, prepares parameters, calls tools and reviews saved outputs. The advisor offers suggestions that require engineering verification. The two modeling batches do not record advisor calls, so the architecture is not evidence that it participated in every run.

The measured cases cover LPDDR package/PCB modeling and a separate HSPICE workflow. Other roles in the architecture describe organization and extension, not physical acceptance of every domain. Use installed-version help for current commands and deployment.

[Case overview](README.md) · [Prompt templates](PROMPTS.md) · [Measured results](RUN_RESULTS.md)

</details>

<details name="readme-language" open>
<summary><strong>简体中文</strong></summary>

[案例首页](README.md) · [参考提示词](PROMPTS.md) · [运行结果](RUN_RESULTS.md)

![演示文稿第 8 页的 KetupaMK 工作流程](assets/01-agent-workflow.png)

图取自脱敏演示文稿第 8 页，保留原有架构，用于说明各部分如何配合。具体命令和部署方法应以安装版本的帮助及当前产品文档为准。

## 一条任务如何完成

1. 工程师通过 Codex、Claude Code 或飞书入口描述目标、输入版本、通道及交付要求。
2. 主控 Agent 检查实际文件和资源，将需求转为工程配置，并调用对应 Skill、MCP 工具。
3. KetupaMK Runtime 读取 CIR、校验参数、安排任务，驱动原生 EDA 完成建模或获准的求解。
4. Agent 读取状态、日志与保存的工程，核对通道数、端口、失败及未核验项，整理交付报告。

```mermaid
flowchart TD
    U[工程师的自然语言任务] --> A[主控 Agent]
    A --> S[Skill 与 MCP 工具]
    A <--> M[1.5B EDA 领域参谋]
    S --> C[CIR 工程配置]
    C --> R[KetupaMK Runtime]
    R --> E[原生 EDA 与资源调度]
    E --> D[模型、网表、波形和运行记录]
    D --> A
    A --> O[核查后的结果与报告]
```

## 各层职责

| 层次 | 完成的工作 | 对本案例的作用 |
|---|---|---|
| 交互入口 | 接收任务、说明输入与交付要求、回传状态 | 通过自然语言组织工程任务 |
| 主控 Agent | 拆分步骤、准备参数、调用工具、检查结果 | 串联输入检查、建模、记录与报告 |
| Skill / MCP | 提供工作流知识与工具调用入口 | 将通道处理步骤复用到多个任务 |
| 1.5B 领域参谋 | 针对 SI/PI、CIR 等具体问题提供建议 | 可供主控咨询；本批日志没有记录其调用 |
| CIR / Runtime | 描述工程、校验配置、调度资源、保存记录 | 固定建模操作、隔离 worker、按资源并发 |
| EDA 与计算资源 | 执行电磁建模、原生求解和电路仿真 | HFSS 3D Layout 建模；独立示例使用 HSPICE / WaveView |
| 交付与版本记录 | 汇总产物、结果、日志与重放脚本 | 保留输入到产物的核查依据 |

## 第 8 页中的专家与平台角色

| 角色 | 架构中的职责 |
|---|---|
| 算法、模拟 IC、数字 IC | 算法分析、电路与数字设计相关工作流 |
| 工程、PI、SI、硬件系统 | 结构、封装与 PCB、电源、高速信道及系统分析 |
| Agent Hub、Web、Git | 客户端接入、服务组织及工程版本管理 |
| LSF / SSH | 按实际服务器、队列、许可证与资源条件执行远程任务 |

上述角色体现平台的组织与扩展方式。本案例的 40 个模型来自 LPDDR 封装与 PCB 两批实际运行；8 个时域工况来自独立的 HSPICE 示例。

## 为什么能减少重复劳动

工程师审核输入与目标后，通道裁剪、端点建模、端口创建和重排、阻抗及求解设置由统一流程执行。每个 worker 使用独立工程和进程，任务完成后释放槽位，后续通道继续进入。相同规则可批量应用，减少逐通道操作 GUI 和手工整理结果的工作。

本次主机只有 8 核、30.8 GB 内存，实际配置 2 个建模 worker，每个 3 核、6 GB。资源分配与执行结果均能在[日志节选](logs/slt-pcb-progress.excerpt.log)中核对。

</details>
