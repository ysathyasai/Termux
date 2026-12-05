# Termux Guide Collection

<p align="center">
  <img width="180" alt="Termux logo" src="https://github.com/user-attachments/assets/87df946c-3d81-40a5-ada7-52e344d5ffa1">
</p>

A practical guide by [Yejju Sathya Sai](https://github.com/ysathyasai) to using Android as a small development workstation. Set up a package-managed shell, build and run a program, customize Bash, and recover your files when you switch devices.

This is an independent documentation project, not an Android app or an installer. You can read everything on GitHub without cloning it or granting any permissions.

## Quick start

1. [Install Termux and verify your first session](General/BasicSetup.md). Start with F-Droid or the official upstream GitHub releases if you are setting up a new device.
2. [Learn the package commands](General/PackageManagement.md) before adding packages. Keep scripts and Git checkouts in Termux's private home directory, not Android shared storage.
3. Pick a workflow below. Install only the tools and Android add-ons that workflow needs.

## Guides

| Start here | What you can do |
| --- | --- |
| [First session](General/BasicSetup.md) | Install the app, update packages, create a workspace, and verify the shell |
| [Termux walkthrough](Guide.md) | Progress from the first session to development, customization, and backups |
| [General](General/README.md) | Find the package, storage, API, SSH, and troubleshooting guides |
| [Programming languages](Programming%20Langs/README.md) | Choose a language and its native Termux toolchain |
| [Development workflows](Programming%20Stuff/README.md) | Explore editors, CI, cloud tools, and containers; check each workflow's prerequisites |
| [Customization and automation](Cool%20Stuff/README.md) | Configure your shell, appearance, and local automation |
| [Tools](Tools/README.md) | Browse development, media, networking, and system utilities |
| [Backup and restore](General/Backup.md) | Verify a backup before uninstalling or changing installation sources |

## Before copying commands

- **Use one installation source.** Mainline Termux and its add-ons must have matching signatures. Don't mix APKs from F-Droid, upstream GitHub, or Google Play. Back up files before removing your existing app.
- **Keep Android storage separate.** Code belongs under `$HOME`. Only grant [shared storage access](General/BasicSetup.md#optional-android-shared-storage) when you need to move files in or out.
- **Termux is not a root shell or an ordinary desktop Linux install.** Packages and paths differ. Check [Termux's execution environment](https://github.com/termux/termux-packages/wiki/Termux-execution-environment) before copying desktop tutorials.
- **Review shell code before running it.** You don't need to pipe a remote script into a shell or replace your configuration to follow this guide. The [optional Bash configuration](General/Environment%20Customisation.md#step-4-using-the-optional-bash-configuration) can be tried without replacing your settings.

## Get help or contribute

If a step fails, try the [troubleshooting guide](General/troubleshooting.md). For a documentation issue, [open a repository issue](https://github.com/ysathyasai/Termux/issues) with the guide name, Android version, Termux installation source, and the exact error. Remove tokens, account details, and private file paths from any logs. Report bugs in the app or its packages to the appropriate [upstream tracker](General/troubleshooting.md#where-to-report-a-problem).

Contributions are welcome. Say which installation source and Android version you tested. Distinguish steps verified on Android from shell examples checked on desktop Linux.

### Validate a change locally

Run these checks from the repository root (on Termux or a system with Python 3 and Bash):

```sh
python3 scripts/check_doc_links.py
bash scripts/check_bash_profile.sh
```

The checks cover relative documentation links and the Bash profile. They do not install Termux or verify Android permissions.

## License

[Apache License 2.0](LICENSE).
