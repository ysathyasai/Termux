# Docker and PRoot from Termux

If you want a Linux shell on your phone, use PRoot-Distro. If your project needs Docker Engine or Compose, run it on a supported host. These are different tools, even when both start with a Linux image.

## Android: use a Linux userspace

Follow the [PRoot-Distro guide](../../General/Distro%27s/README.md) to choose Debian or Ubuntu and use the commands for your installed PRoot-Distro version. This is useful for compilers, package managers, and command-line programs that do not need special kernel features. A PRoot guest shares the phone's Android kernel and is not a container security boundary.

Stock, unrooted Termux with a PRoot guest is **not a supported Docker Engine host**. Guest root is not Android root, and installing a Docker package in the guest does not provide the kernel facilities the daemon needs. Docker's [rootless mode](https://docs.docker.com/engine/security/rootless/#prerequisites) still needs support for user namespaces on the host.

## Docker and Compose: use a supported host

Follow Docker's official setup for [Docker Engine on Linux](https://docs.docker.com/engine/install/) or [Docker Desktop on Windows](https://docs.docker.com/desktop/setup/install/windows-install/). If a supported host is already set up for SSH, you can use Termux as a terminal to that host and run these commands there, not inside PRoot:

```sh
docker version
docker compose version
```

In [`docker version`](https://docs.docker.com/reference/cli/docker/version/), check for a **Server** section from the engine you expect. A **Client** section alone, or output from `docker --version`, does not mean the daemon is running or reachable. `docker compose version` only checks whether the Compose command is available. If the server is missing, check the engine on the host and the active Docker context before running a project.

Once those checks pass, use the project's Compose instructions on that host. For next steps, see [Docker's Compose quickstart](https://docs.docker.com/compose/gettingstarted/). Do not expose the Docker daemon on an unauthenticated network port to connect from your phone.
