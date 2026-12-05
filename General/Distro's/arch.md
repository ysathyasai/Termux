# Arch Linux on Termux (x86-64)

The [official Arch Linux image](https://hub.docker.com/_/archlinux) is **amd64 only**. Use this recipe only when `dpkg --print-architecture` in Termux reports `x86_64`. On an ARM64 Android phone, choose [Debian](debian.md) or [Ubuntu](ubuntu.md) instead. The official Arch image is not an Arch Linux ARM image, and this guide does not use emulation or third-party builds.

Read the [PRoot-Distro setup and version check](README.md#check-your-installed-version) before running these steps. The commands below assume installed PRoot-Distro 5.x.

## Install and verify

Run these in Termux. If `arch-base` is already in `proot-distro list`, keep that guest and choose a different unused name for a separate install.

```sh
proot-distro install archlinux:base --name arch-base
proot-distro login arch-base
```

Inside the guest, check its identity:

```sh
cat /etc/os-release
pacman --version
```

The `base` tag rolls forward as Arch updates. There is no fixed Arch release number to expect.

## Use the guest

Still inside Arch, refresh and upgrade together; do not refresh its package database and then install against an unupgraded system.

```sh
pacman -Syu
```

Read prompts before accepting. Use `exit` to leave. Reenter with `proot-distro login arch-base`. If signature checks fail, see the [upstream package signing documentation](https://wiki.archlinux.org/title/Pacman/Package_signing) rather than bypassing verification.
