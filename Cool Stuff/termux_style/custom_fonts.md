# Install a custom Termux font without losing the old one

Termux reads `$HOME/.termux/font.ttf` as its custom font. Download a complete TrueType (`.ttf`) file from a trusted publisher, such as the [Nerd Fonts releases](https://github.com/ryanoasis/nerd-fonts/releases), and extract it **before** installing it. Prefer a monospaced variant for terminal columns and box drawing. Do not download directly to the active `font.ttf`: an interrupted transfer can replace a working font with a partial file.

## Validate, back up and apply

In native Termux, install the font inspector:

```sh
pkg install fontconfig
```

In the block below, change the source to the path of your downloaded, extracted TTF. A file under your private Termux home does not need Android shared-storage permission.

```sh
(
    set -eu
    umask 077
    source_font="$HOME/JetBrainsMonoNerdFontMono-Regular.ttf"
    config="$HOME/.termux"
    active="$config/font.ttf"
    mkdir -p "$config"
    if [ ! -f "$source_font" ] || [ -L "$source_font" ]; then
        printf 'Expected a downloaded font file: %s\n' "$source_font" >&2
        exit 1
    fi
    if [ -L "$active" ] || { [ -e "$active" ] && [ ! -f "$active" ]; }; then
        printf 'Unexpected font target: %s\n' "$active" >&2
        exit 1
    fi
    stage=$(mktemp -d "$config/font-staging.XXXXXX")
    trap 'rm -f -- "$stage/font.ttf"; rmdir -- "$stage"' EXIT
    cp -- "$source_font" "$stage/font.ttf"
    if ! format=$(fc-scan --format '%{fontformat}' "$stage/font.ttf") ||
        [ "$format" != TrueType ]; then
        printf 'The staged file did not scan as a single TrueType font.\n' >&2
        exit 1
    fi
    if [ -f "$active" ]; then
        backup=$(mktemp -d "$config/font-backup.XXXXXX")
        cp -- "$active" "$backup/font.ttf"
        printf 'Previous font saved at: %s/font.ttf\n' "$backup"
    fi
    mv -fT -- "$stage/font.ttf" "$active"
    termux-reload-settings
)
```

A successful scan checks the format, not the font's trustworthiness or how it renders on Android. If reload fails after the file was installed, the previous font is still in the printed backup folder. Try reopening Termux and check that your usual text and symbols render.

## Restore or reset

To restore the previous font, rerun the block with `source_font` set to the printed backup file. To return to the system font, move `~/.termux/font.ttf` to a new, unused filename under your private home, then run `termux-reload-settings`. Do not dump a binary font into the terminal with `cat`; use `fc-scan` for its metadata.

See the [Termux reload command](https://github.com/termux/termux-tools/blob/master/scripts/termux-reload-settings.in) for the settings it refreshes.
