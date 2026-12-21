# 首个工程：从输入到结果 / First project: inputs to results

[文档 / Docs](../README.md) · [安装 / Install](../installation/README.md) · [工作流 / Workflows](../workflows/README.md)

<details name="readme-language">
<summary><strong>English</strong></summary>

Scope: current 1.0.4 runtime. This is a preparation example, not a supplied solvable customer project. Start with the sample shipped with your exact installer; keep its version-specific settings.

## 1. Verify the environment

After [installation](../installation/README.md) and [activation](../../licenses/README.md):

```text
ketupa --version
ketupa license status
ketupa license-service status
ketupa doctor
```

Locate the actual launcher if `ketupa` is not on PATH. Keep private device/license output out of public issues. Compatible external EDA tools and their licenses are required for stages that use them.

## 2. Prepare one project

```text
my-project/
├── main.cir
├── include/project.module
├── config/environment.local
├── input/PCB/pcb/          # actual layout/database
├── input/PCB/stackup/      # matching XML
└── output/                # generated artifacts, not source inputs
```

PKG needs its package layout/XML; PCB needs its board layout/XML; Merge needs both. Supply reviewed netlist/placement tables and connector `.a3dcomp` models when applicable. A folder name alone does not establish a valid input. Keep source data unchanged.

## 3. Configure and check

Illustrative `main.cir`; replace placeholders and use your installer's supported configuration:

```spice
.global signal=lpddr
.global scenario=pcb
.global name='YOUR_PROJECT'
.global system=auto
.global gui=False
.option dry_run=True
.option mode=0
.include environment='config/environment.local'
.inc 'include/project.module'
.end
```

In `include/project.module`, paths are relative to that module:

```spice
.include pcb_layout='../input/PCB/pcb'
.include pcb_stackup='../input/PCB/stackup'
.export output='../output'
.analysis [0GHz 20GHz steps 50MHz] nyquist=[3.75GHz] band=[0GHz 6.75GHz]
.option port_impedance='45ohm'
.pcb build
```

Sweep and impedance values above are examples, not a protocol recommendation. Configure the actual environment file and required reviewed tables from the shipped example. Then:

```text
ketupa run -sh main.cir check
```

Read the resulting `.lis`; resolve errors before proceeding. This does not build, solve or certify a model.

## 4. Execute only the approved stage

Review inputs, license, resources and output location; change dry-run settings deliberately. Mode 0 builds/configures; Mode 1 performs the configured solve/export flow. Use the [command guide](../workflows/COMMANDS.md), not an assumed automatic fallback. Inspect each batch item; retain failed items rather than silently retrying them.

## 5. Review and archive

Retain source revisions, CIR/includes, tool versions, physical port mapping, specifications, native projects, logs and reports. Verify the actual model and results against the [acceptance checklist](../workflows/RESULTS.md). Next choose [batch operations](../workflows/README.md) or [AI-assisted orchestration](../ai/README.md).

</details>

<details name="readme-language" open>
<summary><strong>简体中文</strong></summary>

适用范围：现行 1.0.4 运行环境。这是工程准备示例，不是已提供真实输入的可求解客户工程。优先复制所装版本自带的示例，保留其版本配置。

## 1. 检查环境

完成[安装](../installation/README.md)和[激活](../../licenses/README.md)后执行：

```text
ketupa --version
ketupa license status
ketupa license-service status
ketupa doctor
```

若 PATH 中没有命令，使用实际安装入口。设备和许可输出不要贴到公开 Issue。使用外部 EDA 的阶段需另有兼容工具与厂商许可。

## 2. 准备一个工程目录

```text
my-project/
├── main.cir
├── include/project.module
├── config/environment.local
├── input/PCB/pcb/          # 真实版图或数据库
├── input/PCB/stackup/      # 对应 XML
└── output/                # 生成结果，不放原始输入
```

PKG 需封装版图与 XML；PCB 需板级版图与 XML；Merge 两套都要。按流程提供审核后的网表/位置表，涉及连接器时另需真实 `.a3dcomp`。目录名称不能证明输入有效，不修改原始资料。

## 3. 配置并检查

`main.cir` 示意如下；替换占位内容，并以安装包支持的配置为准：

```spice
.global signal=lpddr
.global scenario=pcb
.global name='YOUR_PROJECT'
.global system=auto
.global gui=False
.option dry_run=True
.option mode=0
.include environment='config/environment.local'
.inc 'include/project.module'
.end
```

`include/project.module` 中的路径相对于该模块所在目录：

```spice
.include pcb_layout='../input/PCB/pcb'
.include pcb_stackup='../input/PCB/stackup'
.export output='../output'
.analysis [0GHz 20GHz steps 50MHz] nyquist=[3.75GHz] band=[0GHz 6.75GHz]
.option port_impedance='45ohm'
.pcb build
```

扫频与阻抗仅为示例，不是协议推荐值。参照随包示例配置实际环境文件和所需审核表，再执行：

```text
ketupa run -sh main.cir check
```

查看生成的 `.lis`，先解决错误。此步骤不建模、不求解、不证明工程正确。

## 4. 只执行获准阶段

确认输入、许可、资源与输出位置后，再明确调整 dry-run 设置。Mode 0 建模和配置；Mode 1 执行已配置的求解/导出流程。操作见[命令指南](../workflows/COMMANDS.md)，不要假设失败会自动降级或重试。批量任务逐项检查并保留失败项。

## 5. 审核和归档

保存输入版本、CIR/include、工具版本、物理端口映射、规范、原生工程、日志和报告，按[结果验收清单](../workflows/RESULTS.md)核验。下一步可选[批量操作](../workflows/README.md)或 [AI 协同](../ai/README.md)。

</details>
