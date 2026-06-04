from homeassistant.components.sensor import SensorEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import UnitOfTemperature, PERCENTAGE, REVOLUTIONS_PER_MINUTE
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN, SENSOR_TYPES
from .coordinator import DanfossAirCoordinator


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    coordinator: DanfossAirCoordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities(
        DanfossAirSensor(coordinator, entry, sensor_key, sensor_config)
        for sensor_key, sensor_config in SENSOR_TYPES.items()
    )


class DanfossAirSensor(CoordinatorEntity, SensorEntity):
    def __init__(
        self,
        coordinator: DanfossAirCoordinator,
        entry: ConfigEntry,
        sensor_key: str,
        sensor_config: dict,
    ) -> None:
        super().__init__(coordinator)
        self._sensor_key = sensor_key
        self._sensor_config = sensor_config
        device_class = sensor_config["device_class"]
        state_class = sensor_config["state_class"]
        self._attr_unique_id = f"{entry.entry_id}_{sensor_key}"
        self._attr_name = sensor_config["name"]
        self._attr_device_class = device_class
        self._attr_state_class = state_class
        self._attr_icon = sensor_config["icon"]
        self._attr_should_poll = False
        self._attr_has_entity_name = True

    @property
    def native_value(self):
        raw = self.coordinator.get_value(self._sensor_config["read_command"])
        return raw

    @property
    def native_unit_of_measurement(self):
        return self._sensor_config["unit"]
