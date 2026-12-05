# Create and verify a Termux home backup

This backs up files in your private `$HOME`, including dotfiles, plus a list of manually installed packages for later reference. It does not archive packages in `$PREFIX`, Android shared files, or app permissions. Copy shared files separately if you need them.

## Create the backup

Save and close editors and stop jobs that modify your files while you make the archive. Check free space with `df -h "$HOME"`. Run this in Termux:

```sh
(
    set -eu
    umask 077
    backup=$(mktemp -d "$HOME/termux-backup.XXXXXX")
    apt-mark showmanual > "$backup/packages.txt"
    tar --exclude='./storage' --exclude='./termux-backup.*' --exclude='./termux-restore.*' \
        -czf "$backup/home.tar.gz" -C "$HOME" .
    tar -tzf "$backup/home.tar.gz" >/dev/null
    printf 'Verified archive: %s\n' "$backup/home.tar.gz"
)
```

The command reserves the top-level names `termux-backup.*` and `termux-restore.*` for backup and recovery folders and excludes them to avoid archiving old copies. It also excludes the Android shared-storage links in `$HOME/storage`. A command error means the backup is not finished; do not rely on a partial archive.

## Keep a verified copy off-device

The archive can include SSH keys, tokens, browser or CLI credentials, and shell history. Keep the archive private. Do not upload it to a public repository or place it unencrypted where other apps can read it.

Copy both `home.tar.gz` and `packages.txt` to a storage location you control, using encryption if it is shared or cloud storage. Verify that the destination copy is readable before relying on it. A verified copy stored only inside Termux will be lost if the app is uninstalled or the phone is reset. For an encrypted remote example, see [cloud backup](cloud_sync.md).

## Restore

Use the [staged restore guide](restore_guide.md) to inspect the archive and recover files without blindly replacing your current setup.
