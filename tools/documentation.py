#!/usr/bin/env python3
"""Generate and verify complete, role-aware public Markdown navigation."""

import argparse
import json
from pathlib import Path
import posixpath
import re
import subprocess


ROOT = Path(__file__).resolve().parents[1]
FROZEN = {
    'EULA.md', 'LICENSE.md',
    'docs/provenance/Ketupa-AI-Fabric-README.before-migration.md',
    'docs/provenance/internal-test-README.before-flattening.md',
    'docs/provenance/third-party-README.before-review.md',
    'history/Ketupa_v0.0.3/README.md',
}
READ_ORDER = ['README.zh-CN.md', 'docs/product/README.md',
              'docs/installation/README.md', 'licenses/README.md',
              'docs/quickstart/README.md', 'docs/workflows/README.md',
              'docs/workflows/RESULTS.md', 'docs/ai/README.md',
              'docs/ai/LLM_GUIDE.md']
ROUTES = {
    'install_windows': ['docs/installation/WINDOWS.md', 'docs/releases/README.md'],
    'install_linux': ['docs/installation/LINUX.md', 'docs/releases/README.md'],
    'prepare_project': ['docs/quickstart/README.md', 'docs/ai/LLM_GUIDE.md'],
    'batch_channels_signoff_bbs_hspice_ads': ['docs/workflows/README.md', 'docs/workflows/COMMANDS.md'],
    'eye_mask_acceptance': ['docs/workflows/RESULTS.md'],
    'connect_llm': ['docs/ai/README.md', 'docs/ai/PROMPTS.md'],
    'measured_engineering_cases': ['docs/engineering-case-studies/README.md',
                                   'docs/engineering-case-studies/RUN_RESULTS.md',
                                   'docs/engineering-case-studies/PROMPTS.md'],
    'diagnose': ['docs/troubleshooting/README.md', 'SECURITY.md'],
    'maintain_publication': ['AGENTS.md', 'docs/governance/README.md', 'tools/README.md'],
    'historical_records': ['history/README.md', 'docs/provenance/README.md'],
}
LABELS = {
    'entry': ('Product and reading entry', '产品与阅读入口'),
    'product': ('Capabilities and boundaries', '能力与边界'),
    'installation': ('Installation and authorization', '安装与授权'),
    'workflow': ('Engineering workflow and acceptance', '工程流程与验收'),
    'ai': ('AI/LLM connection and contracts', 'AI/LLM 接入与契约'),
    'case-study': ('Measured engineering cases', '工程实测案例'),
    'troubleshooting': ('Diagnosis and security', '排障与安全'),
    'release': ('Version-specific distribution record', '逐版本发行记录'),
    'maintenance': ('Maintenance and source records', '维护与来源记录'),
    'legal': ('Preserved legal text', '保留的法律文本'),
    'historical': ('Frozen historical snapshot', '冻结的历史快照'),
}


def role(path):
    if path in {'EULA.md', 'LICENSE.md'}:
        return 'legal'
    if path in FROZEN:
        return 'historical'
    if path.startswith('docs/product/'):
        return 'product'
    if path.startswith(('docs/installation/', 'licenses/')):
        return 'installation'
    if path.startswith(('docs/workflows/', 'docs/quickstart/')):
        return 'workflow'
    if path.startswith('docs/engineering-case-studies/'):
        return 'case-study'
    if path.startswith('docs/ai/'):
        return 'ai'
    if path == 'SECURITY.md' or path.startswith('docs/troubleshooting/'):
        return 'troubleshooting'
    if path.startswith('docs/releases/'):
        return 'release'
    if path in {'README.md', 'README.zh-CN.md', 'AGENTS.md', 'docs/README.md',
                'docs/PROJECT_MAP.md', 'docs/CONTENTS.md'}:
        return 'entry'
    return 'maintenance'


def inventory(root):
    names = subprocess.check_output(
        ['git', 'ls-files', '--cached', '--others', '--exclude-standard', '-z'], cwd=root
    ).decode('utf-8').split('\0')
    paths = {n for n in names if n.endswith('.md') and (root / n).is_file()}
    paths.add('docs/CONTENTS.md')
    rows = []
    for name in sorted(paths):
        if name == 'docs/CONTENTS.md':
            title = '全部文档索引 / Complete documentation index'
        else:
            text = (root / name).read_text(encoding='utf-8')
            title_match = re.search(r'^#{1,2}\s+(.+)$', text, re.M)
            if not title_match:
                raise ValueError('Markdown document has no title: ' + name)
            title = title_match[1].strip()
        rows.append({'path': name, 'title': title, 'role': role(name),
                     'status': 'frozen' if name in FROZEN else 'maintained',
                     'version_scope': 'exact-release-only' if name.startswith('docs/releases/openketupamk-')
                     else 'historical-or-legal' if name in FROZEN
                     else '1.0.4-examples' if role(name) in {'workflow', 'ai'} else 'see-document'})
    known = {row['path'] for row in rows}
    for name in [*READ_ORDER, *(p for paths in ROUTES.values() for p in paths)]:
        if name not in known:
            raise ValueError('Navigation target is missing: ' + name)
    return rows


def details(en, zh):
    return ('<details name="readme-language">\n<summary><strong>English</strong></summary>\n\n'
            + en + '\n\n</details>\n\n<details name="readme-language" open>\n'
            '<summary><strong>简体中文</strong></summary>\n\n' + zh + '\n\n</details>\n')


def outputs(root):
    rows = inventory(root)
    payload = {'schema_version': 1, 'runtime_examples': '1.0.4',
               'operating_modes': ['human-configured-automation', 'llm-assisted-controlled-orchestration'],
               'read_order': READ_ORDER, 'routes': ROUTES, 'documents': rows}
    bodies = []
    for zh in (False, True):
        heading = ('本索引覆盖仓库全部 Markdown，按职责分类。冻结原件用于历史或法律依据，不当作现行操作指南。工作流与 AI 示例以 1.0.4 为范围，旧版只使用其自身帮助/模板。' if zh else
                   'This index covers every repository Markdown document by role. Frozen originals are historical/legal evidence, not current operating instructions. Workflow/AI examples target 1.0.4; older releases require their own help/templates.')
        table = [heading, '', ('建议顺序：安装与授权 → 首个工程 → 批量工作流 → 结果验收 → 可选 AI 接入。' if zh else
                              'Recommended order: install/authorize → first project → batch workflow → result acceptance → optional AI integration.'), '']
        for category, labels in LABELS.items():
            group = [row for row in rows if row['role'] == category]
            if not group:
                continue
            table.extend(['## ' + labels[zh], '', '| 文档 | 状态 / 范围 |' if zh else '| Document | Status / scope |', '| --- | --- |'])
            for row in group:
                target = posixpath.relpath(row['path'], 'docs')
                title = row['title'].replace('|', '\\|')
                state = ('冻结原件' if zh else 'Frozen') if row['status'] == 'frozen' else ('维护中' if zh else 'Maintained')
                table.append(f'| [{title}]({target}) | {state} · `{row["version_scope"]}` |')
            table.append('')
        bodies.append('\n'.join(table).rstrip())
    return {
        'docs/navigation.json': json.dumps(payload, ensure_ascii=False, indent=2) + '\n',
        'docs/CONTENTS.md': '# 全部文档索引 / Complete documentation index\n\n'
                            '[文档 / Docs](README.md) · [机器导航 / Machine navigation](navigation.json)\n\n'
                            '<!-- Generated by tools/documentation.py; edit canonical documents instead. -->\n\n'
                            + details(*bodies),
    }


def verify(root=ROOT):
    expected = outputs(root)
    for name, value in expected.items():
        path = root / name
        if not path.is_file() or path.read_text(encoding='utf-8') != value:
            raise ValueError('Documentation navigation is stale: ' + name)
    for name in READ_ORDER:
        if f']({name})' not in (root / 'llms.txt').read_text(encoding='utf-8') and name not in {
                'README.zh-CN.md', 'licenses/README.md'}:
            raise ValueError('LLM entry omits a canonical guide: ' + name)
    return len(inventory(root))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    parser.add_argument('--check', action='store_true', help='Check without writing (default)')
    args = parser.parse_args()
    if args.write and args.check:
        parser.error('--write and --check are mutually exclusive')
    if args.write:
        for name, value in outputs(ROOT).items():
            (ROOT / name).write_text(value, encoding='utf-8', newline='\n')
    print(f'{verify()} Markdown documents covered by role-aware navigation')


if __name__ == '__main__':
    main()
