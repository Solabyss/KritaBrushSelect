# SPDX-License-Identifier: GPL-3.0-or-later
"""
KritaBrushSelect - Main Extension

Provides keyboard shortcuts for:
- Selecting brush preset tags
- Navigating through brushes in the current tag
"""

from krita import Krita, Extension

try:
    from PyQt6.QtGui import QPixmap, QIcon
except ImportError:
    from PyQt5.QtGui import QPixmap, QIcon

from .tag_manager import TagManager
from .brush_navigator import BrushNavigator


class KritaBrushSelectExtension(Extension):
    """Main extension class for KritaBrushSelect plugin."""

    def __init__(self, parent):
        super().__init__(parent)
        self._tag_manager = TagManager()
        self._brush_navigator = BrushNavigator(self._tag_manager)
        self._show_messages = True

    def setup(self):
        """Called when Krita is starting up."""
        # Load tag information from database
        self._tag_manager.refresh()

    def createActions(self, window):
        """Create actions for the plugin."""
        self._window = window
        self._tag_actions = {}

        # Tag selection actions (1-20)
        for i in range(1, 21):
            action_name = f"kritabrushselect_tag_{i}"
            # Get tag name if available
            tag_name = self._tag_manager.get_tag_by_index(i - 1)
            if tag_name:
                display_text = f"Tag {i}: {tag_name}"
            else:
                display_text = f"Tag {i}: (empty)"

            action = window.createAction(
                action_name,
                display_text,
                ""
            )
            action.triggered.connect(lambda checked, idx=i: self._select_tag(idx))
            self._tag_actions[i] = action

        # Navigation actions
        action_next = window.createAction(
            "kritabrushselect_next_brush",
            "Select Next Brush",
            ""
        )
        action_next.triggered.connect(self._select_next_brush)

        action_prev = window.createAction(
            "kritabrushselect_prev_brush",
            "Select Previous Brush",
            ""
        )
        action_prev.triggered.connect(self._select_previous_brush)

        # Refresh tags action
        action_refresh = window.createAction(
            "kritabrushselect_refresh_tags",
            "Refresh Tag List",
            ""
        )
        action_refresh.triggered.connect(self._refresh_tags)

    def _update_action_texts(self):
        """Update action texts with current tag names."""
        for i, action in self._tag_actions.items():
            tag_name = self._tag_manager.get_tag_by_index(i - 1)
            if tag_name:
                action.setText(f"Tag {i}: {tag_name}")
            else:
                action.setText(f"Tag {i}: (empty)")

    def _select_tag(self, tag_index):
        """Select a tag by its index (1-based)."""
        # Convert to 0-based index
        idx = tag_index - 1
        tag_name = self._tag_manager.get_tag_by_index(idx)

        if tag_name:
            success = self._brush_navigator.set_tag(tag_name)
            if success:
                preset_count = self._brush_navigator.get_preset_count()
                self._show_message(f"Tag: {tag_name}\n({preset_count} brushes)")
            else:
                self._show_message(f"Tag: {tag_name}\n(No brushes)")
        else:
            self._show_message(f"Tag {tag_index} not found")

    def _select_next_brush(self):
        """Select the next brush in the current tag."""
        current_tag = self._brush_navigator.get_current_tag()

        if not current_tag:
            self._show_message("No tag selected")
            return

        preset_name = self._brush_navigator.select_next()
        if preset_name:
            position = self._brush_navigator.get_current_position_info()
            self._show_brush_message(preset_name, position)
        else:
            self._show_message("No brushes in current tag")

    def _select_previous_brush(self):
        """Select the previous brush in the current tag."""
        current_tag = self._brush_navigator.get_current_tag()

        if not current_tag:
            self._show_message("No tag selected")
            return

        preset_name = self._brush_navigator.select_previous()
        if preset_name:
            position = self._brush_navigator.get_current_position_info()
            self._show_brush_message(preset_name, position)
        else:
            self._show_message("No brushes in current tag")

    def _refresh_tags(self):
        """Refresh tag information from the database."""
        success = self._tag_manager.refresh()
        if success:
            tag_count = self._tag_manager.get_tag_count()
            self._update_action_texts()
            self._show_message(f"Tags refreshed\n({tag_count} tags loaded)")
        else:
            self._show_message("Failed to refresh tags")

    def _show_message(self, message):
        """Show a floating message on the canvas."""
        if not self._show_messages:
            return

        window = Krita.instance().activeWindow()
        if window and window.activeView():
            window.activeView().showFloatingMessage(
                message,
                QIcon(),
                1000,  # Duration in ms
                1      # Priority
            )

    def _show_brush_message(self, preset_name, position):
        """Show a floating message with brush icon."""
        if not self._show_messages:
            return

        window = Krita.instance().activeWindow()
        if not window or not window.activeView():
            return

        # Get the brush preset icon
        all_presets = Krita.instance().resources('preset')
        icon = QIcon()

        if preset_name in all_presets:
            preset = all_presets[preset_name]
            icon = QIcon(QPixmap.fromImage(preset.image()))

        message = f"{preset_name}\n{position}"
        window.activeView().showFloatingMessage(message, icon, 1000, 1)
