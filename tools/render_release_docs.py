#!/usr/bin/env python3
"""Render only the current public navigation, tables and GitHub release notes."""

import argparse
import json
from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://github.com/Shallot-2009/KetupaMK-AI-Fabric'
LEGACY_102 = 'openketupamk-kernel-legacy-v1.0.2'
GROUPS = ('windows', 'standard', 'legacy')
FORMATS = {'windows': ('EXE',), 'standard': ('DEB', 'TAR.GZ'),
           'legacy': ('RPM', 'DEB', 'TAR.GZ', 'RUN')}
LABEL = {'en': ('Windows x64', 'Linux x64 · standard', 'Linux x64 · EL8-compatible'),
         'zh': ('Windows x64', 'Linux x64 · 标准版', 'Linux x64 · EL8 旧内核')}
STATE = {
    'current-preview': ('Current preview', '当前预览'),
    'historical-preview': ('Historical preview', '历史预览'),
    'historical-release': ('Historical release', '历史正式发行'),
    'historical-runtime': ('Historical Runtime', '历史独立 Runtime'),
    'historical-beta': ('Historical Beta', '历史 Beta'),
    'draft-archive': ('Historical source; installers in parent release', '历史源码；安装包归入主发行页'),
    'source-archive': ('Source snapshot only', '仅源码快照'),
}
CHUNKS = re.compile(r'(<details name="readme-language"(?: open)?>\s*'
                    r'<summary><strong>(English|简体中文)</strong></summary>)(.*?)(</details>)', re.S)


def read(root, filename):
    return json.loads((root / filename).read_text(encoding='utf-8'))


def load(root):
    catalog = read(root, 'releases/catalog.json')
    manifest = read(root, 'releases/manifest.json')
    mapped = read(root, 'releases/tag-map.json')
    public, editorial = catalog['public_order'], catalog['releases']
    releases = {r['tag']: r for r in manifest['releases']}
    tags = {r['tag']: r['commit'] for r in mapped['tags']}
    archives = {r['tag']: r for r in catalog['archives']}
    if (catalog['schema_version'] != 1 or len(public) != len(set(public))
            or set(public) != set(editorial) or set(public) & set(archives)
            or set(tags) != set(public) | set(archives)
            or set(releases) != set(public) | {t for t in archives if t in releases}
            or len(releases) != len(manifest['releases'])):
        raise ValueError('Catalog, public releases and tag-map membership do not agree')
    versions = [tuple(map(int, t.rsplit('v', 1)[1].split('.'))) for t in public
                if re.fullmatch(r'openketupamk-v\d+\.\d+\.\d+', t)]
    kinds = [('product' if re.fullmatch(r'openketupamk-v\d+\.\d+\.\d+', t) else
              'runtime' if t.startswith('openketupamk-runtime-') else 'beta' if t == 'openketupamk-beta'
              else 'unknown') for t in public]
    if versions != sorted(versions, reverse=True) or kinds != sorted(kinds, key=('product', 'runtime', 'beta', 'unknown').index) or 'unknown' in kinds:
        raise ValueError('Public display order must be descending product versions, Runtime, then Beta')
    if not public or editorial[public[0]]['state'] != 'current-preview' or sum(
            item['state'] == 'current-preview' for item in editorial.values()) != 1:
        raise ValueError('Expected one current preview, at the top of the public index')
    for tag in public:
        state = editorial[tag]['state']
        if releases[tag]['prerelease'] != (state in {'current-preview', 'historical-preview', 'historical-beta'}):
            raise ValueError('Release status disagrees with catalog: ' + tag)
        groups(releases[tag]['assets'])
    for tag, row in archives.items():
        if row['state'] == 'draft-archive' and (releases[tag].get('visibility') != row['state']
                or releases[tag].get('canonical_tag') != row['canonical_tag'] or row['canonical_tag'] not in public):
            raise ValueError('Archive record has no canonical public release: ' + tag)
    retired = [row for row in archives.values() if row.get('tag_retired')]
    if (len(retired) != 1 or retired[0]['tag'] != LEGACY_102
            or retired[0]['canonical_tag'] != 'openketupamk-v1.0.2'
            or retired[0]['source_commit'] != tags[LEGACY_102]
            or retired[0]['original_tag_object'] != '2cf1fc2e8f50b7d8980286e01bdef9957accc83c'):
        raise ValueError('Only the reviewed 1.0.2 legacy tag may be replaced by its pinned source commit')
    return catalog, manifest, releases, tags


def groups(assets):
    result = {group: {} for group in GROUPS}
    for row in assets:
        file = row['name'].lower()
        fmt = 'TAR.GZ' if file.endswith('.tar.gz') else file.rsplit('.', 1)[-1].upper()
        group = 'legacy' if 'kernel-legacy' in file else 'windows' if fmt == 'EXE' else 'standard'
        if fmt not in FORMATS[group] or fmt in result[group]:
            raise ValueError('Unexpected or duplicate installer format: ' + row['name'])
        result[group][fmt] = row
    return {group: [(fmt, result[group][fmt]) for fmt in FORMATS[group] if fmt in result[group]] for group in GROUPS}


def title(label, assets):
    return f'KetupaMK {label} · Windows / Linux x64' + (' / EL8' if groups(assets)['legacy'] else '')


def state_text(state, lang):
    return STATE[state][lang == 'zh']


def choose_public_rows(catalog, releases, lang, prefix):
    header = 'Version · Status' if lang == 'en' else '版本 · 状态'
    rows = ['| ' + ' | '.join((header, *LABEL[lang])) + ' |', '| --- | --- | --- | --- |']
    for tag in catalog['public_order']:
        item = catalog['releases'][tag]
        links = [f'[{item["label"]}]({prefix}{tag}.md) · {state_text(item["state"], lang)}']
        for packages in groups(releases[tag]['assets']).values():
            links.append(' · '.join(f'[{fmt}]({row["download_url"]})' for fmt, row in packages) or '—')
        rows.append('| ' + ' | '.join(links) + ' |')
    return '\n'.join(rows)


def details(en, zh):
    return (f'<details name="readme-language">\n<summary><strong>English</strong></summary>\n\n{en}\n\n</details>\n\n'
            f'<details name="readme-language" open>\n<summary><strong>简体中文</strong></summary>\n\n{zh}\n\n</details>\n')


def source_links(reference):
    archive = reference if re.fullmatch(r'[0-9a-f]{40}', reference) else 'refs/tags/' + reference
    return f'[ZIP]({BASE}/archive/{archive}.zip) / [TAR.GZ]({BASE}/archive/{archive}.tar.gz)'


def source_ref(root, tag):
    catalog, _, _, _ = load(root)
    retired = next((row for row in catalog['archives'] if row['tag'] == tag and row.get('tag_retired')), None)
    return retired['source_commit'] if retired else tag


def retire_snapshot_urls(text, catalog):
    for row in catalog['archives']:
        if not row.get('tag_retired'):
            continue
        text = text.replace(f'{BASE}/tree/{row["tag"]}', f'{BASE}/tree/{row["source_commit"]}')
        text = text.replace(f'{BASE}/archive/refs/tags/{row["tag"]}.', f'{BASE}/archive/{row["source_commit"]}.')
    return text


def tag_index(catalog, tags, lang):
    zh = lang == 'zh'
    order = ('产品版本由新到旧，其后是独立 Runtime 与 Beta。EL8 源码归档并入所属版本，不再单列重复标签。' if zh else
             'Product versions descend numerically, followed by standalone Runtime and Beta. EL8 source archives are included with their parent version, without duplicate tags.')
    platform = 'GitHub 原生 Tags 页按平台规则排列；这里是手工维护的版本顺序。源码归档不是安装包。' if zh else 'GitHub orders its native Tags page independently; this is the maintained version order. Source snapshots are not installers.'
    heading = '| 标签 | 状态 | 固定提交 | 安装包 | 源码 |' if zh else '| Tag | Status | Pinned commit | Installers | Source |'
    table = [heading, '| --- | --- | --- | --- | --- |']

    def row(tag, state, target, child=False):
        commit = tags[tag]
        prefix = '↳ ' if child else ''
        sources = source_links(tag)
        for archive in catalog['archives']:
            if archive.get('canonical_tag') == tag and archive.get('tag_retired'):
                ref = archive['source_commit']
                sources += f'<br>EL8 [`{ref[:12]}`]({BASE}/tree/{ref}) · {source_links(ref)}'
        return (f'| {prefix}[`{tag}`]({BASE}/tree/{tag}) | {state_text(state, lang)} '
                f'| [`{commit[:12]}`]({BASE}/commit/{commit}) | {target} | {sources} |')

    for tag in catalog['public_order']:
        title_link = '发行页' if zh else 'Release'
        release_link = f'[{title_link}]({BASE}/releases/tag/{tag})'
        table.append(row(tag, catalog['releases'][tag]['state'], release_link))
        for archive in catalog['archives']:
            if archive.get('canonical_tag') == tag and not archive.get('tag_retired'):
                table.append(row(archive['tag'], archive['state'], release_link, child=True))
    standalone = [archive for archive in catalog['archives'] if not archive.get('canonical_tag')]
    if standalone:
        table.extend(('', '### 独立历史归档' if zh else '### Standalone archives', '', heading, '| --- | --- | --- | --- | --- |'))
        table.extend(row(archive['tag'], archive['state'], '—') for archive in standalone)
    use = ('按源码查历史，按[下载索引](README.md)安装产品。现行 [CIR 自动化](../workflows/README.md)与 [AI/LLM 接入](../ai/README.md)说明不改变历史标签的功能范围。' if zh else
           'Use source references for history and the [download index](README.md) to install. Current [CIR automation](../workflows/README.md) and [AI/LLM integration](../ai/README.md) guides do not change historical feature scope.')
    return '\n'.join((order, '', platform, '', *table, '', use))


def guide_blocks(text, assets, seed_missing=False, guide_tag=None):
    ordered = [(group, fmt, row) for group, packages in groups(assets).items() for fmt, row in packages]

    def normalize(match):
        lang = 'zh' if match[2] == '简体中文' else 'en'
        body = match[3]
        if guide_tag:
            current = guide_tag == 'openketupamk-v1.0.4'
            intro = ('本页记录这一版本的准确安装包、校验值和验证范围。先选一种格式，再校验、安装和激活。' if current else
                     '本页是指定旧版本的下载与范围记录，使用该版本随包帮助和模板；不要把现行 1.0.4 工作流直接当作旧版接口。') if lang == 'zh' else (
                     'This page identifies the exact version, packages, checksums and verification scope. Choose one format, verify it, then install and activate.' if current else
                     'This is a historical version-specific download and scope record. Use that installer\'s help/templates; current 1.0.4 workflow instructions do not backport features.')
            next_links = ('[安装步骤](../installation/README.md) · [首个工程](../quickstart/README.md) · [可选 AI/LLM 接入](../ai/README.md)' if lang == 'zh' else
                          '[Installation](../installation/README.md) · [First project](../quickstart/README.md) · [Optional AI/LLM integration](../ai/README.md)')
            note = '<!-- version-reading:start -->\n' + intro + '\n\n' + next_links + '\n<!-- version-reading:end -->'
            body = re.sub(r'\s*<!-- version-reading:start -->.*?<!-- version-reading:end -->\s*', '\n\n', body, flags=re.S)
            body = '\n\n' + note + '\n\n' + body.lstrip()
        table = ['<!-- current-assets:start -->',
                 '| 环境 | 格式 | 安装包 | 字节数 |' if lang == 'zh' else '| Environment | Format | Installer | Bytes |',
                 '| --- | --- | --- | ---: |']
        for group, fmt, row in ordered:
            table.append(f'| {LABEL[lang][GROUPS.index(group)]} | {fmt} | '
                         f'[{row["name"]}]({row["download_url"]}) | {row["size_bytes"]:,} |')
        table.append('<!-- current-assets:end -->')
        marker = r'<!-- current-assets:start -->\n.*?\n<!-- current-assets:end -->'
        if re.search(marker, body, re.S):
            body, n = re.subn(marker, lambda _: '\n'.join(table), body, flags=re.S)
        else:
            download_tables = [m for m in re.finditer(r'(?m)^(?:\|[^\n]*\n)+', body) if '/releases/download/' in m[0]]
            n = len(download_tables)
            if n == 1:
                m = download_tables[0]
                body = body[:m.start()] + '\n'.join(table) + '\n' + body[m.end():]
            elif n == 0 and seed_missing:
                body = body.rstrip() + '\n\n' + '\n'.join(table) + '\n\n'
                n = 1
        if n != 1:
            raise ValueError('Expected one installer table per language')
        sums = '\n'.join(['```text', *(f'{row["sha256"]}  {row["name"]}' for _, _, row in ordered), '```'])
        body, n = re.subn(r'(?m)^```text\n(?:[0-9a-f]{64}  [A-Za-z0-9_.-]+\n)+^```', lambda _: sums, body)
        if n == 0 and seed_missing:
            body = body.rstrip() + '\n\n### SHA-256\n\n' + sums + '\n\n'
            n = 1
        if n != 1:
            raise ValueError('Expected one installer SHA-256 block per language')
        return match[1] + body + match[4]

    value, n = CHUNKS.subn(normalize, text)
    if n != 2:
        raise ValueError('Expected both guide languages')
    return value


def document_outputs(root):
    catalog, manifest, releases, tags = load(root)
    output = {}
    for lang, filename in [('en', 'README.md'), ('zh', 'README.zh-CN.md')]:
        text = (root / filename).read_text(encoding='utf-8')
        start, end = '<!-- public-downloads:start -->', '<!-- public-downloads:end -->'
        block = f'{start}\n{choose_public_rows(catalog, releases, lang, "docs/releases/")}\n{end}'
        if start in text:
            text, count = re.subn(start + r'\n.*?\n' + end, lambda _: block, text, flags=re.S)
        else:
            text, count = re.subn(r'(?m)^\| (?:Version|版本) \| Windows x64[^\n]*\n(?:\|[^\n]*\n)+',
                                  lambda _: block + '\n', text)
        if count != 1:
            raise ValueError('Expected one homepage release table: ' + filename)
        output[filename] = text
    index_links = (f'[Project / 项目主页](../../README.md) · [Documentation / 文档](../README.md) · '
                   f'[Tag index / 标签索引](TAGS.md) · [GitHub Releases]({BASE}/releases)')
    info = {'en': 'Choose a version, select one platform/ABI and one package format, then compare its SHA-256 in the version guide. Standard and EL8-compatible Linux are alternative builds, not interchangeable installs. Follow [installation](../installation/README.md) → [first project](../quickstart/README.md) → [CLI workflows](../workflows/README.md) or [AI/LLM orchestration](../ai/README.md). Source snapshots are not installers; see the [tag index](TAGS.md).',
            'zh': '先选版本，再选平台/ABI 与一种格式，对照版本页 SHA-256。标准 Linux 和 EL8 是不同构建，不混装。随后按[安装](../installation/README.md) → [首个工程](../quickstart/README.md) → [命令行工作流](../workflows/README.md)或 [AI/LLM 编排](../ai/README.md)操作。源码快照不是安装包，见[标签索引](TAGS.md)。'}
    output['docs/releases/README.md'] = ('# 版本与下载 / Releases and downloads\n\n' + index_links + '\n\n' + details(*[
        '\n\n'.join((info[lang], '<a id="legacy-linux-' + lang + '"></a>',
                    choose_public_rows(catalog, releases, lang, ''),
                    '[SHA256SUMS](../../SHA256SUMS) · [Installation / 安装指南](../installation/README.md)'))
        for lang in ('en', 'zh')]))
    output['docs/releases/TAGS.md'] = ('# 标签与归档 / Tags and archives\n\n' + index_links.replace('[Tag index / 标签索引](TAGS.md)', '[Downloads / 下载](README.md)') + '\n\n'
                                      + details(*(tag_index(catalog, tags, lang) for lang in ('en', 'zh'))))
    for tag in (*catalog['public_order'], LEGACY_102, 'openketupamk-kernel-legacy-v1.0.3'):
        path = f'docs/releases/{tag}.md'
        source = retire_snapshot_urls((root / path).read_text(encoding='utf-8'), catalog)
        if tag in catalog['public_order']:
            release = releases[tag]
            release['name'] = title(catalog['releases'][tag]['label'], release['assets'])
            assets = release['assets']
        else:
            canonical = 'openketupamk-v1.0.2' if tag == LEGACY_102 else 'openketupamk-v1.0.3'
            assets = [row for row in releases[canonical]['assets'] if 'kernel-legacy' in row['name']]
        output[path] = guide_blocks(source, assets, seed_missing=tag == 'openketupamk-kernel-legacy-v1.0.3', guide_tag=tag)
    output['releases/manifest.json'] = json.dumps(manifest, ensure_ascii=False, indent=2) + '\n'
    output['releases/github-notes.json'] = json.dumps(github_notes(root), ensure_ascii=False, indent=2) + '\n'
    return output


def github_notes(root):
    catalog, _, releases, tags = load(root)
    rows = []
    for tag in catalog['public_order']:
        item, release = catalog['releases'][tag], releases[tag]
        parts = [f'**{state_text(item["state"], "zh")} / {state_text(item["state"], "en")}**',
                 '', item['description']['zh'], '', item['description']['en'], '',
                 '## 安装包 / Installers', '', '| 平台 / Platform | 下载 / Download |', '| --- | --- |']
        headings = ('Windows x64', '标准 Linux / Standard Linux x64', '旧系统 Linux / EL8 x64')
        for heading, packages in zip(headings, groups(release['assets']).values()):
            if packages:
                parts.append(f'| {heading} | ' + ' · '.join(f'[{fmt}]({r["download_url"]})' for fmt, r in packages) + ' |')
        parts.extend(('', '每套环境只选一种安装格式；标准 Linux 与 EL8 不混装。 / Use one format per installation. Do not mix standard and EL8 builds.',
                      '', f'[版本说明与 SHA-256 / Notes and checksums]({BASE}/blob/main/docs/releases/{tag}.md) · '
                      f'[安装指南 / Installation]({BASE}/blob/main/docs/installation/README.md) · '
                      f'[标签索引 / Tag index]({BASE}/blob/main/docs/releases/TAGS.md)',
                      '', '## 源码快照 / Source snapshots', '', source_links(tag) + ' · 源码快照不是安装包 / Not installers.'))
        if tag == 'openketupamk-v1.0.2':
            parts.extend(('', '### 1.0.2 旧内核归档 / EL8 compatibility archive', '',
                          f'原源码提交 / Original source commit: [`{tags[LEGACY_102][:12]}`]({BASE}/tree/{tags[LEGACY_102]})', '',
                          f'[旧内核说明 / EL8 notes]({BASE}/blob/main/docs/releases/{LEGACY_102}.md) · '
                          f'源码快照 / Source: {source_links(tags[LEGACY_102])}', '',
                          '旧内核的 4 个安装包在上方「旧系统 Linux / EL8 x64」一行。 / '
                          'The four EL8 installers are in the EL8 x64 row above.'))
        rows.append({'tag': tag, 'title': title(item['label'], release['assets']), 'prerelease': release['prerelease'],
                     'body': '\n'.join(parts) + '\n'})
    return rows


def verify(root):
    outputs = document_outputs(root)
    for name, expected in outputs.items():
        file = root / name
        if not file.is_file() or file.read_text(encoding='utf-8') != expected:
            raise ValueError('Generated release documentation is stale: ' + name)
    return len(outputs)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--write', action='store_true', help='Refresh derived public tables, tag index and release titles')
    mode.add_argument('--github-notes', action='store_true', help='Print reviewed GitHub notes JSON without publishing')
    args = parser.parse_args()
    if args.github_notes:
        sys.stdout.reconfigure(encoding='utf-8')
        print(json.dumps(github_notes(ROOT), ensure_ascii=False))
    elif args.write:
        for name, expected in document_outputs(ROOT).items():
            (ROOT / name).write_text(expected, encoding='utf-8', newline='\n')
        print(f'{verify(ROOT)} generated release documents checked')
    else:
        print(f'{verify(ROOT)} generated release documents checked')


if __name__ == '__main__':
    main()
