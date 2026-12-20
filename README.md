# KetupaMK-AI-Fabric

[English](README.md) · [简体中文](README.zh-CN.md) · [Documentation](docs/README.md) · [Releases](docs/releases/README.md) · [Tags](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/tags)

KetupaMK is a CIR-driven engineering automation platform oriented toward **analog IC, channel algorithms, advanced packaging, Interposer, and signal/power integrity (SI/PI)**. It connects PCB/package/interconnect workflows, Touchstone channel analysis, and AI-assisted input preparation on Windows and Linux.

This is the public distribution and documentation repository for KetupaMK. Current proprietary core source is maintained separately. Windows and Linux installers, runtime distributions, test entitlement files, and third-party materials are published here.

<a id="downloads"></a>
<a id="downloads-en"></a>
<a id="legacy-linux"></a>

## Download installers

**1.0.4 preview** · [Open GitHub installers](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/tag/openketupamk-v1.0.4) · [Install and verify SHA-256](docs/releases/openketupamk-v1.0.4.md)

The Windows, Ubuntu 22.04 / 24.04 and EL8-compatible packages were refreshed. Windows installer and payload checks passed; full installed acceptance is pending. Choose one format per installation.

| Version | Windows x64 | Linux x64 (standard) | Linux x64 (EL8-compatible) |
| --- | --- | --- | --- |
| [1.0.4](docs/releases/openketupamk-v1.0.4.md) (current preview) | [EXE](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.4/Ketupa-Windows-Environment-1.0.4-Windows-x64-Setup.exe) | [DEB](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.4/ketupa-ai-fabric-linux_1.0.4_amd64.deb) · [TAR.GZ](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.4/ketupa-ai-fabric-linux-1.0.4-x64.tar.gz) | [DEB](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.4/ketupa-ai-fabric-kernel-legacy_1.0.4_amd64.deb) · [TAR.GZ](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.4/ketupa-ai-fabric-kernel-legacy-1.0.4-x64.tar.gz) · [RPM](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.4/ketupa-ai-fabric-kernel-legacy-1.0.4-1.x86_64.rpm) · [RUN](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.4/ketupa-ai-fabric-kernel-legacy-1.0.4-x64.run) |
| [1.0.3](docs/releases/openketupamk-v1.0.3.md) | [EXE](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.3/Ketupa-AI-Fabric-1.0.3-Windows-x64-Setup.exe) | [DEB](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.3/ketupa-ai-fabric-linux_1.0.3_amd64.deb) · [TAR.GZ](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.3/ketupa-ai-fabric-linux-1.0.3-x64.tar.gz) | [DEB](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.3/ketupa-ai-fabric-kernel-legacy_1.0.3_amd64.deb) · [TAR.GZ](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.3/ketupa-ai-fabric-kernel-legacy-1.0.3-x64.tar.gz) · [RPM](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.3/ketupa-ai-fabric-kernel-legacy-1.0.3-1.x86_64.rpm) · [RUN](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.3/ketupa-ai-fabric-kernel-legacy-1.0.3-x64.run) |
| [1.0.2](docs/releases/openketupamk-v1.0.2.md) | [EXE](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.2/openketupa-ai-fabric-1.0.2-Windows-x64-Setup.exe) | [DEB](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.2/openketupa-ai-fabric-linux_1.0.2_amd64.deb) · [TAR.GZ](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.2/openketupa-ai-fabric-linux-1.0.2-x64.tar.gz) | [DEB](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.2/openketupa-ai-fabric-kernel-legacy_1.0.2_amd64.deb) · [TAR.GZ](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.2/openketupa-ai-fabric-kernel-legacy-1.0.2-x64.tar.gz) · [RPM](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.2/openketupa-ai-fabric-kernel-legacy-1.0.2-1.x86_64.rpm) · [RUN](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.2/openketupa-ai-fabric-kernel-legacy-1.0.2-x64.run) |
| [1.0.1](docs/releases/openketupamk-v1.0.1.md) | [EXE](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.1/Ketupa-AI-Fabric-1.0.1-Windows-x64-Setup.exe) | [DEB](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.1/ketupa-ai-fabric-linux_1.0.1_amd64.deb) · [TAR.GZ](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.1/ketupa-ai-fabric-linux-1.0.1-x64.tar.gz) | — |
| [1.0.0](docs/releases/openketupamk-v1.0.0.md) | [EXE](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.0/openketupa-1.0.0-Windows-x64-Setup.exe) | [DEB](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.0/openketupa-1.0.0-linux-amd64.deb) · [TAR.GZ](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-v1.0.0/openketupa-1.0.0-Linux-x64.tar.gz) | — |
| [Runtime 1.0.0](docs/releases/openketupamk-runtime-v1.0.0.md) | [EXE](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-runtime-v1.0.0/ketupa-runtime-1.0.0-Windows-x64-Setup.exe) | [DEB](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-runtime-v1.0.0/ketupa-runtime-installer_1.0.0_amd64.deb) · [TAR.GZ](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-runtime-v1.0.0/ketupa-runtime-1.0.0-Linux-x64.tar.gz) | — |
| [Beta](docs/releases/openketupamk-beta.md) | [EXE](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-beta/openketupa-Beta-Windows-x64-Setup.exe) | [DEB](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-beta/openketupa-Beta-linux-amd64.deb) · [TAR.GZ](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/releases/download/openketupamk-beta/openketupa-Beta-linux-x64.tar.gz) | — |

[Installation guide](docs/installation/README.md) · [SHA256SUMS](SHA256SUMS) · [Full release index](docs/releases/README.md) · [Original 1.0.2 legacy archive](docs/releases/openketupamk-kernel-legacy-v1.0.2.md)

## What it does

| Area | Available workflow |
| --- | --- |
| CIR workflow control | One entry point, project includes, project queues, and network workers for existing PKG, PCB, and Merge workflows |
| Package/interconnect setup | Bump, solderball, chip orientation, port impedance, mixed-unit frequency sweeps, and traceable output naming |
| DDR reporting | `.tap` reads Touchstone files, explicit port maps, and specifications to report S21 delay and relative skew to Excel |
| AI integration | Network inventory, classification mapping, Excel preprocessing, and optional Skill/Agent/MCP integration |
| Interfaces | Windows Launcher, Linux CLI, and authenticated local HTTPS interfaces with a frontend SDK |
| GDS Interposer | Import assistance; the published scope does not include solving or electrical signoff |

Compatible EDA software, vendor licenses, approved engineering inputs, and a version-appropriate KetupaMK entitlement are required for the workflows that use them. See [product scope](docs/product/README.md) for the version-specific boundaries.

## How to use

1. Choose a [Windows or Linux installer](#downloads). Current 1.0.4 provides Windows, modern Linux (Ubuntu 22/24) and EL8/glibc 2.28 installers. Legacy compatibility packages are also retained for 1.0.3 and 1.0.2. Use the package and license for your actual version.
2. Configure a [valid entitlement](licenses/README.md) and any EDA tools required by your workflow. Check the installed version and license with `ketupa --version` and `ketupa license status`.
3. Prepare the actual project inputs, put global workflow settings in `main.cir`, and put project-specific inputs in its included module. Run `ketupa run -sh main.cir check` before executing a build or analysis. See [product scope](docs/product/README.md) for the required inputs and [project map](docs/PROJECT_MAP.md) for the document layout.

<a id="licenses"></a>
<a id="licenses-en"></a>

## Test entitlements and software terms

Available test licenses are listed below. Each link opens its GitHub file page; use **Download raw file** there to save the `.lic`.

1. [Offline test](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/blob/main/licenses/openketupamk-offline-test-12w.lic)
2. [Internal test](https://github.com/Shallot-2009/KetupaMK-AI-Fabric/blob/main/licenses/openketupamk-internal-test-12w.lic)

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
├── docs/          Product, installation, release notes, governance, provenance
├── history/       Ketupa_v0.0.3 foundation, origin record, preservation manifest
├── licenses/      Public test LIC files, instructions, checksums
├── releases/      Installer manifest and immutable tag map
├── third-party/   Component notices and corresponding source archives
├── tools/         Repository integrity checks
└── .github/       Automated checks and issue/PR templates
```

`main` is the current documentation and distribution index. Tags preserve specific historical snapshots: `legacy-v0.0.3` for the original project, `openketupamk-v*` for product releases, `openketupamk-runtime-v*` for Runtime, and `openketupamk-kernel-legacy-v*` for legacy Linux environments. A tag is a fixed reference, not a branch. [Branch and release policy](docs/governance/README.md).

## Documentation and contact

[Documentation index](docs/README.md) · [Project foundation](history/README.md) · [Security reporting](SECURITY.md)

Current public author attribution: **Asenjo HB**. The [Ketupa_v0.0.3 foundation](history/README.md) retains its original author attribution and files.

For licensing, rights, and private security reports: [asenjoaupa@gmail.com](mailto:asenjoaupa@gmail.com) · [3405802009@qq.com](mailto:3405802009@qq.com). Public issues are for reproducible product and documentation reports; remove customer data and private entitlements before posting.
