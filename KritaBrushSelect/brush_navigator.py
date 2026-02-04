# SPDX-License-Identifier: GPL-3.0-or-later
"""
Brush Navigator for KritaBrushSelect

Handles navigation through brush presets within a selected tag.
"""

from krita import Krita


class BrushNavigator:
    """Navigates through brush presets within the current tag."""

    def __init__(self, tag_manager):
        self._tag_manager = tag_manager
        self._current_tag = None
        self._current_presets = []
        self._current_index = 0

    def set_tag(self, tag_name):
        """Set the current tag and load its presets."""
        self._current_tag = tag_name
        self._current_presets = self._tag_manager.get_presets_for_tag(tag_name)
        self._current_index = 0

        # Try to find current brush in the new tag's preset list
        self._sync_with_current_brush()

        return len(self._current_presets) > 0

    def _sync_with_current_brush(self):
        """Sync internal index with currently selected brush in Krita."""
        window = Krita.instance().activeWindow()
        if not window or len(window.views()) == 0:
            return

        current_preset = window.views()[0].currentBrushPreset()
        if current_preset:
            current_name = current_preset.name()
            if current_name in self._current_presets:
                self._current_index = self._current_presets.index(current_name)

    def get_current_tag(self):
        """Get the currently selected tag name."""
        return self._current_tag

    def get_preset_count(self):
        """Get the number of presets in the current tag."""
        return len(self._current_presets)

    def select_next(self):
        """Select the next brush preset in the current tag."""
        if not self._current_presets:
            return None

        self._current_index = (self._current_index + 1) % len(self._current_presets)
        return self._activate_current_preset()

    def select_previous(self):
        """Select the previous brush preset in the current tag."""
        if not self._current_presets:
            return None

        self._current_index = (self._current_index - 1) % len(self._current_presets)
        return self._activate_current_preset()

    def _activate_current_preset(self):
        """Activate the preset at the current index."""
        if not self._current_presets:
            return None

        preset_name = self._current_presets[self._current_index]
        return self._activate_preset_by_name(preset_name)

    def _activate_preset_by_name(self, preset_name):
        """Activate a brush preset by its name."""
        all_presets = Krita.instance().resources('preset')
        window = Krita.instance().activeWindow()

        if not window or len(window.views()) == 0:
            return None

        if preset_name in all_presets:
            preset = all_presets[preset_name]
            window.views()[0].activateResource(preset)
            return preset_name

        return None

    def get_current_preset_name(self):
        """Get the name of the currently selected preset."""
        if self._current_presets and 0 <= self._current_index < len(self._current_presets):
            return self._current_presets[self._current_index]
        return None

    def get_current_position_info(self):
        """Get position info string (e.g., '3/10')."""
        if self._current_presets:
            return f"{self._current_index + 1}/{len(self._current_presets)}"
        return "0/0"
