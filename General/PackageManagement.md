# Termux package management

Use these commands in the [upstream Termux app](BasicSetup.md#installation), not in a distro started with PRoot. A distro uses its own package tools and repositories.

| Task | Command |
| --- | --- |
| Refresh package metadata | `pkg update` |
| Apply available updates | `pkg upgrade` |
| Look up a package | `pkg search python` |
| Read its package description | `pkg show python` |
| Install it | `pkg install python` |
| List installed packages | `pkg list-installed` |
| Remove it | `pkg uninstall python`, after reviewing the proposed removals |
| Free space used by downloaded package archives | `apt clean` |

Run updates when you have time to read prompts:

```sh
pkg update && pkg upgrade
```

## Recover from a broken mirror

If package commands report a mirror or release-file error:

1. Confirm your internet connection and that Termux comes from a supported [installation source](BasicSetup.md#installation).
2. Run `termux-change-repo` and select an official mirror for the main repository. Select mirrors for any other enabled Termux repositories as well.
3. Run `pkg update && pkg upgrade` and retry your command.

If the mirror chooser is absent or the app still points at retired servers, follow the [official package recovery instructions](https://github.com/termux/termux-packages/wiki/Package-Management). Do not append duplicate mirror entries, add desktop Debian or Ubuntu repositories to Termux, or disable signature verification.

## When a package is missing

Search for its Termux name and inspect the result before installing. Some upstream projects have different names on Android; others do not provide builds for your architecture. Use `termux-info` and include the Termux source and exact package error when [reporting issues upstream](https://github.com/termux/termux-packages/issues).
