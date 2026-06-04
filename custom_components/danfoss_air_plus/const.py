from pydanfossair.commands import ReadCommand, UpdateCommand

DOMAIN = "danfoss_air_plus"
CONF_HOST = "host"

DEFAULT_SCAN_INTERVAL = 30

SENSOR_TYPES = {
    "exhaust_temperature": {
        "name": "Exhaust Temperature",
        "read_command": ReadCommand.exhaustTemperature,
        "unit": "°C",
        "device_class": "temperature",
        "state_class": "measurement",
        "icon": "mdi:thermometer",
    },
    "outdoor_temperature": {
        "name": "Outdoor Temperature",
        "read_command": ReadCommand.outdoorTemperature,
        "unit": "°C",
        "device_class": "temperature",
        "state_class": "measurement",
        "icon": "mdi:thermometer",
    },
    "supply_temperature": {
        "name": "Supply Temperature",
        "read_command": ReadCommand.supplyTemperature,
        "unit": "°C",
        "device_class": "temperature",
        "state_class": "measurement",
        "icon": "mdi:thermometer",
    },
    "extract_temperature": {
        "name": "Extract Temperature",
        "read_command": ReadCommand.extractTemperature,
        "unit": "°C",
        "device_class": "temperature",
        "state_class": "measurement",
        "icon": "mdi:thermometer",
    },
    "room_temperature": {
        "name": "Room Temperature",
        "read_command": ReadCommand.roomTemperature,
        "unit": "°C",
        "device_class": "temperature",
        "state_class": "measurement",
        "icon": "mdi:thermometer",
    },
    "room_temperature_calculated": {
        "name": "Room Temperature Calculated",
        "read_command": ReadCommand.roomTemperatureCalculated,
        "unit": "°C",
        "device_class": "temperature",
        "state_class": "measurement",
        "icon": "mdi:thermometer",
    },
    "humidity": {
        "name": "Humidity",
        "read_command": ReadCommand.humidity,
        "unit": "%",
        "device_class": "humidity",
        "state_class": "measurement",
        "icon": "mdi:water-percent",
    },
    "filter_percent": {
        "name": "Remaining Filter Lifetime",
        "read_command": ReadCommand.filterPercent,
        "unit": "%",
        "device_class": None,
        "state_class": "measurement",
        "icon": "mdi:air-filter",
    },
    "fan_step": {
        "name": "Fan Step",
        "read_command": ReadCommand.fan_step,
        "unit": "%",
        "device_class": None,
        "state_class": "measurement",
        "icon": "mdi:fan",
    },
    "exhaust_fan_speed": {
        "name": "Exhaust Fan Speed",
        "read_command": ReadCommand.exhaust_fan_speed,
        "unit": "RPM",
        "device_class": None,
        "state_class": "measurement",
        "icon": "mdi:fan",
    },
    "supply_fan_speed": {
        "name": "Supply Fan Speed",
        "read_command": ReadCommand.supply_fan_speed,
        "unit": "RPM",
        "device_class": None,
        "state_class": "measurement",
        "icon": "mdi:fan",
    },
    "dial_battery": {
        "name": "Dial Battery",
        "read_command": ReadCommand.battery_percent,
        "unit": "%",
        "device_class": "battery",
        "state_class": None,
        "icon": "mdi:battery",
    },
}

BINARY_SENSOR_TYPES = {
    "bypass_active": {
        "name": "Bypass Active",
        "read_command": ReadCommand.bypass,
        "device_class": "opening",
        "icon": "mdi:swap-horizontal-bold",
    },
    "away_mode_active": {
        "name": "Away Mode Active",
        "read_command": ReadCommand.away_mode,
        "device_class": None,
        "icon": "mdi:exit-run",
    },
}

SWITCH_TYPES = {
    "boost": {
        "name": "Boost",
        "read_command": ReadCommand.boost,
        "on_command": UpdateCommand.boost_activate,
        "off_command": UpdateCommand.boost_deactivate,
        "icon": "mdi:rocket-launch",
    },
    "bypass": {
        "name": "Bypass",
        "read_command": ReadCommand.bypass,
        "on_command": UpdateCommand.bypass_activate,
        "off_command": UpdateCommand.bypass_deactivate,
        "icon": "mdi:swap-horizontal-bold",
    },
    "automatic_bypass": {
        "name": "Automatic Bypass",
        "read_command": ReadCommand.automatic_bypass,
        "on_command": UpdateCommand.automatic_bypass_activate,
        "off_command": UpdateCommand.automatic_bypass_deactivate,
        "icon": "mdi:swap-horizontal-bold",
    },
}

FAN_STEP_COMMANDS = {
    1: UpdateCommand.set_fan_step_1,
    2: UpdateCommand.set_fan_step_2,
    3: UpdateCommand.set_fan_step_3,
    4: UpdateCommand.set_fan_step_4,
    5: UpdateCommand.set_fan_step_5,
    6: UpdateCommand.set_fan_step_6,
    7: UpdateCommand.set_fan_step_7,
    8: UpdateCommand.set_fan_step_8,
    9: UpdateCommand.set_fan_step_9,
    10: UpdateCommand.set_fan_step_10,
}

OPERATION_MODE_COMMANDS = {
    "demand": UpdateCommand.operation_mode_demand,
    "program": UpdateCommand.operation_mode_program,
    "manual": UpdateCommand.operation_mode_manual,
}

OPERATION_MODE_OPTIONS = list(OPERATION_MODE_COMMANDS.keys())
FAN_STEP_OPTIONS = [str(i) for i in range(1, 11)]
