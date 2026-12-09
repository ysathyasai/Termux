# Cron Jobs Guide for Termux

Use Cronie for recurring shell commands in native Termux. For a single delayed command, see the [one-time scheduler guide](task_scheduler.md).

## Table of Contents

- [Installing cron](#installing-cron)
- [Understanding cron syntax](#understanding-cron-syntax)
- [Creating cron jobs](#creating-cron-jobs)
- [Managing cron jobs](#managing-cron-jobs)
- [Troubleshooting](#troubleshooting)

## Installing cron

Install Cronie and the [Termux service manager](https://github.com/termux/termux-services):

```bash
pkg install termux-services cronie
```

After installation, close and reopen the Termux shell so the service manager starts. Use the `crond` service provided by the [Termux Cronie package](https://github.com/termux/termux-packages/blob/master/packages/cronie/build.sh):

```bash
sv up crond
sv status crond
```

If you want the service to start automatically whenever the Termux service manager starts, use `sv-enable crond` instead of relying on a manual start. That is not an Android boot or uptime guarantee. Use the service manager rather than launching a second copy of `crond`.

## Understanding cron syntax

Each job line in your personal crontab has five time fields followed by a shell command:

```text
minute hour day-of-month month day-of-week command
```

| Schedule | Time fields |
| --- | --- |
| Every minute (for the test below) | `* * * * *` |
| Every day at 2 AM | `0 2 * * *` |
| Mondays at 8 PM | `0 20 * * 1` |
| First day of every month | `0 0 1 * *` |

If you restrict both day-of-month and day-of-week, Cronie runs the job when **either** matches. Keep a literal percent sign out of the command field unless escaped; putting date-format strings inside a script avoids Cronie's special handling of `%`. See the [Cronie crontab format reference](https://github.com/cronie-crond/cronie/blob/master/man/crontab.5).

## Creating cron jobs

Start with a harmless job that appends a UTC timestamp to a log in your private Termux home. Check that `date -u` works by itself in your shell, then open your crontab:

```bash
crontab -e
```

Keep all other lines. Add the following as **one line in the editor**, not as a shell command. If you already use this log name, pick a distinct name in this line and the log command below. Leave a newline after the last crontab line.

```cron
* * * * * date -u >> "$HOME/.termux-cron-demo.log" 2>&1
```

Save and exit. The following commands check two different things:

```bash
crontab -l
tail -n 5 "$HOME/.termux-cron-demo.log"
```

The first command should show the new entry. Keep Termux open and run the second after the next minute boundary. Look for a **new timestamp** from this test: a saved entry, a running service, or an old log line alone does not prove that the job ran.

## Managing cron jobs

Once the test works, use `crontab -e` again and delete only the line containing `.termux-cron-demo.log`. Save and run `crontab -l` to confirm that the demo is gone and your other entries remain. Avoid `crontab -r` for this: it removes the whole personal crontab. Editing your table does not delete logs or stop a job already running.

For a real job, first run your command manually. Use a quoted private path like `"$HOME/.scripts/my-task.sh"` for an executable script with a valid shebang, and use absolute tool paths inside the script if it needs commands from outside the default Termux PATH. Give the job its own log and retain only as much output as you need. Don't schedule unattended upgrades or cleanups just to test cron.

## Troubleshooting

- **The service isn't running:** Reopen the shell after installing `termux-services`, then use `sv status crond`. If present, inspect `"$PREFIX/var/log/sv/crond/current"` for service errors.
- **The entry is listed but nothing ran:** Check the time fields, wait for a matching minute, and inspect the job output file. Check the command and whether its log directory exists and is writable. Cron does not load your interactive aliases or Bash startup profile for you.
- **It works with Termux open but misses runs in the background:** Android can suspend or stop Termux. Test on your device before relying on the schedule. Don't use it for alarms, critical backups, or strict deadlines.
