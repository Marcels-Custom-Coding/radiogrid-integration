"""Config-Flow: eine einzige Instanz, keine Eingabefelder."""

from __future__ import annotations

from homeassistant.config_entries import ConfigFlow

from .const import DOMAIN


class RadioGridConfigFlow(ConfigFlow, domain=DOMAIN):
    """Ein-Klick-Einrichtung über Einstellungen -> Geräte & Dienste."""

    VERSION = 1

    async def async_step_user(self, user_input=None):
        await self.async_set_unique_id(DOMAIN)
        self._abort_if_unique_id_configured()
        if user_input is not None:
            return self.async_create_entry(title="Radio Grid", data={})
        return self.async_show_form(step_id="user")
