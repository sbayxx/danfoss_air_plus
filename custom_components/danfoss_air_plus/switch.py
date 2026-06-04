from homeassistant.components.switch import SwitchEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN, SWITCH_TYPES
from .coordinator import DanfossAirCoordinator


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    coordinator: DanfossAirCoordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities(
        DanfossAirSwitch(coordinator, entry, switch_key, switch_config)
        for switch_key, switch_config in SWITCH_TYPES.items()
    )


class DanfossAirSwitch(CoordinatorEntity, SwitchEntity):
    def __init__(
        self,
        coordinator: DanfossAirCoordinator,
        entry: ConfigEntry,
        switch_key: str,
        switch_config: dict,
    ) -> None:
        super().__init__(coordinator)
        self._switch_key = switch_key
        self._switch_config = switch_config
        self._attr_unique_id = f"{entry.entry_id}_{switch_key}"
        self._attr_name = switch_config["name"]
        self._attr_icon = switch_config["icon"]
        self._attr_should_poll = False
        self._attr_has_entity_name = True

    @property
    def is_on(self):
        raw = self.coordinator.get_value(self._switch_config["read_command"])
        if raw is None:
            return None
        return raw

    async def async_turn_on(self, **kwargs):
        await self.coordinator.async_execute_command(self._switch_config["on_command"])
        self.coordinator.data[
            self._switch_config["read_command"].name
        ] = True
        self.async_write_ha_state()

    async def async_turn_off(self, **kwargs):
        await self.coordinator.async_execute_command(self._switch_config["off_command"])
        self.coordinator.data[
            self._switch_config["read_command"].name
        ] = False
        self.async_write_ha_state()
