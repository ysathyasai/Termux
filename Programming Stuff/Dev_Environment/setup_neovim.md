# Set up Neovim in Termux

Start with the native Termux package and a small configuration that works offline after installation. You do not need Android shared-storage permission to edit projects in Termux's private home.

## Install and try it

In native Termux, follow [package management](../../General/PackageManagement.md) to refresh your packages and resolve any mirror errors. Then run:

```sh
pkg install neovim
nvim --version
nvim --clean hello.txt
```

Press `i` to type, then `Esc` and `:wq` to save and quit. `:q!` quits without saving. `--clean` starts without your personal configuration, which helps distinguish an editor problem from a configuration problem.

## Add a small Lua configuration

Neovim's default configuration directory is `~/.config/nvim`. If you set `XDG_CONFIG_HOME` or `NVIM_APPNAME`, run `:echo stdpath('config')` inside your usual Neovim session to find the actual directory. For the default location:

```sh
mkdir -p "$HOME/.config/nvim"
nvim "$HOME/.config/nvim/init.lua"
```

Back up an existing configuration before editing. If you already use `init.vim`, keep using it or migrate it first; Neovim does not load both as the main configuration. Put this in a new `init.lua`, or merge the settings you want into your existing one:

```lua
vim.opt.number = true
vim.opt.relativenumber = true
vim.opt.expandtab = true
vim.opt.tabstop = 4
vim.opt.shiftwidth = 4
vim.opt.softtabstop = 4

vim.g.mapleader = " "
vim.keymap.set("n", "<leader>w", "<cmd>write<CR>", { desc = "Save file" })
```

Reopen Neovim normally and use `:set number? shiftwidth?` to verify the settings. Use `:Ex` to browse files with the built-in file explorer, `:find name` to locate a file on the editor's search path, and `:help` for built-in documentation. Plugins are optional; add them only after the basic setup works. An older config using Packer can still be kept separately, but [Packer's maintainers mark it unmaintained](https://github.com/wbthomason/packer.nvim#readme).

## Diagnose startup or clipboard issues

- If regular startup fails but `nvim --clean` works, check the configuration path above and read `:messages`. Do not delete your config to diagnose an error.
- The editor's normal yank and paste commands work inside Neovim without an Android clipboard provider. Run `:checkhealth vim.provider` before enabling system clipboard integration. Setting `clipboard=unnamedplus` does not install a provider.
- A language server is a separate executable. If you later configure one, confirm it is installed for your Termux environment and start with Neovim's [LSP documentation](https://neovim.io/doc/user/lsp.html).

See [Neovim startup documentation](https://neovim.io/doc/user/starting.html) for configuration paths and startup options.
