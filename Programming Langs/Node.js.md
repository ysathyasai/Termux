# Run Node.js in Termux

Install Node.js in native Termux, and keep the project under your private home. No shared-storage permission is needed. Use [Termux package management](../General/PackageManagement.md) if the package or mirror fails.

```sh
pkg install nodejs
node --version
```

## Start a same-device HTTP server

Create a scratch directory and save this as `server.cjs` inside it. The example uses Node's built-in HTTP module, so it needs no npm packages.

```javascript
const { createServer } = require('node:http');

const host = '127.0.0.1';
const port = 3000;
const server = createServer((req, res) => {
  const found = req.method === 'GET' && req.url === '/';
  res.writeHead(found ? 200 : 404, {
    'Content-Type': 'text/plain; charset=utf-8',
  });
  res.end(found ? 'Hello, Termux!\n' : 'Not found\n');
});

server.listen(port, host, () => {
  console.log(`Listening on http://${host}:${port}/`);
});
```

Run the server from that directory:

```sh
node server.cjs
```

Open `http://127.0.0.1:3000/` on the same phone, or run `curl -fS http://127.0.0.1:3000/` from a second Termux session with curl installed. Expect `Hello, Termux!`. Press Ctrl+C in the server session to stop it. If Node reports `EADDRINUSE`, choose an unused port in the example and change the URL to match; do not stop an unrelated process.

Keep the explicit loopback address. A message that says “localhost” does not restrict what address a server listens on. [Node's listener documentation](https://nodejs.org/api/net.html#serverlistenport-host-backlog-callback) explains the default when the host is omitted. This is only a local development example, not a public deployment or an Android background service.

## Add packages when your project needs them

Current [Termux Node packages](https://github.com/termux/termux-packages/blob/master/packages/nodejs/build.sh) package npm separately. Install it if you need it:

```sh
pkg install npm
npm --version
```

For a brand-new project, `npm init -y` creates a manifest. In an existing project, follow its own manifest and lockfile; use `npm ci` when it has a matching npm lockfile. Upgrade Termux-managed tools through the package manager, not `npm install -g npm@latest`.
