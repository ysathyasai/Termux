# Keep an encrypted Termux backup off-device

A home backup can contain credentials and personal data. Use a location you control, and encrypt the archive before it leaves your private workspace. You can use [an rclone crypt remote](https://rclone.org/crypt/) to encrypt while copying.

Install `rclone` with `pkg install rclone` if needed. Run `rclone config` and follow the [official provider setup](https://rclone.org/docs/#configure-your-cloud-storage) with only the permissions you need. Create a crypt remote over a dedicated location using the upstream instructions; the examples call it `termux-crypt:`. Keep the rclone configuration and recovery credentials private and somewhere retrievable if the phone is lost. Do not save the encryption password next to the archive unprotected.

## Preview and upload the backup pair

Change into the private backup directory made by the [backup guide](backup_guide.md). Keep the original files there until the restore test passes. Preview the upload:

```sh
(
    set -eu
    remote="termux-crypt:${PWD##*/}"
    for file in home.tar.gz packages.txt; do
        if [ ! -f "$file" ] || [ -L "$file" ]; then
            printf 'Expected a regular backup file: %s\n' "$file" >&2
            exit 1
        fi
    done
    for file in home.tar.gz packages.txt; do
        rclone copyto --dry-run "./$file" "$remote/$file"
    done
)
```

Confirm the destination is the crypt remote and the preview covers only those two files. Then run the same block without `--dry-run`. [`copyto`](https://rclone.org/commands/rclone_copyto/) can replace the named destination files, but it does not delete neighboring files. Use a fresh backup directory for each snapshot. If either transfer fails, the upload may be incomplete.

## Test a download before relying on it

Still in the original backup directory, download both files into a fresh private folder and compare them with the originals. Make sure you have space for a second copy. A remote listing alone does not verify that you can recover the data.

```sh
(
    set -eu
    umask 077
    remote="termux-crypt:${PWD##*/}"
    verify=$(mktemp -d "$HOME/termux-restore.XXXXXX")
    for file in home.tar.gz packages.txt; do
        rclone copyto "$remote/$file" "$verify/$file"
        if ! cmp -s "./$file" "$verify/$file"; then
            printf 'Could not verify the downloaded file: %s\n' "$file" >&2
            exit 1
        fi
    done
    printf 'Verified both downloaded files in %s\n' "$verify"
)
```

If verification fails, keep the originals and correct the problem before trusting the remote copy. The verification folder may contain partial downloads. Use the [staged restore guide](restore_guide.md) from the verified download directory to inspect or test-extract the archive without overwriting your current files. Remove local test copies when no longer needed; the downloaded files are plaintext.
