"""Resolve reviewed history IDs and verify the current public attachment records.

Historical snapshots keep their original fields and checksums. A separately
pinned record describes the authorized ID mapping and current attachments.
"""
from functools import lru_cache
import hashlib
import json
import re
from render_release_docs import load as load_catalog, title as release_title, source_ref

HISTORY_MAP_SHA256 = '4b1bf1887f970e4419da40ebcb02f69dd0fb9ef608b99c90746acdd7cf29c007'
PUBLICATION_REVISION_SHA256 = '9ce3440e01c4e74bb634a654feb6054ff640fb3e993e3ba4cd4e67702cb82921'
PRE_CLOCK_PUBLICATION = '3e54572752e2dd763d272e9a4b8e79e0fded3268'
CLOCK_TAG = 'openketupamk-v1.0.4'
ARCHIVED_LEGACY_TAG = 'openketupamk-kernel-legacy-v1.0.2'
UNIFIED_102_TAG = 'openketupamk-v1.0.2'
CLOCK_ASSETS = {
    'Ketupa-Windows-Environment-1.0.4-Windows-x64-Setup.exe': (414818207, '6855ab44e2d392fb8972dc3241bca58e39f3ccac0c9587869f8b869906473ceb'),
    'ketupa-ai-fabric-linux-1.0.4-x64.tar.gz': (393467795, '392a5f76ffba602ffe7c19e5bef66456943951597e6b7545dde662e7d8fc9365'),
    'ketupa-ai-fabric-linux_1.0.4_amd64.deb': (393360878, '3ff7ae6cdb4e37140bcd85ace9863c401a94ebaf6f2c29c20d73126a1798b972'),
    'ketupa-ai-fabric-kernel-legacy-1.0.4-x64.tar.gz': (392722293, '7c4735db21a9d16956a544ea95df1c647fac1aef5385b2413b34735b99e16298'),
    'ketupa-ai-fabric-kernel-legacy_1.0.4_amd64.deb': (392369490, '2eaf2a5fa65529076aa9d5dfcd3245607e49d4b4b6eacc99bb06360b66d9e3db'),
    'ketupa-ai-fabric-kernel-legacy-1.0.4-1.x86_64.rpm': (346657983, '6a81f4f294abfb53bb9797e3c3fbb2a7667d41528a37d6c972dc959cd0d639d6'),
    'ketupa-ai-fabric-kernel-legacy-1.0.4-x64.run': (392723176, 'd2f186752090253c13151546e405d5b80b4818fac4bb6c0aa1dd9306b0d8ee47'),
}
FANIN_REVISION = 'serdes-fanin-public-r1'
FANIN_ASSETS = {
    'ketupa-ai-fabric-linux-1.0.4-x64.tar.gz': (393479653, '29f197520c8f758303248a7b9ec39d610a01c7d52d0b1e9caff5ce91862b0c79', 915414616),
    'ketupa-ai-fabric-linux_1.0.4_amd64.deb': (393376186, 'ae2ee5cbbdef03b241735488fb31ea2b50dc2914ac8d7e661c6777a0f2e87d90', 915414618),
}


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
    baseline = json.loads(git('show', PRE_CLOCK_PUBLICATION + ':releases/manifest.json'))
    dated = json.loads((root / 'releases/clock-refresh-104.json').read_text('utf-8'))
    require(dated['repository'] == repository and dated['tag'] == CLOCK_TAG,
            'Unexpected clock refresh repository or tag')
    require(len(dated['packages']) == 7 and
            {a['name']: (a['size_bytes'], a['sha256']) for a in dated['packages']} == CLOCK_ASSETS,
            'The clock refresh must match the seven reviewed packages')
    old_releases = {r['tag']: r for r in baseline['releases']}
    current_releases = {r['tag']: r for r in manifest['releases']}
    require(len(current_releases) == len(manifest['releases']) and set(old_releases) == set(current_releases),
            'Unexpected release membership change')
    editorial, _, _, _ = load_catalog(root)
    permitted_metadata = {
        ARCHIVED_LEGACY_TAG: {'name': 'KetupaMK 1.0.2 · Archived legacy mirror',
                              'visibility': 'draft-archive', 'canonical_tag': UNIFIED_102_TAG},
    }
    for tag in editorial['public_order']:
        permitted_metadata[tag] = {'name': release_title(editorial['releases'][tag]['label'], current_releases[tag]['assets'])}
    require(all({**row, **permitted_metadata.get(key, {})} == current_releases[key]
                for key, row in old_releases.items() if key != CLOCK_TAG),
            'An older release or its archived mirror identity changed')
    fanin = json.loads((root / 'releases/fanin-public-r1-104.json').read_text('utf-8'))
    require(fanin['repository'] == repository and fanin['tag'] == CLOCK_TAG and fanin['revision'] == FANIN_REVISION,
            'Unexpected fan-in publication identity')
    require(len(fanin['packages']) == 2 and
            {a['name']: (a['size_bytes'], a['sha256'], a['github_asset_id']) for a in fanin['packages']} == FANIN_ASSETS,
            'Current Ubuntu revision must match both reviewed, staged GitHub assets')
    updates = {a['name']: a for a in fanin['packages']}
    pinned_assets = []
    for asset in dated['packages']:
        update = updates.get(asset['name'], asset)
        require(update['download_url'] == asset['download_url'], 'Revision must preserve canonical download filenames')
        pinned_assets.append(update)
    current = current_releases[CLOCK_TAG]
    require(len(pinned_assets) == 7, 'Previous fan-in revision no longer resolves all reviewed assets')
    refresh = pinned_json(root, 'releases/fanin-all-104.json', '26c274958cf1f4b65c0f1b24310cd1c1ab90ecd1ee65823016681fc427dcaf85')
    require(refresh['repository'] == repository and refresh['tag'] == CLOCK_TAG
            and refresh['revision'] == 'serdes-fanin-all104'
            and refresh['previous_revision'] == FANIN_REVISION, 'Unexpected cross-platform fan-in identity')
    assets = refresh['packages']
    previous = {a['name']: a for a in pinned_assets}
    require(len(assets) == 7 and {a['name'] for a in assets} == set(previous)
            and len({a['github_asset_id'] for a in assets}) == 7,
            'Cross-platform refresh must preserve all seven canonical names')
    require(all(a['download_url'] == previous[a['name']]['download_url']
                and a['sha256'] != previous[a['name']]['sha256']
                and a['github_asset_id'] != previous[a['name']]['github_asset_id'] for a in assets),
            'Cross-platform refresh changed a URL or retained an old package')
    networks = pinned_json(root, 'releases/customer-netnames-104.json', '1006423ea2ba96d48e292b542bddbf8c2f60f4f9f62d926bfcd6efdebf2d08d1')
    require(networks['repository'] == repository and networks['tag'] == CLOCK_TAG
            and networks['previous_revision'] == refresh['revision']
            and networks['revision'] == 'customer-netnames104',
            'Unexpected customer network maintenance publication identity')
    published = networks['packages']
    previous_networks = {a['name']: a for a in assets}
    require(len(published) == 7 and {a['name'] for a in published} == set(previous_networks)
            and len({a['github_asset_id'] for a in published}) == 7,
            'The network update must preserve all seven canonical installer names')
    require(all(a['download_url'] == previous_networks[a['name']]['download_url']
                and a['sha256'] != previous_networks[a['name']]['sha256']
                and a['github_asset_id'] != previous_networks[a['name']]['github_asset_id'] for a in published),
            'The network update changed an existing URL or retained an old attachment')
    ports = pinned_json(root, 'releases/port-names-104.json', '8af781485092d6f6524d51456ae5f2521985168fce3dbcc61250ade692bb14a5')
    require(ports['repository'] == repository and ports['tag'] == CLOCK_TAG
            and ports['previous_revision'] == networks['revision'] and ports['revision'] == 'port-names104-final',
            'Unexpected port naming release')
    prior_ports = {a['name']: a for a in published}
    published = ports['packages']
    require(len(published) == 7 and {a['name'] for a in published} == set(prior_ports)
            and len({a['github_asset_id'] for a in published}) == 7,
            'Port naming update must preserve all seven canonical formats')
    require(all(a['download_url'] == prior_ports[a['name']]['download_url']
                and a['sha256'] != prior_ports[a['name']]['sha256']
                and a['github_asset_id'] != prior_ports[a['name']]['github_asset_id'] for a in published),
            'Port naming maintenance changed a canonical URL or kept the previous installer')
    require(current['assets'] == published and current['prerelease'] and current['artifact_revision'] == ports['revision'],
            'Current 1.0.4 release is not bound to the signed port naming installers')
    require(all(current_releases[tag]['name'] == permitted_metadata[tag]['name'] for tag in editorial['public_order']),
            'Release titles do not match the catalog presentation')
    observed = {}
    for release in manifest['releases']:
        tag = release['tag']
        notes = language_sections((root / f'docs/releases/{tag}.md').read_text('utf-8'))
        for asset in release['assets']:
            key = (tag, asset['name'])
            require(key not in observed, 'Duplicate public attachment')
            pinned = expected.get(key)
            if pinned is None:
                # 1.0.3 legacy attachments and 1.0.4 were added after the
                # historical privacy review. Their current identities are
                # independently bound by the baseline and refresh above.
                pinned = {'bytes': asset['size_bytes'], 'sha256': asset['sha256'],
                          'id': asset['github_asset_id'], 'url': asset['download_url']}
            require(isinstance(asset['github_asset_id'], int) and asset['github_asset_id'] > 0,
                    'Invalid GitHub asset ID')
            require(asset['size_bytes'] == pinned['bytes'] and asset['sha256'] == pinned['sha256']
                    and asset['github_asset_id'] == pinned['id'], 'Current attachment identity changed')
            url = f'https://github.com/{repository}/releases/download/{tag}/{asset["name"]}'
            require(asset['download_url'] == pinned['url'] == url, 'Current download URL changed')
            require(re.fullmatch(r'[0-9a-f]{64}', asset['sha256']) and asset['size_bytes'] > 0,
                    'Invalid current package size or digest')
            if tag == ARCHIVED_LEGACY_TAG:
                mirrors = [row for row in current_releases[UNIFIED_102_TAG]['assets']
                           if row['name'] == 'open' + asset['name']]
                require(len(mirrors) == 1 and mirrors[0]['sha256'] == asset['sha256']
                        and mirrors[0]['size_bytes'] == asset['size_bytes'],
                        'Archived 1.0.2 mirror does not match the unified download')
                url = mirrors[0]['download_url']
            for note in notes.values():
                require(url in note and asset['sha256'] in note, 'Maintained bilingual release note is stale: ' + tag)
            observed[key] = asset
    require(set(expected) <= set(observed) and len(observed) == 37,
            'Current catalog omits a public attachment')
    public_assets = {a['name']: a['sha256'] for (tag, _), a in observed.items()
                     if tag != ARCHIVED_LEGACY_TAG}
    require(len(public_assets) == 33 and checksum_map('SHA256SUMS') == public_assets,
            'Current SHA256SUMS disagrees with current attachments')
    mapping = json.loads((root / 'releases/tag-map.json').read_text('utf-8'))
    require(mapping == json.loads(git('show', PRE_CLOCK_PUBLICATION + ':releases/tag-map.json'))
            and all(row in mapping['tags'] for row in revision['current_tags']), 'Pinned current tag map changed')
    require({r['tag'] for r in mapping['tags']} == {r['tag'] for r in manifest['releases']} | {'legacy-v0.0.3'},
            'Current tags and releases disagree')
    for row in mapping['tags']:
        reference = source_ref(root, row['tag'])
        require(git('rev-parse', reference + '^{commit}').decode().strip() == row['commit'],
                'Protected published tag target changed: ' + row['tag'])
        if reference != row['tag']:
            require(not git('for-each-ref', '--format=%(refname)', 'refs/tags/' + row['tag']).strip(),
                    'Retired duplicate tag was recreated: ' + row['tag'])
            git('merge-base', '--is-ancestor', reference, 'HEAD')
    for name in ['README.md', 'README.zh-CN.md']:
        home = (root / name).read_text('utf-8')
        for key, asset in observed.items():
            if key[0] in {UNIFIED_102_TAG, 'openketupamk-v1.0.3', CLOCK_TAG}:
                require(asset['download_url'] in home, 'Current installer missing from product README')
    return len(public_assets)
