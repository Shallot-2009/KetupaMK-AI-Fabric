# 可直接改写的 AI 提示词 / Adaptable AI prompts

[AI 接入 / Integration](README.md) · [工程契约 / Contract](LLM_GUIDE.md)

<details name="readme-language">
<summary><strong>English</strong></summary>

Replace the bracketed fields. These are requests to an agent, not CIR syntax or proof that a task ran. Use the installed version's examples and help; a prompt cannot create missing inputs or authorize cloud disclosure.

## Prepare a project without execution

> Use KetupaMK [version/platform]. Prepare a [signal] [PCB/PKG/Merge] project under [authorized project root]. Inventory the supplied layout, matching XML and reviewed network/placement inputs. Report missing or ambiguous roles; do not guess revisions or physical pins. Put global controls in main.cir and project paths in include modules. Run check only and summarize the actual .lis. Do not build, solve or upload data.

## Batch channel extraction

> Review the project list [file] and extraction scope [channels]. Show each CIR, source revision, port mapping, output directory, required tool/license and resource plan. After I approve those exact stages, execute the configured solve/export workflow. Preserve per-item results and failures; do not silently resubmit uncertain jobs. Report actual Touchstone files and port identity.

## Signoff and downstream simulation

> Review [Touchstone directory], [approved port map/reference planes] and [specification revision]. Prepare one-command Signoff and list the measurements and thresholds first. For BBS/HSPICE/ADS, verify the native tools, templates and terminal mapping. For eye reports, verify rate, clock, Vref and Mask definition/support. Distinguish generated files from native simulation and independent acceptance. Missing evidence stays UNVERIFIED.

## Diagnose an existing result

> Inspect the existing job [ID/output directory] without resubmitting. Separate configuration, licensing, native-tool, data and engineering-limit failures. Cite actual records, redact secrets and propose the smallest correction. Do not change source data, activation records or acceptance thresholds to force PASS.

</details>

<details name="readme-language" open>
<summary><strong>简体中文</strong></summary>

替换方括号字段后使用。这些是给智能体的任务描述，不是 CIR 语法，也不表示任务已执行。以安装版本示例和帮助为准；提示词不能补造输入或授权上传云端。

## 只准备工程，不执行仿真

> 使用 KetupaMK [版本/平台]，在[获准工程目录]准备[信号类型]的 [PCB/PKG/Merge] 工程。清点版图、对应 XML 和审核后的网络/位置数据。列出缺失与歧义，不猜版本或物理引脚。main.cir 放全局控制，include 模块放具体路径。只运行 check 并归纳实际 .lis，不建模、不求解、不上传资料。

## 批量提取信道

> 审阅工程列表[文件]和提取范围[信道]，逐项列出 CIR、输入版本、端口映射、输出目录、所需工具/许可和资源计划。等我批准明确阶段后，再执行已配置的求解/导出。逐项保留结果与失败，不对状态不明的任务静默重提。报告真实 Touchstone 和端口身份。

## Signoff 与下游仿真

> 审阅[Touchstone 目录]、[获批端口映射/参考面]及[规范版本]。准备一键 Signoff，先列出测量项与阈值。BBS/HSPICE/ADS 先核对原生工具、模板和端子映射；眼图报告核对速率、时钟、Vref、Mask 定义及支持情况。区分文件生成、原生仿真和独立验收，证据不足保留 UNVERIFIED。

## 排查已有结果

> 检查已有任务[ID/输出目录]，不要重复提交。区分配置、授权、原生工具、数据和工程超限问题，引用实际记录并隐去凭据，给出最小修正。不改源数据、激活记录或验收阈值来强行得到 PASS。

</details>
