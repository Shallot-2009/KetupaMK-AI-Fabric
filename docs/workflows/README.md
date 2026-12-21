# 批量仿真与信道处理 / Batch simulation and channel processing

[文档 / Docs](../README.md) · [命令 / Commands](COMMANDS.md) · [结果验收 / Acceptance](RESULTS.md) · [AI 接入 / AI](../ai/README.md)

<details name="readme-language">
<summary><strong>English</strong></summary>

Scope: configured workflows in the current 1.0.4 environment; older versions require their own shipped help/templates. Each operation can be configured directly by an engineer or prepared by a connected AI/LLM through the same authorized runtime.

## 1. Batch modeling, solve and S-parameter export

Prepare real layouts, matching XML, reviewed network/placement inputs and project CIR/includes. The primary workflow matrix is:

| Signal | PCB | PKG | Merge |
| --- | --- | --- | --- |
| `lpddr` | Board | Package | Package + board |
| `pcie` | Board | Package | Package + board |
| `serdes` | Board | Package | Package + board |
| `pll_clk` | Board | Package | Package + board |
| `custom` | Reviewed Excel | Reviewed Excel | Reviewed Excel + connection plan |

These are 15 entry combinations, not 15 independent protocol certifications. Custom does not invent protocol classification or automatic acceptance. GDS Interposer is a separate import-only flow, not a sixteenth solve/signoff promise.

For each project, run `check`, confirm physical selection/ports, then execute the approved build/solve/export stages. Project queueing and network worker parallelism are separate resource controls; use the installed examples and license/resource limits rather than an arbitrary worker count. Outputs are native projects, per-channel Touchstones, plots and run records as declared by the selected workflow.

## 2. Continue an existing native project

If it has already been solved, export without solving again. After checking the deck and selecting the exact saved project:

```text
ketupa run -sh main.cir export --project saved.aedt --execute
ketupa run -sh main.cir tap --project saved.aedt --tap-stages sparameters,plots --execute
```

These are alternative routes, not commands to run consecutively. Add `solve` to the approved stage list only when a new native solve is required. Never infer valid solved data merely from the existence of an AEDT file.

## 3. One-command Signoff

Bind the selected Touchstones, physical port mapping, reference planes and specification in CIR/`.tap`; check them first. Then one command starts the configured batch assessment:

```text
ketupa run -sh main.cir signoff --input /path/to/touchstone --execute
```

Outputs include selected metrics, reports and input/specification traceability. DDR delay/skew requires explicit signal coverage and a common comparison frequency. Missing signals or unapproved reference planes remain UNVERIFIED. Frequency-domain screening is not eye/BER/JEDEC approval. “One command” describes execution convenience, not automatic approval.

## 4. Convert channels to BBS

```text
ketupa run -sh main.cir trans --input /path/to/touchstone --execute
```

Configure the genuine native Broadband SPICE tool and the actual input/group/port plan. Keep sources separate from conversion outputs. Inspect model terminal order, fitting range/error and tool records; a generated BBS is not proof of approved fitting accuracy.

## 5. Batch HSPICE netlists and ADS cases

Declare the relevant `.tap hspice` or `.tap ads` configuration, approved templates and output paths. For saved, reviewed input models:

```text
ketupa run -sh main.cir netlist --execute
```

HSPICE needs actual BBS terminal order, IBIS/device models and topology-specific templates. Configure `HSPICE_EXE`; native execution is disabled unless explicitly enabled. Same-run BBS consumption uses a fully declared conversion/solve pipeline, not this command alone.

ADS uses a reviewed ChannelSim schematic-exported text-netlist template. Bind quoted `@KETUPA_PKG_SNP@` / `@KETUPA_PCB_SNP@`, define each case's name/pkg/pcb and selected eye variable, and configure `ADS_SIM_EXE`. It prepares template-based project/case artifacts and, when enabled, runs native ADS. It does not create arbitrary complete GUI `.wrk` workspaces without a template.

## 6. Batch eye reports and Mask annotation

Use actual HSPICE/WaveView or ADS outputs and reviewed analysis templates. Configure rate/UI, clocks/edges, lane names, Vref and measurement limits before generating per-case eye measurements and reports. WaveView native PNG output requires its vendor GUI session and explicit execution settings.

Mask overlay requires a supported native tool/template and the actual approved Mask definition. Verify units, offsets, standard revision and the rendered annotation. Generic automatic Mask overlay for every workflow is not established here: unsupported/missing configurations must be reported, not drawn as fabricated compliance evidence. See [the acceptance checklist](RESULTS.md).

</details>

<details name="readme-language" open>
<summary><strong>简体中文</strong></summary>

适用范围：现行 1.0.4 已配置的工作流；旧版本使用自身帮助和随包模板。每项操作既可由工程师直接配置，也可由接入的 AI/LLM 辅助准备，再通过同一授权内核执行。

## 1. 批量建模、仿真和 S 参数导出

准备真实版图、对应 XML、审核后的网络/位置数据及 CIR/include。主工作流矩阵如下：

| 信号 | PCB | PKG | Merge |
| --- | --- | --- | --- |
| `lpddr` | 板级 | 封装 | 封装 + 板级 |
| `pcie` | 板级 | 封装 | 封装 + 板级 |
| `serdes` | 板级 | 封装 | 封装 + 板级 |
| `pll_clk` | 板级 | 封装 | 封装 + 板级 |
| `custom` | 审核 Excel | 审核 Excel | 审核 Excel + 连接方案 |

这是 15 种入口组合，不是 15 项独立协议认证。custom 不凭空分类协议或自动出合规结论。GDS Interposer 是独立的仅导入流程，不代表新增求解/签核承诺。

逐工程先 `check`，核对物理选择与端口，再执行获准的建模/求解/导出。工程排队与网络 worker 并行分别控制资源；按安装包示例及许可/资源上限设置，不任意拉高 worker。按所选流程输出原生工程、分信道 Touchstone、图表和运行记录。

## 2. 接续已有原生工程

工程已求解时可以直接导出，不重复求解。检查网表并选定准确工程后：

```text
ketupa run -sh main.cir export --project saved.aedt --execute
ketupa run -sh main.cir tap --project saved.aedt --tap-stages sparameters,plots --execute
```

这是两种可选路径，不是要求连续运行。确需重新求解时，才将 `solve` 加入获准阶段。不能因 AEDT 文件存在就认定有有效求解数据。

## 3. 一键 Signoff

在 CIR/`.tap` 中绑定 Touchstone、物理端口映射、参考面和规范，先检查，再用一条命令启动已配置的批量评估：

```text
ketupa run -sh main.cir signoff --input /path/to/touchstone --execute
```

输出所选指标、报告及输入/规范追溯。DDR 延迟/skew 须明确覆盖信号和共同比较频率；缺失信号或参考面未获批时保留 UNVERIFIED。频域筛查不等于眼图、BER 或 JEDEC 认可。“一键”只表示执行便捷，不表示自动批准。

## 4. 信道转换为 BBS

```text
ketupa run -sh main.cir trans --input /path/to/touchstone --execute
```

配置真实原生 Broadband SPICE 工具及输入/分组/端口方案，源数据与转换输出分开。核对端子顺序、拟合频段/误差和工具记录；生成 BBS 不等于拟合精度已获批准。

## 5. 批量生成 HSPICE 网表和 ADS 算例

声明所需 `.tap hspice` 或 `.tap ads` 配置、获批模板和输出目录。使用已保存且审核过的输入模型时：

```text
ketupa run -sh main.cir netlist --execute
```

HSPICE 需真实 BBS 端子顺序、IBIS/器件模型和对应拓扑模板。配置 `HSPICE_EXE`，显式启用前不执行原生仿真。同次运行消费 BBS 要完整声明转换/求解流水线，不能只靠上述命令。

ADS 使用经审核的 ChannelSim 原理图导出的文本网表模板，绑定带引号的 `@KETUPA_PKG_SNP@` / `@KETUPA_PCB_SNP@`，配置各 case 的 name/pkg/pcb、眼图变量和 `ADS_SIM_EXE`。它按模板准备工程/算例，并在启用后调用原生 ADS；不承诺无模板生成任意完整 GUI `.wrk` 工作区。

## 6. 批量眼图报告与 Mask 标注

使用真实 HSPICE/WaveView 或 ADS 输出及审核后的分析模板，先确定速率/UI、时钟/边沿、lane 名、Vref 和测量限值，再生成逐算例眼图测量与报告。WaveView 原生 PNG 需厂商 GUI 会话和明确的执行设置。

Mask 叠加须有工具/模板支持及获批 Mask 定义，核对单位、偏移、标准版本和实际图中标注。本说明未建立“所有流程通用自动画 Mask”的能力；缺失或不支持时必须报告，不伪造合规图。[结果验收清单](RESULTS.md)。

</details>
