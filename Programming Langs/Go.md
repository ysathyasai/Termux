# Go Programming Guide for Termux

Install Go through Termux, then create, run, and test a small module. The example uses only the Go standard library, so it needs no module downloads after installation.

## Table of Contents

- [Installation](#installation)
- [Project setup](#project-setup)
- [Writing and running Go programs](#writing-and-running-go-programs)
- [Testing and building](#testing-and-building)
- [Troubleshooting](#troubleshooting)

## Installation

In native Termux, install the [Termux Go package](https://github.com/termux/termux-packages/tree/master/packages/golang):

```bash
pkg update && pkg install golang && go version
```

Run `go version` after the installation succeeds. This walkthrough keeps all source files and binaries in Termux's private home directory; it doesn't need Android shared-storage permission.

## Project setup

Run this once from your Termux shell. Choose an unused directory name if you already have a project at this path.

```bash
mkdir -p "$HOME/projects" &&
  mkdir "$HOME/projects/go-hello" &&
  cd "$HOME/projects/go-hello" &&
  go mod init example.com/go-hello
```

The directory is intentionally outside `$HOME/go/src`. A Go module is identified by its `go.mod` file, not by its location in `GOPATH`. The example module path is a local identifier here; `go mod init` does not register a domain. No `.bashrc` edits or `GOPATH` overrides are needed.

When you return to the project later, just run `cd "$HOME/projects/go-hello"`. Don't initialize it again.

## Writing and running Go programs

Create `main.go` in the module root:

```go
package main

import (
	"fmt"
	"strings"
)

func greeting(name string) string {
	name = strings.TrimSpace(name)
	if name == "" {
		name = "Go"
	}
	return "Hello, " + name + "!"
}

func main() {
	fmt.Println(greeting(""))
}
```

Run the current package from the project directory:

```bash
go run .
```

Expected output: `Hello, Go!`

## Testing and building

Create `main_test.go` next to `main.go`:

```go
package main

import "testing"

func TestGreeting(t *testing.T) {
	for _, tc := range []struct {
		name string
		want string
	}{
		{"", "Hello, Go!"},
		{"   ", "Hello, Go!"},
		{" Ada ", "Hello, Ada!"},
	} {
		if got := greeting(tc.name); got != tc.want {
			t.Errorf("greeting(%q) = %q; want %q", tc.name, got, tc.want)
		}
	}
}
```

Format the code, run the tests and static checks, then build and run the executable:

```bash
go fmt ./... &&
  go test ./... &&
  go vet ./... &&
  go build -o ./go-hello . &&
  ./go-hello
```

The final command should again print `Hello, Go!`. The resulting binary is built for the environment you ran the commands in. For another standalone program, create another module or use a separate subdirectory; two files declaring `func main()` cannot belong to the same package.

## Troubleshooting

- **`go: command not found`**: Check that `pkg install golang` succeeded in native Termux. A PRoot distro has its own Go package and commands.
- **Go can't find `go.mod`**: Change to the project directory or check `go env GOMOD`. Don't enable module mode globally to fix a missing project file.
- **A standalone Go tool isn't on `PATH`**: Check `go env GOBIN GOPATH`. Installed tools go into `GOBIN` if set, or normally into the first `GOPATH` entry's `bin` directory. No external tools are needed for the walkthrough.
- **Next steps**: Try the official [Go module tutorial](https://go.dev/doc/tutorial/create-module) or [Go HTTP examples](https://pkg.go.dev/net/http#pkg-examples).
