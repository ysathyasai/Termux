# Restore Termux files safely

Only extract an archive you created or received through a verified, trusted path. This guide assumes the format in [Create and verify a Termux home backup](backup_guide.md). The archive does not contain your installed packages.

## Inspect and stage

Change to the directory containing the trusted backup. List its contents before extracting:

```sh
tar -tzf home.tar.gz
```

Check that everything is expected. Then expand into a fresh private directory rather than overwriting your current home:

```sh
stage=$(mktemp -d "$HOME/termux-restore.XXXXXX") &&
    tar -xzf home.tar.gz -C "$stage" &&
    printf 'Review your restored files in %s\n' "$stage"
```

If the command fails, the staging folder can be incomplete. Correct the error and verify your archive before retrying.

## Bring back selected files

Review the staged files and copy only what you need. Back up any existing files before replacing them. Stale startup files can refer to tools, directories, or keys that are not present on your new device; check Bash startup syntax with `bash -n` and read it before enabling it. Keep credentials private.

## Reinstall packages

Read `packages.txt` as a reference. Use [package management](../PackageManagement.md) to update your package index, then install the packages you need by name. The list does not record the old package versions, and some entries can differ by device or by repository.
