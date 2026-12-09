# Ruby on Termux

Install Ruby with Termux's package manager, then run your first program from private storage. Start with a working [Termux session](../General/BasicSetup.md). You do not need root, a desktop Ruby version manager, or Android shared-storage permission for this guide.

## Install and verify

```sh
pkg update
pkg install ruby
ruby --version
gem --version
```

Use [the package-management guide](../General/PackageManagement.md) if the mirror is unavailable or asks you to resolve an upgrade. Keep Ruby and RubyGems on the Termux package upgrade path rather than replacing RubyGems separately.

## Run your first script

```sh
mkdir -p "$HOME/projects/ruby-hello"
cd "$HOME/projects/ruby-hello"
```

Create `hello.rb` in that directory:

```ruby
name = ARGV.fetch(0, "Ruby")
puts "Hello, #{name}!"
```

Check its syntax and run it:

```sh
ruby -c hello.rb
ruby hello.rb
ruby hello.rb Termux
```

The commands print `Syntax OK`, `Hello, Ruby!`, and `Hello, Termux!`. No gems or network access are needed for this example after installation.

## Manage project dependencies

If an existing project has a `Gemfile`, check `bundle --version`, then follow that project's Ruby and Bundler version requirements. Use `bundle install` from that directory and run its commands with `bundle exec`. Keep `Gemfile.lock` under version control for applications so collaborators resolve the same dependency versions. A project that requires a different Ruby version may need a separate environment rather than a change to your main Termux installation.

## Troubleshooting

- **Ruby not found:** Make sure you installed it in the same environment where you are running it. A PRoot Linux guest has a separate package manager from the main Termux shell.
- **A gem fails to compile a native extension:** Read the first compiler error and the gem's upstream requirements. The [Termux Ruby package recipe](https://github.com/termux/termux-packages/blob/master/packages/ruby/build.sh) declares the build tools it recommends. If needed, run `pkg install clang make pkg-config` and install the specific library the gem requires; there is no separate Ruby development package to install. Some gems do not support Android.
- **The gem registry reports a certificate error:** Check the phone's date and time, then update packages and certificates through Termux. Do not disable TLS verification.

See the [Ruby documentation](https://www.ruby-lang.org/en/documentation/), [RubyGems guides](https://guides.rubygems.org/), and [Bundler documentation](https://bundler.io/guides/getting_started.html).
