# Debian 12 on Termux

Use the [official Debian container image](https://hub.docker.com/_/debian) tagged `12` (Bookworm), available for ARM64 and x86-64. Read the [PRoot-Distro setup and version check](README.md#check-your-installed-version) before running these steps. The commands below assume installed PRoot-Distro 5.x.

## Install and verify

Run these in Termux. If `debian12` is already in `proot-distro list`, keep that guest and choose a different unused name for a separate install.

```sh
proot-distro install debian:12 --name debian12
proot-distro login debian12
```

Inside Debian, confirm the release and architecture:

```sh
cat /etc/os-release
dpkg --print-architecture
```

Expect Debian with `VERSION_ID="12"`. The architecture is normally `arm64` on ARM64 or `amd64` on x86-64.

## Use the guest

Still inside Debian, use its package manager:

```sh
apt update && apt upgrade
```

Read prompts before accepting. Use `exit` to leave. Reenter with `proot-distro login debian12`. Install guest packages only after that login; Termux packages are managed separately in the host.
