# PCB_SLT LPDDR PCB 模型自动提取与 DDR 通道仿真报告

<details name="readme-language">
<summary><strong>English</strong></summary>

## SLT PCB modeling evidence

This report preserves the anonymized SLT PCB process, settings and execution statistics. The batch completed 20 LPDDR channel models, 740 nets and 1,480 ports with two workers in 1 h 56 min 56 s, with zero failed channels. It used Mode 0 and did not run HFSS solving.

Section 9 reuses the same separate 8-case HSPICE example cited by the package report. It is not a solved result for this SLT board. Original screenshots are restored with localized permanent pixel masks over sensitive fields. The detailed source-language report follows below.

[Case overview](../README.md) · [Progress log excerpt](../logs/slt-pcb-progress.excerpt.log)

</details>

<details name="readme-language" open>
<summary><strong>简体中文</strong></summary>

> **公开脱敏版**　用于展示自动化效果与运行统计。工程名称、输入文件标识及本地路径已匿名化，原始截图已恢复，仅对项目、公司、路径等敏感信息作局部像素遮盖。SLT 名称保留。数值、耗时和验收范围沿用原报告。

| 项目 | 内容 |
|---|---|
| Run ID | `PCB_SLT_20261127_150523` |
| 工作流 | KetupaMK `lpddr-pcb`（Variant: `reference_case`） |
| 运行日期 | 2026-11-27 15:05:36 → 17:02:32（UTC+8） |
| 运行结果 | **SUCCEEDED**（exit code 0；20/20 通道成功，0 失败） |
| 总耗时 | **1 h 56 min 56 s**（全自动，无人工干预） |
| 执行模式 | **Mode 0：仅建模，未执行 HFSS 求解**（详见第 7 节） |
| 求解器平台 | Ansys Electronics Desktop 2026.1.0 / HFSS 3D Layout（批处理，无 GUI） |
| DDR 通道仿真 | 见第 9 节：S 参数 → BBS → HSPICE 批量网表 → 仿真 → WaveView 眼图（示例数据来自另一块 PCB，见 9.3 节说明） |

---

## 0. AI 自动化与手工建模对比

### 0.1 概述

本节对比同一建模任务在两种方式下的工作量与耗时。任务为：为 SLT 测试板的 20 个 LPDDR 通道分别搭建 HFSS 3D Layout 模型，每个通道 37 个网络、74 个端口。

- **手工建模**：耗时为有经验的仿真工程师给出的经验估算，每个通道 20–30 min。
- **AI 自动化**：耗时取自本次运行日志（实测）。服务器满并行的数据是按实测单通道耗时推算的估算值。
- 本次运行为 Mode 0，对比**仅包含模型搭建**，不包含 HFSS 求解时间。

### 0.2 工作量与耗时对比

| 对比项 | 手工建模 | AI 自动化 | 数据来源 |
|---|---|---|---|
| 单通道操作内容 | 导入叠层、裁剪（cutout）、设置焊球模型、创建并命名 74 个端口、端口重排、设置端口阻抗、AirBox、Setup、Sweep | 同左，由工作流模块自动执行（见 3.3 节） | — |
| 单通道耗时 | 20–30 min，全程需要人工操作 | 平均 11 min 27 s（8 min 24 s – 13 min 58 s），机器执行，无需人工操作 | 手工：经验估算；AI：实测 |
| 20 个通道总耗时 | 400–600 min（约 6.7–10 h），按 1 人串行计 | 117 min（1 h 56 min 56 s），本机 2 并发 | 手工：估算；AI：实测 |
| 20 个通道总耗时（满并行） | — | 约 16 min（建模约 14 min，取最慢通道 + 预处理约 1.3 min + 合并约 0.9 min），20 并发 | 估算，前提见下文 |
| 人工投入 | 全部操作时间 | 准备输入、下达指令、审核结果 | — |
| 覆盖范围 | 取决于可投入的人工工时 | 本次 20 个通道全部完成：740 个网络、1480 个端口 | AI：实测 |
| 一致性 | 1480 个端口的命名、排序、阻抗需逐项手工输入和复核 | 按同一规则生成：命名规则相同，顺序统一为 DQ-DMI-RDQS-WCK-CA-CS-CK，阻抗统一 45 Ω | AI：日志与工程核对 |
| 可追溯 / 可复现 | 依赖操作记录 | 输入文件 SHA-256、完整日志、参数化重放脚本 `full_workflow_replay.sh` | AI：交付记录 |
| 故障隔离 | — | 每个通道独立进程、独立 AEDT 端口；本次 20 个通道 0 失败 | AI：实测 |

**20 个通道总耗时（墙钟时间）对比**：

| 场景 | 耗时 | 与手工耗时之比 | 性质 |
|---|---|---|---|
| 手工，1 名工程师串行 | 400–600 min | 1× | 估算 |
| AI，本机 2 并发 | 117 min | 3.4–5.1× | 实测 |
| AI，20 并发 | 约 16 min | 约 25–37× | 估算 |

**说明与限制**：

1. 每个通道的机器耗时（约 11.5 min）与手工耗时（20–30 min）处于同一量级。AI 方式的收益主要来自**无需人工操作**和**多通道并行**，而不是单通道明显更快。
2. 手工估算未计入休息、上下文切换和复核时间。AI 耗时未计入输入准备（网络表 Excel、摆放表、叠层 XML）和结果审核时间。
3. 20 并发的估算以本次配置（每个 worker 3 核 / 6 GB）为前提，需要约 60 个 CPU 核、120 GB 内存和 20 个可同时使用的 AEDT 许可证，并假设资源充足时单通道耗时不变。满并行时建模阶段由最慢的通道决定（本次最长 13 min 58 s）。这一点尚未在服务器上实测。
4. 本次运行期间（约 15:05–15:18），本机另有 AEDT 交互会话在运行，对最初几个通道的耗时可能有轻微影响。

### 0.3 系统组成

AI 自动化由以下部分组成。工程师通过自然语言与 AI Agent 交互，由 Agent 调用相应的 Skill 和工具完成建模：

```
 工程师（自然语言描述任务）
        │
        ▼
 AI Agent（Claude Code）：理解需求、编排流程、核验结果、整理报告
   ├─ Skill：ketupamk、h3dl-agent      工作流知识（CIR 配置、网络分类、DDR 验收、HFSS 3D Layout 作业）
   ├─ Sub-agent：ketupamk              处理 KetupaMK 建模任务
   ├─ MCP 工具：modeling_prepare、deck_check、deck_execute、deck_status 等
   │                                   预处理清点 → 配置检查 → 执行 → 状态跟踪
   └─ LLM 参谋：Ketupa-EDA-Lite-1.5b    EDA 领域模型，针对具体疑点提供建议
        │
        ▼  CIR 配置（main.cir）
 KetupaMK 运行时 → 资源调度 → Ansys AEDT 2026 R1（HFSS 3D Layout），多 worker 并行
        │
        ▼
 20 个通道模型、合并总工程、日志、校验记录、重放脚本
```

| 组成 | 作用 | 备注 |
|---|---|---|
| 自然语言交互 | 用中文描述任务，不需要编写脚本或手动操作 GUI | 本报告的数据整理和 AEDT 截图由 AI Agent 根据运行日志和交付工程完成 |
| AI Agent | 规划步骤、调用工具、读取日志和工程、核对数据并给出结论 | 例：整理本报告时，从 AEDT 对话框读取并核对了焊球参数、扫频设置和 20 层叠层 |
| 领域 LLM 参谋 | `Ketupa-EDA-Lite-1.5b`，模型文件部署在本机（约 2.9 GB），用于含糊问题的专业咨询 | 建议须经实际文件、软件语法和工具结果核验后才采用，不能单独作为执行或验收依据；本次运行日志中没有参谋模型的调用记录 |
| Skill / MCP 工具 | `ketupamk`、`h3dl-agent` 两个 Skill，以及 KetupaMK MCP 工具集，把建模流程固化为可复用的步骤 | — |
| 资源自适应并行 | 探测主机 CPU 和内存，确定并发数、每个 worker 的核数和内存，并为每个 worker 分配独立的 AEDT 端口 | 本次配置上限为 `MAX_WORKERS=3`，按可用内存实际只运行 2 个 |

### 0.4 本机硬件资源

本次运行使用的主机配置（从系统信息和运行日志读取）：

| 项目 | 配置 |
|---|---|
| 机型 | Lenovo ThinkPad X1 Carbon Gen 13（笔记本） |
| CPU | Intel Core Ultra 7 258V，8 核 / 8 线程 |
| GPU | Intel 集成显卡（Lunar Lake）。运行日志显示 `GPU: not detected`，本次 HFSS 未使用 GPU |
| NPU | Intel Lunar Lake NPU（本次未使用） |
| 内存 | 30.8 GB（系统识别容量）；运行开始时可用 17.2 GB |
| 存储 | NVMe SSD，系统分区 915 GB |
| 操作系统 | Ubuntu 24.04.5 LTS，Linux 6.17 |
| EDA 软件 | Ansys Electronics Desktop 2026 R1 |
| 本次资源分配 | 为系统预留 1 核 + 3.1 GB；2 个 HFSS worker，每个 3 核 / 6 GB（受可用内存限制） |

在上述笔记本配置下，2 并发完成 20 个通道的建模用时 1 h 57 min。在核数、内存和许可证更充足的服务器上，可以通过提高并行数缩短总耗时（估算见 0.2 节）。

---

## 1. 结论摘要

- 从一个 PCB 版图（`.brd`）、一份网络表 Excel、一份器件摆放表和一个叠层 XML 出发，**全自动生成了 20 个 LPDDR 通道级 HFSS 3D Layout 仿真模型**，共 **740 个信号网络、1480 个端口**，并合并为一个总工程 `Ketupa_PCB_SLT_lpddr_pcb_ALL_CHANNELS.aedt`。
- 每个通道模型自动完成：切割（cutout）→ 端点焊球模型 → 端口 → 端口阻抗 → 端口重排 → AirBox → 求解设置 → 导出配置 → 保存。
- 2 个 worker 并行运行，单通道平均约 **11 min 27 s**。串行累计 3 h 49 min 的工作在 **1 h 55 min** 墙钟时间内完成，**并行加速比 2.00×**（理论上限 2×）。
- 20 个通道全部一次完成（8 min 24 s ~ 13 min 58 s），过程中没有失败或重试。

---

## 2. 输入

| 类型 | 文件 | 说明 |
|---|---|---|
| PCB 版图 | `SLT 测试板 .brd`（原文件名已脱敏） | SHA-256 `已保留于私有运行记录`，导入为 AEDT 设计（设计名已脱敏） |
| 网络表 | `NetListReport_<已脱敏>_LPDDR.xlsx` | 工作表 `All`，前缀 `ALL`，741 行 → 740 个网络 |
| 器件摆放表 | `Placement_<已脱敏>_LPDDR.xlsx` | 提供各器件所在面（TOP / BOTTOM） |
| 叠层 | 20 层 PCB 叠层 XML（文件名已脱敏） | 以 XML 方式应用到版图 |

**网络划分**：10 组（M0–M9）× 2 通道（CHA / CHB）× CHIP_1 = **20 个通道模型**，每个 37 个网络。

| 信号类别 | 网络 | 数量 |
|---|---|---|
| DQ | DQ_0–DQ_15 | 16 |
| DMI | DMI_0–DMI_1 | 2 |
| RDQS（差分） | RDQS_DP/DN_0、RDQS_DP/DN_1 | 4 |
| WCK（差分） | WCK_DP/DN_0、WCK_DP/DN_1 | 4 |
| CA | CA_0–CA_6 | 7 |
| CS | CS_N_0、CS_N_1 | 2 |
| CK（差分） | CK_DP/DN | 2 |
| **合计** | | **37** |

**端点器件**：

| 列 | RefDes | 角色 | 端点模型 |
|---|---|---|---|
| B 列 | `U77`（TOP） | SoC 封装（`SOC_PKG_BGA`，Flip chip，Chip down） | BGA 焊球：Spheroid，直径 400 µm / 中径 500 µm / 高 380 µm，材料 solder |
| C 列 | `U100`–`U109`（TOP / BOTTOM） | LPDDR5 颗粒（`LPDDR5_X32_BGA315`） | BGA 焊球：Spheroid，直径 300 µm / 中径 450 µm / 高 250 µm，材料 solder |

- 每组 M 对应一颗 LPDDR5：M0 → U100，M1 → U101，……，M9 → U109；每颗颗粒的 CHA / CHB 各生成一个模型。
- 颗粒所在面（来自摆放表）：U100、U104、U105、U109 在 BOTTOM，U101、U102、U103、U106、U107、U108 在 TOP。
- 以上焊球参数从交付的 AEDT 工程中读取，以 M0 通道（U77 / U100）为例（截图见第 5 节）。

---

## 3. 流程与步骤（基于 log）

### 3.1 总体流程

```
 输入(.brd + 网络表 Excel + 摆放表 + Stackup XML)
        │
 [1] 预处理：导入 AEDT 工程 → 应用叠层 → 校验 740 个网络 → 识别 11 个端点器件     ~1.2 min
        │
 [2] 并行通道建模：20 个独立 worker 工程，2 并发                                 1 h 55 min
        │   每个 worker: 打开工程 → 建模配置 → 保存 checkpoint → 导出配置 → 保存交付
        │
 [3] 并行合并（fan-in）：3 个分片（7 / 7 / 6 个设计）→ 最终合并为 20 设计总工程   54 s
        │
 [4] 交付归档：97 个产物登记，含 SHA-256 校验 + 可重放脚本
```

### 3.2 时间线

| 阶段 | 开始 | 结束 | 耗时 | 占比 |
|---|---|---|---|---|
| 启动 & 输入选择 | 15:05:36 | 15:05:42 | 6 s | 0.1 % |
| [1] 预处理（AEDT 批处理：导入/叠层/网络校验） | 15:05:42 | 15:06:52 | 1 min 10 s | 1.0 % |
| [2] 并行通道建模（20 个模型） | 15:06:52 | 17:01:38 | 1 h 54 min 46 s | 98.1 % |
| [3] 合并总工程 | 17:01:38 | 17:02:32 | 54 s | 0.8 % |
| **合计** | 15:05:36 | 17:02:32 | **1 h 56 min 56 s** | 100 % |

### 3.3 单个 worker 内部步骤

每个通道 worker 都执行同一套模块链（日志中的 `[stage]`）：

| # | 步骤 | 模块 | 说明 / 本次结果 |
|---|---|---|---|
| 1 | 打开工程 | — | 平均 14.0 s（13.1 ~ 15.1 s） |
| 2 | 切割 | `vbsmodule.cutout` | Hull 外形，外扩 3.5 mm，参考网络 **GND**，37 个信号网络 |
| 3 | 端点模型 | `ddr.role_solder_ball` | U77 = TOP SoC BGA 焊球，U100–U109 = LPDDR5 BGA 焊球（按摆放表自动区分 TOP / BOTTOM） |
| 4 | 端口 | `vbsmodule.port` | 2 个 RefDes × 37 网络 = **74 个端口** |
| 5 | 端口阻抗 | `vbsmodule.port_impedance` | 74 个端口统一设为 **45 Ω** |
| 6 | 端口重排 | `vbsmodule.port_reorder` | 端点 A 37 个 + 端点 B 37 个；顺序 DQ-DMI-RDQS-WCK-CA-CS-CK |
| 7 | AirBox | `vbsmodule.airbox` | 使用模板参数 |
| 8 | 求解设置 | `vbsmodule.setup` | `LPDDR_Setup1:Sweep1`，每个 worker 3 个 HFSS 核（参数见第 4 节） |
| — | 小计：建模配置 `configure_model` | | 平均 **667 s（11 min 07 s）**，约占 worker 时间的 97 % |
| 9 | 保存 checkpoint | — | ≈ 0.3 s |
| 10 | S 参数自动导出配置 | `vbsmodule.automatic_s_parameter_export` | < 0.1 s |
| 11 | 保存交付工程 | — | ≈ 0.1 s |
| 12 | 仿真 | `aedt.resource_scheduled_simulation` | **跳过**（`KETUPA_SELECTED_MODE = 0`） |

---

## 4. 模型说明

### 4.1 交付的模型

| 模型 | 数量 | 大小 | 路径 |
|---|---|---|---|
| 单通道模型 | 20 | 每个约 2.0–2.6 MB，合计 47 MB | `h3d_projects/parallel_workers/M{0..9}_CH{A,B}_CHIP1/*.aedt` |
| 全通道合并工程 | 1（包含 20 个设计） | `.aedt` 6.1 MB + `.aedb` 24.5 MB | `h3d_projects/Ketupa_PCB_SLT_lpddr_pcb_ALL_CHANNELS.aedt` |

命名规则：`Ketupa_PCB_SLT_lpddr_pcb_M<组>_CH<A|B>_CHIP1`

### 4.2 每个模型的求解设置（从交付的 AEDT 工程读取）

| 参数 | 值 |
|---|---|
| Setup / Sweep | `LPDDR_Setup1` / `Sweep1` |
| 求解器 | HFSS（3D Layout），Auto Solver（MUMPS），1 阶基函数 |
| 自适应频率 | 3.75 GHz（Single） |
| 最大 pass 数 / 收敛标准 | 20 / Maximum Delta S = 0.02 |
| 每 pass 网格加密比例 | 15 % |
| 扫频 | 插值扫频（Interpolating），**Linear Step 1 Hz – 20 GHz，步长 50 MHz**（400 点） |
| 插值误差 / 最多求解点数 | 0.5 %（S 绝对误差 0.005）/ 250 |
| 叠层 | 20 层：TOP、ART02、GND03、ART04、GND05、PWR06、GND07、PWR08、GND09、PWR10、PWR11、GND12、PWR13、GND14、PWR15、GND16、ART17、GND18、ART19、BOTTOM |
| 无源性 / 因果性 | 强制无源（容差 1e-4）/ 因果材料开启 |
| 过孔建模 | 6 边形，铜 |
| 端口参考阻抗 | 45 Ω |
| 每个 worker 的 CPU 核数 | 3 |

### 4.3 合并工程校验

- 合并工程中包含 20 个设计（M0–M9 × CHA/CHB），与 20 个通道一一对应（截图见 5.1 节）。
- 交付记录 `records/status.json` 共登记 **97 个产物**；`records/artifacts.json` 中每个工程都绑定源版图的 SHA-256，可以追溯。

---

## 5. 模型与设置展示

本节恢复原始工程截图，仅局部遮盖敏感标识，保留建模细节与求解设置。第 9 节眼图效果保持原样。

以下原始截图来自本次交付的 AEDT 工程（Ansys Electronics Desktop 2026 R1 / HFSS 3D Layout），以通道 **M0_CHA_CHIP1**（U77 ↔ U100）为例；其余 19 个通道的结构和设置相同。图片位于 `images_pcb/`。截图仅打开工程查看，未执行任何仿真。

### 5.1 工程总览：20 个通道工程

**单独的 20 个通道工程目录**（`h3d_projects/parallel_workers/`，每个通道一个独立文件夹，内含 `.aedt` + `.aedb`）：

![20 个通道工程目录树](../assets/report-images/images_pcb/04_workers_20_projects_tree.png)

![AEDT 中浏览 parallel_workers 目录](../assets/report-images/images_pcb/03_workers_folder.png)

**合并总工程**：`ALL_CHANNELS.aedt` 中包含全部 20 个设计（M0–M9 × CHA/CHB）。

![合并总工程中的 20 个设计](../assets/report-images/images_pcb/02_merged_project_20_designs.png)

**单通道工程界面**：项目树（Excitations / Analysis / Setup / Sweep）+ 切割后的版图。

![AEDT 单通道工程总览](../assets/report-images/images_pcb/01_aedt_overview.png)

### 5.2 版图与 3D 结构

**切割后的通道版图（Top 视图，全部 20 层可见）**：左侧为 SoC BGA（U77），右侧为 LPDDR5 BGA（U100），中间是 37 个 LPDDR 信号的走线。

![切割后版图 Top 视图](../assets/report-images/images_pcb/05_layout_top_routing.png)

**3D 视图（全部层，Z 方向放大 2 倍便于观察）**：

![3D 全层视图](../assets/report-images/images_pcb/06_3d_all_layers.png)

**SoC BGA 焊球与过孔局部放大**：

![BGA 焊球 3D 局部](../assets/report-images/images_pcb/07_3d_bga_closeup.png)

**叠层**：20 层（TOP、ART02 … ART19、BOTTOM）。

![叠层面板](../assets/report-images/images_pcb/08_layer_stackup.png)

### 5.3 端点模型：SoC BGA 与 LPDDR5 BGA 焊球

| SoC BGA 焊球（U77） | LPDDR5 BGA 焊球（U100） |
|---|---|
| Flip chip / Chip down，Spheroid，直径 400 µm，中径 500 µm，高 380 µm，solder | Flip chip / Chip up，Spheroid，直径 300 µm，中径 450 µm，高 250 µm，solder |
| ![SoC BGA solder ball](../assets/report-images/images_pcb/09_bga_solder_ball_U77_soc.png) | ![LPDDR5 BGA solder ball](../assets/report-images/images_pcb/10_bga_solder_ball_U100_lpddr.png) |

### 5.4 端口

每个通道 74 个端口（37 个网络 × 2 个端点），命名规则为 `<组>_<通道>_<信号>_<RefDes>_<Pin>_<CH>`，例如 `M0_CHA_DQ_0_U77_BV105_CHA`，端口阻抗统一 45 Ω。

![74 个端口列表](../assets/report-images/images_pcb/11_ports_74.png)

### 5.5 求解设置与扫频

| 自适应设置 `LPDDR_Setup1` | 扫频 `Sweep1` |
|---|---|
| 3.75 GHz，最大 20 pass，ΔS = 0.02 | Interpolating，Linear Step 1 Hz – 20 GHz，步长 50 MHz（400 点） |
| ![Setup](../assets/report-images/images_pcb/12_setup_adaptive.png) | ![Sweep](../assets/report-images/images_pcb/13_sweep_1Hz_20GHz.png) |

插值设置：最多 250 个求解点，误差容限 0.5 %。

![Sweep 插值设置](../assets/report-images/images_pcb/14_sweep_interpolation.png)

---

## 6. 并行与资源调度

### 6.1 主机与资源分配（log 中的 `Host resource allocation`）

| 项目 | 值 |
|---|---|
| 主机 | ThinkPad X1 Carbon（笔记本），Linux 6.17 |
| CPU | Intel Core Ultra 7 258V，8 核 |
| 内存 | 30.8 GB（启动时可用 17.2 GB） |
| GPU | 未检测到 |
| 系统预留 | 1 核 + 3.1 GB |
| **建模并发** | **2 个 worker**，每个 3 核 / 6.0 GB |
| 合并并发 | 3 个 worker，每个 2 核 / 4.0 GB |
| 并发受限于 | `memory`（配置上限 `MAX_WORKERS=3`，可用内存只够运行 2 个） |
| AEDT 端口 | 基础 57051；worker 57061–57251；合并 57261/57271/57281/57291（互相隔离，互不冲突） |

调度策略：20 个任务排队，**有空闲槽位时才复制该任务的独立工程**，避免一次性复制 20 份工程占用磁盘和内存。一个 worker 完成后，立即启动下一个任务。

### 6.2 各通道执行明细

| #      | 通道         | 开始           | 结束           | 总耗时                               | 建模配置       |
| ------ | ---------- | ------------ | ------------ | --------------------------------- | ---------- |
| 1      | A\|M0      | 15:06:52     | 15:20:21     | 13m28s                            | 787.7 s    |
| 2      | B\|M0      | 15:06:52     | 15:16:47     | 9m54s                             | 573.0 s    |
| 3      | A\|M1      | 15:16:46     | 15:29:39     | 12m52s                            | 751.6 s    |
| 4      | B\|M1      | 15:20:20     | 15:34:19     | 13m58s                            | 818.0 s    |
| 5      | A\|M2      | 15:29:38     | 15:42:13     | 12m34s                            | 734.0 s    |
| 6      | B\|M2      | 15:34:18     | 15:46:19     | 12m00s                            | 699.7 s    |
| 7      | A\|M3      | 15:42:13     | 15:55:00     | 12m46s                            | 746.2 s    |
| 8      | B\|M3      | 15:46:19     | 15:56:34     | 10m14s                            | 593.1 s    |
| 9      | A\|M4      | 15:54:59     | 16:08:12     | 13m12s                            | 772.5 s    |
| 10     | B\|M4      | 15:56:33     | 16:07:56     | 11m22s                            | 661.9 s    |
| 11     | A\|M5      | 16:07:55     | 16:19:15     | 11m19s                            | 658.3 s    |
| 12     | B\|M5      | 16:08:11     | 16:18:00     | 9m48s                             | 567.3 s    |
| 13     | A\|M6      | 16:18:00     | 16:30:13     | 12m12s                            | 712.7 s    |
| 14     | B\|M6      | 16:19:15     | 16:32:22     | 13m06s                            | 765.4 s    |
| 15     | A\|M7      | 16:30:12     | 16:38:37     | 8m24s                             | 484.0 s    |
| 16     | B\|M7      | 16:32:21     | 16:41:55     | 9m33s                             | 552.7 s    |
| 17     | A\|M8      | 16:38:36     | 16:49:23     | 10m46s                            | 626.9 s    |
| 18     | B\|M8      | 16:41:54     | 16:51:04     | 9m09s                             | 530.2 s    |
| 19     | A\|M9      | 16:49:22     | 17:01:10     | 11m47s                            | 686.2 s    |
| 20     | B\|M9      | 16:51:03     | 17:01:38     | 10m34s                            | 613.4 s    |
| **合计** | **20 个通道** | **15:06:52** | **17:01:38** | **串行累计 3h49m03s / 实际墙钟 1h54m46s** | 平均 666.7 s |

**总时间估算**：每次同时并行 **2 个任务**，因此

```
总时间 ≈ 单通道平均时间 × 通道数 ÷ 并行数
       ≈ 11.5 min × 20 ÷ 2
       = 115 min ≈ 1.9 小时
```

实测并行阶段为 **114.8 min（1 h 54 min 46 s）**，和估算一致（单通道实际平均 11 min 27 s）。按这个公式，提高并行数可以等比例缩短总时间。

**服务器资源充足、并行开满时**：20 个通道一次全部并行，建模阶段只需要一轮，时间由最慢的通道决定：

```
总时间 ≈ 最慢单通道时间 ≈ 14 min（平均 11.5 min）
```

也就是说，**整套 20 通道 PCB 模型提取大约 14 分钟就能完成**（加上预处理约 1.2 min 和合并约 1 min，端到端约 16 min）。

| 并行数 | 建模轮数 | 建模阶段时间（估算） |
|---|---|---|
| 2（本次笔记本实测） | 10 | ≈ 115 min（实测 114.8 min） |
| 4 | 5 | ≈ 57 min |
| 10 | 2 | ≈ 23–28 min |
| 20（并行开满） | 1 | **≈ 12–14 min** |

> 前提：按本次每个 worker 3 核 / 6 GB 的配置，20 个 worker 同时运行约需 **60 个 CPU 核、120 GB 内存**，以及 20 个可同时使用的 AEDT 许可证。资源足够时，单通道耗时基本不变。

### 6.3 并行效果

| 指标 | 值 |
|---|---|
| 单通道耗时 平均 / 最短 / 最长 | 11 min 27 s / 8 min 24 s (A\|M7) / 13 min 58 s (B\|M1) |
| 20 个通道串行累计 | 3 h 49 min 03 s |
| 并行阶段墙钟时间 | 1 h 54 min 46 s |
| **加速比 / 并行效率** | **2.00× / 99.8 %**（2 个 worker） |

```
时间    15:07   15:30   15:55   16:18   16:40   17:02
槽位1   [M0-A ][M1-A ][M2-A ][M3-A ][M4-A ][M5-A ][M6-A ][M7-A ][M8-A ][M9-A ]
槽位2   [M0-B ][M1-B ][M2-B ][M3-B ][M4-B ][M5-B ][M6-B ][M7-B ][M8-B ][M9-B ]
        （槽位按任务完成顺序滚动补位；10 轮 × 约 11.5 min）
```

与封装模型相比，PCB 各通道的建模耗时差异更大（8 min 24 s – 13 min 58 s），因为各颗粒的位置、所在面和走线长度不同，裁剪区域的复杂度也不同。

### 6.4 合并阶段（fan-in）

| 步骤 | 开始 | 耗时 | 内容 |
|---|---|---|---|
| 分片 1 | 17:01:43 | 17.5 s | 合并 7 个设计 |
| 分片 2（与分片 1、3 并行） | 17:01:43 | 20.0 s | 合并 7 个设计 |
| 分片 3（与分片 1、2 并行） | 17:01:43 | 18.6 s | 合并 6 个设计 |
| 最终合并 | 17:02:05 | 23.8 s | 3 个分片 → 20 个设计的总工程 |
| **合并合计** | | **53.3 s** | |

---

## 7. 范围说明与后续工作

本次运行的执行模式是 **Mode 0（只建模，不求解）**，因此：

- 日志中每个 worker 都记录了 `Simulation skipped because KETUPA_SELECTED_MODE = 0`。以上所有耗时都是**模型提取 / 建模时间，不包含 HFSS 求解时间**。
- **本次运行没有生成 S 参数（Touchstone）文件，也没有 S11/S21 等曲线报告**。`results/` 里只放本报告和模型截图。
- 物理验收状态为 `UNVERIFIED`。模型几何、端口和设置已就绪，但还没有经过求解结果验证。

建议的下一步：

1. 以求解模式重新运行，或直接打开 `ALL_CHANNELS.aedt` / 单通道工程提交求解，得到 20 组 74 端口的 S 参数。
2. 基于导出的 Touchstone 文件做 DDR 验收：插损、回损、串扰、时延 / skew、无源性和因果性检查。
3. 将 PCB 的 74 端口 S 参数转换为 BBS，与封装模型级联后进入第 9 节的 HSPICE 通道仿真流程。
4. 本机受可用内存限制只能 2 并发。如果换到内存更大的服务器，可以按 `MAX_WORKERS` 提高并行数，进一步缩短墙钟时间。

---

## 8. 运行日志与警告

| 项目 | 结果 |
|---|---|
| 失败 worker | 0 / 20 |
| 错误（ERROR） | 0 |
| 警告 | 34 条，均为导入 `.brd` 时的 `Extracta Translation` 信息：部分非 LPDDR 网络的差分对重复定义，后一次定义被忽略。不涉及本次 740 个 LPDDR 网络，不影响结果 |
| 可重放 | `h3d_projects/recorded_scripts/full_workflow_replay.sh`（记录了全部参数，可原样复现） |

**相关日志文件**：

| 文件 | 内容 |
|---|---|
| `logs/global/progress.log` | 主进度日志（本报告的主要数据来源） |
| `logs/global/workflow.log` / `console.log` | 工作流配置与控制台输出 |
| `logs/global/merge.worker.log`、`logs/global/merge_parts/` | 合并阶段日志 |
| `logs/models/<模型名>/worker.log` | 每个通道 worker 的独立日志 |
| `logs/summary.log` | 起止状态（STARTING → SUCCEEDED） |
| `records/status.json`、`artifacts.json`、`delivery.json` | 运行状态、产物清单（含 SHA-256）、交付记录 |

---

## 9. DDR 通道仿真自动化：S 参数 → BBS → HSPICE → 眼图

第 1–8 节完成的是 **PCB 无源通道建模**。本节介绍下游的 **LPDDR5 通道时域仿真**自动化：把提取得到的 S 参数自动转换为宽带模型（BBS），批量生成 HSPICE 网表并运行仿真，最后调用 WaveView TCL 脚本自动生成读/写眼图和眼宽统计。

> **说明**：本 SLT 测试板本次只完成了建模（Mode 0），还没有 S 参数，因此尚未进入本节流程。9.3–9.4 的示例数据来自另一块 PCB（`PCB-A`）与封装的组合，用于展示流程和耗时构成；SLT 板求解出 74 端口 S 参数后，可以按同一流程处理。

### 9.1 技术路线

```
 ① S 参数（Touchstone .sNp，由 HFSS 提取）
        │  端口注释核对（端口数、顺序、与模板实例一致）→ Ketupa check → Ketupa trans --execute
        ▼
 ② BBS 宽带模型（HSPICE 子电路）            —— PHY 封装 / PCB / MEM 封装，按 M 位置 × 通道配对
        │  DDR Channel Studio：选择模型、IBIS、方向、工况、角点
        ▼
 ③ 批量生成模块化 HSPICE 网表（.sp）         —— 顶层 .sp + lib/{pkg,pcb,phy,mem,mem_pkg,sim}.sp
        │  生成前严格校验：同一 M/通道配对、端口数量与顺序、IBIS 读写类型和 corner
        ▼
 ④ 批量运行 HSPICE（本机多进程并行）         —— 每个网表输出 .lis / .tr0 / console.log
        │  完成判定：退出码 0 且 .lis 含 "job concluded" 且 .tr0 非空
        ▼
 ⑤ WaveView TCL 自动打眼图                   —— 读：PHY pad，RDQS 差分触发；写：DRAM die，WCK 双沿触发
        │
        ▼
 ⑥ 眼图 PNG + 每条 DQ/DM 眼宽 summary + 多版本对比表（Excel）
```

| 步骤 | 实现 | 输入 → 输出 | 自动校验 |
|---|---|---|---|
| ① → ② S 参数转 BBS | `conversion.py` 调用 Ketupa `check` / `trans --execute` | `.sNp` → `*_BBSckt.txt` | 逐个核对 Touchstone 端口注释与模板实例端口顺序；记录数据 SHA-256；转换后校验 PASS 状态、引脚数、子电路名 |
| ③ 批量生成网表 | DDR Channel Studio（Qt 界面 + `backend.py`） | 模型路径 + 配置 → 模块化 `.sp` | 缺失或不匹配直接报错，不生成网表 |
| ④ 批量仿真 | HSPICE（`run_all.py` 多进程调度） | `.sp` → `.tr0` / `.lis` | 退出码、`job concluded`、`.tr0` 大小三项全部满足才算完成 |
| ⑤ 自动打眼图 | WaveView `wv_lp5_wr_eye.tcl` / `wv_lp5_rd_eye.tcl` | `.tr0` → PNG + `.eye_width.summary` | 按 `.tr0` 中实际存在的信号自动识别通道；测不到的信号记为 `NA` |
| ⑥ 结果汇总 | 脚本汇总 | summary → Excel 对比表 | — |

**网表结构**：顶层文件只有 `.include`，各模块分开存放，替换模型时只需改动对应模块：

```
M2_CHA_dqsso_random/
  lpddr5_dqsso_7500Mbps_..._cha_wovddq_min_random.sp   # 顶层，10 行，仅 .include
  lib/
    pkg.sp       # PHY 封装 BBS 引用与实例
    pcb.sp       # PCB BBS 引用与实例（74 端口 + 参考地）
    phy.sp       # PHY IBIS 定义与实例
    mem.sp       # DIE0 / DIE1 IBIS 定义与实例
    mem_pkg.sp   # MEM 封装 BBS（DQA0 / DQA1）
    sim.sp       # 分析参数、LFSR 激励、探针、电源
  out/           # run.lis / run.tr0 / run.console.log
```

PCB 模型在网表中以 74 端口子电路接入（37 个网络 × PHY / MEM 两端），与第 1–8 节每个通道的 74 个端口一一对应。

### 9.2 工具界面

DDR Channel Studio：左侧选择颗粒位置与通道，中间是单链路电路图（PHY IBIS → PHY 封装 → PCB → MEM 封装 → DIE0/DIE1 IBIS），右侧生成网表。方向（读/写/双向）、工况（random / xtalk）和角点（min / typ / max）为全局设置。

![DDR Channel Studio 界面](../assets/report-images/images_pcb/15_ddr_ui_schematic.png)

### 9.3 示例：PCB 走线方案对比（PCB-A，M2 / CHA，LPDDR5 7500 Mb/s）

**配置**：

| 项目 | 设置 |
|---|---|
| 速率 / 码型 | 7500 Mb/s，LFSR random，600 UI |
| 角点 | min |
| PHY 驱动 / 接收 | `drv_ron30` / `rcv_odt80` |
| DRAM 驱动 / 接收 | `DQ_PU40_PD40` / `DQ_IN_ODT80` |
| 拓扑 | PHY 封装 → PCB → MEM 封装（双 DIE） |
| PCB 方案 | PCB-A 的 4 个版本：V1 原始、V2 原始、V2 线宽 2.39 mil、V2 线宽 2.69 mil |
| 方向 | 写（DQSSO）+ 读（DQSSI） |
| 工况总数 | 4 个 PCB 版本 × 2 个方向 = **8 个 HSPICE 网表** |

**运行情况**（本机，HSPICE 本地运行，未提交 LSF）：

| 阶段 | 开始 | 结束 | 并行 | 单个网表耗时 |
|---|---|---|---|---|
| 生成 8 个网表 | 11:44:21 | 11:44:22 | — | **约 1 s 全部生成** |
| 写方向 4 个仿真 | 11:45:26 | 12:27:08 | 4 | 2465 – 2502 s（41.1 – 41.7 min） |
| 读方向 4 个仿真 | 12:27:08 | 13:07:32 | 4 | 2286 – 2302 s（38.1 – 38.4 min） |
| 合计（仿真阶段） | 11:45:26 | 13:07:32 | — | 墙钟 **1 h 22 min**；8 个仿真串行累计 5 h 19 min |

- 8 个 HSPICE 全部退出码 0，`.lis` 均含 `job concluded`，`.tr0` 共 191 MB。
- 眼图由 WaveView TCL 脚本批量生成，每个 `.tr0` 用时为**秒级**：写方向每个 byte 一张图约 3 s，读方向 5 张图约 6–9 s。本次 8 个 `.tr0` 共导出 36 张眼图和 8 份眼宽 summary。

**时间分布**：生成网表和打眼图都是秒级，**总耗时几乎全部是 HSPICE 运行时间**。网表是纯文本，由代码按模板批量生成，增加工况数量不会明显增加生成时间；工况越多，并行运行的收益越大。

### 9.4 结果示例（PCB-A V2 原始方案）

**写眼图（DRAM die 端，WCK 触发）**：每张图对应一个 byte 的 8 个 DQ 和 DM，黄框为眼宽测量窗口。

| DIE0 · byte0 | DIE1 · byte1 |
|---|---|
| ![写眼图 die0 byte0](../assets/report-images/images_pcb/16_eye_write_die0_byte0.png) | ![写眼图 die1 byte1](../assets/report-images/images_pcb/17_eye_write_die1_byte1.png) |

**读眼图（PHY pad 端，RDQS 差分触发）**：

| byte0 逐条 DQ | byte0 叠加（含 RDQS） |
|---|---|
| ![读眼图 byte0](../assets/report-images/images_pcb/18_eye_read_byte0.png) | ![读眼图 byte0 叠加](../assets/report-images/images_pcb/19_eye_read_byte0_composite.png) |

RDQS 差分波形：

![RDQS 眼图](../assets/report-images/images_pcb/20_eye_read_rdqs.png)

**PCB-A 4 个方案的眼宽对比**（单位 ps；写方向统计 36 条 DQ/DM，读方向统计 18 条）：

| PCB 方案 | 写·最小眼宽 | 写·平均 | 读·最小眼宽 | 读·平均 |
|---|---|---|---|---|
| V1 原始 | 77.2（DQ7 · DIE0） | 88.2 | 81.1（DQ5） | 87.5 |
| V2 原始 | 76.0（DQ7 · DIE0） | 88.1 | 82.2（DQ5） | 88.2 |
| V2 线宽 2.39 mil | 76.2（DQ7 · DIE0） | 86.5 | 81.6（DQ5） | 85.6 |
| V2 线宽 2.69 mil | 76.4（DQ7 · DIE0） | 87.1 | 79.9（DQ5） | 86.8 |

> 测量电平：写 Vref = 0.14 V，读 Vref = 0.115 V，Vdc / Vac = 0.04 V；7500 Mb/s 下 1 UI ≈ 133.3 ps。

**结果的使用限制**：本例中 DRAM 封装模型与 DRAM IBIS 模型的器件规格还没有核实对应关系，因此以上结果只能用于**流程验证和方案间的相对比较**，不能作为器件级签核依据。另外，读方向的 Vref 需按 PHY 接收端规格确认。以上数据不代表 SLT 测试板的结果。

### 9.5 小结

| 项目 | 说明 |
|---|---|
| 自动化范围 | S 参数转 BBS、网表生成、HSPICE 批量运行、眼图与眼宽统计全部由脚本完成，不需要逐个手工搭网表、提交仿真和截图 |
| 耗时构成 | 主要是 HSPICE 运行时间（示例中单个网表约 38–42 min）；网表生成约 1 s，眼图为秒级 |
| 扩展方式 | 增加 PCB 方案、M 位置、通道、方向或角点，只是多生成几份文本网表；总耗时取决于 HSPICE 许可证数和 CPU 核数决定的并行度 |
| 可追溯性 | 每次生成都有 `manifest.json` 记录全部模型与参数；仿真结果记录在 `results.json`（退出码、耗时、`.tr0` 路径） |
| 与 SLT 板的衔接 | SLT 板 20 个通道求解后得到 20 组 74 端口 S 参数，转为 BBS 即可按通道批量生成网表；M0–M9 × CHA/CHB × 读/写共 40 个网表，生成仍为秒级，耗时取决于 HSPICE 并行度 |

---

*第 1–8 节依据本 run 目录下的日志、records 和交付的 AEDT 工程整理（截图时仅打开工程，未运行任何仿真）；第 9 节依据 DDR 通道仿真的 manifest、results.json、HSPICE .lis 和 WaveView 输出整理。生成日期 2026-11-27。*

</details>
