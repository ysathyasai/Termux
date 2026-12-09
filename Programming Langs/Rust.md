# Build and test Rust in Termux

Use the native [Termux Rust package](https://github.com/termux/termux-packages/blob/master/packages/rust/build.sh), not the desktop installer or a PRoot toolchain. A project in your private Termux home does not need shared-storage permission.

```sh
pkg install rust
rustc --version
cargo --version
```

If the package is unavailable, check [Termux package management](../General/PackageManagement.md) and your installation source before using a different installer.

## Create a first project

In your private home, create a new Cargo binary project. Use a different directory name if this one already exists.

```sh
cd "$HOME" && cargo new --vcs none termux-rust-demo && cd termux-rust-demo
```

`Cargo.toml` describes the project, and `src/main.rs` is its entry point. Replace the generated contents of `src/main.rs` with:

```rust
fn double(n: u32) -> Option<u32> {
    n.checked_mul(2)
}

fn main() {
    match double(21) {
        Some(value) => println!("{value}"),
        None => eprintln!("The result does not fit in u32"),
    }
}

#[cfg(test)]
mod tests {
    use super::double;

    #[test]
    fn doubles_a_small_number() {
        assert_eq!(double(21), Some(42));
    }

    #[test]
    fn reports_overflow() {
        assert_eq!(double(u32::MAX), None);
    }
}
```

Build and run from the project directory:

```sh
cargo run --offline
cargo test --offline
```

The program prints `42` and both tests pass. This project has no external dependencies, so it builds offline once the toolchain is installed. Projects that add crates may need an initial download before the same flags work.

## Formatting, linting and dependencies

- Check whether your installed toolchain provides the tools with `cargo fmt --version` and `cargo clippy --version`. If available, use `cargo fmt --check` or `cargo clippy --all-targets` from the project directory.
- If either command is missing, you can still build and test. Do not use `cargo install rustfmt` or `cargo install clippy` to try to install today's toolchain components: Cargo's install command installs published packages, not matching toolchain components. Consult the [Clippy installation guide](https://doc.rust-lang.org/stable/clippy/installation.html) and [Rustfmt documentation](https://github.com/rust-lang/rustfmt) for the toolchain you are using.
- Use the built-in [`cargo add` command](https://doc.rust-lang.org/cargo/commands/cargo-add.html) to add dependencies when needed, rather than installing a separate tool just to edit the manifest.

If linking fails, read the first linker error and check that you are using the compiler from native Termux and building inside private storage. Use the [Cargo Book](https://doc.rust-lang.org/cargo/) for additional project and test commands.
