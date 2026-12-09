# Schedule a one-time job in Termux

Use `at` to queue a one-time shell command. Use [cron](cron_jobs.md) for recurring schedules, or a [startup script](startup_scripts.md) for a command that should run when your shell opens. Android can suspend or stop background processes, so do not rely on Termux jobs for alarms or critical deadlines.

## Start the scheduler

In native Termux, install the [at package](https://github.com/termux/termux-packages/blob/master/packages/at/build.sh) and [Termux services](https://github.com/termux/termux-services):

```sh
pkg install at termux-services
```

After installation, restart the Termux shell so the service supervisor starts. Enable the packaged scheduler and check its status:

```sh
sv-enable atd
sv status atd
```

Look for `run: atd:` in the status. If it is down or missing, resolve that before depending on a queued job. Check the service log at `$PREFIX/var/log/sv/atd/current` if present. Accepting a job and executing it are separate steps.

## Queue and verify a harmless test

Run this from a shell without exported credentials. `at` keeps much of the submission environment with the job, so do not queue secrets or paste saved job scripts into support threads.

```sh
(
    set -eu
    umask 077
    demo_dir=$(mktemp -d "$HOME/at-demo.XXXXXX")
    export demo_dir
    at now + 2 minutes <<'JOB'
date > "$demo_dir/ran-at.txt"
JOB
    printf 'After the scheduled time, check: %s/ran-at.txt\n' "$demo_dir"
)
```

Record the job number that `at` prints. Run `atq` to list queued jobs. After the scheduled time, open the printed file and check its timestamp. The file is the proof the test ran; a job disappearing from `atq` is not. If nothing appears, check `sv status atd`, then try again with Termux open before relying on background execution.

## Cancel or defer work

To cancel a job that has not started, run `atrm JOB_ID` with the exact number from `atq`, then run `atq` again. This does not stop a command that has already started.

`batch` also queues one-time work, but it waits for system load to be low enough. It is not a schedule for a fixed time. See the [at and batch manual](https://manpages.debian.org/trixie/at/at.1.en.html) for command options and accepted time formats.
