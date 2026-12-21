# 接入 AI/LLM，或独立自动化 / AI/LLM integration or standalone automation

[文档 / Docs](../README.md) · [输入契约 / LLM contract](LLM_GUIDE.md) · [提示词 / Prompts](PROMPTS.md)

<details name="readme-language">
<summary><strong>English</strong></summary>

## One platform, two operating modes

KetupaMK's core is an engineering automation platform. Connecting an AI/LLM adds natural-language input review and controlled task orchestration; it does not turn a language model into a physical solver. Without an LLM, engineers configure CIR/CLI directly and the same platform executes the automation.

| Responsibility | Conventional automation | AI-assisted automation |
| --- | --- | --- |
| Define intent and inputs | Engineer prepares CIR/includes | LLM proposes CIR/parameters from the request; engineer reviews ambiguities |
| Invoke a task | CLI or Launcher | Skill/Agent/MCP calls into the authorized runtime |
| Build/solve/convert | Ketupa runtime and compatible native tools | The same runtime and native tools, not model-generated results |
| Accept results | Review specifications and physical evidence | The same review; AI may summarize but cannot invent PASS |

```text
Engineer → CIR / CLI ──────────────┐
Engineer → AI/LLM → Skill/Agent/MCP ├→ Ketupa runtime → native EDA → artifacts + records
                                  ┘
```

## Connect a supported client

Scope: current runtime examples target 1.0.4. Confirm `ketupa integrate --help` in the installed version. Use a dedicated, user-owned project directory; preserve other client settings.

```text
ketupa integrate --workspace "/absolute/path/to/my-project" --skill --mcp --agent
```

On Windows, replace the example with an absolute Windows project path. Reload the detected client and confirm the project adapter is present. Use the installed editable AI kit (under `assets/ai` in Windows 1.0.3+ distributions); do not modify protected runtime files. Client configuration locations vary by client/version; generated integration is preferable to guessing a JSON schema.

MCP starts read-only by default. First ask for input inventory, deck inspection and `check`. A manually started server can be scoped with `ketupa mcp --root "/absolute/path/to/my-project"`. Execution requires deliberate opt-in, operator authorization, valid licensing and tool availability; do not expose this endpoint publicly without an authenticated deployment design.

## LLM client, model service and runtime are different

Codex/Claude Code or another supported client supplies the model and tool orchestration. Skill is guidance, MCP is a tool interface, and Agent is orchestration logic; none alone is a model weight file. Connecting a client does not train or fine-tune its model.

The separately deployed advisor uses the `ketupaMK` model-client command where provided by that service. The engineering runtime uses `ketupa`. Model API credentials, Ketupa runtime LIC and vendor tool licenses are different credentials; none substitutes for the others. This repository does not promise that an arbitrary model/API client supports MCP or that a cloud advisor is bundled with every installer.

## Safe first request

Use the [prompt examples](PROMPTS.md). Specify the version, workflow, actual authorized input roots and allowed stage. Cloud models receive only data you authorize; project files and tool output may contain sensitive information. [Input/evidence contract](LLM_GUIDE.md) · [Security](../../SECURITY.md).

</details>

<details name="readme-language" open>
<summary><strong>简体中文</strong></summary>

## 同一平台，两种操作方式

KetupaMK 的核心是工程自动化平台。接入 AI/LLM 后，增加自然语言输入核对与受控任务编排，不是让语言模型替代物理求解器。不接 LLM 时，工程师直接配置 CIR/命令，由同一平台执行自动化。

| 职责 | 常规自动化 | AI 协同自动化 |
| --- | --- | --- |
| 表达意图和输入 | 工程师编写 CIR/include | LLM 按需求提出 CIR 和参数，歧义由工程师确认 |
| 发起任务 | 命令行或 Launcher | Skill/Agent/MCP 调用已授权运行环境 |
| 建模、求解、转换 | Ketupa 内核与兼容原生工具 | 仍由同一内核与工具执行，不由模型编造结果 |
| 验收结果 | 审核规范与物理依据 | 保持同样审核；AI 可归纳，不能虚构 PASS |

```text
工程师 → CIR / 命令行 ───────────┐
工程师 → AI/LLM → Skill/Agent/MCP ├→ Ketupa 内核 → 原生 EDA → 产物与记录
                                ┘
```

## 接入受支持的客户端

示例以现行 1.0.4 为范围，先核对本机 `ketupa integrate --help`。选择用户可写的专用工程目录，保留其他客户端设置。

```text
ketupa integrate --workspace "/absolute/path/to/my-project" --skill --mcp --agent
```

Windows 请换成实际绝对路径。重新加载已检测的客户端，确认工程适配器存在。使用安装包提供的可编辑 AI 工具集（Windows 1.0.3+ 发行位于 `assets/ai`），不修改受保护内核。客户端配置位置依产品和版本变化，优先采用集成命令，不猜 JSON 格式。

MCP 默认只读，先做输入清单、网表审阅和 `check`。手动启动可用 `ketupa mcp --root "/absolute/path/to/my-project"` 限定工程范围。执行必须明确启用、获操作者授权，并具备有效许可和工具；没有鉴权部署方案时不要直接暴露到公网。

## 区分客户端、模型服务与运行内核

Codex/Claude Code 等受支持客户端负责模型与工具编排。Skill 是使用指导，MCP 是工具接口，Agent 是编排逻辑；它们本身都不是模型权重。接入客户端不等于训练或微调其模型。

独立参谋模型服务如提供 `ketupaMK` 客户端，它与工程命令 `ketupa` 不同。模型 API 凭据、Ketupa 环境 LIC 和外部工具许可彼此独立，不能互相替代。本仓库不承诺任意 API 客户端均支持 MCP，也不表示每个安装包都内置云端参谋。

## 安全的首次提问

按[提示词示例](PROMPTS.md)给出版本、工作流、获准输入目录和允许阶段。使用云模型前确认允许发送的资料范围，工程文件和工具输出可能包含机密。[输入与结果契约](LLM_GUIDE.md) · [安全说明](../../SECURITY.md)。

</details>
