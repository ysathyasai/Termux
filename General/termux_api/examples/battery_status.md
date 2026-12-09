# Read battery status with Termux:API

Set up the Android add-on and the Termux package using the [Termux:API guide](../setup_termux_api.md). In Termux, install the JSON parser with `pkg install jq`.

## Take one reading

Save this as `battery_status.sh` in your private Termux home, then run `bash battery_status.sh`. It calls the Android API once, so the charge level, charging state, and warning all come from the same response. Missing optional fields appear as `unknown`.

```bash
#!/data/data/com.termux/files/usr/bin/bash

if ! command -v jq >/dev/null 2>&1; then
    printf '%s\n' 'Install jq first: pkg install jq' >&2
    exit 1
fi
if ! reading=$(termux-battery-status); then
    printf '%s\n' 'Termux:API did not return a battery reading.' >&2
    exit 1
fi

if ! summary=$(printf '%s\n' "$reading" | jq -ers '
    select(length == 1) | .[0] | objects
    | def percent: numbers | select(. >= 0 and . <= 100 and . == floor);
      def field_label: strings | select(length > 0);
      def degrees: numbers | "\(.)°C";
      (.percentage | percent) as $charge
    | "Charge level: \($charge)%",
      "Status: \((.status | field_label) // "unknown")",
      "Temperature: \((.temperature | degrees) // "unknown")",
      "Health: \((.health | field_label) // "unknown")",
      "Power source: \((.plugged | field_label) // "unknown")",
      (if $charge < 20 then "Warning: battery charge is below 20%." else empty end)
' 2>/dev/null); then
    printf '%s\n' 'No usable battery percentage in the Termux:API response.' >&2
    exit 1
fi
printf '%s\n' "$summary"
```

For example:

```text
Charge level: 19%
Status: DISCHARGING
Temperature: 28.5°C
Health: GOOD
Power source: UNPLUGGED
Warning: battery charge is below 20%.
```

The script reports an error instead of inventing a charge level when the API call fails, the JSON is invalid, or the percentage is unavailable. To inspect what your phone actually returns, run `termux-battery-status` on its own. See the [upstream battery implementation](https://github.com/termux/termux-api/blob/master/app/src/main/java/com/termux/api/apis/BatteryStatusAPI.java) for the fields the add-on can report.

If you take readings periodically, test on your own phone before depending on the timing. Android can stop the Termux process or delay background execution; this script is not a replacement for a system battery alert.
