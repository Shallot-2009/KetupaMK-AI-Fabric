# 工程任务参考提示词

<details name="readme-language">
<summary><strong>English</strong></summary>

## Reference task prompts

The Chinese section provides templates for input inspection, 20-channel Mode 0 modeling, LPDDR5 circuit simulation, LSF planning and publication-ready reports. They were written from the case workflow and have not been executed as part of this documentation task.

For each task, specify actual files and revisions, signal/scenario, permitted stages, resources and expected outputs. Use the installed version's command help. PKG needs its package layout and matching XML, PCB needs its board layout and matching XML, and Merge needs both sides and approved connectivity. Connector workflows need the actual component model.

Keep check, modeling, solve and signoff separate in the requested report. The Mode 0 batches in this case do not provide Touchstone inputs for the separate HSPICE template. Quotes of estimated manual or server timings remain estimates.

[Case overview](README.md) · [Architecture](ARCHITECTURE.md) · [Run records](RUN_RESULTS.md)

</details>

<details name="readme-language" open>
<summary><strong>简体中文</strong></summary>

[案例首页](README.md) · [架构说明](ARCHITECTURE.md) · [运行结果](RUN_RESULTS.md)

以下为依据案例流程整理的参考模板，供工程师按实际版本、文件、资源和目标修改。它们没有在本次文档整理中重新执行。工程命令以安装版本的帮助为准。

## 1. 检查输入并准备方案

```text
请检查当前工作区的 LPDDR 建模输入，目标为 PCB 场景。
核对实际板级版图、对应 XML 叠层、网络表、位置数据与通道范围。
如果存在多个版图或叠层版本，请列出差异并向我确认对应关系。

请给出输入清单、缺失项、端口与通道组织方式，以及 CIR 配置方案。
先执行安装版本支持的 check，报告实际检查结果。
这一步只检查和准备配置。
```

## 2. 自动交付 20 通道模型

```text
使用已经确认的 LPDDR PCB 输入与 CIR，完成 M0–M9、CHA/CHB 共 20 个通道建模。
本次授权 Mode 0 建模；每个通道按审核后的网络和端点创建模型。
请按实际资源设置不超过 2 个并发 worker，每个 3 核、6 GB，先检查是否可用。

自动完成通道裁剪、端点焊球模型、端口创建与重排、阻抗、Setup 和 Sweep 设置。
每个通道保存独立工程，完成后合并为包含 20 个设计的总工程。
跟踪已有任务状态，记录通道数、端口数、失败、耗时和交付文件。
只根据真实日志与工程核对结果，注明未执行 HFSS 求解及尚未核验的项目。
```

纯封装场景可将目标改为 PKG，并提供封装版图、对应 XML 叠层和网络表。Merge 场景需要封装与 PCB 两侧输入及审核后的连接关系。使用连接器时提供真实 `.a3dcomp` 模型。

## 3. 批量时域仿真与眼图

```text
使用已提取并审核的 Touchstone 数据、BBS 模板及 PHY/MEM 模型，准备 LPDDR5 通道仿真。
先核对端口注释、端口顺序、通道对应、IBIS 读写类型和 corner。

目标为 7500 Mb/s、600 UI、min corner，4 个 PCB 方案分别运行读和写，共 8 个工况。
本次授权模型转换、网表生成、本机 HSPICE 仿真与眼图后处理。
按实际 CPU、内存和许可证决定并发上限，最多 4 个任务同时运行。

导出 WaveView 读写眼图和每条 DQ/DM 的眼宽统计，汇总方案差异。
分别记录网表生成、仿真与后处理耗时。
核对退出码、job concluded 和波形文件，对模型匹配及测量条件未确认的部分明确标记。
```

此模板需要已经存在的通道数据。案例中的两批 Mode 0 建模尚未生成 Touchstone，不能直接据此执行上述时域流程。

## 4. 使用服务器队列执行求解

```text
对已经审核的工程准备 LSF 求解计划。
请先读取实际主机、队列、CPU、内存和许可证状态，列出每任务资源及可用并发数。
按已确认的 Setup 和 Sweep 执行，缺少工程输入或队列信息时列出待补充项。

获得本次求解授权后提交任务，保留 Job ID、资源配置、状态变化和失败原因。
重连后先查询已有任务，再决定下一步操作。
完成后整理 Touchstone、求解记录与实际资源耗时，区分未完成、已完成及未核验结果。
```

## 5. 从日志整理公开报告

```text
请依据指定任务的真实日志、状态记录和保存的工程整理报告。
内容包括输入角色、执行步骤、主机资源、并发、通道及端口数量、阶段耗时、失败和产物。
每项关键数字说明来自哪份记录，区分建模、求解与后处理。

公开材料使用通用工程名称，保留 SLT，隐藏内部工程截图。
选取资源分配、任务完成和耗时统计的原文行作为日志节选。
加入架构图与代表性眼图，说明图片对应的任务和结果范围。
手工基线及满并发推算注明估算，不将它们写成实际节省费用或产品交付提前时间。
```

</details>
