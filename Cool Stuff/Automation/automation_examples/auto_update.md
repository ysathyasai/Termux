# Review Termux package updates

Schedule a reminder, not an unattended upgrade. A background job cannot respond to package prompts and Android may stop it. Use a repeating reminder in your calendar, then do the update in an open Termux session. These commands are for native Termux, not a PRoot guest.

## Stop the old update job, if installed

Run `crontab -l` and look for the entry that runs `~/.scripts/auto_update.sh`. If you added it using the earlier version of this guide, use `crontab -e` to comment out or remove **only that entry**. Leave other jobs intact. Check `crontab -l` again to confirm the old job will not run on its next schedule. There is no need to delete the script or its log.

## Run updates when you can review them

Close any other package-manager session. In Termux, run:

```sh
pkg update && pkg upgrade
```

If the metadata refresh reports a repository error, read the output and fix it before continuing. See [mirror recovery](../../../General/PackageManagement.md#recover-from-a-broken-mirror). Do not bypass signature checks. Read the list of proposed changes and answer prompts yourself; skip the upgrade if it proposes an unexpected removal.

Do not add `-y` to silence prompts or include package removals and cache cleanup in the update job. For a separate space issue, see [package management](../../../General/PackageManagement.md) and review the cleanup commands before running them.
