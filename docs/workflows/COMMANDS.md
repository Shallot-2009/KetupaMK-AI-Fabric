# 命令与执行阶段 / Commands and execution stages

[工作流 / Workflows](README.md) · [入门 / Quickstart](../quickstart/README.md)

<details name="readme-language">
<summary><strong>English</strong></summary>

Scope: 1.0.4 runtime. This is a task-oriented reference, not an exhaustive cross-version API contract. Discover the actual interface with `ketupa --help`, `ketupa cmd list`, `ketupa run --help` and each command's help. Do not substitute the separate `ketupaMK` model client.

## Inspect first

| Command | Purpose |
| --- | --- |
| `ketupa --version` / `ketupa about` | Identify the installed product |
| `ketupa cmd list --json` | Enumerate the installed command catalog |
| `ketupa doctor` | Check environment health; not a solver acceptance test |
| `ketupa env --discover-system --json` | Read-only system tool discovery |
| `ketupa license status` / `ketupa license-service status` | Inspect entitlement/service state; keep sensitive output private |
| `ketupa workspace status` / `ketupa workspace env` | Inspect workspace configuration |

Use `ketupa workspace init DIRECTORY` to create workspace configuration deliberately, not as a read-only check. Configure real tool paths with the supported `set`/workspace settings after inspecting their help.

## CIR stages

Append a stage to `ketupa run -sh main.cir`:

| Stage | Meaning |
| --- | --- |
| `check` | Validate declarations/inputs and inspect `.lis`; no simulation |
| `preprocess --execute` | Approved native preprocessing to network/placement data |
| `build --mode 0 --execute` | Build/configure a native model; no implied solved channel |
| `solve --mode 1 --execute` | Execute configured native solve/export pipeline |
| `export --project saved.aedt --execute` | Export selected results from an existing project |
| `tap --execute` | Run declared continuation stages |
| `signoff --input CHANNEL_DIR --execute` | Run configured assessments on selected channels/specifications |
| `trans --input CHANNEL_DIR --execute` | Convert selected channels through the configured BBS tool |
| `netlist --execute` | Declared HSPICE/ADS continuation using approved inputs/templates |

`--execute` is an intentional execution request, not a guarantee that the environment, license or inputs will pass. Keep dry-run and CIR stage declarations consistent. Do not run every row in sequence blindly. Preprocessing `py`, `sh` and `auto` are supported dispatch choices, not permission to execute arbitrary code or retry native errors. Windows `-sh` does not require installing Wine, Git Bash or WSL as an assumed fallback.

## Windows and Linux invocation

When PATH is configured, commands are the same. Otherwise use the actual installed launcher:

```powershell
& 'C:\Path\To\Ketupa\ketupa.com' run -sh 'C:\Projects\Example\main.cir' check
```

```bash
/opt/ketupa-ai-fabric/ketupa run -sh '/path/to/main.cir' check
```

Paths above are examples, not discovery results. Native EDA support is version/platform dependent. For AI/MCP, see [integration](../ai/README.md); for scheduling, SSH, SFTP, nodes and jobs, use the installed catalog/help and approved infrastructure configuration. These services are not started by reading this guide.

</details>

<details name="readme-language" open>
<summary><strong>简体中文</strong></summary>

适用范围：1.0.4 运行环境。本页按任务导航，不宣称穷尽所有版本 API。通过 `ketupa --help`、`ketupa cmd list`、`ketupa run --help` 和各子命令帮助查看本机接口；不要换成独立模型客户端 `ketupaMK`。

## 先检查

| 命令 | 用途 |
| --- | --- |
| `ketupa --version` / `ketupa about` | 确认安装产品 |
| `ketupa cmd list --json` | 列出已安装命令目录 |
| `ketupa doctor` | 检查环境，不等于求解验收 |
| `ketupa env --discover-system --json` | 只读发现系统工具 |
| `ketupa license status` / `ketupa license-service status` | 查询授权/服务状态，敏感输出不公开 |
| `ketupa workspace status` / `ketupa workspace env` | 查询工作区配置 |

`ketupa workspace init DIRECTORY` 会创建工作区配置，应明确执行，不当作只读检查。配置真实工具路径前，先查 `set`/workspace 对应帮助。

## CIR 阶段

在 `ketupa run -sh main.cir` 后添加阶段：

| 阶段 | 含义 |
| --- | --- |
| `check` | 检查声明/输入并读取 `.lis`，不仿真 |
| `preprocess --execute` | 获准的原生预处理，生成网络/位置数据 |
| `build --mode 0 --execute` | 建模和配置，不代表信道已求解 |
| `solve --mode 1 --execute` | 执行已配置的原生求解/导出流水线 |
| `export --project saved.aedt --execute` | 从指定已有工程导出结果 |
| `tap --execute` | 执行已声明续算阶段 |
| `signoff --input CHANNEL_DIR --execute` | 按选定信道与规范运行评估 |
| `trans --input CHANNEL_DIR --execute` | 调用已配置 BBS 工具转换信道 |
| `netlist --execute` | 按获批输入和模板接续 HSPICE/ADS 流程 |

`--execute` 表示明确请求执行，不保证环境、许可或输入通过。dry-run 与 CIR 阶段须保持一致，不要把表中命令全部盲目串行运行。预处理 `py`、`sh`、`auto` 是调度选择，不授权任意脚本或原生错误重试；Windows 的 `-sh` 不意味着必须安装 Wine、Git Bash 或 WSL。

## Windows 和 Linux 调用

PATH 配好后命令一致；否则使用准确安装入口：

```powershell
& 'C:\Path\To\Ketupa\ketupa.com' run -sh 'C:\Projects\Example\main.cir' check
```

```bash
/opt/ketupa-ai-fabric/ketupa run -sh '/path/to/main.cir' check
```

上面路径是示例，不是检测结果。原生 EDA 支持依版本/平台确定。AI/MCP 见[接入说明](../ai/README.md)；调度、SSH、SFTP、node/jobs 依据本机命令目录及已批准的基础设施配置。本指南不会自动开启这些服务。

</details>
