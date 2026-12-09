# C++ on Termux

Use Clang to compile C++ in a normal [Termux session](../General/BasicSetup.md). You don't need Android root or shared-storage access. Keep the project under Termux's private home directory so the compiled executable can run.

## Install the C++ compiler

```sh
pkg update
pkg install clang
clang++ --version
mkdir -p "$HOME/projects/cpp-add"
cd "$HOME/projects/cpp-add"
```

`clang++` is the C++ driver for Clang. Termux's [LLVM package recipe](https://github.com/termux/termux-packages/blob/master/packages/libllvm/build.sh) also provides a `g++` alias for Clang; that name does not make it GNU GCC. Use `clang++` explicitly in the examples below.

## Build and run a small C++17 project

Create the following three files in the project directory with your editor. The program reads two integers and prints their sum, like a small programming-judge exercise.

### `add.hpp`

```cpp
#pragma once
long long add(int a, int b);
```

### `add.cpp`

```cpp
#include "add.hpp"

long long add(int a, int b) {
    return static_cast<long long>(a) + b;
}
```

### `main.cpp`

```cpp
#include <iostream>
#include "add.hpp"

int main() {
    int a, b;
    if (!(std::cin >> a >> b)) {
        std::cerr << "Expected two integers.\n";
        return 1;
    }
    std::cout << add(a, b) << '\n';
}
```

Save `8 -3` in a file named `input.txt`. Then compile and run:

```sh
clang++ -std=c++17 -Wall -Wextra -pedantic main.cpp add.cpp -o add
./add < input.txt
```

The result is `5`. Include both `.cpp` files in the compile command; compiling only `main.cpp` leaves the `add` function undefined at link time. Use `-g` when you need debug symbols, or add `-O2` for an optimized build.

## Make the build repeatable

Install `make` with `pkg install make` if you don't already have it. Save this file next to the source. Indent the recipe line with a real tab.

### `Makefile`

```makefile
CXX := clang++
CXXFLAGS := -std=c++17 -Wall -Wextra -pedantic

add: main.cpp add.cpp add.hpp
	$(CXX) $(CXXFLAGS) main.cpp add.cpp -o $@
```

Run `make`, then `./add < input.txt`. The build runs again when either source file or the shared header changes. You can also run `make -B` to force a rebuild after changing the compiler flags.

## Troubleshooting

- **`clang++: command not found`:** Install `clang` in the same shell where you plan to build. A PRoot guest has its own package manager. See [package management](../General/PackageManagement.md).
- **`Permission denied` when running the binary:** If you built under Android shared storage, move the source to a private project directory under `$HOME` and rebuild there.
- **`undefined reference`:** Confirm that the relevant `.cpp` files are part of the same link command. A declaration in a header does not link its implementation on its own.
