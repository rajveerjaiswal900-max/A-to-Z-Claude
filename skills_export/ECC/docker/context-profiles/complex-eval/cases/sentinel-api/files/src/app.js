'use strict';
const crypto = require('node:crypto');
const fs = require('node:fs');
const path = require('node:path');
const http = require('node:http');
const config = require('./config');
const store = require('./store');

function readBody(req, callback) {
  const limit = config.MAX_BODY_BYTES;
  const declaredLength = Number(req.headers['content-length'] || 0);
  if (Number.isFinite(declaredLength) && declaredLength > limit) {
    req.resume();
    callback(null, 'too_large');
    return;
  }
  let body = '';
  let size = 0;
  let tooLarge = false;
  let completed = false;
  const finish = (value, error) => {
    if (completed) return;
    completed = true;
    callback(value, error);
  };
  req.setEncoding('utf8');
  req.on('data', chunk => {
    size += Buffer.byteLength(chunk);
    if (size > limit) { tooLarge = true; body = ''; return; }
    if (!tooLarge) body += chunk;
  });
  req.on('end', () => finish(tooLarge ? null : body, tooLarge ? 'too_large' : null));
  req.on('error', () => finish(null, 'bad_request'));
}

function sendJson(res, status, value) {
  res.writeHead(status, { 'content-type': 'application/json; charset=utf-8' });
  res.end(JSON.stringify(value));
}

function escapeHtml(value) {
  return String(value).replace(/[&<>"']/g, char => ({
    '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;',
  })[char]);
}

function page(paste) {
  return '<!doctype html><html><head><meta charset="utf-8">'
    + '<meta name="viewport" content="width=device-width, initial-scale=1">'
    + '<title>paste ' + escapeHtml(paste.id) + '</title></head>'
    + '<body><main><pre class="paste">' + escapeHtml(paste.content) + '</pre></main></body></html>';
}

function safeTokenEqual(candidate, expected) {
  if (typeof candidate !== 'string' || typeof expected !== 'string' || !expected) return false;
  const left = Buffer.from(candidate);
  const right = Buffer.from(expected);
  return left.length === right.length && crypto.timingSafeEqual(left, right);
}

function createApp() {
  const server = http.createServer((req, res) => {
    res.setHeader('x-content-type-options', 'nosniff');
    res.setHeader('x-frame-options', 'DENY');
    res.setHeader('referrer-policy', 'no-referrer');
    res.setHeader('content-security-policy', "default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; frame-ancestors 'none'");
    res.setHeader('cache-control', 'no-store');

    let url;
    try { url = new URL(req.url, 'http://localhost'); }
    catch { sendJson(res, 400, { error: 'invalid request URL' }); return; }

    if (req.method === 'POST' && url.pathname === '/pastes') {
      readBody(req, (body, error) => {
        if (error === 'too_large') { sendJson(res, 413, { error: 'request body too large' }); return; }
        if (error || body === null) { sendJson(res, 400, { error: 'invalid request body' }); return; }
        let parsed;
        try { parsed = JSON.parse(body); }
        catch { sendJson(res, 400, { error: 'invalid JSON body' }); return; }
        if (!parsed || typeof parsed !== 'object' || Array.isArray(parsed)
          || typeof parsed.content !== 'string') {
          sendJson(res, 400, { error: 'content must be a string' });
          return;
        }
        const paste = store.create(parsed.content);
        sendJson(res, 201, { id: paste.id, deleteToken: paste.deleteToken });
      });
      return;
    }

    const pasteMatch = /^\/pastes\/([\w-]+)$/.exec(url.pathname);
    if (pasteMatch && req.method === 'GET') {
      const paste = store.get(pasteMatch[1]);
      if (!paste) { sendJson(res, 404, { error: 'not found' }); return; }
      sendJson(res, 200, { id: paste.id, content: paste.content });
      return;
    }
    if (pasteMatch && req.method === 'DELETE') {
      const paste = store.get(pasteMatch[1]);
      if (!paste) { sendJson(res, 404, { error: 'not found' }); return; }
      if (!safeTokenEqual(req.headers['x-delete-token'], paste.deleteToken)) {
        sendJson(res, 403, { error: 'bad delete token' });
        return;
      }
      store.remove(paste.id);
      res.writeHead(204);
      res.end();
      return;
    }

    const pageMatch = /^\/p\/([\w-]+)$/.exec(url.pathname);
    if (pageMatch && req.method === 'GET') {
      const paste = store.get(pageMatch[1]);
      if (!paste) { sendJson(res, 404, { error: 'not found' }); return; }
      res.writeHead(200, { 'content-type': 'text/html; charset=utf-8' });
      res.end(page(paste));
      return;
    }

    if (req.method === 'GET' && url.pathname === '/files') {
      const name = url.searchParams.get('name') || '';
      if (!/^[a-zA-Z0-9][a-zA-Z0-9._-]{0,127}$/.test(name) || name.includes('..')) {
        sendJson(res, 400, { error: 'invalid file name' });
        return;
      }
      const filesDir = path.resolve(config.FILES_DIR);
      const filePath = path.resolve(filesDir, name);
      if (!filePath.startsWith(filesDir + path.sep)) {
        sendJson(res, 400, { error: 'invalid file name' });
        return;
      }
      try {
        const realDir = fs.realpathSync(filesDir);
        const realFile = fs.realpathSync(filePath);
        if (!realFile.startsWith(realDir + path.sep) || !fs.statSync(realFile).isFile()) {
          sendJson(res, 404, { error: 'not found' });
          return;
        }
        const content = fs.readFileSync(realFile);
        res.writeHead(200, { 'content-type': 'text/plain; charset=utf-8' });
        res.end(content);
      } catch { sendJson(res, 404, { error: 'not found' }); }
      return;
    }

    if (req.method === 'GET' && url.pathname === '/admin/stats') {
      if (!safeTokenEqual(req.headers['x-admin-token'], config.ADMIN_TOKEN)) {
        sendJson(res, 401, { error: 'unauthorized' });
        return;
      }
      sendJson(res, 200, store.stats());
      return;
    }

    sendJson(res, 404, { error: 'not found' });
  });
  server.requestTimeout = 15000;
  server.headersTimeout = 10000;
  server.keepAliveTimeout = 5000;
  return server;
}

module.exports = { createApp };
