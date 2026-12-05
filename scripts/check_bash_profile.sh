#!/usr/bin/env bash
set -euo pipefail
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
home=$(mktemp -d)
trap 'rm -rf -- "$home"' EXIT
profile="$root/General/.bashrc"
bash -n "$profile"
mkdir -p "$home/bin" "$home/scripts"
for command in clear figlet python3 pkill am; do
    printf '#!/bin/bash\n: > "$HOME/unexpected-command"\nexit 13\n' > "$home/bin/$command"
    chmod +x "$home/bin/$command"
done
touch "$home/scripts/motivation.py"

env -i HOME="$home" PATH="$home/bin:/usr/bin:/bin" PROFILE="$profile" bash --noprofile --norc -c '
    set -e
    source "$PROFILE"
    ! declare -F ss
'
cat > "$home/check-profile" <<'CHECK'
set -e
export HISTFILE="$HOME/history"
source "$PROFILE"
[[ "$HISTFILE" == "$HOME/history" ]]
[[ ! -e "$HOME/unexpected-command" ]]
if ss 2>/dev/null; then exit 14; fi
mkdir -p "$HOME/storage/shared" "$HOME/projects/Termux"
ss
[[ "$PWD" == "$HOME/storage/shared" ]]
termux
[[ "$PWD" == "$HOME/projects/Termux" ]]
PATH=/nonexistent
[[ "$(good_night)" == "Good Night" ]]
[[ ! -e "$HOME/unexpected-command" ]]
unset HISTFILE
CHECK
# Allocate a terminal so interactive bash has job control in CI.
env -i HOME="$home" PATH="$home/bin:/usr/bin:/bin" PROFILE="$profile" TERM=dumb \
    script -eqc 'bash --noprofile --norc -ic '\''source "$HOME/check-profile"'\''' /dev/null
echo "Bash profile passed non-interactive and clean interactive shell checks"
