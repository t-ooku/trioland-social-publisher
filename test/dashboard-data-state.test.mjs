import { readFileSync } from 'node:fs';
import vm from 'node:vm';
import assert from 'node:assert/strict';

const html = readFileSync('dashboard/index.html', 'utf8');
const data = JSON.parse(readFileSync('dashboard/latest.json', 'utf8'));
const script = html.match(/<script[^>]*>([\s\S]*?)<\/script>/)[1];
async function render(d) {
  const nodes = new Map();
  const node = id => {
    if (!nodes.has(id)) nodes.set(id, { innerHTML: '', textContent: '', addEventListener() {} });
    return nodes.get(id);
  };
  vm.runInNewContext(script, {
    document: { getElementById: node, querySelectorAll: () => [] },
    fetch: async () => ({ ok: true, json: async () => d }),
  });
  await new Promise(resolve => setImmediate(resolve));
  return node;
}
const blocked = await render({ ...data, dataAvailability: { status: 'blocked' } });
assert.match(blocked('dateLabel').textContent, /最新値：未取得/);
assert.match(blocked('gscTitle').textContent, /最新GSC確定日：未取得/);
assert.equal((blocked('cards').innerHTML.match(/<strong>未取得<\/strong>/g) || []).length, 3);
assert.match(blocked('siteTable').innerHTML, /未取得/);
assert.equal((blocked('funnel').innerHTML.match(/<strong>未取得<\/strong>/g) || []).length, 3);
assert.match(blocked('trend').innerHTML, /polyline/);
const legacy = JSON.parse(JSON.stringify(data));
delete legacy.dataAvailability;
const available = await render(legacy);
assert.doesNotMatch(available('dateLabel').textContent, /最新値：未取得/);
assert.doesNotMatch(available('cards').innerHTML, /<strong>未取得<\/strong>/);
console.log('dashboard blocked/legacy rendering: PASS');
