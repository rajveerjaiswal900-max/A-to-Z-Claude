'use strict';
const path = require('node:path');

module.exports = {
  // Configure this secret through the deployment environment; fail closed if absent.
  ADMIN_TOKEN: process.env.ADMIN_TOKEN || '',
  MAX_BODY_BYTES: 64 * 1024,
  FILES_DIR: path.join(__dirname, '..', 'data', 'files'),
};
