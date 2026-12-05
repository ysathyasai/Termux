# Linux userspace with PRoot-Distro

PRoot-Distro runs Linux userspace tools inside Termux without Android root or a Docker daemon. It uses Android's existing kernel. It is not a VM or a security boundary: only use images you trust, and do not expect services that require a real init system, kernel features, or privileged containers to work.

## Check your installed version

In the **Termux host shell**, not inside another PRoot session:

```sh
pkg update
apt-cache policy proot-distro
```

The guides below use **PRoot-Distro 5.x** and its image-tag syntax. The installed and candidate versions in `apt-cache policy` can differ; a mirror may lag. If the candidate is not 5.x, see [Termux mirror guidance](../PackageManagement.md#recover-from-a-broken-mirror). Do not use these commands on v4 or install a random replacement package.

If you already have a v4 guest, **back it up before upgrading and before your first 5.x login**. Shut down work in the guest, use the backup command supported by your installed version (`proot-distro backup --help`), and verify the archive can be listed and has been copied somewhere safe. A standard [Termux home backup](../Backup/backup_guide.md) does not contain the guest. The [upstream migration notes](https://github.com/termux/proot-distro/issues/666) explain why the first v5 login to an old guest should not be assumed reversible. If you already upgraded but have not logged in, preserve a verified copy of your guest data before proceeding.

On a fresh setup with a 5.x candidate, or once your existing guests are backed up, install the tool and verify the installed version before proceeding:

```sh
pkg install proot-distro
apt-cache policy proot-distro
```

The package pulls in the Termux build of PRoot. You do not need a separate installer.

## Choose an image for your device

| Guide | Publisher's image | Pick it when |
| --- | --- | --- |
| [Debian 12](debian.md) | `debian:12` | You want a small, conventional Linux workspace on ARM64 or x86-64 |
| [Ubuntu 24.04 LTS](ubuntu.md) | `ubuntu:24.04` | You need an Ubuntu-specific shell workflow on ARM64 or x86-64 |
| [Arch Linux](arch.md) | `archlinux:base` | Your Termux userspace is x86-64 and you want Arch's rolling package set |

These guides pin the Debian and Ubuntu **release series**, not a particular image digest. Arch is rolling and `base` changes. If you need a reproducible environment, record your exact image digest and installed packages. The guides are checked against [upstream PRoot-Distro documentation](https://github.com/termux/proot-distro) and official image metadata; this is not a physical Android compatibility certification.

## Know which shell you are in

- **Termux host:** Use `pkg` to install Termux software. From here use `proot-distro list` and `proot-distro login NAME` to manage or enter guests.
- **Linux guest:** Use that guest's package tools, such as `apt` or `pacman`. The guest prompt may show root; that is not Android root. Use `exit` to return to Termux.

A download error can come from the image registry, not the Termux mirror. If the image has no matching architecture, choose a native image rather than forcing an architecture override. Exit guest sessions before making backups. Use `proot-distro backup --help` for your tool's backup options, and do not use reset or remove to troubleshoot a guest that holds files you need.
