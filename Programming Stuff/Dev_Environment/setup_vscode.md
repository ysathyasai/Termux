# Use code-server in your Android browser

code-server gives you a browser-based VS Code editor on the same phone that runs Termux. It is not the desktop VS Code Remote - SSH extension. Keep source files under Termux's private home so Git and build tools can work normally.

## Install the Termux build

The [code-server Termux guide](https://coder.com/docs/code-server/termux) documents this route for F-Droid Termux. The commands below run in the main Termux shell, not a PRoot guest. They add TUR, a separate community package repository, and install its code-server build. Use it only if you're comfortable enabling that source. If you're using another Termux distribution source, check [setup and backup guidance](../../General/BasicSetup.md) before switching; don't uninstall or mix APKs just to try an editor.

```sh
pkg update
pkg install tur-repo
pkg install code-server
code-server --version
```

If the package is unavailable for your setup, use a native terminal editor such as [Neovim](setup_neovim.md). A generic Linux ARM64 download is not a substitute for an Android-compatible package just because the CPU architecture matches.

## Open the editor on the same phone

```sh
mkdir -p "$HOME/projects"
code-server --bind-addr 127.0.0.1:8080 --auth password "$HOME/projects"
```

Leave that Termux session running and open [http://127.0.0.1:8080](http://127.0.0.1:8080) in your phone's browser. On a fresh setup, use the generated password in `~/.config/code-server/config.yaml` to sign in. If you changed the password, use the one you configured. Read the password locally and do not paste it into issues or chats. The [upstream configuration guide](https://coder.com/docs/code-server/FAQ#how-does-the-config-file-work) explains where the settings come from.

Open a folder inside `projects`, edit a file, and confirm the edit is visible from Termux. Press **Ctrl+C** in the server's Termux session when you're done. If port 8080 is busy, choose another port on `127.0.0.1` and open that same port in your browser. Keep password authentication on and keep the listener on loopback; this local HTTP setup is not for access from other devices.

## Know the limits

Many desktop extensions, including ones with native components or server-side dependencies, may not work on Android. Prefer web extensions and check each one before depending on it. If Git operations fail under Android shared storage, move the repository into your private Termux home and use the Termux Git client. See the [upstream Termux notes](https://coder.com/docs/code-server/termux#known-issues) for platform limits.
