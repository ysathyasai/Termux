# Use OpenJDK 17 in Termux

Install the JDK in native Termux, not inside a PRoot Linux guest. Check your [Termux installation source](../Guide.md) and use [package management](../General/PackageManagement.md) if the package index or mirror fails.

```sh
pkg install openjdk-17
java -version
javac -version
```

`java` runs programs; `javac` compiles them. Check both version outputs. When multiple JDKs are installed, the plain commands may not select 17.

## Compile and run a program

In a project directory under your Termux home, save the following as `HelloWorld.java`. The filename must match the public class name.

```java
public class HelloWorld {
    public static void main(String[] args) {
        String name = args.length == 0 ? "Termux" : args[0];
        System.out.println("Hello, " + name + "!");
    }
}
```

```sh
javac --release 17 HelloWorld.java &&
    java -cp . HelloWorld "Ada Lovelace"
```

Expected output: `Hello, Ada Lovelace!`. Run without the quoted argument to get `Hello, Termux!`. The explicit classpath `.` tells Java to load the compiled class from the current directory. `--release 17` targets Java 17; it does not switch the runtime that `java` uses.

## Select the exact JDK for one task

You do not need to change `JAVA_HOME` or `PATH` globally. If a build requires Java 17 exactly, use the JDK directory from the [Termux package definition](https://github.com/termux/termux-packages/blob/master/packages/openjdk-17/build.sh). `$PREFIX` is the Termux package prefix, not the JDK root. Remove any old `JAVA_HOME=$PREFIX` assignment you added from an earlier version of this guide.

From the directory containing `HelloWorld.java`:

```sh
(
    export JAVA_HOME="${PREFIX:?Run this in native Termux}/lib/jvm/java-17-openjdk"
    if [ ! -x "$JAVA_HOME/bin/java" ] || [ ! -x "$JAVA_HOME/bin/javac" ]; then
        printf 'OpenJDK 17 not found at %s; install openjdk-17 first.\n' "$JAVA_HOME" >&2
        exit 1
    fi
    "$JAVA_HOME/bin/javac" --release 17 HelloWorld.java &&
        "$JAVA_HOME/bin/java" -cp . HelloWorld
)
```

The parentheses limit the environment change to this block. For another build tool, pass it the same JDK home only for that build and check the tool's supported Java versions.
