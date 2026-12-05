# Ubuntu 24.04 LTS on Termux

Use [Canonical's official Ubuntu image](https://hub.docker.com/_/ubuntu) tagged `24.04` (Noble Numbat), available for ARM64 and x86-64. Read the [PRoot-Distro setup and version check](README.md#check-your-installed-version) before running these steps. The commands below assume installed PRoot-Distro 5.x.

## Install and verify

Run these in Termux. If `ubuntu2404` is already in `proot-distro list`, keep that guest and choose a different unused name for a separate install.

```sh
proot-distro install ubuntu:24.04 --name ubuntu2404
proot-distro login ubuntu2404
```

Inside Ubuntu, confirm the release and architecture:

```sh
cat /etc/os-release
dpkg --print-architecture
```

Expect Ubuntu with `VERSION_ID="24.04"`. The architecture is normally `arm64` on ARM64 or `amd64` on x86-64.

## Use the guest

Still inside Ubuntu, use its package manager:

```sh
apt update && apt upgrade
```

Read prompts before accepting. Use `exit` to leave. Reenter with `proot-distro login ubuntu2404`. This is a minimal shell environment, not Ubuntu Desktop. Tools requiring a real system boot, such as snapd, are outside this guide.
