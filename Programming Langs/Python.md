# Python on Termux

Start with the [Termux setup guide](../General/BasicSetup.md). Use Termux's private home directory for code and virtual environments. Android shared storage is fine for exporting files, not for running a development environment.

## Install and run Python

```sh
pkg update
pkg upgrade
pkg install python python-pip python-ensurepip-wheels

mkdir -p "$HOME/projects/python-demo"
cd "$HOME/projects/python-demo"
python --version
python -m pip --version
```

Create `hello.py` in that directory:

```python
print("Hello, Termux!")
```

```sh
python hello.py
```

## Isolate each project's dependencies

Run these commands from the project directory:

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip --version
```

The pip path printed by the last command should contain the project's `.venv`. Activation applies only to the current shell. Use `deactivate` when done, or run `.venv/bin/python` directly without activating.

If `venv` reports an `ensurepip` failure, install or update `python-ensurepip-wheels` with `pkg`, then retry with a **new** environment name so you retain the old directory until recovery is confirmed. If a Termux Python upgrade changes the Python version used by a project, rebuild its environment from its requirements file rather than copying the old environment to another phone.

Keep Python and pip themselves updated with Termux's package manager. Install project libraries inside your environment, not into Termux's system Python. See the [pip guide](Pip.md) for dependency commands and native extension caveats.

## Test an HTML page locally

This example only serves the dedicated preview directory and binds to loopback:

```sh
mkdir -p "$HOME/projects/python-demo/preview"
printf '%s\n' '<h1>Hello, Termux!</h1>' > "$HOME/projects/python-demo/preview/index.html"
python -m http.server 8000 --bind 127.0.0.1 --directory "$HOME/projects/python-demo/preview"
```

Open `http://127.0.0.1:8000/` on the same device. Stop the server with Ctrl+C. This is for local development, not production.

Sources: [Termux Python package recipe](https://github.com/termux/termux-packages/blob/master/packages/python/build.sh) and [Python venv documentation](https://docs.python.org/3/library/venv.html).
