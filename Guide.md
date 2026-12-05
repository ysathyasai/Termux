# Termux walkthrough

Termux brings a package-managed shell to Android without requiring root. It runs as an Android app, not as a standalone Linux distribution, so file paths, permissions, background jobs, and package availability differ from desktop Linux.

## Getting started

### Installation

Follow the [installation steps](General/BasicSetup.md#installation) and keep the main app and its add-ons on the same source. This guide assumes the upstream F-Droid or GitHub builds unless noted.

### Basic setup

[Update packages and make a private workspace](General/BasicSetup.md#first-launch-and-package-update). Use [shared storage](General/BasicSetup.md#optional-android-shared-storage) only when importing or exporting files.

## Programming and development

Here are small end-to-end checks for three common toolchains. Install the one you want to use and run the commands in a writable directory under `$HOME`.

### Python

```sh
pkg install python
python -c 'print("Hello from Termux")'
```

Use the [Python guide](Programming%20Langs/Python.md) for a longer setup.

### C

```sh
pkg install clang
mkdir -p "$HOME/projects/termux-hello"
cd "$HOME/projects/termux-hello"
cat > hello.c <<'C'
#include <stdio.h>

int main(void) {
    puts("Hello from Termux");
    return 0;
}
C
clang -Wall -Wextra hello.c -o hello
./hello
```

The native compiler here is Clang; use `clang++` for C++. See the [C guide](Programming%20Langs/C.md) and [C++ guide](Programming%20Langs/C%2B%2B.md).

### JavaScript

```sh
pkg install nodejs
node -e 'console.log("Hello from Termux")'
```

For projects with native dependencies, check whether the project explicitly supports Android; a successful Node installation does not make every npm module portable. See the [language guides](Programming%20Langs/README.md) for other toolchains.

## Customizing your environment

Set aliases, prompts, fonts, and colors with the [environment guide](General/Environment%20Customisation.md). Try the optional Bash settings without overwriting your current configuration.

## Automation and productivity

See [local automation](Cool%20Stuff/README.md) and [the tmux setup guide](Programming%20Stuff/Dev_Environment/setup_tmux.md). Android may suspend or stop jobs in the background, so test schedules on the actual device before relying on them.

## Networking and device features

Use the [SSH guide](General/RemoteAccess.md) for devices you control and the [Termux:API guide](General/termux_api/setup_termux_api.md) for optional Android features. Grant only the permissions that the command needs.

## Backup and restore

Follow [backup and restore](General/Backup.md) before uninstalling or changing distribution channels. A home archive covers files, not the installed packages under `$PREFIX`.

## Troubleshooting

Use the [troubleshooting guide](General/troubleshooting.md) to distinguish app signature, storage, package, and Android background issues.

## Upstream resources

- [Termux app and installation guidance](https://github.com/termux/termux-app)
- [Package management](https://github.com/termux/termux-packages/wiki/Package-Management)
- [Execution environment](https://github.com/termux/termux-packages/wiki/Termux-execution-environment)
