# SPDX-License-Identifier: GPL-3.0-or-later
"""
Tag Manager for KritaBrushSelect

Reads tag information from Krita's SQLite resource cache database.
"""

import os
import sqlite3
from pathlib import Path


class TagManager:
    """Manages brush preset tags by reading from Krita's SQLite database."""

    def __init__(self):
        self._tags = {}  # {tag_name: [preset_name, ...]}
        self._tag_list = []  # Ordered list of tag names
        self._db_path = self._find_database_path()

    def _find_database_path(self):
        """Find the Krita resource cache database path based on OS."""
        import sys

        if sys.platform == 'darwin':  # macOS
            base_path = Path.home() / 'Library' / 'Application Support' / 'Krita'
        elif sys.platform == 'win32':  # Windows
            base_path = Path(os.environ.get('APPDATA', '')) / 'krita'
        else:  # Linux
            base_path = Path.home() / '.local' / 'share' / 'krita'

        db_path = base_path / 'resourcecache.sqlite'
        return db_path if db_path.exists() else None

    def refresh(self):
        """Refresh tag information from the database."""
        self._tags = {}
        self._tag_list = []

        if not self._db_path or not self._db_path.exists():
            print(f"KritaBrushSelect: Database not found at {self._db_path}")
            return False

        try:
            conn = sqlite3.connect(str(self._db_path))
            cursor = conn.cursor()

            # Get all tags for paintoppresets (brush presets)
            # The database structure may vary, so we try different approaches
            query = """
                SELECT DISTINCT t.name, r.name as preset_name
                FROM tags t
                JOIN resource_tags rt ON t.id = rt.tag_id
                JOIN resources r ON rt.resource_id = r.id
                JOIN resource_types rtype ON r.resource_type_id = rtype.id
                WHERE rtype.name = 'paintoppresets'
                AND t.active = 1
                AND r.status = 1
                ORDER BY t.id, r.name
            """

            try:
                cursor.execute(query)
                rows = cursor.fetchall()

                for tag_name, preset_name in rows:
                    if tag_name not in self._tags:
                        self._tags[tag_name] = []
                        self._tag_list.append(tag_name)
                    self._tags[tag_name].append(preset_name)

            except sqlite3.OperationalError as e:
                # Try alternative query structure
                print(f"KritaBrushSelect: First query failed, trying alternative: {e}")
                self._try_alternative_query(cursor)

            conn.close()
            print(f"KritaBrushSelect: Loaded {len(self._tag_list)} tags")
            return True

        except Exception as e:
            print(f"KritaBrushSelect: Error reading database: {e}")
            return False

    def _try_alternative_query(self, cursor):
        """Try alternative database query structure."""
        try:
            # List all tables to understand the structure
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
            tables = cursor.fetchall()
            print(f"KritaBrushSelect: Available tables: {[t[0] for t in tables]}")

            # Try to find tags table structure
            cursor.execute("PRAGMA table_info(tags)")
            columns = cursor.fetchall()
            print(f"KritaBrushSelect: Tags table columns: {columns}")

            # Try simpler query
            query = """
                SELECT DISTINCT t.name, r.name
                FROM tags t
                JOIN resource_tags rt ON t.id = rt.tag_id
                JOIN resources r ON rt.resource_id = r.id
                WHERE t.name IS NOT NULL
                ORDER BY t.id, r.name
            """
            cursor.execute(query)
            rows = cursor.fetchall()

            for tag_name, preset_name in rows:
                if tag_name and preset_name:
                    if tag_name not in self._tags:
                        self._tags[tag_name] = []
                        self._tag_list.append(tag_name)
                    self._tags[tag_name].append(preset_name)

        except Exception as e:
            print(f"KritaBrushSelect: Alternative query also failed: {e}")

    def get_tag_list(self):
        """Get ordered list of tag names."""
        return self._tag_list.copy()

    def get_presets_for_tag(self, tag_name):
        """Get list of preset names for a given tag."""
        return self._tags.get(tag_name, []).copy()

    def get_tag_by_index(self, index):
        """Get tag name by index (0-based)."""
        if 0 <= index < len(self._tag_list):
            return self._tag_list[index]
        return None

    def get_tag_count(self):
        """Get the number of tags."""
        return len(self._tag_list)
