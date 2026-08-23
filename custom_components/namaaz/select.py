"""Select platform for Namaaz Timer integration."""
from __future__ import annotations

from homeassistant.components.select import SelectEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from . import DOMAIN

CATEGORIES = {
    "sura": "Surah",
    "dua": "Dua",
    "adhan": "Adhan",
}


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up Namaaz Timer select entities."""
    coordinator = hass.data[DOMAIN][entry.entry_id]

    entities = [
        NamaazSelectEntity(coordinator, cat_key, cat_name)
        for cat_key, cat_name in CATEGORIES.items()
    ]

    async_add_entities(entities)


class NamaazSelectEntity(CoordinatorEntity, SelectEntity):
    """Representation of a Namaaz audio select entity."""

    def __init__(self, coordinator, category_key: str, category_name: str) -> None:
        """Initialize the select entity."""
        super().__init__(coordinator)
        self._category_key = category_key
        self._category_name = category_name
        self._attr_name = f"Namaaz {category_name}"
        self._attr_unique_id = f"namaaz_{category_key}_select"
        self._attr_current_option = None

    @property
    def options(self) -> list[str]:
        """Return available options for the dropdown."""
        if not self.coordinator.data or self._category_key not in self.coordinator.data:
            return []
        options = [item["name"] for item in self.coordinator.data[self._category_key]]
        if self._attr_current_option is None and options:
            self._attr_current_option = options[0]
        return options

    @property
    def extra_state_attributes(self) -> dict[str, str] | None:
        """Return extra attributes including selected audio URL."""
        if not self.current_option or not self.coordinator.data:
            return None

        tracks = self.coordinator.data.get(self._category_key, [])
        match = next((t for t in tracks if t["name"] == self.current_option), None)
        if match:
            return {"url": match["url"]}
        return None

    async def async_select_option(self, option: str) -> None:
        """Change the selected option."""
        self._attr_current_option = option
        self.async_write_ha_state()