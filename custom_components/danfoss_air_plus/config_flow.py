import logging
from socket import AF_INET, SOCK_STREAM, socket as Socket, timeout as SocketTimeout

from pydanfossair.commands import ReadCommand
from pydanfossair.danfossclient import DanfossClient

import voluptuous as vol

from homeassistant import config_entries
from homeassistant.const import CONF_HOST
from homeassistant.core import HomeAssistant
from homeassistant.data_entry_flow import FlowResult

from .const import DOMAIN

_LOGGER = logging.getLogger(__name__)


async def validate_host(hass: HomeAssistant, host: str) -> str | None:
    def _try_connect():
        try:
            with Socket(AF_INET, SOCK_STREAM) as test_sock:
                test_sock.settimeout(5)
                test_sock.connect((host, 30046))
            client = DanfossClient(host)
            client.command(ReadCommand.outdoorTemperature)
            return None
        except SocketTimeout:
            return "Connection timed out - check IP address"
        except Exception as err:
            return str(err)

    return await hass.async_add_executor_job(_try_connect)


class DanfossAirPlusConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    VERSION = 1

    async def async_step_user(self, user_input=None) -> FlowResult:
        errors = {}

        if user_input is not None:
            host = user_input[CONF_HOST]
            error = await validate_host(self.hass, host)
            if error is not None:
                errors["base"] = "cannot_connect"
            else:
                safe_host = host.replace(".", "_")
                await self.async_set_unique_id(f"{DOMAIN}_{safe_host}")
                self._abort_if_unique_id_configured()
                return self.async_create_entry(
                    title=f"Danfoss Air+ ({host})",
                    data={CONF_HOST: host},
                )

        return self.async_show_form(
            step_id="user",
            data_schema=vol.Schema({
                vol.Required(CONF_HOST): str,
            }),
            errors=errors,
        )
