# Load personal shortcuts when Bash opens

Use Bash startup files for quick, local settings such as aliases and prompt changes. Put delayed work in [at](task_scheduler.md), recurring work in [cron](cron_jobs.md), and do not run installs, upgrades or daemons each time you open a shell.

## Try a shortcut without changing startup files

Check that you are in Bash with `printf '%s\n' "${BASH_VERSION:-not Bash}"`. In an interactive Bash session, run:

```bash
alias ll='ls -la'
```

Type `ll` on the next line to try it. This change lasts only in that shell.

## Keep the shortcut across sessions

Back up `~/.bashrc` if it already exists. Open it in your editor and add this block once near the end, after any earlier definition of the same alias. Do not replace the rest of your file.

```bash
case $- in
    *i*) alias ll='ls -la' ;;
esac
```

The condition limits the customization to interactive shells without skipping anything else in your file. Run `bash -n "$HOME/.bashrc"` to check the syntax. Then open another Bash session and run `alias ll` to confirm it loaded. If you already have a reviewed local copy of this repo's [optional Bash profile](../../General/.bashrc), it includes this alias; you can instead keep that file separate and source it as described in the [environment setup guide](../../General/Environment%20Customisation.md).

## If a new shell does not pick it up

An interactive **non-login** Bash reads `~/.bashrc`. A login Bash reads `/etc/profile` and the first readable user file among `~/.bash_profile`, `~/.bash_login`, and `~/.profile`. From Bash, `shopt -q login_shell && printf 'login shell\n'` tells you if that distinction matters. If your active login file does not already source `~/.bashrc`, add the following block once to that file; do not create a higher-priority file that would hide your existing setup.

```bash
case $- in
    *i*)
        if [ -r "$HOME/.bashrc" ]; then
            . "$HOME/.bashrc"
        fi
        ;;
esac
```

If a configuration error makes your usual shell difficult to use, start `bash --noprofile --norc` from a working terminal to inspect or restore the file. If you use Zsh, use its own startup files rather than expecting it to load Bash aliases.

See [Bash startup files](https://www.gnu.org/software/bash/manual/html_node/Bash-Startup-Files.html) for the full loading rules.
