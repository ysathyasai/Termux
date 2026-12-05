# Review storage before cleaning Termux

Start with a read-only report. A large directory isn't automatically disposable, and a file named `.log` or `.tmp` might still be important.

```sh
df -h "$HOME"
du -h -d 1 -x "$HOME" | sort -h
```

This reports sizes under Termux's private home without following symlinks by default. It doesn't delete, upload, or modify files. Large projects can make the scan take a while; Ctrl+C stops it.

To list older files in a project cache you explicitly created for disposable demo output:

```sh
cache="$HOME/projects/demo/cache"
if [ -d "$cache" ] && [ ! -L "$cache" ]; then
    find -P "$cache" -xdev -type f -mtime +14 -print
fi
```

The example is a preview only. Review the printed paths and remove individual files only if you recognize them and can regenerate them. Avoid scheduling blanket removal of your home directory's logs or temporary files. If you use cron for a report, don't place commands that remove files or packages in that job.

## Reclaim package download space

`pkg clean` removes downloaded package archives, not your installed packages or home files. A future install may need to download those archives again. If you want to remove unused dependencies as well, first run `apt -s autoremove` to preview the proposed package changes, then review them before acting. Never schedule an unattended removal just to free space.

See [Package Management](../../../General/PackageManagement.md) and [Backup and Restore](../../../General/Backup.md) before removing anything you might need.
