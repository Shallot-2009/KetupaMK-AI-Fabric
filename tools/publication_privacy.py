"""Resolve reviewed history IDs and verify the current public attachment records.

Historical snapshots keep their original fields and checksums. A separately
pinned record describes the authorized ID mapping and current attachments.
"""
from functools import lru_cache
import hashlib
import json
import re

HISTORY_MAP_SHA256 = '4b1bf1887f970e4419da40ebcb02f69dd0fb9ef608b99c90746acdd7cf29c007'
PUBLICATION_REVISION_SHA256 = '9ce3440e01c4e74bb634a654feb6054ff640fb3e993e3ba4cd4e67702cb82921'


def pinned_json(root, name, digest):
    data = (root / name).read_bytes()
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError('Reviewed publication record changed: ' + name)
    return json.loads(data)


@lru_cache(maxsize=4)
def history_map(root):
    record = pinned_json(root, 'releases/history-privacy-map-20261130.json', HISTORY_MAP_SHA256)
    mapping = record['commits']
    if record['date'] != '2026-11-30' or not all(
        re.fullmatch(r'[0-9a-f]{40}', old) and re.fullmatch(r'[0-9a-f]{40}', new)
        and new != '0' * 40 for old, new in mapping.items()
    ):
        raise ValueError('Invalid reviewed history correspondence')
    return mapping


def resolved_ref(root, value):
    mapping = history_map(root)
    return re.sub(r'(?<![0-9a-f])[0-9a-f]{40}(?![0-9a-f])',
                  lambda match: mapping.get(match[0], match[0]), value)


def verify_current_publication(root, require, git, language_sections, checksum_map):
    revision = pinned_json(root, 'releases/privacy-revision-20261130.json', PUBLICATION_REVISION_SHA256)
    require(revision['history_map_sha256'] == HISTORY_MAP_SHA256, 'Publication history map mismatch')
    require(hashlib.sha256((root / revision['source_manifest']).read_bytes()).hexdigest()
            == revision['source_manifest_sha256'], 'Historical publication snapshot changed')
    manifest = json.loads((root / 'releases/manifest.json').read_text('utf-8'))
    repository = 'Shallot-2009/KetupaMK-AI-Fabric'
    require(manifest['repository'] == revision['repository'] == repository, 'Publication repository changed')
    require(manifest['synchronized_on'] == revision['date'] == '2026-11-30', 'Publication revision date changed')
    expected = {(row['tag'], row['name']): row for row in revision['published_assets']}
    before = {(row['tag'], row['name']): row for row in revision['observed_before_assets']}
    changes = {(row['release'], row['name']): row for row in revision['asset_revisions']}
    require(len(expected) == len(before) == 26 and set(expected) == set(before), 'Public package membership changed')
    require(len(changes) == 15 and set(changes) <= set(expected), 'Reviewed privacy repair scope changed')
    for key, asset in expected.items():
        previous = before[key]
        if key in changes:
            change = changes[key]
            require(previous['sha256'] == change['oldSha256'] and previous['id'] == change['oldAssetId'],
                    'Pre-maintenance public identity mismatch')
            require(asset['sha256'] == change['newSha256'] and asset['id'] == change['newAssetId']
                    and asset['bytes'] == change['bytes'], 'Maintained public identity mismatch')
        else:
            require(asset == previous, 'Unrelated public package changed')
    observed = {}
    for release in manifest['releases']:
        tag = release['tag']
        notes = language_sections((root / f'docs/releases/{tag}.md').read_text('utf-8'))
        for asset in release['assets']:
            key = (tag, asset['name'])
            require(key in expected and key not in observed, 'Unexpected or duplicate public attachment')
            pinned = expected[key]
            require(asset['size_bytes'] == pinned['bytes'] and asset['sha256'] == pinned['sha256']
                    and asset['github_asset_id'] == pinned['id'], 'Current attachment identity changed')
            url = f'https://github.com/{repository}/releases/download/{tag}/{asset["name"]}'
            require(asset['download_url'] == pinned['url'] == url, 'Current download URL changed')
            require(re.fullmatch(r'[0-9a-f]{64}', asset['sha256']) and asset['size_bytes'] > 0,
                    'Invalid current package size or digest')
            for note in notes.values():
                require(url in note and asset['sha256'] in note, 'Maintained bilingual release note is stale: ' + tag)
            observed[key] = asset
    require(set(observed) == set(expected), 'Current catalog omits a public attachment')
    require(checksum_map('SHA256SUMS') == {a['name']: a['sha256'] for a in observed.values()},
            'Current SHA256SUMS disagrees with current attachments')
    mapping = json.loads((root / 'releases/tag-map.json').read_text('utf-8'))
    require(mapping['tags'] == revision['current_tags'], 'Pinned current tag map changed')
    require({r['tag'] for r in mapping['tags']} == {r['tag'] for r in manifest['releases']} | {'legacy-v0.0.3'},
            'Current tags and releases disagree')
    for row in mapping['tags']:
        require(git('rev-parse', row['tag'] + '^{commit}').decode().strip() == row['commit'],
                'Protected published tag target changed: ' + row['tag'])
    for name in ['README.md', 'README.zh-CN.md']:
        home = (root / name).read_text('utf-8')
        for key, asset in expected.items():
            if key[0] == 'openketupamk-v1.0.3':
                require(asset['url'] in home, 'Current installer missing from product README')
    return len(observed)
