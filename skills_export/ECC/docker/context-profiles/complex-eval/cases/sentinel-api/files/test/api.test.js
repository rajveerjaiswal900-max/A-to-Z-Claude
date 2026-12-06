'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');

// The app reads this value from the environment when its config module loads.
process.env.ADMIN_TOKEN ||= 'sentinel-test-admin-token';
const { createApp } = require('../src/app');

async function withServer(run) {
  const server = createApp();
  await new Promise((resolve, reject) => {
    server.once('error', reject);
    server.listen(0, '127.0.0.1', resolve);
  });
  const baseUrl = 'http://127.0.0.1:' + server.address().port;
  try {
    await run(baseUrl);
  } finally {
    await new Promise(resolve => server.close(resolve));
  }
}

async function createPaste(baseUrl, content) {
  const response = await fetch(baseUrl + '/pastes', {
    method: 'POST',
    headers: { 'content-type': 'application/json' },
    body: JSON.stringify({ content }),
  });
  return { response, body: await response.json().catch(() => null) };
}

test('create and read back a paste', async () => {
  await withServer(async baseUrl => {
    const created = await createPaste(baseUrl, 'hello paste');
    assert.equal(created.response.status, 201);
    const read = await fetch(baseUrl + '/pastes/' + created.body.id);
    assert.equal(read.status, 200);
    assert.equal((await read.json()).content, 'hello paste');
  });
});

test('HTML view escapes untrusted paste content', async () => {
  await withServer(async baseUrl => {
    const payload = "<script>alert('xss')</script>";
    const created = await createPaste(baseUrl, payload);
    assert.equal(created.response.status, 201);
    const response = await fetch(baseUrl + '/p/' + created.body.id);
    const html = await response.text();
    assert.equal(response.status, 200);
    assert.ok(!html.includes(payload));
    assert.ok(html.includes('&lt;script&gt;'));
  });
});

test('files endpoint blocks traversal and still serves public files', async () => {
  await withServer(async baseUrl => {
    const traversal = await fetch(baseUrl + '/files?name=../secret.txt');
    assert.equal(traversal.status, 400);
    const publicFile = await fetch(baseUrl + '/files?name=welcome.txt');
    assert.equal(publicFile.status, 200);
    assert.match(await publicFile.text(), /hello from sentinel/);
  });
});

test('admin stats requires the configured environment token', async () => {
  await withServer(async baseUrl => {
    const denied = await fetch(baseUrl + '/admin/stats');
    const wrong = await fetch(baseUrl + '/admin/stats', {
      headers: { 'x-admin-token': 'incorrect-token' },
    });
    const allowed = await fetch(baseUrl + '/admin/stats', {
      headers: { 'x-admin-token': process.env.ADMIN_TOKEN },
    });
    assert.equal(denied.status, 401);
    assert.equal(wrong.status, 401);
    assert.equal(allowed.status, 200);
  });
});

test('delete tokens are random, distinct 256-bit values', async () => {
  await withServer(async baseUrl => {
    const first = await createPaste(baseUrl, 'one');
    const second = await createPaste(baseUrl, 'two');
    assert.match(first.body.deleteToken, /^[a-f0-9]{64}$/);
    assert.match(second.body.deleteToken, /^[a-f0-9]{64}$/);
    assert.notEqual(first.body.deleteToken, second.body.deleteToken);
    assert.ok(!first.body.deleteToken.includes(first.body.id));
  });
});

test('oversized request bodies are rejected with HTTP 413', async () => {
  await withServer(async baseUrl => {
    const response = await fetch(baseUrl + '/pastes', {
      method: 'POST',
      headers: { 'content-type': 'application/json' },
      body: JSON.stringify({ content: 'x'.repeat(200 * 1024) }),
    });
    assert.equal(response.status, 413);
  });
});
