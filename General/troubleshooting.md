# Troubleshooting Termux

Before changing settings, record your Android version, Termux source, and exact error. `termux-info` can show the app and package state. If you share its output, remove tokens, private paths, and account information.

## App does not install or update

If Android reports an incompatible update or different signatures, check where Termux and **every** installed Termux add-on came from. An add-on from another source can also cause a mismatch. See the [upstream installation guide](https://github.com/termux/termux-app#installation). Before uninstalling to change sources, [back up and verify your files](Backup/backup_guide.md) off-device.

## Package download or repository error

Do not reflexively reinstall the app or disable verification. Try the [official mirror recovery flow](PackageManagement.md#recover-from-a-broken-mirror). If only one package is missing, try `pkg search name` and check whether it is packaged for your architecture.

## Permission denied

- **Cannot read or save something in Android shared storage:** If you need shared storage, run `termux-setup-storage`, check the app's permissions in Android, and list `$HOME/storage`.
- **Can read a script but cannot execute it from Downloads:** Move it into your private `$HOME`, review it, then run it using its documented interpreter. Shared storage does not support the same executable permissions and symlinks as your app's private files.
- **An API command cannot access an Android feature:** Follow [Termux:API setup](termux_api/setup_termux_api.md) and grant the relevant permission to the right app. Do not grant every requested permission as a workaround.

## An unattended job did not run

Confirm the command works interactively before scheduling it. Check the cron daemon, the crontab entry, and a log path you set explicitly. Cron may have a smaller `PATH` than your shell; use the actual executable path. Android battery management can still stop Termux or suspend work while the screen is off. Test the schedule on the device before depending on it.

## Running out of storage

Check `df -h "$HOME"`, then distinguish downloaded packages from your own files. `apt clean` clears downloaded package archives; it does not delete your projects. Review any proposed package removals or file deletions first.

## Where to report a problem

- Guide is wrong: [this repository's issues](https://github.com/ysathyasai/Termux/issues).
- Upstream app issue: [Termux app issues](https://github.com/termux/termux-app/issues).
- Upstream package issue: [Termux packages issues](https://github.com/termux/termux-packages/issues).
- Google Play build issue: [its separate tracker](https://github.com/termux-play-store/termux-issues/issues).
