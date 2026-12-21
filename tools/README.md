# 仓库检查 / Repository checks

[Home / 项目主页](../README.md) · [Documentation / 文档](../docs/README.md)

点击语言标题即可在本页切换；另一语言会自动折叠。 / Select a language below; the other section collapses on this page.

<details name="readme-language">
<summary><strong>English</strong></summary>

From a full Git checkout with its original history and tags, run:

```bash
python3 tools/check_repository.py
```

The checker uses the Python standard library. It verifies the complete 111-file foundation, 17 preserved distribution records, the designated public client LIC, public installers, historical metadata, tag targets, generated release tables, third-party hashes, document links and known secret patterns. It does not execute archived code, installers, licensing operations or EDA workflows.

After reviewing `releases/catalog.json` and `releases/manifest.json`, run `python3 tools/render_release_docs.py --write` to refresh the generated sections. `python3 tools/render_release_docs.py --github-notes` prints the canonical preview notes without contacting GitHub or publishing anything.

After changing Markdown, run `python3 tools/documentation.py --write` to regenerate `docs/CONTENTS.md` and `docs/navigation.json`; `--check` verifies without writing. The full checker also enforces complete Markdown coverage and canonical LLM routes. These checks add navigation coverage without relaxing archive, license, tag or installer-preservation checks. [AI/LLM reading rules](../AGENTS.md) · [Documentation style](../docs/governance/README.md).

With Node.js 22+ and an authenticated Git credential helper, `node tools/sync_release_notes.mjs --check` compares the live Releases pages without editing them. After the reviewed docs are committed and pushed, `--apply` updates titles and descriptions only; `--verify` checks the result. It verifies tags and assets before editing and saves prior descriptions locally for rollback.

Tag-map commits must be full commit hashes. A tagged publication snapshot may use `self` for its own HEAD; after tagging, the next `main` commit records the concrete hash. The checker still requires the resolved local tag to match and never relaxes the six original tag baselines. The sanitized compatibility acceptance record distinguishes supplied prior tests from publication checks.

GitHub Actions runs the same command. A shallow clone must fetch the original history and tags before validation. Changes to published artifact baselines require explicit review; editing a manifest alone must not redefine the preserved foundation.

The redundant standalone EL8 1.0.2 tag is retired into the main 1.0.2 release. Its original commit remains pinned in the unchanged tag map and reachable from main. The checker requires this one retired tag to be absent and the original source commit to remain available; all other published tag targets and installer identities are still verified. Do not recreate the retired tag with `git push --tags`.

</details>

<details name="readme-language" open>
<summary><strong>简体中文</strong></summary>

在包含完整原始历史和标签的 Git 副本根目录执行：

```bash
python3 tools/check_repository.py
```

脚本仅使用 Python 标准库，核对 111 个基础项目文件、17 个发行保全记录、指定公开客户端 LIC、公开安装包、历史元数据、标签指向、生成的发行表格、第三方哈希、文档链接和已知凭据特征。不执行归档代码、安装器、授权操作或 EDA 工作流。

审核 `releases/catalog.json` 和 `releases/manifest.json` 后，执行 `python3 tools/render_release_docs.py --write` 刷新生成区块。`python3 tools/render_release_docs.py --github-notes` 仅打印统一版 GitHub 说明预览，不访问 GitHub 或执行发布。

修改 Markdown 后运行 `python3 tools/documentation.py --write`，更新 `docs/CONTENTS.md` 和 `docs/navigation.json`；`--check` 只校验。总检查器同时要求全部 Markdown 纳入索引及 LLM 主路径完整；新增覆盖不放宽归档、许可、标签或安装包保全规则。[AI/LLM 阅读规则](../AGENTS.md) · [文档写作规范](../docs/governance/README.md)。

使用 Node.js 22+ 和已登录的 Git 凭据助手时，`node tools/sync_release_notes.mjs --check` 只对照 GitHub 发行页。审核后的说明提交并推送后，`--apply` 仅同步标题和正文，`--verify` 核对结果。操作前检查标签和附件，原说明在本机保留回退副本。

标签映射应记录完整提交哈希；已打标签的发布快照可使用 `self` 表示自身 HEAD，后续 `main` 提交改记具体哈希。检查器仍要求本地标签解析一致，不放宽六个原有标签基准。兼容版脱敏验收记录区分提供的既往测试与本次发布核验。

GitHub Actions 执行相同命令。浅克隆需先取得原始历史和标签。已发布文件基准的变更需要明确审核，不应只修改清单就重新定义基础项目的保全依据。

重复的独立 EL8 1.0.2 标签已并入主 1.0.2 发行。原提交继续由未改变的标签映射固定，并从 main 历史保持可达。检查器要求这一条已撤下标签不存在、原源码提交仍可访问；其他已发布标签指向和全部安装包身份仍严格核验。不要用 `git push --tags` 重新创建已撤下标签。

</details>
