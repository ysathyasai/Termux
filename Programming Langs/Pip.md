# Manage Python packages on Termux

Use `pkg` for the Termux-managed Python runtime and pip. Use `python -m pip` inside a project environment for Python libraries. Termux guards its packaged pip against replacement; don't use pip to upgrade itself in the system environment.

## Create an environment

Follow [Python setup](Python.md) to install the Termux packages. From your project directory in Termux's private home:

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip --version
```

Confirm the output points into `.venv` before adding a dependency. If pip is missing in a freshly created environment, use the [Python setup recovery steps](Python.md#isolate-each-projects-dependencies).

## Install and inspect a project dependency

```sh
python -m pip install requests
python -m pip show requests
python -m pip check
```

Install packages only from sources you trust. Packages involving compiled extensions may not publish Android-compatible wheels. Check the [Termux package guide](../General/PackageManagement.md) for supported native packages before trying to build large dependencies. A library installed into system Python is not automatically visible in an isolated environment; don't install two copies or disable isolation just to hide an error.

## Rebuild from requirements

If the project already has a requirements file, use it rather than replacing it:

```sh
python -m pip install -r requirements.txt
python -m pip check
```

To share a snapshot of an otherwise clean environment, run `python -m pip freeze` and review the output before saving it; it can include transitive dependencies or local paths. Don't commit the `.venv/` directory. Recreate it when moving projects to another machine or after a Python version change.

Sources: [Termux's pip guard](https://github.com/termux/termux-packages/blob/master/packages/python-pip/install_py_preventing_pip_from_installing.patch) and the [Python packaging guide](https://packaging.python.org/en/latest/guides/installing-using-pip-and-virtual-environments/).
