"""Radio Grid – gemeinsamer, serverseitiger Sender-Speicher für alle HA-Benutzer.

Stellt zwei WebSocket-Befehle bereit, die die Lovelace-Karten `radiogrid-card`
nutzen, sobald diese Integration installiert ist:

    radiogrid/get  ->  { data: <pool|null> }
    radiogrid/set  ->  speichert den Pool, { success: true }

Ohne diese Integration fällt die Karte automatisch auf den (pro Benutzer
getrennten) Frontend-User-Storage zurück.
"""

from __future__ import annotations

import voluptuous as vol

from homeassistant.components import websocket_api
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers import config_validation as cv
from homeassistant.helpers.storage import Store
from homeassistant.helpers.typing import ConfigType

from .const import DOMAIN, EVENT_UPDATED, STORAGE_KEY, STORAGE_VERSION

# Nur über den Config-Flow einrichtbar, keine YAML-Konfiguration.
CONFIG_SCHEMA = cv.config_entry_only_config_schema(DOMAIN)


async def async_setup(hass: HomeAssistant, config: ConfigType) -> bool:
    """Nichts über YAML nötig – die Einrichtung läuft über den Config-Flow."""
    return True


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Store anlegen und WebSocket-Befehle registrieren (einmalig)."""
    if DOMAIN not in hass.data:
        hass.data[DOMAIN] = Store(hass, STORAGE_VERSION, STORAGE_KEY)
        websocket_api.async_register_command(hass, ws_get)
        websocket_api.async_register_command(hass, ws_set)
    return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Die WS-Befehle bleiben registriert; nichts weiter abzubauen."""
    return True


@websocket_api.websocket_command({vol.Required("type"): "radiogrid/get"})
@websocket_api.async_response
async def ws_get(
    hass: HomeAssistant,
    connection: websocket_api.ActiveConnection,
    msg: dict,
) -> None:
    """Gemeinsamen Sender-Pool zurückgeben (für jeden angemeldeten Benutzer)."""
    store: Store = hass.data[DOMAIN]
    data = await store.async_load()
    connection.send_result(msg["id"], {"data": data})


@websocket_api.websocket_command(
    {
        vol.Required("type"): "radiogrid/set",
        vol.Required("data"): dict,
    }
)
@websocket_api.async_response
async def ws_set(
    hass: HomeAssistant,
    connection: websocket_api.ActiveConnection,
    msg: dict,
) -> None:
    """Gemeinsamen Sender-Pool speichern und andere Clients informieren."""
    store: Store = hass.data[DOMAIN]
    await store.async_save(msg["data"])
    hass.bus.async_fire(EVENT_UPDATED)
    connection.send_result(msg["id"], {"success": True})
