# Environment customization

Make small, reversible changes to the shell you actually use. Start with the [basic setup](BasicSetup.md). Keep configuration files in your private `$HOME`, not in Android shared storage.

## Step 1: Choose your shell

- **Bash:** Put interactive settings in `$HOME/.bashrc`.
- **Zsh:** Install it with `pkg install zsh` and try `zsh` in the current session before changing the default. Put interactive settings in `$HOME/.zshrc`. If you decide to make it the default, run `chsh -s zsh` and start a new session.

## Step 2: Start with a small change

Edit your shell's configuration in a text editor:

```sh
alias ll='ls -la'
alias gs='git status'
```

Bash users can check syntax with `bash -n "$HOME/.bashrc"`; Zsh users can use `zsh -n "$HOME/.zshrc"`. Then start a new session. A syntax check does not confirm that outside programs or plugins are installed.

## Step 3: Configure appearance

Terminal colors and fonts are separate from the shell prompt. Read the [Termux terminal settings](https://wiki.termux.com/wiki/Terminal_Settings) before changing them. If you already have theme files, back them up and change one setting at a time. Use `termux-reload-settings` to apply supported app settings.

For a Zsh framework, follow its [upstream manual setup](https://github.com/ohmyzsh/ohmyzsh#manual-installation) and review any installer or plugin before running it. The rest of this guide does not require a framework.

## Step 4: Using the optional Bash configuration

The included [Bash configuration](.bashrc) is opt-in. It does not need to replace `$HOME/.bashrc`. From a local clone of this repository, review it first:

```sh
less General/.bashrc
bash -n General/.bashrc
```

After reviewing it, test it in a temporary interactive Bash session:

```sh
bash --rcfile "$PWD/General/.bashrc" -i
```

Type `exit` to return to your current shell. To keep these defaults, save the file under a different name without overwriting an older copy:

```sh
cp -i General/.bashrc "$HOME/.termux-guide.bashrc"
```

Add this line **once** to your existing `$HOME/.bashrc`. Put your own prompt and aliases after it if you want your settings to take precedence:

```bash
[ ! -r "$HOME/.termux-guide.bashrc" ] || source "$HOME/.termux-guide.bashrc"
```

Run `bash -n "$HOME/.bashrc"` and start a new session. To undo the change, remove the line you added and open a new session. To recover from a broken startup file in an existing shell, try `bash --noprofile --norc -i` and edit the file before reopening Termux.
