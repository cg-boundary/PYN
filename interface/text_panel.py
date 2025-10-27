# ------------------------------------------------------------------------------- #
# IMPORTS
# ------------------------------------------------------------------------------- #

import bpy
from ..utils.addon import user_prefs
from ..utils.text import poll_text_editor
from ..ops.text_editor import text_editor_is_active

# ------------------------------------------------------------------------------- #
# BASE
# ------------------------------------------------------------------------------- #

class PYN_TextPanel(bpy.types.Panel):
    bl_label = 'PYN_TextPanel'
    bl_space_type = 'TEXT_EDITOR'
    bl_region_type = 'UI'
    bl_category = "PYN"
    bl_options = {'DEFAULT_CLOSED'}

    @classmethod
    def poll(cls, context):
        return poll_text_editor(context)

# ------------------------------------------------------------------------------- #
# PANELS
# ------------------------------------------------------------------------------- #

class PYN_PT_TextEditor(PYN_TextPanel):
    bl_label = "Editor"
    bl_options = {'HEADER_LAYOUT_EXPAND'}

    def draw(self, context):
        box = self.layout.box()
        row = box.row()
        is_active = text_editor_is_active(context)
        row.alert = is_active
        text = "Stop Editor" if is_active else "Start Editor"
        icon = 'GHOST_ENABLED' if is_active else 'GHOST_DISABLED'
        row.operator('pyn.text_editor', text=text, icon=icon)


class PYN_PT_TextLibarary(PYN_TextPanel):
    bl_label = "Library"

    def draw(self, context):
        prefs = user_prefs()
        tmi = prefs.settings.text_module_importer
        tmi.draw_modules(context, self.layout)
