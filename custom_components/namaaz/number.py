"""Number platform for Namaaz Timer integration."""
from __future__ import annotations

from homeassistant.components.number import NumberEntity, NumberMode
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from . import DOMAIN


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up Namaaz Timer number entities."""
    async_add_entities([NamaazOffsetNumberEntity()])


class NamaazOffsetNumberEntity(NumberEntity):
    """Representation of the pre-adhan offset minutes number entity."""

    def __init__(self) -> None:
        """Initialize offset number entity."""
        self._attr_name = "Namaaz Adhan Offset Minutes"
        self._attr_unique_id = "namaaz_adhan_offset_number"
        self._attr_native_min_value = 5
        self._attr_native_max_value = 30
        self._attr_native_step = 1
        self._attr_native_value = 5
        self._attr_mode = NumberMode.BOX

    async def async_set_native_value(self, value: float) -> None:
        """Set new value."""
        self._attr_native_value = value
        self.async_write_ha_state()