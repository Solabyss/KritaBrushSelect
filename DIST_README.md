# Krita Brush Select Plugin

A Krita plugin that allows you to:
1. Select brush tags via shortcuts (up to 20 tags supported).
2. Cycle through next/previous brushes within the selected tag using shortcuts.
3. Automatically detect tag names from Krita's database.

## Installation

1. Unzip `KritaBrushSelect_v1.0.zip`.
2. Copy the `KritaBrushSelect` folder to your Krita resources folder:
   - **Windows**: `%APPDATA%\krita\pykrita\`
   - **macOS**: `~/Library/Application Support/Krita/pykrita/`
   - **Linux**: `~/.local/share/krita/pykrita/`
3. Copy the `kritabrushselect.action` file to your Krita actions folder:
   - **Windows**: `%APPDATA%\krita\actions\`
   - **macOS**: `~/Library/Application Support/Krita/actions/`
   - **Linux**: `~/.local/share/krita/actions/`
4. Restart Krita.
5. Enable the plugin in **Settings > Configure Krita > Python Plugin Manager**.
6. Restart Krita again.
7. Configure shortcuts in **Settings > Configure Krita > Keyboard Shortcuts** (search for "Krita Brush Select").

## Usage

- Assign shortcuts to "Select Tag X" to switch tags.
- Assign shortcuts to "Select Next Brush" and "Select Previous Brush" to cycle through brushes.
- Use "Refresh Tag List" if you add or rename tags.

The plugin sorts tags by their ID (creation order), so existing shortcuts won't change when you rename tags. New tags are added to the end.
