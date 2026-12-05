# Basic setup for Termux

These steps target the upstream Termux app on **Android 7 or later** with its standard package repositories. You do not need root.

## Installation

- **F-Droid:** Use the [official F-Droid package](https://f-droid.org/packages/com.termux/).
- **Upstream GitHub:** Use the [official Termux releases](https://github.com/termux/termux-app/releases) and follow the [upstream APK selection instructions](https://github.com/termux/termux-app#github). Do not install repackaged GitHub builds from other sites.
- **Google Play:** The [separate Play build](https://github.com/termux-play-store) supports Android 11 and later and differs from mainline builds. Use its own documentation when commands or add-ons behave differently.

Keep Termux and its add-ons on the **same source**. When changing sources, [back up and verify your files](Backup/backup_guide.md) off-device before following [upstream migration guidance](https://github.com/termux/termux-app#installation). Uninstalling the app removes its private data.

## First launch and package update

Open Termux and wait for the first-launch setup to complete. Then run these commands **inside Termux**, not in an Android settings screen or a desktop shell:

```sh
pkg update && pkg upgrade
termux-info
```

Read upgrade prompts before accepting. If the repository is unreachable, [check the mirror](PackageManagement.md#recover-from-a-broken-mirror) before trying unrelated fixes. If a tool is missing, install it by name:

```sh
pkg install git nano
git --version
```

## Create a private workspace

```sh
mkdir -p "$HOME/projects"
cd "$HOME/projects"
printf '%s\n' 'Termux is ready.'
```

The app's private `$HOME` supports the permissions and symlinks Git checkouts and development tools expect. To save a local copy of these guides, run `git clone https://github.com/ysathyasai/Termux.git` from your workspace. To configure Git commits or GitHub authentication, see the [Git guide](../Cool%20Stuff/Git.md).

## Optional: Android shared storage

Skip this step unless Termux needs access to your Downloads, photos, or other shared files:

```sh
termux-setup-storage
ls -l "$HOME/storage"
```

Approve the Android permission prompt if shown. The folders under `$HOME/storage` are links to storage Android exposes to Termux. Keep Git clones, scripts, virtual environments, and keys in your private home. Copy only the files you want to share out to Downloads. A permission change does not turn shared storage into a normal Unix filesystem. See the [upstream storage and execution notes](https://github.com/termux/termux-packages/wiki/Termux-execution-environment).

## Next steps

- [Package management](PackageManagement.md) for installing and removing tools.
- [Termux:API](termux_api/setup_termux_api.md) for optional device integrations.
- [Troubleshooting](troubleshooting.md) for install, permission, and package errors.
