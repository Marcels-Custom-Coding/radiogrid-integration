"""Konstanten für die Radio-Grid-Integration."""

DOMAIN = "radiogrid"

# Storage: landet unter <config>/.storage/radiogrid.pool – serverseitig,
# gemeinsam für ALLE Home-Assistant-Benutzer, überlebt Neustarts.
STORAGE_KEY = "radiogrid.pool"
STORAGE_VERSION = 1

# Event, das nach jedem Schreibvorgang gefeuert wird (für spätere Live-Updates).
EVENT_UPDATED = "radiogrid_updated"
