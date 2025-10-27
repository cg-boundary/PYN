# ------------------------------------------------------------------------------- #
# IMPORTS
# ------------------------------------------------------------------------------- #

from bpy.types import AddonPreferences
from bpy.props import EnumProperty, PointerProperty
from ..utils import addon
from .addon_settings import PYN_PROP_AddonSettings

# ------------------------------------------------------------------------------- #
# ADDON
# ------------------------------------------------------------------------------- #

TAB_OPTS = (
    ('SETTINGS', "Settings", ""),
)


class PYN_ADDON_Prefs(AddonPreferences):
    bl_idname = addon.get_addon_name()
    settings : PointerProperty(type=PYN_PROP_AddonSettings, name="Settings")
    tabs: EnumProperty(items=TAB_OPTS, default='SETTINGS')


    def draw(self, context):
        layout = self.layout
        if self.tabs == 'SETTINGS':
            pass
