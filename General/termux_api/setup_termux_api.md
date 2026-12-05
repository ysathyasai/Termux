# Termux:API setup

Termux:API lets terminal commands read supported Android device information or request Android features. You do not need it for ordinary shell and package commands.

## Install matching components

For **F-Droid or upstream GitHub Termux**:

1. Install the Termux:API Android add-on from the same source as the main app: [F-Droid add-on](https://f-droid.org/packages/com.termux.api/) or [upstream GitHub releases](https://github.com/termux/termux-api/releases).
2. Run the following inside Termux to install the command-line client:

   ```sh
   pkg install termux-api
   ```

Matching signatures are required. Installing the CLI alone does not install the Android add-on. See the [upstream Termux:API instructions](https://github.com/termux/termux-api#installation).

The **Google Play build** has a different set of API commands and built-in integrations. Check [its current documentation](https://github.com/termux-play-store) instead of installing an F-Droid or GitHub add-on on top of it.

## Verify a low-risk command

```sh
termux-battery-status
```

On a supported installation this prints JSON, such as battery percentage and charging status. See the [battery example](examples/battery_status.md) for more context.

Grant permissions only for features you use. General shared-storage permission is not a prerequisite for getting battery status. Camera, location, SMS, notifications, and other features may depend on Android version, grant state, or installation source. An SMS command sends a real message and can incur carrier charges; do not use it just to test that the API is installed.

## Troubleshooting

- **Command not found:** Confirm that the CLI package is installed inside Termux.
- **Command hangs or cannot connect:** Verify the add-on is installed and that it and the main app were obtained from the same source. Compare with [upstream installation guidance](https://github.com/termux/termux-app#installation).
- **Permission error:** Check the app permissions in Android for the specific feature, then retry that command. Some requests need Termux open in the foreground.
- **No support for a command on the Play build:** Use that build's published list; don't try to bypass Android's signing checks.
