# Danfoss Air+

[![HACS Validation](https://github.com/sbayxx/danfoss_air_plus/actions/workflows/validate.yml/badge.svg)](https://github.com/sbayxx/danfoss_air_plus/actions/workflows/validate.yml)
[![hacs_badge](https://img.shields.io/badge/HACS-Custom-41BDF5.svg)](https://github.com/hacs/integration)

Modern Home Assistant integration for Danfoss Air HRV systems, replacing the legacy built-in `danfoss_air` component with full config flow support and complete entity coverage.

## Features

- **Config flow UI setup** — no YAML configuration needed
- **20 entities** covering all Danfoss Air capabilities
- **30-second polling** via `DataUpdateCoordinator`
- **Async TCP communication** (doesn't block the event loop)

### Sensors (12)

| Entity | Description |
|--------|-------------|
| Outdoor Temperature | Outside air temperature |
| Supply Temperature | Air temperature after heat exchanger |
| Extract Temperature | Air temperature before heat exchanger |
| Exhaust Temperature | Exhaust air temperature |
| Room Temperature | Temperature from the room dial |
| Room Temperature Calculated | Calculated room temperature |
| Humidity | Relative humidity |
| Remaining Filter Lifetime | Filter wear percentage |
| Fan Step | Current fan step (1–10, shown as 10–100%) |
| Supply Fan Speed | Supply fan RPM |
| Exhaust Fan Speed | Exhaust fan RPM |
| Dial Battery | Room dial battery level |

### Binary Sensors (2)

| Entity | Description |
|--------|-------------|
| Bypass Active | Whether bypass is currently engaged |
| Away Mode Active | Whether away mode is active |

### Switches (3)

| Entity | Description |
|--------|-------------|
| Boost | Temporarily increases fan speed |
| Bypass | Manually engage/disengage bypass |
| Automatic Bypass | Enable/disable automatic bypass control |

### Selects (2)

| Entity | Options |
|--------|---------|
| Operation Mode | `demand`, `program`, `manual` |
| Fan Step | 1–10 |

### Fan (1)

- Speed slider (1–10 steps, mapped to 10–100%)
- Turn on/off (off = step 1)
- Percentage presets

## Installation

### Via HACS (recommended)

1. Make sure [HACS](https://hacs.xyz) is installed in your Home Assistant
2. Go to **HACS → Integrations → Custom repositories**
3. Add this repository URL: `https://github.com/sbayxx/danfoss_air_plus`
4. Category: **Integration**
5. Click **Install** on the Danfoss Air+ card
6. Restart Home Assistant

### Manual installation

1. Copy the `custom_components/danfoss_air_plus/` folder to your Home Assistant `custom_components/` directory
2. Restart Home Assistant

## Configuration

1. Go to **Settings → Devices & Services → Add Integration**
2. Search for **Danfoss Air+**
3. Enter the **IP address** of your Danfoss Air CCM unit
4. Click Submit

The integration will validate the connection and create all entities automatically.

### Removing the built-in integration

If you previously used the built-in `danfoss_air` integration, remove its YAML configuration:

```yaml
# Remove this from configuration.yaml:
# danfoss_air:
#   host: 192.168.1.x
```

Then restart HA. No YAML is needed for Danfoss Air+ — everything is done through the UI.

## Known Limitations

- **Single connection**: The Danfoss Air CCM only accepts one TCP connection at a time. If you use the HRV PC-Tool, openHAB, or another client simultaneously, the integration will fail to connect.
- **No auto-discovery**: The CCM must be configured with a static IP or a DHCP reservation.
- **Read-only for some values**: Some registers are exposed as sensors that cannot be controlled (e.g., temperatures, fan speeds).

## Supported Hardware

- Danfoss Air CCM (Central Control Module)
- Danfoss Air HRV units compatible with the CCM

Tested with HA 2026.5.4 and pydanfossair 0.3.0.

## Troubleshooting

### "Cannot connect" during setup

1. Verify the IP address is correct
2. Ensure no other client (PC-Tool, openHAB) is connected to the CCM
3. Ping the CCM from your HA machine
4. Check that port 30046 is open: `nc -zv <ip> 30046`

### Entities show "unavailable"

1. The CCM may have a stale TCP connection — power cycle the CCM
2. Check that the CCM is powered on and has network connectivity

## Development

The component is structured as a standard HA custom component:

```
danfoss_air_plus/
├── __init__.py          # Platform setup
├── manifest.json        # Component manifest
├── const.py             # Constants and entity definitions
├── config_flow.py       # Config flow (UI setup)
├── coordinator.py       # DataUpdateCoordinator (polling)
├── sensor.py            # 12 sensor entities
├── binary_sensor.py     # 2 binary sensor entities
├── switch.py            # 3 switch entities
├── select.py            # 2 select entities
├── fan.py               # 1 fan entity
├── strings.json         # Config flow translations
└── translations/
    └── en.json          # English translations
```

## License

MIT
