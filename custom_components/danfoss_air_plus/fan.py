import math

from pydanfossair.commands import ReadCommand

from homeassistant.components.fan import FanEntity, FanEntityFeature
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity
from homeassistant.util.percentage import (
    percentage_to_ranged_value,
    ranged_value_to_percentage,
)

from .const import DOMAIN, FAN_STEP_COMMANDS
from .coordinator import DanfossAirCoordinator

SPEED_MIN = 1
SPEED_MAX = 10


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    coordinator: DanfossAirCoordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities([DanfossAirFan(coordinator, entry)])


class DanfossAirFan(CoordinatorEntity, FanEntity):
    def __init__(
        self,
        coordinator: DanfossAirCoordinator,
        entry: ConfigEntry,
    ) -> None:
        super().__init__(coordinator)
        self._attr_unique_id = f"{entry.entry_id}_fan"
        self._attr_name = "Fan"
        self._attr_icon = "mdi:fan"
        self._attr_should_poll = False
        self._attr_has_entity_name = True
        self._attr_supported_features = (
            FanEntityFeature.SET_SPEED | FanEntityFeature.TURN_OFF | FanEntityFeature.TURN_ON
        )
        self._attr_speed_count = SPEED_MAX

    @property
    def is_on(self):
        raw = self.coordinator.get_value(ReadCommand.fan_step)
        if raw is None:
            return None
        return int(raw) > 0

    @property
    def percentage(self):
        raw = self.coordinator.get_value(ReadCommand.fan_step)
        if raw is None:
            return None
        step = int(raw) // 10
        return ranged_value_to_percentage((SPEED_MIN, SPEED_MAX), step)

    async def async_set_percentage(self, percentage: int) -> None:
        step = math.ceil(percentage_to_ranged_value((SPEED_MIN, SPEED_MAX), percentage))
        command = FAN_STEP_COMMANDS.get(step)
        if command:
            await self.coordinator.async_execute_command(command)
            self.coordinator.data[ReadCommand.fan_step.name] = step * 10
            self.async_write_ha_state()

    async def async_turn_on(self, speed=None, percentage=None, preset_mode=None, **kwargs):
        if percentage is not None:
            await self.async_set_percentage(percentage)
        else:
            await self.async_set_percentage(50)

    async def async_turn_off(self, **kwargs):
        command = FAN_STEP_COMMANDS.get(1)
        if command:
            await self.coordinator.async_execute_command(command)
            self.coordinator.data[ReadCommand.fan_step.name] = 10
            self.async_write_ha_state()
