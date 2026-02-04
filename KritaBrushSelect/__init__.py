# SPDX-License-Identifier: GPL-3.0-or-later

from krita import Krita
from .kritabrushselect import KritaBrushSelectExtension

# Register the extension
Krita.instance().addExtension(KritaBrushSelectExtension(Krita.instance()))
