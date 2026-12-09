# TypeScript Programming Guide for Termux

Compile a small TypeScript program and run the resulting JavaScript in native Termux. This example uses a project-local compiler and needs no shared-storage permission.

## Install Node.js and npm

Follow the [Node.js guide](Node.js.md#add-packages-when-your-project-needs-them), or install both native packages directly:

```sh
pkg install nodejs npm
node --version
npm --version
```

For this walkthrough, use TypeScript 6.0.3, whose compiler runs in JavaScript. The npm release of [TypeScript 7.0.2](https://registry.npmjs.org/typescript/7.0.2) uses platform-specific native binaries and does not list an Android binary. A global, unpinned install is not a reliable native Termux setup. In an existing project, check its own compiler version and lockfile rather than changing them for this example.

## Create a new project

Run this once. If the project directory already exists, choose an unused name.

```sh
mkdir -p "$HOME/projects" &&
  mkdir "$HOME/projects/ts-hello" &&
  cd "$HOME/projects/ts-hello" &&
  npm init -y &&
  npm install --save-dev --save-exact --ignore-scripts typescript@6.0.3 &&
  npm pkg set "type=commonjs" "scripts.build=tsc -p tsconfig.json" "scripts.start=node dist/index.js" &&
  mkdir src
```

Create `tsconfig.json` in the same folder as `package.json`:

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "NodeNext",
    "rootDir": "src",
    "outDir": "dist",
    "strict": true,
    "noEmitOnError": true
  },
  "include": ["src/**/*.ts"]
}
```

Create `src/index.ts`:

```typescript
function double(value: number): number {
  return value * 2;
}

console.log("7 doubled is " + double(7));
```

## Build and run

From the project directory:

```sh
npm run build && npm start
```

Expected output includes `7 doubled is 14`. The build uses the project's `tsc` and writes `dist/index.js`. You can run the generated file directly with `node dist/index.js`.

To see the type checker work, temporarily replace `double(7)` with `double("7")` and run `npm run build`. The build should fail. No new JavaScript is emitted on a type error, but an older successful build can still be present in `dist/`; don't run it as if it came from the failed build. Restore the number and rebuild.

## Rebuild from the lockfile

Keep `package.json`, `package-lock.json`, `tsconfig.json`, and `src/`. When starting from a fresh checkout, run:

```sh
npm ci --ignore-scripts &&
  npm run build &&
  npm start
```

The first install needs access to the npm registry or a populated npm cache. Running the compiled program does not need a network connection. Do not commit `node_modules/`; `dist/` can be rebuilt.

For configuration details, see the [TypeScript handbook](https://www.typescriptlang.org/docs/handbook/tsconfig-json.html). For React, follow [React's current setup guide](https://react.dev/learn/installation) and check your chosen build tool's Android support separately; the command-line example above does not verify a web bundler.
