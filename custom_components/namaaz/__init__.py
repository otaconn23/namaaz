"""Initialization for Namaaz Timer integration."""
from __future__ import annotations

import logging
from datetime import timedelta

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

DOMAIN = "namaaz"
PLATFORMS = ["select", "number", "text"]
MANIFEST_URL = "https://raw.githubusercontent.com/otaconn23/namaaz/main/manifest.json"

_LOGGER = logging.getLogger(__name__)


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Set up Namaaz Timer from a config entry."""
    session = async_get_clientsession(hass)

    async def async_fetch_manifest():
        try:
            async with session.get(MANIFEST_URL) as response:
                if response.status != 200:
                    raise UpdateFailed(f"Error fetching manifest: {response.status}")
                return await response.json(content_type=None)
        except Exception as err:
            raise UpdateFailed(f"Failed to connect to audio manifest: {err}") from err

    coordinator = DataUpdateCoordinator(
        hass,
        _LOGGER,
        name="Namaaz Audio Manifest",
        update_method=async_fetch_manifest,
        update_interval=timedelta(hours=1),
    )

    await coordinator.async_config_entry_first_refresh()

    hass.data.setdefault(DOMAIN, {})[entry.entry_id] = coordinator

    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)

    return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Unload a config entry."""
    unload_ok = await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
    if unload_ok:
        hass.data[DOMAIN].pop(entry.entry_id)
    return unload_ok