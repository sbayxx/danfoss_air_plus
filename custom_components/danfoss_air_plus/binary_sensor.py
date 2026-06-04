from homeassistant.components.binary_sensor import BinarySensorEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN, BINARY_SENSOR_TYPES
from .coordinator import DanfossAirCoordinator


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    coordinator: DanfossAirCoordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities(
        DanfossAirBinarySensor(coordinator, entry, sensor_key, sensor_config)
        for sensor_key, sensor_config in BINARY_SENSOR_TYPES.items()
    )


class DanfossAirBinarySensor(CoordinatorEntity, BinarySensorEntity):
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
        self._attr_unique_id = f"{entry.entry_id}_{sensor_key}"
        self._attr_name = sensor_config["name"]
        self._attr_device_class = sensor_config["device_class"]
        self._attr_icon = sensor_config["icon"]
        self._attr_should_poll = False
        self._attr_has_entity_name = True

    @property
    def is_on(self):
        raw = self.coordinator.get_value(self._sensor_config["read_command"])
        if raw is None:
            return None
        return raw
