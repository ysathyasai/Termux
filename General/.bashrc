# Optional Bash profile for Termux. Source from an existing ~/.bashrc.
# No external commands are run just by loading this file.
case $- in
    *i*) ;;
    *) return 0 ;;
esac

ss() {
    if [[ ! -d "$HOME/storage/shared" ]]; then
        printf '%s\n' 'Shared storage is unavailable. If needed, run termux-setup-storage and grant access.' >&2
        return 1
    fi
    cd -- "$HOME/storage/shared"
}

termux() {
    local project_dir=${TERMUX_PROJECT_DIR:-"$HOME/projects/Termux"}
    if [[ ! -d "$project_dir" ]]; then
        printf 'Project directory not found: %s\n' "$project_dir" >&2
        return 1
    fi
    cd -- "$project_dir"
}

termux_banner() {
    if command -v figlet >/dev/null 2>&1; then
        figlet -- "$1"
    else
        printf '%s\n' "$1"
    fi
}

good_night() { termux_banner 'Good Night'; }
good_morning() { termux_banner 'Good Morning'; }

alias p='python'
alias sb='source ~/.bashrc'
alias n='nano'
alias m='micro'
alias mb='micro ~/.bashrc'
alias f='figlet'
alias code='code-server'
alias ll='ls -la'
alias pkgupdate='pkg update && pkg upgrade'
alias aptupdate='apt update && apt upgrade'
alias c='clear'
alias cl='clear'
alias cle='clear'
alias clea='clear'
alias e='exit'
alias eng='exit'
alias enjoy='exit'
alias browse='w3m'
