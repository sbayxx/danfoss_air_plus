import logging
from datetime import timedelta

from pydanfossair.danfossclient import DanfossClient
from pydanfossair.commands import ReadCommand

from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed
from homeassistant.core import HomeAssistant

from .const import DOMAIN, DEFAULT_SCAN_INTERVAL

_LOGGER = logging.getLogger(__name__)


class DanfossAirCoordinator(DataUpdateCoordinator):
    def __init__(self, hass: HomeAssistant, host: str) -> None:
        super().__init__(
            hass,
            _LOGGER,
            name=DOMAIN,
            update_interval=timedelta(seconds=DEFAULT_SCAN_INTERVAL),
        )
        self._client = DanfossClient(host)
        self._host = host

    async def _async_update_data(self):
        return await self.hass.async_add_executor_job(self._fetch_data)

    def _fetch_data(self):
        try:
            raw = self._client.read_all()
            data = {cmd.name: val for cmd, val in raw.items()}
            _LOGGER.debug("Fetched %d values from Danfoss Air", len(data))
            return data
        except Exception as err:
            raise UpdateFailed(f"Error communicating with Danfoss Air: {err}") from err

    def get_value(self, read_command: ReadCommand):
        return self.data.get(read_command.name) if self.data else None

    def execute_command(self, command):
        return self._client.command(command)

    async def async_execute_command(self, command):
        return await self.hass.async_add_executor_job(self._client.command, command)

    @property
    def host(self):
        return self._host
