# KetupaMK 工程实测案例

<details name="readme-language">
<summary><strong>English</strong></summary>

## Measured engineering workflows

KetupaMK connects optional AI Agents, CIR workflows and native EDA tools to deliver models, simulation outputs and traceable execution records. These anonymized cases use existing logs and technical reports.

| Case | Workload | Measured result |
|---|---|---|
| LPDDR package modeling | 20 channels, 740 nets, 1,480 ports | 2 workers, 2 h 36 min 17 s, zero failed channels |
| SLT PCB modeling | 20 channels, 740 nets, 1,480 ports | 2 workers, 1 h 56 min 56 s, zero failed channels |
| Separate LPDDR5 circuit example | 4 board variants, read/write, 8 cases | About 1 s for netlists, 4 concurrent HSPICE runs, about 1 h 22 min, 36 eye images and 8 summaries |

The two modeling batches used an 8-core laptop with 30.8 GB detected memory and Mode 0. They did not solve HFSS or generate Touchstones. The separate HSPICE example supports workflow validation and relative comparison, with device-model correspondence still to be confirmed.

[Engineering gallery](GALLERY.md), [architecture based on slide 8](ARCHITECTURE.md), [prompt templates](PROMPTS.md), [resources and results](RUN_RESULTS.md), [package report](reports/REPORT_LPDDR_PKG.md), [SLT PCB report](reports/REPORT_SLT_PCB.md), [publication scope](PUBLICATION.md).

Original modeling and execution screenshots are restored with localized pixel masking of sensitive fields.

![Package channel geometry](assets/report-images/images_pkg/06_3d_all_layers.png)

![PCB channel geometry](assets/report-images/images_pcb/06_3d_all_layers.png)

![Agent workflow from slide 8](assets/01-agent-workflow.png)

These are personally developed project materials. The current repository distributes documentation and product packages, with the proprietary core maintained separately.

</details>

<details name="readme-language" open>
<summary><strong>简体中文</strong></summary>

**自然语言驱动工程流程，交付模型、仿真结果与可追溯记录。**

本案例展示 KetupaMK 如何连接 AI Agent、CIR 工作流与 EDA 工具，自动完成批量建模、资源调度、时域仿真和结果整理。材料来自实际运行日志、已保存的工程和技术报告，项目标识已匿名化。

[官网](https://asen-tech.com) · [GitHub](https://github.com/Shallot-2009/KetupaMK-AI-Fabric) · [工程图集](GALLERY.md) · [参考提示词](PROMPTS.md) · [详细运行记录](RUN_RESULTS.md) · [演示文稿](KetupaMK_自动化效果展示.pptx)

## 实测成果

| 场景 | 实际工作量 | 资源与耗时 | 交付结果 |
|---|---|---|---|
| LPDDR 封装建模 | 20 通道，每批 740 网络、1,480 端口 | 8 核、30.8 GB 笔记本，2 并发，2 小时 36 分 17 秒 | 20 个通道模型及合并工程，0 失败 |
| SLT PCB 建模 | 20 通道，每批 740 网络、1,480 端口 | 同一笔记本，2 并发，1 小时 56 分 56 秒 | 20 个通道模型及合并工程，0 失败 |
| LPDDR5 时域仿真 | 4 个方案，读写共 8 个工况 | 本机 4 并发，约 1 小时 22 分 | 8 个仿真正常结束，36 张眼图、8 份眼宽统计 |

两批建模共交付 **40 个通道模型、2,960 个端口**。时域示例约 **1 秒生成 8 份网表**，眼图与眼宽统计由脚本批量导出。

前两批为 Mode 0，仅完成 HFSS 建模。第三项为独立的 HSPICE 时域示例，结果用于流程验证和方案相对比较。

## 项目优势

- **用自然语言组织交付。** Agent 理解任务、检查输入、准备 CIR、调用工具，最后汇总模型、日志和报告。
- **把工程操作固化为流程。** 通道裁剪、焊球与凸点、端口创建及重排、阻抗和求解设置按统一规则执行。
- **按资源安排并发。** 本次每个建模 worker 分配 3 核、6 GB 内存，独立进程和 AEDT 端口隔离；完成一个任务后继续调度下一个。
- **让结果可以核查。** 保留输入校验、任务状态、逐通道耗时、失败记录、产物清单和重放脚本。
- **覆盖模型到眼图的连续处理。** Touchstone 经端口检查后转换为 BBS，再生成 HSPICE 网表、运行仿真并导出 WaveView 眼图。

SLT PCB 的 20 通道建模实测约 1.95 小时。相对单人手工 6.7–10 小时的经验估算，建模周期约缩短 **71%–81%**。比较范围为建模运行阶段，不含输入准备、结果审核及 HFSS 求解。

## Agent 与工程执行架构

![KetupaMK Agent 工作流程，取自演示文稿第 8 页](assets/01-agent-workflow.png)

主控 Agent 通过 Skill、MCP 调用 KetupaMK Runtime，由 CIR 与固定工作流连接原生 EDA。Ketupa-EDA-Lite-1.5b 提供领域咨询，工程文件、工具输出和实际运行记录用于核对结论。

第 8 页还展示七类领域专家、Agent Hub、Web 和版本管理的组织方式，以及 LSF、SSH 等执行入口。本页的量化成果对应上述具体案例。[查看架构与各层职责](ARCHITECTURE.md)。

## 真实运行过程

![根据逐通道完成时间和 elapsed 重建的实际执行时间线](assets/02-parallel-runtime.png)

两个图分别对应封装和 SLT PCB 的 20 通道建模。每条横线代表一个实际任务，显示 2 并发下的持续补位过程。图表由日志数值重建，不含预处理与最终合并。

| 原始记录节选 | 可核对内容 |
|---|---|
| [封装 progress.log 节选](logs/pkg-progress.excerpt.log) | 资源分配、20 个任务的启动与完成、端口数、Mode 0、总耗时 |
| [SLT PCB progress.log 节选](logs/slt-pcb-progress.excerpt.log) | 内存限制、2 worker 分配、20 通道完成情况与合并耗时 |
| [封装状态日志](logs/pkg-summary.log) / [PCB 状态日志](logs/slt-pcb-summary.log) | STARTING、SUCCEEDED 与退出码 |
| [封装逐通道数据](logs/pkg-channel-times.csv) / [PCB 逐通道数据](logs/slt-pcb-channel-times.csv) | 完成时间、elapsed，以及据此重建的任务起点 |

日志节选保留选中行原文与源文件行号，省略私有工程内容。[读取运行结果与统计口径](RUN_RESULTS.md)。

## 代表性效果

### 封装与 PCB 通道模型

![封装通道三维结构](assets/report-images/images_pkg/06_3d_all_layers.png)

![PCB 通道三维结构](assets/report-images/images_pcb/06_3d_all_layers.png)

恢复多层布线、BGA/C4、端口及工程设置的原始截图，仅局部遮盖敏感标识。[工程图集](GALLERY.md)还展示 Agent 建模过程、独立 LSF 求解资源记录与领域模型接入界面。

### 写方向眼图

![LPDDR5 写方向眼图，DRAM die 端，WCK 触发](assets/03-lpddr-write-eye.png)

7500 Mb/s、600 UI 条件下，在 DRAM die 端检查 DQ/DM，黄框为眼宽测量窗口。

### 读方向叠加眼图

![LPDDR5 读方向叠加眼图，PHY pad 端，RDQS 差分触发](assets/04-lpddr-read-eye.png)

在 PHY pad 端采用 RDQS 差分触发，批量生成各信号眼图和眼宽统计，支持多方案对比。

### PCIe Slot 结构展示

![PCIe Slot 连接器内部端子结构](assets/05-slot-contact-structure.jpg)

该图用于展示连接器结构及系统级建模场景，独立于上面的 LPDDR 建模与时域结果。

## 完整材料

| 文档 | 内容 |
|---|---|
| [工程图集](GALLERY.md) | 原始建模、Agent 执行、资源记录及模型接入截图，敏感信息局部遮盖 |
| [架构说明](ARCHITECTURE.md) | 第 8 页架构、Agent、领域模型、工作流与 EDA 的职责 |
| [参考提示词](PROMPTS.md) | 输入检查、20 通道建模、时域仿真、集群调度与报告整理 |
| [运行结果](RUN_RESULTS.md) | 资源、阶段时间、效率与证据对应关系 |
| [封装详细报告](reports/REPORT_LPDDR_PKG.md) | 输入、建模步骤、端口、并行、合并及日志 |
| [SLT PCB 详细报告](reports/REPORT_SLT_PCB.md) | PCB 通道提取及独立 LPDDR5 时域示例 |
| [脱敏与使用说明](PUBLICATION.md) | 图片、日志、数据范围与材料来源 |

KetupaMK 为个人自研项目。本案例不代表任何雇主或客户。当前仓库提供公开发行、文档及历史基础项目，现行核心源码单独维护。

</details>
