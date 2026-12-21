// Synchronize presentation only. No asset, tag, visibility or publication writes.
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import fs from 'node:fs/promises';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const [mode = '--check', ...extra] = process.argv.slice(2);
assert.ok(!extra.length && ['--check', '--apply', '--verify'].includes(mode),
  'Usage: node tools/sync_release_notes.mjs [--check|--apply|--verify]');
const repository = 'Shallot-2009/KetupaMK-AI-Fabric';
const read = async (name) => JSON.parse(await fs.readFile(path.join(root, name), 'utf8'));
const manifest = await read('releases/manifest.json');
const tagMap = await read('releases/tag-map.json');
const catalog = await read('releases/catalog.json');
const entries = new Map(manifest.releases.map((row) => [row.tag, row]));
const run = (command, args, options = {}) => {
  const result = spawnSync(command, args, { cwd: root, encoding: 'utf8', timeout: 20000, windowsHide: true, ...options });
  if (result.status !== 0) throw Error(`${command} did not complete (${result.status ?? result.error?.code ?? 'failed'})`);
  return result.stdout;
};
const notes = await read('releases/github-notes.json');
assert.deepEqual(notes.map((row) => row.tag), catalog.public_order);
for (const row of notes) {
  const release = entries.get(row.tag);
  assert.equal(row.title, release?.name);
  assert.equal(row.prerelease, release.prerelease);
  assert.ok(release.assets.every((asset) => row.body.includes(asset.download_url)),
    `Release notes missing installer links: ${row.tag}`);
}
const token = process.env.KETUPA_RELEASE_ACCESS_TOKEN || run('git', ['credential', 'fill'], {
  input: `protocol=https\nhost=github.com\npath=${repository}.git\n\n`,
  env: { ...process.env, GIT_TERMINAL_PROMPT: '0', GCM_INTERACTIVE: 'Never' },
}).split(/\r?\n/).find((line) => line.startsWith('password='))?.slice(9);
delete process.env.KETUPA_RELEASE_ACCESS_TOKEN;
assert.ok(token, 'Existing GitHub authentication is required');

const apiRoot = `https://api.github.com/repos/${repository}`;
async function api(route, method = 'GET', data) {
  // URL components below come from the pinned tag map and numeric release IDs.
  const result = await fetch(`${apiRoot}${route}`, {
    method,
    headers: {
      Authorization: `Bearer ${token}`, Accept: 'application/vnd.github+json',
      'User-Agent': 'KetupaMK-release-notes', 'X-GitHub-Api-Version': '2022-11-28',
      ...(data ? { 'Content-Type': 'application/json' } : {}),
    },
    body: data ? JSON.stringify(data) : undefined,
    redirect: 'error', signal: AbortSignal.timeout(20000),
  });
  if (!result.ok) throw Error(`${method} ${route} returned HTTP ${result.status}`);
  return result.json();
}

const repo = await api('');
assert.equal(repo.full_name, repository);
assert.equal(repo.id, manifest.repository_id);
assert.equal(repo.default_branch, tagMap.default_branch);
assert.ok(repo.permissions?.push, 'This check needs maintainer access to verify the draft archive');
if (mode === '--apply') {
  assert.equal(run('git', ['status', '--porcelain']).trim(), '', 'Commit the reviewed catalog and docs first');
  const remote = await api(`/git/ref/heads/${repo.default_branch}`);
  assert.equal(remote.object.sha, run('git', ['rev-parse', 'HEAD']).trim(), 'Push the reviewed docs to the primary branch first');
}

async function verifyTags() {
  const refs = await api('/git/matching-refs/tags/');
  const retired = catalog.archives.filter((row) => row.tag_retired);
  assert.equal(retired.length, 1);
  assert.equal(retired[0].tag, 'openketupamk-kernel-legacy-v1.0.2');
  assert.equal(retired[0].canonical_tag, 'openketupamk-v1.0.2');
  assert.equal(retired[0].source_commit, tagMap.tags.find((row) => row.tag === retired[0].tag)?.commit);
  assert.ok(!refs.some((row) => row.ref === `refs/tags/${retired[0].tag}`), 'Retired duplicate tag is still advertised');
  const archivedCommit = await api(`/git/commits/${retired[0].source_commit}`);
  assert.equal(archivedCommit.sha, retired[0].source_commit, 'Original EL8 source commit is unavailable');
  const active = tagMap.tags.filter((row) => !retired.some(({ tag }) => row.tag === tag));
  const relevant = refs.filter((row) => active.some(({ tag }) => row.ref === `refs/tags/${tag}`));
  assert.equal(relevant.length, active.length);
  for (const row of relevant) {
    let ref = row.object;
    for (let depth = 0; ref.type === 'tag' && depth < 4; depth++)
      ref = (await api(`/git/tags/${ref.sha}`)).object;
    const pinned = tagMap.tags.find(({ tag }) => row.ref === `refs/tags/${tag}`);
    assert.equal(ref.type, 'commit');
    assert.equal(ref.sha, pinned.commit, `Published tag moved: ${pinned.tag}`);
  }
  return relevant.map(({ ref, object }) => [ref, object.sha]).sort((a, b) => a[0].localeCompare(b[0]));
}

function verifyRelease(live, expected) {
  assert.equal(live.tag_name, expected.tag);
  assert.equal(live.draft, expected.visibility === 'draft-archive');
  assert.equal(live.prerelease, expected.prerelease);
  assert.equal(live.assets.length, expected.assets.length, `Asset count differs: ${expected.tag}`);
  for (const row of expected.assets) {
    const asset = live.assets.find((candidate) => candidate.id === row.github_asset_id);
    assert.ok(asset?.state === 'uploaded' && asset.name === row.name && asset.size === row.size_bytes
      && asset.digest === `sha256:${row.sha256}` && (live.draft || asset.browser_download_url === row.download_url),
    `Attachment identity differs: ${expected.tag}/${row.name}`);
  }
}

const beforeTags = await verifyTags();
const before = await api('/releases?per_page=100');
assert.deepEqual(before.filter((row) => !row.draft).map((row) => row.tag_name).sort(), [...catalog.public_order].sort());
for (const expected of manifest.releases) {
  const matches = before.filter((row) => row.tag_name === expected.tag);
  assert.equal(matches.length, 1, `Missing or duplicate release: ${expected.tag}`);
  verifyRelease(matches[0], expected);
}

const canon = (body) => (body || '').replaceAll('\r\n', '\n').trimEnd();
const changes = notes.map((note) => ({ note, live: before.find((row) => row.tag_name === note.tag) }))
  .filter(({ note, live }) => note.title !== live.name || canon(note.body) !== canon(live.body));
console.log(JSON.stringify({ mode, publicReleases: notes.length, verifiedTags: beforeTags.length,
  archivedReleases: manifest.releases.filter((row) => row.visibility === 'draft-archive').length,
  changes: changes.map(({ note }) => note.tag) }));
if (mode === '--verify') assert.equal(changes.length, 0, 'GitHub notes are not synchronized');
if (mode !== '--apply' || !changes.length) process.exit(0);

const backup = await fs.mkdtemp(path.join(os.tmpdir(), 'ketupamk-release-notes-'));
await fs.writeFile(path.join(backup, 'before.json'), JSON.stringify(changes.map(({ live }) => ({
  id: live.id, tag: live.tag_name, title: live.name, body: live.body, published_at: live.published_at,
})), null, 2) + '\n', { flag: 'wx' });
const attempted = [];
try {
  for (const change of changes) {
    const { live, note } = change;
    assert.ok(!live.immutable, `Immutable release: ${live.tag_name}`);
    const route = `/releases/${live.id}`;
    const current = await api(route);
    verifyRelease(current, entries.get(note.tag));
    assert.equal(current.name, live.name, `Concurrent release title edit: ${note.tag}`);
    assert.equal(canon(current.body), canon(live.body), `Concurrent release note edit: ${note.tag}`);
    attempted.push(change);
    const updated = await api(route, 'PATCH', { name: note.title, body: note.body });
    verifyRelease(updated, entries.get(note.tag));
    assert.equal(updated.published_at, live.published_at);
    assert.equal(updated.name, note.title);
    assert.equal(canon(updated.body), canon(note.body));
    console.log(`Updated presentation: ${note.tag}`);
  }
  assert.deepEqual(await verifyTags(), beforeTags, 'Published tag objects changed');
} catch (error) {
  const rollbackFailures = [];
  for (const { note, live } of attempted.reverse()) {
    try {
      const route = `/releases/${live.id}`;
      const current = await api(route);
      if (current.name === note.title && canon(current.body) === canon(note.body)) {
        const rolledBack = await api(route, 'PATCH', { name: live.name, body: live.body });
        assert.equal(rolledBack.name, live.name);
        assert.equal(canon(rolledBack.body), canon(live.body));
      } else if (current.name !== live.name || canon(current.body) !== canon(live.body)) {
        rollbackFailures.push(`${live.tag_name}: concurrent edit, left intact`);
      }
    } catch {
      rollbackFailures.push(live.tag_name);
    }
  }
  console.error('Release-note rollback backup:', backup, 'unconfirmed:', rollbackFailures);
  throw error;
}
console.log('Release-note rollback backup:', backup);
