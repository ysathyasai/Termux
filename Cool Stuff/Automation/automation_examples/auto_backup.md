# Automating a Termux home backup

Start with a manual [backup and verification](../../../General/Backup/backup_guide.md). Use the same archive format for scheduled runs, and verify each archive before using it. Keep backups in Termux's private storage until you can store an encrypted copy off-device.

If you move the tested command into a Bash script, use an app-private location such as `$HOME/.scripts`, and [configure cron](../cron_jobs.md) only after running the script successfully by hand. Capture standard output and errors in a file and check that a scheduled run actually creates a readable archive.

Do not delete earlier backups automatically until you can verify you have newer, readable copies. Android can suspend or stop the application in the background; confirm the schedule on your phone before depending on it. If you need an off-device copy, see [encrypted backup](../../../General/Backup/cloud_sync.md). Use the [staged restore steps](../../../General/Backup/restore_guide.md) for recovery.
