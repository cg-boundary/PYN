# ------------------------------------------------------------------------------- #
# IMPORTS
# ------------------------------------------------------------------------------- #

from bpy.types import TEXT_HT_footer
from ..ops.text_editor import text_editor_is_active

# ------------------------------------------------------------------------------- #
# FOOTER
# ------------------------------------------------------------------------------- #

def draw_footer(self, context):
    is_active = text_editor_is_active(context)
    self.layout.alert = is_active
    text = "Stop Editor" if is_active else "Start Editor"
    icon = 'GHOST_ENABLED' if is_active else 'GHOST_DISABLED'
    self.layout.operator('pyn.text_editor', text=text, icon=icon)
    self.layout.alert = False

# ------------------------------------------------------------------------------- #
# REGISTER
# ------------------------------------------------------------------------------- #

def register():
    TEXT_HT_footer.prepend(draw_footer)


def unregister():
    TEXT_HT_footer.remove(draw_footer)
