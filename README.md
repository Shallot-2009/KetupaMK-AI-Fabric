# KetupaMK-AI-Fabric

[English](README.md) · [简体中文](README.zh-CN.md) · [Documentation](docs/README.md) · [Downloads](docs/releases/README.md) · [Tags and archives](docs/releases/TAGS.md)

KetupaMK is an engineering automation and AI collaboration platform oriented toward analog IC, channel modeling and algorithmic analysis, advanced packaging, Interposer structures, and signal/power integrity (SI/PI), with Windows and Linux support. CIR workflows connect PCB, package and high-speed interconnect inputs, compatible EDA tools and traceable results to organize batch simulation, channel/S-parameter extraction, specification-driven Signoff, BBS conversion, HSPICE netlist generation and template-driven ADS project/case preparation.

Use it in two ways: **configure CIR/CLI yourself and let the workflow execute**, or **connect an AI/LLM to interpret requests and orchestrate approved operations through Skill, Agent or MCP interfaces**. The execution engine is the same; an LLM does not replace the solver, engineering inputs or acceptance criteria. [AI-assisted versus conventional automation](docs/ai/README.md).

This is the public distribution and documentation repository. Current proprietary core source is maintained separately. Installers are attached to GitHub Releases; guides, the designated public client license and third-party materials are in the repository.

<a id="downloads"></a>
<a id="downloads-en"></a>
<a id="legacy-linux"></a>

## Download installers

**1.0.4 preview** · [Open GitHub installers](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/tag/openketupamk-v1.0.4) · [Install and verify SHA-256](docs/releases/openketupamk-v1.0.4.md)

The Windows, Ubuntu 22.04 / 24.04 and EL8-compatible packages were refreshed. Windows installer and payload checks passed; full installed acceptance is pending. Choose one format per installation.

<!-- public-downloads:start -->
| Version · Status | Windows x64 | Linux x64 · standard | Linux x64 · EL8-compatible |
| --- | --- | --- | --- |
| [1.0.4](docs/releases/openketupamk-v1.0.4.md) · Current preview | [EXE](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.4/Ketupa-Windows-Environment-1.0.4-Windows-x64-Setup.exe) | [DEB](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.4/ketupa-ai-fabric-linux_1.0.4_amd64.deb) · [TAR.GZ](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.4/ketupa-ai-fabric-linux-1.0.4-x64.tar.gz) | [RPM](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.4/ketupa-ai-fabric-kernel-legacy-1.0.4-1.x86_64.rpm) · [DEB](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.4/ketupa-ai-fabric-kernel-legacy_1.0.4_amd64.deb) · [TAR.GZ](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.4/ketupa-ai-fabric-kernel-legacy-1.0.4-x64.tar.gz) · [RUN](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.4/ketupa-ai-fabric-kernel-legacy-1.0.4-x64.run) |
| [1.0.3](docs/releases/openketupamk-v1.0.3.md) · Historical preview | [EXE](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.3/Ketupa-AI-Fabric-1.0.3-Windows-x64-Setup.exe) | [DEB](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.3/ketupa-ai-fabric-linux_1.0.3_amd64.deb) · [TAR.GZ](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.3/ketupa-ai-fabric-linux-1.0.3-x64.tar.gz) | [RPM](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.3/ketupa-ai-fabric-kernel-legacy-1.0.3-1.x86_64.rpm) · [DEB](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.3/ketupa-ai-fabric-kernel-legacy_1.0.3_amd64.deb) · [TAR.GZ](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.3/ketupa-ai-fabric-kernel-legacy-1.0.3-x64.tar.gz) · [RUN](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.3/ketupa-ai-fabric-kernel-legacy-1.0.3-x64.run) |
| [1.0.2](docs/releases/openketupamk-v1.0.2.md) · Historical preview | [EXE](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.2/openketupa-ai-fabric-1.0.2-Windows-x64-Setup.exe) | [DEB](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.2/openketupa-ai-fabric-linux_1.0.2_amd64.deb) · [TAR.GZ](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.2/openketupa-ai-fabric-linux-1.0.2-x64.tar.gz) | [RPM](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.2/openketupa-ai-fabric-kernel-legacy-1.0.2-1.x86_64.rpm) · [DEB](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.2/openketupa-ai-fabric-kernel-legacy_1.0.2_amd64.deb) · [TAR.GZ](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.2/openketupa-ai-fabric-kernel-legacy-1.0.2-x64.tar.gz) · [RUN](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.2/openketupa-ai-fabric-kernel-legacy-1.0.2-x64.run) |
| [1.0.1](docs/releases/openketupamk-v1.0.1.md) · Historical preview | [EXE](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.1/Ketupa-AI-Fabric-1.0.1-Windows-x64-Setup.exe) | [DEB](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.1/ketupa-ai-fabric-linux_1.0.1_amd64.deb) · [TAR.GZ](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.1/ketupa-ai-fabric-linux-1.0.1-x64.tar.gz) | — |
| [1.0.0](docs/releases/openketupamk-v1.0.0.md) · Historical release | [EXE](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.0/openketupa-1.0.0-Windows-x64-Setup.exe) | [DEB](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.0/openketupa-1.0.0-linux-amd64.deb) · [TAR.GZ](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.0/openketupa-1.0.0-Linux-x64.tar.gz) | — |
| [Runtime 1.0.0](docs/releases/openketupamk-runtime-v1.0.0.md) · Historical Runtime | [EXE](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-runtime-v1.0.0/ketupa-runtime-1.0.0-Windows-x64-Setup.exe) | [DEB](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-runtime-v1.0.0/ketupa-runtime-installer_1.0.0_amd64.deb) · [TAR.GZ](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-runtime-v1.0.0/ketupa-runtime-1.0.0-Linux-x64.tar.gz) | — |
| [Beta](docs/releases/openketupamk-beta.md) · Historical Beta | [EXE](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-beta/openketupa-Beta-Windows-x64-Setup.exe) | [DEB](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-beta/openketupa-Beta-linux-amd64.deb) · [TAR.GZ](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-beta/openketupa-Beta-linux-x64.tar.gz) | — |
<!-- public-downloads:end -->

[Installation guide](docs/installation/README.md) · [SHA256SUMS](SHA256SUMS) · [Full release index](docs/releases/README.md)

## What it does

| Task | Inputs → operation → outputs |
| --- | --- |
| Batch simulation and channel extraction | Layout + matching XML + reviewed network inputs → PKG/PCB/Merge modeling and native solve → saved projects, channel Touchstones and execution records |
| One-command Signoff | Touchstones + approved port maps/specifications → batch checks → metrics, reports and PASS/FAIL/UNVERIFIED status; not an unconditional compliance certificate |
| BBS conversion | Reviewed channel data + native Broadband SPICE tool → conversion → BBS models and records; fitting accuracy needs separate review |
| HSPICE netlists | BBS + terminal order + device models + templates → batch generation; optional licensed simulator execution → netlists and actual simulation outputs |
| ADS project/case preparation | Reviewed ChannelSim text-netlist template + channel combinations → batch preparation and native ADS simulation → case files and datasets; not arbitrary GUI workspace synthesis |
| Eye reports and Mask annotation | Native waveforms/datasets + approved templates → batch eye measurement and reports; Mask overlays require tool/template support and a supplied Mask definition |
| AI/LLM integration | Natural language → input review, CIR preparation, parameter passing and controlled orchestration; CLI automation remains available without an LLM |

These are configured workflows, not claims that every project or standard has passed acceptance. Compatible EDA software, vendor licenses, approved inputs and version-scoped KetupaMK entitlements remain required. [Capabilities and limits](docs/product/README.md) · [Batch workflow guide](docs/workflows/README.md) · [Result acceptance](docs/workflows/RESULTS.md).

## Measured engineering cases

[Process, resources and results](docs/engineering-case-studies/README.md) · [Agent architecture](docs/engineering-case-studies/ARCHITECTURE.md) · [Prompt templates](docs/engineering-case-studies/PROMPTS.md)

- Two Mode 0 batches on an 8-core laptop with 30.8 GB RAM delivered **40 LPDDR channel models and 2,960 ports**, using two workers with no failed channels. Package and SLT PCB modeling took about 2 h 36 min and 1 h 57 min.
- A separate HSPICE example generated **8 netlists in about 1 s**, ran four cases concurrently in about 1 h 22 min, and exported **36 eye images and 8 summaries** for workflow validation and relative comparison.
- The cases include original log excerpts, channel timings, the architecture from presentation slide 8, and anonymized images.

## How to use

1. Choose a [Windows or Linux installer](#downloads). Current 1.0.4 provides Windows, modern Linux (Ubuntu 22/24) and EL8/glibc 2.28 installers. Legacy compatibility packages are also retained for 1.0.3 and 1.0.2. Use the package and license for your actual version.
2. Configure a [valid entitlement](licenses/README.md) and any EDA tools required by your workflow. Check the installed version and license with `ketupa --version` and `ketupa license status`.
3. Follow the [first-project guide](docs/quickstart/README.md): prepare inputs, configure `main.cir` and includes, then run `ketupa run -sh main.cir check`. A check does not execute simulation.
4. Choose [CLI automation](docs/workflows/COMMANDS.md) or [AI/LLM orchestration](docs/ai/README.md). Execute only approved stages, inspect actual artifacts and retain the evidence.

<a id="licenses"></a>
<a id="licenses-en"></a>

## Test entitlements and software terms

One client license is currently available: [Download the public LIC](licenses/KetupaMK-AI-Fabric-Pro-Licensing-master-20261220-213907-592.lic). On the file page, use **Download raw file** to save it. The earlier test downloads are no longer listed.

[Selection and activation instructions](licenses/README.md).

The `.lic` files are software entitlements, distinct from copyright licenses. Their version, module, device, and validity restrictions follow the original files and software validation; download does not renew them or grant commercial use.

| Material | Terms |
| --- | --- |
| Original first-party v0.0.3 source | [Archived Apache-2.0 LICENSE](history/Ketupa_v0.0.3/LICENSE) and [NOTICE](history/Ketupa_v0.0.3/NOTICE); earlier BSD-2-Clause grants remain effective |
| Current proprietary product | [LICENSE.txt](LICENSE.txt), [EULA.md](EULA.md#english), and applicable valid written agreements |
| Third-party components and engineering materials | Their separate terms, notices, and source obligations; see [third-party materials](third-party/README.md) |

Read the [license scope](LICENSE.md) and [commercial delivery review](docs/governance/REVIEW.md). The repository is not offered under one blanket open-source license.

## Repository map

```text
KetupaMK-AI-Fabric/
├── docs/          Quickstart, installation, workflows, AI, results, troubleshooting
├── history/       Ketupa_v0.0.3 foundation, origin record, preservation manifest
├── licenses/      Public test LIC files, instructions, checksums
├── releases/      Installer manifest and immutable tag map
├── third-party/   Component notices and corresponding source archives
├── tools/         Repository integrity checks
└── .github/       Automated checks and issue/PR templates
```

`main` is the current documentation and distribution index. Tags preserve historical snapshots, not working branches. The redundant EL8 1.0.2 tag was retired; its pinned source commit remains documented with the parent release. [Directory map](docs/PROJECT_MAP.md) · [All documents](docs/CONTENTS.md) · [LLM reading contract](AGENTS.md) · [Branch and release policy](docs/governance/README.md).

## Documentation and contact

[Documentation index](docs/README.md) · [Project foundation](history/README.md) · [Security reporting](SECURITY.md)

Current public author attribution: **Asenjo HB**. The [Ketupa_v0.0.3 foundation](history/README.md) retains its original author attribution and files.

For licensing, rights, and private security reports: [asenjoaupa@gmail.com](mailto:asenjoaupa@gmail.com) · [3405802009@qq.com](mailto:3405802009@qq.com). Public issues are for reproducible product and documentation reports; remove customer data and private entitlements before posting.
