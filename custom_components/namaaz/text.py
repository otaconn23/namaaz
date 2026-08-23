"""Text platform for Namaaz Timer integration."""
from __future__ import annotations

from homeassistant.components.text import TextEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from . import DOMAIN


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up Namaaz Timer text entities."""
    async_add_entities([NamaazTargetDevicesTextEntity()])


class NamaazTargetDevicesTextEntity(TextEntity):
    """Representation of the target devices text entity."""

    def __init__(self) -> None:
        """Initialize target devices text entity."""
        self._attr_name = "Namaaz Target Devices"
        self._attr_unique_id = "namaaz_target_devices_text"
        self._attr_native_value = "media_player.living_room_speaker"

    async def async_set_value(self, value: str) -> None:
        """Set new text value."""
        self._attr_native_value = value
        self.async_write_ha_state()