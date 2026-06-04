from pydanfossair.commands import ReadCommand

from homeassistant.components.select import SelectEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import (
    DOMAIN,
    OPERATION_MODE_COMMANDS,
    OPERATION_MODE_OPTIONS,
    FAN_STEP_COMMANDS,
    FAN_STEP_OPTIONS,
)
from .coordinator import DanfossAirCoordinator


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    coordinator: DanfossAirCoordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities([
        DanfossAirOperationModeSelect(coordinator, entry),
        DanfossAirFanStepSelect(coordinator, entry),
    ])


class DanfossAirOperationModeSelect(CoordinatorEntity, SelectEntity):
    def __init__(
        self,
        coordinator: DanfossAirCoordinator,
        entry: ConfigEntry,
    ) -> None:
        super().__init__(coordinator)
        self._attr_unique_id = f"{entry.entry_id}_operation_mode"
        self._attr_name = "Operation Mode"
        self._attr_icon = "mdi:state-machine"
        self._attr_options = OPERATION_MODE_OPTIONS
        self._attr_should_poll = False
        self._attr_has_entity_name = True

    @property
    def current_option(self):
        raw = self.coordinator.get_value(ReadCommand.operation_mode)
        if raw is None:
            return None
        return str(raw)

    async def async_select_option(self, option: str) -> None:
        command = OPERATION_MODE_COMMANDS.get(option)
        if command:
            await self.coordinator.async_execute_command(command)
            self.coordinator.data[ReadCommand.operation_mode.name] = option
            self.async_write_ha_state()


class DanfossAirFanStepSelect(CoordinatorEntity, SelectEntity):
    def __init__(
        self,
        coordinator: DanfossAirCoordinator,
        entry: ConfigEntry,
    ) -> None:
        super().__init__(coordinator)
        self._attr_unique_id = f"{entry.entry_id}_fan_step_select"
        self._attr_name = "Fan Step"
        self._attr_icon = "mdi:fan-speed"
        self._attr_options = FAN_STEP_OPTIONS
        self._attr_should_poll = False
        self._attr_has_entity_name = True

    @property
    def current_option(self):
        raw = self.coordinator.get_value(ReadCommand.fan_step)
        if raw is None:
            return None
        step = int(raw) // 10
        return str(step)

    async def async_select_option(self, option: str) -> None:
        step = int(option)
        command = FAN_STEP_COMMANDS.get(step)
        if command:
            await self.coordinator.async_execute_command(command)
            self.coordinator.data[ReadCommand.fan_step.name] = step * 10
            self.async_write_ha_state()
