# Keep an encrypted Termux backup off-device

A home backup can contain credentials and personal data. Use a location you control, and encrypt the archive before it leaves your private workspace. You can use [an rclone crypt remote](https://rclone.org/crypt/) to encrypt while copying.

Install `rclone` with `pkg install rclone` if needed. Run `rclone config` and follow the [official provider setup](https://rclone.org/docs/#configure-your-cloud-storage) with only the permissions you need. Create a crypt remote over a dedicated location using the upstream instructions; the examples call it `termux-crypt:`. Keep the rclone configuration and recovery credentials private and somewhere retrievable if the phone is lost. Do not save the encryption password next to the archive unprotected.

From a backup directory created with the [backup guide](backup_guide.md), run:

```sh
backup_name=${PWD##*/}
rclone copy "$PWD" "termux-crypt:$backup_name" --dry-run
```

When the preview shows only your expected files and the intended encrypted destination, remove `--dry-run`. Unlike `sync`, [`copy`](https://rclone.org/commands/rclone_copy/) does not delete files at the destination. Confirm the encrypted remote can be read:

```sh
rclone ls "termux-crypt:$backup_name"
```

Test a real download into an empty private directory before relying on the backup. Follow the [restore guide](restore_guide.md) to inspect it without overwriting your current files.
