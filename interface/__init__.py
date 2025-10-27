# ------------------------------------------------------------------------------- #
# IMPORTS
# ------------------------------------------------------------------------------- #

from .node_panel import PYN_PT_NodeOperators
from .text_panel import PYN_PT_TextEditor, PYN_PT_TextLibarary
from . import text_footer

# ------------------------------------------------------------------------------- #
# REGISTER
# ------------------------------------------------------------------------------- #

CLASSES = (
    # Node
    PYN_PT_NodeOperators,
    # Text
    PYN_PT_TextEditor,
    PYN_PT_TextLibarary,
)


def register():
    # Classes
    from bpy.utils import register_class
    for cls in CLASSES:
        register_class(cls)
    # Footer
    text_footer.register()


def unregister():
    # Footer
    text_footer.unregister()
    # Classes
    from bpy.utils import unregister_class
    for cls in reversed(CLASSES):
        unregister_class(cls)
