# 仓库与发行规范 / Repository and release policy

[Home / 项目主页](../../README.md) · [Documentation / 文档](../README.md)

点击语言标题即可在本页切换；另一语言会自动折叠。 / Select a language below; the other section collapses on this page.

<details name="readme-language">
<summary><strong>English</strong></summary>

## Branch and tag roles

| Reference | Role | Update rule |
| --- | --- | --- |
| `main` | Current product documentation, distribution index, manifests, and preservation checks | Review changes and pass repository checks; ordinary forward commits |
| `legacy-v0.0.3` | Preserved foundational project root | Keep the verified [tag target](../releases/TAGS.md); original-source hash correspondence is recorded separately |
| `openketupamk-v*` | Product release snapshots | Published targets remain fixed |
| `openketupamk-runtime-v*` | Runtime release snapshots | Published targets remain fixed |
| `openketupamk-kernel-legacy-v*` | Retained Linux compatibility snapshots | Retained targets stay fixed; retired EL8 1.0.2 is represented by its pinned source commit |
| `openketupamk-beta` | Historical Beta | Preserve its existing target |

Only `main` is the published working branch at this review. Tags are fixed references, not working branches. Historical tags may show the original distribution layout rather than today's `main` layout. The [tag map](../../releases/tag-map.json) is the preservation baseline. Do not move old tags to improve their appearance.

Repository rules protect `main` against deletion and force pushes, and the foundation/product/runtime/compatibility/Beta tag namespace against updates and deletion. These safeguards do not require every change to use a pull request or imply a mandatory external review. Automated integrity checks run for pushes and pull requests.

## Preserve the foundation

`history/Ketupa_v0.0.3/` retains the complete foundational project. Its Git tree must remain `ea29d263d3a6c98b62ef9cb17c326523e5cc383b`. The original 111 files, paths, modes, author credits, LICENSE, and NOTICE remain unchanged. Place historical explanation and corrections in the guides beside the archive. Preserve both source repositories' commit ancestry.

## Publish a product version

1. Define the version, platform/ABI coverage, entitlement scope and acceptance criteria. Use `openketupamk-vX.Y.Z` for the product; reserve `openketupamk-runtime-vX.Y.Z` for an independently distributed Runtime. Preserve retained compatibility targets; do not recreate the retired EL8 1.0.2 tag. Publish standard and EL8-compatible packages together under the primary product release.
2. Build on the relevant platforms. Keep build identity, dependency inventory, corresponding source and notices, signatures, and acceptance evidence. Verify an actual install/upgrade where claimed. Review [commercial delivery requirements](REVIEW.md) before making production claims.
3. Stage only verified installers on a GitHub draft. In the human-facing table use Windows EXE → standard Linux DEB/TAR.GZ → EL8 RPM/DEB/TAR.GZ/RUN, omitting unavailable formats. Source archives are a separate section. Do not add private keys, operator credentials or customer entitlements.
4. Record exact filenames, bytes, SHA-256 and GitHub asset IDs in the manifest. Keep the immutable tag commit in the tag map and the intended display order/status in the catalog. Run `python3 tools/render_release_docs.py --write` and `python3 tools/check_repository.py`. Review the English/Chinese guides and GitHub note preview.
5. Publish with the correct status and existing version tag intact. After publishing, compare live asset digests, test every direct download and confirm the docs commit on `main`. Use a new version or explicit revision for a functional change; never silently replace an installer or move a published tag.
6. For archival, verify any canonical replacement is byte-identical before hiding a redundant release. Retain source tags, asset provenance and prior checksums. A documentation-only change does not create or change any tag.

Public release guides describe downloads, supported systems, features, and how to install. Keep engineering logs and test records in the private maintenance workspace.

## Documentation ownership

Use the [directory map](../PROJECT_MAP.md) before adding a file. Root READMEs are language-specific entry points; guides in `docs/` keep English and Chinese together. Use one page per release and keep platform limits in its own section. Change generated download/checksum blocks through the manifest and catalog. Corrections to archived documents belong in current navigation or explanatory notes; keep original snapshots and legal texts byte-for-byte.

Describe KetupaMK consistently as engineering automation with optional AI/LLM orchestration. State inputs, native operations, outputs and dependencies; distinguish generated, executed and accepted results. Do not backport current features into historical release claims. Regenerate the complete index with `python3 tools/documentation.py --write`; [LLM contracts](../ai/LLM_GUIDE.md) apply to agent-assisted maintenance too.

## Legal and operational records

Keep operative LICENSE/EULA text and its revision traceable. A new website document does not retroactively change accepted agreements or previously granted historical rights. Commercial delivery needs a verified legal identity, entitlement evidence, actual data-processing disclosures, support terms, and version-specific dependency/source coverage. Do not label unverified items as completed.

Public issues accept sanitized product/documentation reports. Rights, private entitlements, and security reports use the [private contact](../../SECURITY.md).

## Structure references

The organization was reviewed against [VS Code](https://github.com/microsoft/vscode), [PowerToys](https://github.com/microsoft/PowerToys), and [Ollama](https://github.com/ollama/ollama): product-first entry points, distinct documentation, clear downloads, contribution/security guidance, and repository automation. Their licenses, trademarks, support commitments, and feature claims do not transfer to this project.

Platform references: [GitHub licensing](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository) · [GitHub releases and tags](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases).

</details>

<details name="readme-language" open>
<summary><strong>简体中文</strong></summary>

## 分支和标签职责

| 引用 | 职责 | 更新规则 |
| --- | --- | --- |
| `main` | 当前产品文档、发行导航、清单与保全检查 | 审核变更并通过仓库检查，使用普通前向提交 |
| `legacy-v0.0.3` | 保全的基础项目根目录 | 保留已核对的[标签指向](../releases/TAGS.md)，原始来源哈希对应关系另行存档 |
| `openketupamk-v*` | 产品发行快照 | 已发布标签固定指向原提交 |
| `openketupamk-runtime-v*` | Runtime 发行快照 | 已发布标签固定指向原提交 |
| `openketupamk-kernel-legacy-v*` | 仍保留的 Linux 兼容快照 | 保留标签不移动；已撤下 EL8 1.0.2 以固定源码提交表示 |
| `openketupamk-beta` | 历史 Beta | 保留既有指向 |

本次检查时，仅 `main` 作为公开工作分支。标签是固定引用，不是工作分支；历史标签可能显示原发行目录，而非当前 `main` 布局。[标签映射](../../releases/tag-map.json)是保全基准，不为调整页面外观而重指向旧标签。

仓库规则防止删除或强制推送 `main`，并防止更新或删除基础项目、产品、Runtime、兼容版及 Beta 标签命名空间。这些保护不强制所有变更走 PR，也不等于强制外部审核。推送与 PR 均执行自动完整性检查。

## 保全基础项目

`history/Ketupa_v0.0.3/` 保留完整基础项目，Git tree 固定为 `ea29d263d3a6c98b62ef9cb17c326523e5cc383b`。原 111 个文件的路径、模式、字节、作者署名、LICENSE 与 NOTICE 保持原样；历史说明和纠正写在归档旁的指南中，两个来源仓库的提交历史继续保留。

## 发布产品版本

1. 确定版本、平台与 ABI、授权范围和验收标准。产品标签采用 `openketupamk-vX.Y.Z`；独立 Runtime 使用 `openketupamk-runtime-vX.Y.Z`。保留仍存在的兼容标签指向，不恢复已撤下的 EL8 1.0.2 标签。标准版和 EL8 安装包统一放到对应主发行页。
2. 在相应环境构建安装包，保全构建记录、依赖清单、对应源码与声明、签名及验收依据。声明支持实装或升级前要实际验证；商用前完成[商业交付审查](REVIEW.md)。
3. 在 GitHub 草稿中暂存通过核验的包。下载按 Windows EXE → 标准 Linux DEB/TAR.GZ → EL8 RPM/DEB/TAR.GZ/RUN 排列，缺失格式不列出。源码快照单列，不夹带私钥、管理员凭据或客户 LIC。
4. 清单记录准确文件名、大小、SHA-256 和 GitHub 附件 ID；标签映射记录固定提交；展示目录记录版本顺序和状态。运行 `python3 tools/render_release_docs.py --write` 和 `python3 tools/check_repository.py`，检查中英文说明与 GitHub 发行页预览。
5. 按实际状态发布，例如预览版保持 pre-release。上线后对照实际附件哈希、逐一验证直链，检查文档提交已同步到 `main`。功能改动使用新版本或明确修订，不静默换包，不移动旧标签。
6. 整理历史镜像前先核对主版本副本逐字节相同，再隐藏重复入口；保留源码标签、来源记录与原摘要。纯文档修改不新增或改动标签。

公开发行说明提供下载入口、适用系统、功能范围和安装方法。工程日志和测试记录保存在内部维护工作区。

## Markdown 文档归属

新增文档前先查[目录地图](../PROJECT_MAP.md)。根目录中英文 README 分开，`docs/` 内维护指南同页双语。每个发行只设一个主说明，平台限制分栏写清楚。生成的下载表和校验区通过清单与展示目录更新；如需纠正旧文，应写在现行导航或解释页，原始归档和法律文本保持原字节。

统一描述为“可选接入 AI/LLM 的工程自动化平台”，注明输入、原生操作、输出与依赖，区分生成、执行和验收。不向历史版本倒灌现行功能声明。使用 `python3 tools/documentation.py --write` 更新完整索引；智能体维护也遵守 [LLM 契约](../ai/LLM_GUIDE.md)。

## 法律与运营记录

正式 LICENSE/EULA 文本和修订应可追溯。网站更新不追溯改变已接受的协议或历史已授予权利。商业交付需要核实法律主体、授权依据、实际数据处理告知、支持条款，以及逐版本依赖/源码覆盖。未核实事项不标记为完成。

公开 Issue 接收脱敏产品和文档反馈。权利、私有授权和安全报告使用[私密联系渠道](../../SECURITY.md)。

## 架构参考

本次参考 [VS Code](https://github.com/microsoft/vscode)、[PowerToys](https://github.com/microsoft/PowerToys) 与 [Ollama](https://github.com/ollama/ollama) 的产品首页、独立文档、清晰下载、贡献/安全说明和仓库自动化组织方式。其许可、商标、支持承诺及功能声明不转移到本项目。

平台依据：[GitHub 许可说明](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository) · [GitHub 发行与标签](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases)。

</details>
