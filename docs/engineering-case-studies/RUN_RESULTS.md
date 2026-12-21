# 运行过程、资源与结果

<details name="readme-language">
<summary><strong>English</strong></summary>

## Resources and results

Both modeling batches ran on an 8-core Core Ultra 7 258V laptop with 30.8 GB detected RAM. Each modeling worker was configured for 3 cores and 6 GB, with two concurrent workers. Package and PCB runs saw 18.1 GB and 17.2 GB available at startup. The PCB log identifies memory as its limiting resource.

Each batch completed 20 channel models with no failures. End-to-end times were 2 h 36 min 17 s for package modeling and 1 h 56 min 56 s for SLT PCB modeling. Modeling-phase speed ratios of accumulated job durations to wall time were 1.99 and 2.00. These are not separately measured serial baselines.

A separate 7500 Mb/s, 600 UI HSPICE example generated 8 netlists in about 1 s, ran four cases concurrently and completed in about 1 h 22 min, producing 36 eye images and 8 eye-width summaries. The two technical reports refer to this same example once.

The estimated manual baseline is 20–30 min per channel. The 71–81% PCB cycle reduction compares measured modeling runtime to that estimate and excludes input preparation, review and solving. No achieved outsourcing savings or full-product schedule gains are claimed.

[Package log excerpt](logs/pkg-progress.excerpt.log) · [PCB log excerpt](logs/slt-pcb-progress.excerpt.log) · [Case overview](README.md)

</details>

<details name="readme-language" open>
<summary><strong>简体中文</strong></summary>

[案例首页](README.md) · [封装详细报告](reports/REPORT_LPDDR_PKG.md) · [SLT PCB 详细报告](reports/REPORT_SLT_PCB.md)

本页汇总两批 LPDDR 建模和一组独立时域仿真的实际记录。建模的资源与完成情况附有原始日志节选，时域数据依据技术报告第 9 节。

## 计算资源

| 项目 | 封装建模 | SLT PCB 建模 |
|---|---|---|
| 主机 | ThinkPad X1 Carbon 笔记本 | 同一笔记本 |
| CPU | Core Ultra 7 258V，8 核 / 8 线程 | 同左 |
| 识别内存 | 30.8 GB | 30.8 GB |
| 启动时可用内存 | 18.1 GB | 17.2 GB |
| 系统预留 | 1 核、3.1 GB | 1 核、3.1 GB |
| 实际建模并发 | 2 worker | 2 worker |
| 每 worker 的配置 | 3 核、6 GB | 3 核、6 GB |
| 调度记录 | 配置限制为 2 并发 | 日志标明受内存限制 |
| GPU | 日志未检测到 GPU，任务未使用 GPU 求解 | 同左 |
| 工具与模式 | AEDT 2026 R1 / HFSS 3D Layout，Mode 0 | 同左 |

这里的每 worker 配置为调度分配，不能据此推定 CPU 持续满载或内存峰值。HSPICE 示例采用本机 4 并发，原报告未给出每任务 CPU 与内存配置。

## 两批建模的执行步骤

| 阶段 | 自动化工作 | 交付依据 |
|---|---|---|
| 输入准备与检查 | 选择实际版图、XML 叠层和网络数据，核对通道及端点 | 输入记录、工程配置 |
| 预处理 | 导入工程、应用叠层、清点网络和端点 | 工作流日志、保存的基础工程 |
| 通道建模 | 裁剪、端点模型、端口、阻抗、重排、AirBox、Setup 与 Sweep | 20 个独立工程及逐通道日志 |
| 资源调度 | 2 个 worker 持续补位，独立进程与 AEDT 端口 | 启动、完成及资源分配记录 |
| 合并与归档 | 合并分片与总工程，登记产物 | 合并日志、产物清单、重放脚本 |

| 耗时 | 封装建模 | SLT PCB 建模 |
|---|---|---|
| 单通道平均 | 15 分 10 秒 | 11 分 27 秒 |
| 单通道范围 | 13 分 45 秒–16 分 | 8 分 24 秒–13 分 58 秒 |
| 通道作业耗时累计 | 5 小时 03 分 17 秒 | 3 小时 49 分 03 秒 |
| 并行建模阶段墙钟 | 2 小时 32 分 28 秒 | 1 小时 54 分 46 秒 |
| 合并阶段 | 2 分 25.6 秒 | 53.3 秒 |
| 总耗时 | 2 小时 36 分 17 秒 | 1 小时 56 分 56 秒 |
| 作业累计 / 并行墙钟 | 1.99 倍 | 2.00 倍 |
| 完成 / 失败 | 20 / 0 | 20 / 0 |

作业耗时累计是各通道 elapsed 的和，用于分析并行效果，没有另行进行相同任务的串行对照实验。总耗时采用进度日志的 `Script total elapsed time`，状态日志的 STARTING 时间属于状态记录口径。

![逐通道建模时间线](assets/02-parallel-runtime.png)

图中任务起点由日志完成时间减去 elapsed 重建，CSV 已保留这三个字段。[封装数据](logs/pkg-channel-times.csv) · [PCB 数据](logs/slt-pcb-channel-times.csv)。

## 独立 LPDDR5 时域仿真

| 项目 | 记录 |
|---|---|
| 速率与长度 | 7500 Mb/s，600 UI |
| 场景 | 4 个 PCB 走线方案，各运行读和写 |
| 工况 | 8 个 HSPICE 网表 |
| 网表生成 | 11:44:21–11:44:22，约 1 秒 |
| 写方向 | 4 并发，单任务 2465–2502 秒 |
| 读方向 | 4 并发，单任务 2286–2302 秒 |
| 仿真墙钟 | 11:45:26–13:07:32，约 1 小时 22 分 |
| 任务耗时累计 | 约 5 小时 19 分 |
| 完成检查 | 8 个退出码均为 0，`.lis` 含 `job concluded`，`.tr0` 非空 |
| 输出 | 波形约 191 MB，36 张眼图，8 份眼宽统计 |

流程包括 Touchstone 端口检查、BBS 转换、模块化网表生成、HSPICE 运行、WaveView 眼图与统计。生成与后处理为秒级，主要耗时集中于原生电路仿真。

两份技术报告的第 9 节引用同一组时域示例，按 8 个工况计数。该组结果用于流程验证与相对比较，DRAM 封装及 IBIS 规格对应关系、读方向 Vref 仍需结合器件规格确认。

## 如何理解效率收益

| 比较 | 结论 | 口径 |
|---|---|---|
| 手工经验基线 | 20–30 分钟 / 通道，即 6.7–10 小时 / 20 通道 | 经验估算 |
| SLT PCB 自动建模 | 实测 1 小时 56 分 56 秒，相对基线周期缩短约 71%–81% | 只比较建模运行阶段 |
| 封装自动建模 | 实测 2 小时 36 分 17 秒，约为基线交付效率的 2.6–3.8 倍 | 同一经验基线 |
| 20 worker 的服务器扩展 | 原报告提供基于每任务耗时的估算 | 未在本案例实测，不计入实绩 |

没有外包报价、人工工时记录和项目里程碑对照，因此不将这些时间差折算为已节省费用或产品提前交付时间。

## 证据与状态

| 要核对的内容 | 文件 |
|---|---|
| 资源、通道执行、Mode 0 与总耗时 | [封装进度节选](logs/pkg-progress.excerpt.log)、[PCB 进度节选](logs/slt-pcb-progress.excerpt.log) |
| 任务最终状态与退出码 | [封装状态](logs/pkg-summary.log)、[PCB 状态](logs/slt-pcb-summary.log) |
| 逐通道时间 | [封装 CSV](logs/pkg-channel-times.csv)、[PCB CSV](logs/slt-pcb-channel-times.csv) |
| 汇总数字 | [建模测量数据](logs/measurements.json) |
| 过程、模型设置、告警、产物与时域示例 | 两份详细技术报告 |

两批建模均为 Mode 0，没有在该批生成 Touchstone，物理验收状态保留为 UNVERIFIED。独立的 HSPICE 示例完成原生仿真，未作器件级签核结论。

</details>
